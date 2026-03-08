// dictionary_loader.h
// Responsible for loading words from a dictionary file (dictionary.txt)

#pragma once

#include "trie.h"
#include <string>

using namespace std;

namespace VocabParser {

    int loadFromFile(const string& filePath, LexTree& trie);

}
