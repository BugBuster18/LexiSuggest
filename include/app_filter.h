// app_filter.h
// Component to detect the currently focused application and filter

#pragma once

#include <string>

using namespace std;

namespace ContextFilter {
    void loadExclusions(const string& filePath);

    bool isCurrentAppExcluded();
}
