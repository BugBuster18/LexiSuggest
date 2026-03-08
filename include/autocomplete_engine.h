// autocomplete_engine.h
// The autocomplete engine ties together the LexTree and the StreamTracker.

#pragma once

#include "trie.h"
#include <string>
#include <vector>

using namespace std;

class Predictor {
public:
    explicit Predictor(const LexTree& trie);

    vector<string> getSuggestions(const string& prefix, int maxResults = 5) const;

private:
    const LexTree& trie;
};
