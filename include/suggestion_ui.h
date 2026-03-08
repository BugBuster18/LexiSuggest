// suggestion_ui.h
// Manages the floating suggestion popup window.

#pragma once

#include <windows.h>
#include <string>
#include <vector>
#include <functional>

using namespace std;

class FloatOverlay {
public:
    using SelectionCallback = function<void(const string& selectedWord)>;

    FloatOverlay();
    ~FloatOverlay();

    bool create(HINSTANCE hInstance);

    void showSuggestions(const string& prefix, const vector<string>& suggestions);

    void hide();

    void moveSelectionUp();
    void moveSelectionDown();

    string getSelectedSuggestion() const;

    bool isVisible() const;

    void setSelectionCallback(SelectionCallback callback);

    HWND getWindowHandle() const;

    static LRESULT CALLBACK windowProc(HWND hwnd, UINT msg, WPARAM wParam, LPARAM lParam);

private:
    HWND hwnd;
    HINSTANCE hInstance;
    string activeHead;
    vector<string> activeTokens;
    int selectedIndex;
    SelectionCallback onSelection;
    bool visible;

    int calculateHeight() const;

    void paint(HDC hdc);

    void positionAdaptiveFixed();
};
