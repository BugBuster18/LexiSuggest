// dictionary_loader.cpp
// Reads a text file line by line and inserts each word into the LexTree.

#include "dictionary_loader.h"
#include <fstream>
#include <iostream>
#include <algorithm>

using namespace std;

namespace VocabParser {

    int loadFromFile(const string& filePath, LexTree& trie) {
        ifstream file(filePath);

        if (!file.is_open()) {
            cerr << "[VocabParser] ERROR: Could not open file: "
                 << filePath << endl;
            return 0;
        }

        int wordCount = 0;
        string line;

        while (getline(file, line)) {
            size_t start = line.find_first_not_of(" \t\r\n");
            size_t end   = line.find_last_not_of(" \t\r\n");

            if (start == string::npos) {
                continue;
            }

            string word = line.substr(start, end - start + 1);
            int frequency = 10000000 - wordCount;

            size_t spacePos = word.find_first_of(" \t");
            if (spacePos != string::npos) {
                string part1 = word.substr(0, spacePos);
                string part2 = word.substr(word.find_first_not_of(" \t", spacePos));

                try {
                    if (isdigit(part1[0])) {
                        frequency = stoi(part1);
                        word = part2;
                    } else if (isdigit(part2[0])) {
                        frequency = stoi(part2);
                        word = part1;
                    }
                } catch(...) {}
            }

            bool valid = true;
            for (char ch : word) {
                if (!isalpha(static_cast<unsigned char>(ch))) {
                    valid = false;
                    break;
                }
            }

            if (valid && !word.empty()) {
                trie.insert(word, frequency);
                wordCount++;
            }
        }

        file.close();

        cout << "[VocabParser] Loaded " << wordCount
             << " words from: " << filePath << endl;

        return wordCount;
    }

}
