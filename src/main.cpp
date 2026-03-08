// main.cpp
// Entry point for the Autocomplete Typing Assistant.

#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <iostream>
#include <string>
#include <vector>

#include "trie.h"
#include "dictionary_loader.h"
#include "buffer_manager.h"
#include "autocomplete_engine.h"
#include "keyboard_hook.h"
#include "suggestion_ui.h"
#include "app_filter.h"

using namespace std;

static LexTree              coreLexicon;
static StreamTracker     inputBuf;
static Predictor* predictEng  = nullptr;
static FloatOverlay*     overlayMgr        = nullptr;

static bool activeEmit = false;

void applyToken(const string& word) {
    activeEmit = true;

    size_t prefixLen = inputBuf.length();

    size_t totalEvents = (prefixLen + word.length() + 1) * 2;

    vector<INPUT> inputs(totalEvents);
    size_t idx = 0;

    for (size_t i = 0; i < prefixLen; i++) {
        inputs[idx].type       = INPUT_KEYBOARD;
        inputs[idx].ki.wVk     = VK_BACK;
        inputs[idx].ki.dwFlags = 0;
        idx++;

        inputs[idx].type       = INPUT_KEYBOARD;
        inputs[idx].ki.wVk     = VK_BACK;
        inputs[idx].ki.dwFlags = KEYEVENTF_KEYUP;
        idx++;
    }

    for (char ch : word) {
        inputs[idx].type       = INPUT_KEYBOARD;
        inputs[idx].ki.wScan   = static_cast<WORD>(ch);
        inputs[idx].ki.dwFlags = KEYEVENTF_UNICODE;
        idx++;

        inputs[idx].type       = INPUT_KEYBOARD;
        inputs[idx].ki.wScan   = static_cast<WORD>(ch);
        inputs[idx].ki.dwFlags = KEYEVENTF_UNICODE | KEYEVENTF_KEYUP;
        idx++;
    }

    inputs[idx].type       = INPUT_KEYBOARD;
    inputs[idx].ki.wScan   = static_cast<WORD>(' ');
    inputs[idx].ki.dwFlags = KEYEVENTF_UNICODE;
    idx++;

    inputs[idx].type       = INPUT_KEYBOARD;
    inputs[idx].ki.wScan   = static_cast<WORD>(' ');
    inputs[idx].ki.dwFlags = KEYEVENTF_UNICODE | KEYEVENTF_KEYUP;
    idx++;

    SendInput(static_cast<UINT>(totalEvents), inputs.data(), sizeof(INPUT));

    inputBuf.clear();
    overlayMgr->hide();

    activeEmit = false;
}

void refreshOverlay() {
    if (inputBuf.isReady()) {
        vector<string> suggestions =
            predictEng->getSuggestions(inputBuf.getBuffer(), 5);

        if (!suggestions.empty()) {
            overlayMgr->showSuggestions(inputBuf.getBuffer(), suggestions);
        } else {
            overlayMgr->hide();
        }
    } else {
        overlayMgr->hide();
    }
}

bool keyInterceptor(DWORD vkCode, bool isKeyDown) {
    if (!isKeyDown) return false;

    if (activeEmit) return false;

    if (ContextFilter::isCurrentAppExcluded()) {
        if (inputBuf.length() > 0 || overlayMgr->isVisible()) {
            inputBuf.clear();
            overlayMgr->hide();
        }
        return false;
    }

    if (overlayMgr->isVisible()) {
        if (vkCode == VK_UP) {
            overlayMgr->moveSelectionUp();
            return true;
        }

        if (vkCode == VK_DOWN) {
            overlayMgr->moveSelectionDown();
            return true;
        }

        if (vkCode == VK_TAB) {
            string selected = overlayMgr->getSelectedSuggestion();
            if (!selected.empty()) {
                applyToken(selected);
            }
            return true;
        }

        if (vkCode == VK_ESCAPE) {
            overlayMgr->hide();
            return true;
        }
    }

    if (vkCode == VK_BACK) {
        inputBuf.removeLastCharacter();
        refreshOverlay();
        return false;
    }

    if (vkCode == VK_SPACE || vkCode == VK_RETURN ||
        vkCode == VK_OEM_PERIOD || vkCode == VK_OEM_COMMA ||
        vkCode == VK_OEM_1 ||
        vkCode == VK_OEM_2 ||
        vkCode == VK_OEM_7) {
        inputBuf.clear();
        overlayMgr->hide();
        return false;
    }

    if (vkCode >= 0x41 && vkCode <= 0x5A) {
        char ch = static_cast<char>(vkCode - 0x41 + 'a');
        inputBuf.addCharacter(ch);
        refreshOverlay();
        return false;
    }

    return false;
}

string getExeDirectory() {
    char exePath[MAX_PATH];
    GetModuleFileNameA(nullptr, exePath, MAX_PATH);

    string dir(exePath);
    size_t lastSlash = dir.find_last_of("\\/");
    if (lastSlash != string::npos) {
        return dir.substr(0, lastSlash + 1);
    }

    return dir;
}

int WINAPI WinMain(HINSTANCE hInstance, HINSTANCE, LPSTR, int) {
    AllocConsole();

    #ifdef _MSC_VER
    #pragma warning(disable: 4996)  // suppress deprecation warning on MSVC
    #endif
    freopen("CONOUT$", "w", stdout);
    freopen("CONOUT$", "w", stderr);

    cout << "========================================" << endl;
    cout << "  LexiSuggest v1.0                      " << endl;
    cout << "========================================" << endl;
    cout << endl;

    string exeDir = getExeDirectory();
    
    string exclPath = exeDir + "excluded_apps.txt";
    ContextFilter::loadExclusions(exclPath);

    string dictPath = exeDir + "dictionary.txt";
    cout << "[Main] Loading dictionary from: " << dictPath << endl;

    int wordCount = VocabParser::loadFromFile(dictPath, coreLexicon);
    if (wordCount == 0) {
        cerr << "[Main] WARNING: No words loaded! "
                  << "Make sure dictionary.txt is next to the executable."
                  << endl;
        MessageBoxA(nullptr,
            "Could not load dictionary.txt!\n"
            "Place the file next to the executable.",
            "LexiSuggest - Error",
            MB_OK | MB_ICONERROR);
        return 1;
    }

    Predictor engine(coreLexicon);
    predictEng = &engine;

    FloatOverlay ui;
    overlayMgr = &ui;

    if (!ui.create(hInstance)) {
        cerr << "[Main] Failed to create suggestion UI." << endl;
        return 1;
    }

    if (!OsIntercept::install(keyInterceptor)) {
        cerr << "[Main] Failed to install keyboard hook." << endl;
        return 1;
    }

    cout << endl;
    cout << "[Main] LexiSuggest is running!" << endl;
    cout << "[Main] Start typing in any application." << endl;
    cout << "[Main] Close this console window to exit." << endl;
    cout << endl;
    cout << "Controls:" << endl;
    cout << "  Up/Down Arrow  - Navigate suggestions" << endl;
    cout << "  Tab            - Accept suggestion" << endl;
    cout << "  Escape         - Dismiss suggestions" << endl;
    cout << endl;

    MSG msg;
    while (GetMessage(&msg, nullptr, 0, 0)) {
        TranslateMessage(&msg);
        DispatchMessage(&msg);
    }

    OsIntercept::uninstall();

    cout << "[Main] LexiSuggest stopped." << endl;

    FreeConsole();

    return 0;
}
