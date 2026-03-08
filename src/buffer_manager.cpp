// buffer_manager.cpp
// Implementation of the typing buffer manager.

#include "buffer_manager.h"

StreamTracker::StreamTracker() : buffer("") {}

void StreamTracker::addCharacter(char ch) {
    buffer += ch;
}

void StreamTracker::removeLastCharacter() {
    if (!buffer.empty()) {
        buffer.pop_back();
    }
}

void StreamTracker::clear() {
    buffer.clear();
}

const string& StreamTracker::getBuffer() const {
    return buffer;
}

bool StreamTracker::isReady() const {
    return buffer.length() >= MIN_PREFIX_LENGTH;
}

size_t StreamTracker::length() const {
    return buffer.length();
}
