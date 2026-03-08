// buffer_manager.h
// Manages the "typing buffer" -- the word the user is currently typing.

#pragma once

#include <string>

using namespace std;

class StreamTracker {
public:
    StreamTracker();

    void addCharacter(char ch);

    void removeLastCharacter();

    void clear();

    const string& getBuffer() const;

    bool isReady() const;

    size_t length() const;

private:
    string buffer;

    static const size_t MIN_PREFIX_LENGTH = 2;
};
