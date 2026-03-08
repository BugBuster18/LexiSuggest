// trie.cpp
// Implementation of the LexTree (Prefix Tree).

#include "trie.h"
#include <algorithm>  // for sort

LexTree::LexTree() : root(make_unique<LexNode>()) {}

void LexTree::insert(const string& word, int frequency) {
    LexNode* current = root.get();

    for (char ch : word) {
        char lowerCh = static_cast<char>(tolower(ch));

        if (current->children.find(lowerCh) == current->children.end()) {
            current->children[lowerCh] = make_unique<LexNode>();
        }

        current = current->children[lowerCh].get();
    }

    current->isTerminal = true;
    current->frequency = max(current->frequency, frequency);
}

vector<string> LexTree::matchHead(const string& prefix, int maxResults) const {
    vector<string> results;

    const LexNode* current = root.get();

    string lowerPrefix;
    for (char ch : prefix) {
        lowerPrefix += static_cast<char>(tolower(ch));
    }

    for (char ch : lowerPrefix) {
        auto it = current->children.find(ch);
        if (it == current->children.end()) {
            return results;
        }
        current = it->second.get();
    }

    vector<pair<int, string>> allMatches;
    harvestTokens(current, lowerPrefix, allMatches);

    sort(allMatches.begin(), allMatches.end(), [](const pair<int, string>& a, const pair<int, string>& b) {
        if (a.first != b.first) return a.first > b.first;
        return a.second < b.second;
    });

    for (int i = 0; i < min((int)allMatches.size(), maxResults); i++) {
        results.push_back(allMatches[i].second);
    }

    return results;
}

bool LexTree::contains(const string& word) const {
    const LexNode* current = root.get();

    for (char ch : word) {
        char lowerCh = static_cast<char>(tolower(ch));
        auto it = current->children.find(lowerCh);
        if (it == current->children.end()) {
            return false;
        }
        current = it->second.get();
    }

    return current->isTerminal;
}

void LexTree::harvestTokens(const LexNode* node,
                        const string& current,
                        vector<pair<int, string>>& results) const {
    if (node->isTerminal) {
        results.push_back({node->frequency, current});
    }

    vector<char> sortedKeys;
    for (const auto& pair : node->children) {
        sortedKeys.push_back(pair.first);
    }
    sort(sortedKeys.begin(), sortedKeys.end());

    for (char ch : sortedKeys) {
        harvestTokens(node->children.at(ch).get(), current + ch, results);
    }
}

vector<string> LexTree::findProximity(const string& word, int maxEditDistance, int maxResults) const {
    string lowerWord;
    for (char ch : word) lowerWord += static_cast<char>(tolower(ch));

    if (lowerWord.empty()) return {};

    int cols = static_cast<int>(lowerWord.length()) + 1;
    vector<int> currentRow(cols);
    for (int i = 0; i < cols; ++i) {
        currentRow[i] = i;
    }

    vector<tuple<int, int, string>> allMatches;

    for (const auto& pair : root->children) {
        if (pair.first != lowerWord[0]) continue;

        string childCharStr;
        childCharStr += pair.first;
        dfsProximityWalk(pair.second.get(), childCharStr, lowerWord, currentRow, allMatches, maxEditDistance);
    }

    sort(allMatches.begin(), allMatches.end(), [](const tuple<int, int, string>& a, const tuple<int, int, string>& b) {
        if (get<0>(a) != get<0>(b)) return get<0>(a) < get<0>(b);
        if (get<1>(a) != get<1>(b)) return get<1>(a) > get<1>(b);
        return get<2>(a) < get<2>(b);
    });

    vector<string> results;
    for (int i = 0; i < min((int)allMatches.size(), maxResults); i++) {
        results.push_back(get<2>(allMatches[i]));
    }

    return results;
}

void LexTree::dfsProximityWalk(const LexNode* node,
                          const string& currentWord,
                          const string& targetWord,
                          const vector<int>& prevRow,
                          vector<tuple<int, int, string>>& results,
                          int maxEditDistance) const {
    
    int cols = static_cast<int>(targetWord.length()) + 1;
    vector<int> currentRow(cols);
    currentRow[0] = prevRow[0] + 1;

    int minVal = currentRow[0];

    char ch = currentWord.back();

    for (int i = 1; i < cols; i++) {
        int insertCost  = currentRow[i - 1] + 1;
        int deleteCost  = prevRow[i] + 1;
        int replaceCost = prevRow[i - 1];

        if (targetWord[i - 1] != ch) {
            replaceCost++;
        }

        currentRow[i] = min({insertCost, deleteCost, replaceCost});
        if (currentRow[i] < minVal) {
            minVal = currentRow[i];
        }
    }

    int finalDistance = currentRow.back();
    if (finalDistance <= maxEditDistance && node->isTerminal) {
        results.push_back(make_tuple(finalDistance, node->frequency, currentWord));
    }

    if (minVal <= maxEditDistance) {
        vector<char> sortedKeys;
        for (const auto& pair : node->children) {
            sortedKeys.push_back(pair.first);
        }
        sort(sortedKeys.begin(), sortedKeys.end());
        
        for (char nextCh : sortedKeys) {
            dfsProximityWalk(node->children.at(nextCh).get(), currentWord + nextCh, targetWord, currentRow, results, maxEditDistance);
        }
    }
}
