// autocomplete_engine.cpp
// Implementation of the autocomplete engine.

#include "autocomplete_engine.h"

Predictor::Predictor(const LexTree& trie) : trie(trie) {}

vector<string> Predictor::getSuggestions(
    const string& prefix, int maxResults) const {

    if (prefix.empty()) {
        return {};
    }

    vector<string> results = trie.matchHead(prefix, maxResults);

    if (results.empty() && prefix.length() >= 3) {
        int distance = (prefix.length() <= 4) ? 1 : 2;
        results = trie.findProximity(prefix, distance, maxResults);
    }

    return results;
}
