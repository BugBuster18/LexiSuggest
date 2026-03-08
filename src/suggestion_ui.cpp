// suggestion_ui.cpp
// Minimal modern autocomplete UI widget.

#include "suggestion_ui.h"
#include <iostream>

using namespace std;

static FloatOverlay* g_instance = nullptr;

namespace UIStyle {
    constexpr COLORREF BG = RGB(22, 22, 32);
    constexpr COLORREF HEADER_TEXT = RGB(150, 150, 160);
    constexpr COLORREF TEXT_NORMAL = RGB(220, 220, 225);
    constexpr COLORREF TEXT_SEL = RGB(255, 255, 255);
    constexpr COLORREF SEL_BG = RGB(26, 42, 74);
    constexpr COLORREF ACCENT = RGB(0, 212, 255);
    constexpr COLORREF BORDER = RGB(40, 40, 50);
    constexpr COLORREF HINT_TEXT = RGB(100, 100, 110);
    constexpr int WIDTH = 320;
    constexpr int ITEM_H = 44;
    constexpr int HEADER_H = 44;
    constexpr int FOOTER_H = 34;
    constexpr int PAD_X = 18;
    constexpr int CORNER = 12;
}

static HFONT MakeFont(int size, bool bold = false) {
    return CreateFont(
        size, 0, 0, 0,
        bold ? FW_SEMIBOLD : FW_NORMAL,
        FALSE, FALSE, FALSE,
        DEFAULT_CHARSET,
        OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS,
        CLEARTYPE_QUALITY,
        DEFAULT_PITCH | FF_SWISS,
        TEXT("Segoe UI")
    );
}

static void FillRoundRect(HDC hdc, RECT r, int radius, COLORREF color) {
    HBRUSH br = CreateSolidBrush(color);
    HRGN rgn = CreateRoundRectRgn(r.left, r.top, r.right, r.bottom, radius * 2, radius * 2);
    FillRgn(hdc, rgn, br);
    DeleteObject(rgn);
    DeleteObject(br);
}

static void FrameRoundRect(HDC hdc, RECT r, int radius, COLORREF color) {
    HPEN pen = CreatePen(PS_SOLID, 1, color);
    HPEN op = (HPEN)SelectObject(hdc, pen);
    HBRUSH nb = (HBRUSH)GetStockObject(NULL_BRUSH);
    HBRUSH ob = (HBRUSH)SelectObject(hdc, nb);
    RoundRect(hdc, r.left, r.top, r.right, r.bottom, radius * 2, radius * 2);
    SelectObject(hdc, op);
    SelectObject(hdc, ob);
    DeleteObject(pen);
}

FloatOverlay::FloatOverlay()
    : hwnd(nullptr), hInstance(nullptr), selectedIndex(0),
      onSelection(nullptr), visible(false) {
    g_instance = this;
}

FloatOverlay::~FloatOverlay() {
    if (hwnd) DestroyWindow(hwnd);
    g_instance = nullptr;
}

bool FloatOverlay::create(HINSTANCE hInst) {
    this->hInstance = hInst;

    WNDCLASSEX wc    = {};
    wc.cbSize        = sizeof(WNDCLASSEX);
    wc.lpfnWndProc   = FloatOverlay::windowProc;
    wc.hInstance     = hInst;
    wc.lpszClassName = TEXT("MinimalAutocompleteUI");
    wc.hbrBackground = nullptr;
    wc.hCursor       = LoadCursor(nullptr, IDC_ARROW);

    if (!RegisterClassEx(&wc)) {
        DWORD err = GetLastError();
        if (err != ERROR_CLASS_ALREADY_EXISTS) {
            cerr << "[FloatOverlay] RegisterClassEx failed: " << err << "\n";
            return false;
        }
    }

    hwnd = CreateWindowEx(
        WS_EX_TOPMOST | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE,
        TEXT("MinimalAutocompleteUI"),
        TEXT(""),
        WS_POPUP,
        0, 0, UIStyle::WIDTH, 100,
        nullptr, nullptr, hInst, nullptr
    );

    if (!hwnd) {
        cerr << "[FloatOverlay] CreateWindowEx failed: " << GetLastError() << "\n";
        return false;
    }

    cout << "[FloatOverlay] Minimal popup created (Fixed bottom-right).\n";
    return true;
}

void FloatOverlay::showSuggestions(const string& prefix, const vector<string>& suggestions) {
    activeHead = prefix;
    activeTokens = suggestions;
    selectedIndex = 0;

    if (suggestions.empty()) { hide(); return; }

    int height = calculateHeight();
    positionAdaptiveFixed();

    SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, UIStyle::WIDTH, height,
                 SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW);

    HRGN rgn = CreateRoundRectRgn(0, 0, UIStyle::WIDTH, height,
                                  UIStyle::CORNER * 2, UIStyle::CORNER * 2);
    SetWindowRgn(hwnd, rgn, TRUE);

    ShowWindow(hwnd, SW_SHOWNOACTIVATE);
    visible = true;
    InvalidateRect(hwnd, nullptr, TRUE);
}

void FloatOverlay::hide() {
    ShowWindow(hwnd, SW_HIDE);
    visible = false;
    activeTokens.clear();
    activeHead.clear();
    selectedIndex = 0;
}

void FloatOverlay::moveSelectionUp() {
    if (!activeTokens.empty() && selectedIndex > 0) {
        selectedIndex--;
        InvalidateRect(hwnd, nullptr, TRUE);
    }
}

void FloatOverlay::moveSelectionDown() {
    if (!activeTokens.empty() &&
        selectedIndex < static_cast<int>(activeTokens.size()) - 1) {
        selectedIndex++;
        InvalidateRect(hwnd, nullptr, TRUE);
    }
}

string FloatOverlay::getSelectedSuggestion() const {
    if (selectedIndex >= 0 &&
        selectedIndex < static_cast<int>(activeTokens.size()))
        return activeTokens[selectedIndex];
    return "";
}

bool FloatOverlay::isVisible() const { return visible; }

void FloatOverlay::setSelectionCallback(SelectionCallback cb) { onSelection = cb; }

HWND FloatOverlay::getWindowHandle() const { return hwnd; }

int FloatOverlay::calculateHeight() const {
    return UIStyle::HEADER_H 
         + static_cast<int>(activeTokens.size()) * UIStyle::ITEM_H 
         + UIStyle::FOOTER_H 
         + 6;
}

void FloatOverlay::positionAdaptiveFixed() {
    int height = calculateHeight();
    RECT workArea;
    SystemParametersInfo(SPI_GETWORKAREA, 0, &workArea, 0);

    int defaultX = workArea.right - UIStyle::WIDTH - 24;
    int defaultY = workArea.bottom - height - 24;
    
    int finalX = defaultX;
    int finalY = defaultY;

    HWND fgWindow = GetForegroundWindow();
    DWORD threadId = GetWindowThreadProcessId(fgWindow, NULL);
    GUITHREADINFO guiInfo = {};
    guiInfo.cbSize = sizeof(GUITHREADINFO);

    bool dodged = false;
    RECT uiRect = { defaultX, defaultY, defaultX + UIStyle::WIDTH, defaultY + height };
    
    int buf = 120; 

    if (GetGUIThreadInfo(threadId, &guiInfo) && guiInfo.hwndCaret) {
        POINT ptBottom = { guiInfo.rcCaret.left, guiInfo.rcCaret.bottom };
        ClientToScreen(guiInfo.hwndCaret, &ptBottom);
        
        POINT ptTop = { guiInfo.rcCaret.left, guiInfo.rcCaret.top };
        ClientToScreen(guiInfo.hwndCaret, &ptTop);

        if (ptBottom.x >= uiRect.left - buf && ptTop.y <= uiRect.bottom + buf &&
            ptBottom.y >= uiRect.top - buf && ptBottom.x <= uiRect.right + buf) {
            
            finalX = workArea.left + 24;
            dodged = true;
        }
    }
    
    if (!dodged) {
        POINT ptMouse;
        if (GetCursorPos(&ptMouse)) {
            if (ptMouse.x >= uiRect.left - buf && ptMouse.y >= uiRect.top - buf) {
                finalX = workArea.left + 24;
            }
        }
    }

    SetWindowPos(hwnd, HWND_TOPMOST, finalX, finalY, 0, 0, SWP_NOSIZE | SWP_NOACTIVATE);
}

void FloatOverlay::paint(HDC hdc) {
    RECT cr;
    GetClientRect(hwnd, &cr);
    int W = cr.right;
    int H = cr.bottom;

    HDC memDC = CreateCompatibleDC(hdc);
    HBITMAP memBmp = CreateCompatibleBitmap(hdc, W, H);
    HBITMAP oldBmp = (HBITMAP)SelectObject(memDC, memBmp);

    FillRoundRect(memDC, cr, UIStyle::CORNER, UIStyle::BG);

    HFONT headerFont = MakeFont(-16, true);
    HFONT oldF = (HFONT)SelectObject(memDC, headerFont);
    SetBkMode(memDC, TRANSPARENT);
    SetTextColor(memDC, UIStyle::HEADER_TEXT);

    RECT headerR = { UIStyle::PAD_X, 10, W - UIStyle::PAD_X, 10 + UIStyle::HEADER_H };
    string title = activeHead + "_";
    wstring wTitle(title.begin(), title.end());
    DrawTextW(memDC, wTitle.c_str(), -1, &headerR, DT_LEFT | DT_VCENTER | DT_SINGLELINE);
    SelectObject(memDC, oldF);
    DeleteObject(headerFont);

    HFONT itemFont = MakeFont(-20, false);
    oldF = (HFONT)SelectObject(memDC, itemFont);

    int currentY = UIStyle::HEADER_H;

    for (int i = 0; i < static_cast<int>(activeTokens.size()); i++) {
        RECT itemR = { 
            UIStyle::PAD_X, currentY, 
            W - UIStyle::PAD_X, currentY + UIStyle::ITEM_H 
        };

        if (i == selectedIndex) {
            FillRoundRect(memDC, itemR, 6, UIStyle::SEL_BG);
            
            RECT accentR = { itemR.left, itemR.top + 6, itemR.left + 3, itemR.bottom - 6 };
            FillRoundRect(memDC, accentR, 2, UIStyle::ACCENT);

            SetTextColor(memDC, UIStyle::TEXT_SEL);
        } else {
            SetTextColor(memDC, UIStyle::TEXT_NORMAL);
        }

        RECT textRect = { itemR.left + 12, itemR.top, itemR.right - 8, itemR.bottom };
        wstring ws(activeTokens[i].begin(), activeTokens[i].end());
        DrawTextW(memDC, ws.c_str(), -1, &textRect, DT_LEFT | DT_VCENTER | DT_SINGLELINE | DT_END_ELLIPSIS);

        currentY += UIStyle::ITEM_H;
    }
    SelectObject(memDC, oldF);
    DeleteObject(itemFont);

    currentY += 4;
    HFONT hintFont = MakeFont(-14, false);
    oldF = (HFONT)SelectObject(memDC, hintFont);
    SetTextColor(memDC, UIStyle::HINT_TEXT);
    
    RECT hintR = { UIStyle::PAD_X, currentY, W - UIStyle::PAD_X, currentY + UIStyle::FOOTER_H };
    DrawTextW(memDC, L"Tab \x21E5", -1, &hintR, DT_RIGHT | DT_VCENTER | DT_SINGLELINE);
    
    SelectObject(memDC, oldF);
    DeleteObject(hintFont);

    FrameRoundRect(memDC, cr, UIStyle::CORNER, UIStyle::BORDER);

    BitBlt(hdc, 0, 0, W, H, memDC, 0, 0, SRCCOPY);

    SelectObject(memDC, oldBmp);
    DeleteObject(memBmp);
    DeleteDC(memDC);
}

LRESULT CALLBACK FloatOverlay::windowProc(HWND hwnd, UINT msg,
                                           WPARAM wParam, LPARAM lParam) {
    switch (msg) {
        case WM_PAINT: {
            PAINTSTRUCT ps;
            HDC hdc = BeginPaint(hwnd, &ps);
            if (g_instance) g_instance->paint(hdc);
            EndPaint(hwnd, &ps);
            return 0;
        }

        case WM_ERASEBKGND:
            return 1;

        case WM_MOUSEACTIVATE:
            return MA_NOACTIVATE;

        default:
            return DefWindowProc(hwnd, msg, wParam, lParam);
    }
}