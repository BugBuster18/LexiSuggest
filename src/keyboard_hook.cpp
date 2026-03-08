// keyboard_hook.cpp
// Implementation of the global low-level keyboard hook.

#include "keyboard_hook.h"
#include <iostream>

using namespace std;

namespace OsIntercept {

    static HHOOK hookHandle = nullptr;
    static KeyCallback userCallback = nullptr;

    bool install(KeyCallback callback) {
        userCallback = callback;

        hookHandle = SetWindowsHookEx(
            WH_KEYBOARD_LL,
            hookProc,
            GetModuleHandle(nullptr),
            0
        );

        if (hookHandle == nullptr) {
            cerr << "[OsIntercept] ERROR: Failed to install hook. "
                 << "Error code: " << GetLastError() << endl;
            return false;
        }

        cout << "[OsIntercept] Global keyboard hook installed successfully."
             << endl;
        return true;
    }

    void uninstall() {
        if (hookHandle != nullptr) {
            UnhookWindowsHookEx(hookHandle);
            hookHandle = nullptr;
            cout << "[OsIntercept] Keyboard hook removed." << endl;
        }
    }

    LRESULT CALLBACK hookProc(int nCode, WPARAM wParam, LPARAM lParam) {
        if (nCode >= 0 && userCallback) {
            KBDLLHOOKSTRUCT* keyData = reinterpret_cast<KBDLLHOOKSTRUCT*>(lParam);

            bool isKeyDown = (wParam == WM_KEYDOWN || wParam == WM_SYSKEYDOWN);

            bool isInjected = (keyData->flags & LLKHF_INJECTED) != 0;

            if (!isInjected) {
                bool consumed = userCallback(keyData->vkCode, isKeyDown);
                if (consumed) {
                    return 1;
                }
            }
        }

        return CallNextHookEx(hookHandle, nCode, wParam, lParam);
    }

}
