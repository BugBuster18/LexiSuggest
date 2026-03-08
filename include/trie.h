// trie.h
// Header for the LexTree (Prefix Tree) data structure.

#pragma once

#include <string>
#include <vector>
#include <unordered_map>
#include <memory>
#include <tuple>

using namespace std;

struct LexNode {
    unordered_map<char, unique_ptr<LexNode>> children;
    bool isTerminal = false;
    int frequency = 0;
};

class LexTree {
public:
    LexTree();

    void insert(const string& word, int frequency = 0);

    vector<string> matchHead(const string& prefix, int maxResults = 5) const;

    vector<string> findProximity(const string& word, int maxEditDistance = 2, int maxResults = 5) const;

    bool contains(const string& word) const;

private:
    unique_ptr<LexNode> root;

    void harvestTokens(const LexNode* node,
                      const string& current,
                      vector<pair<int, string>>& results) const;

    void dfsProximityWalk(const LexNode* node, 
                          const string& currentWord,
                          const string& targetWord,
                          const vector<int>& prevRow,
                          vector<tuple<int, int, string>>& results,
                          int maxEditDistance) const;
};
