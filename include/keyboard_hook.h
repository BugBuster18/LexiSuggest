// keyboard_hook.h
// Global keyboard hook using the Win32 API.

#pragma once

#include <windows.h>
#include <functional>

using namespace std;

namespace OsIntercept {

    using KeyCallback = function<bool(DWORD vkCode, bool isKeyDown)>;

    bool install(KeyCallback callback);

    void uninstall();

    LRESULT CALLBACK hookProc(int nCode, WPARAM wParam, LPARAM lParam);

}
