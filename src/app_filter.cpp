// app_filter.cpp
// Implementation of the application-aware input filter.

#include "app_filter.h"
#include <windows.h>

#ifndef PROCESS_QUERY_LIMITED_INFORMATION
#define PROCESS_QUERY_LIMITED_INFORMATION 0x1000
#endif

#include <iostream>
#include <fstream>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <cctype>

using namespace std;

namespace ContextFilter {

    static vector<string> excludedApps;
    static unordered_map<DWORD, bool> pidCache;
    
    static DWORD lastPid = 0;
    static bool lastResult = false;

    static string toLower(const string& str) {
        string lowerStr = str;
        transform(lowerStr.begin(), lowerStr.end(), lowerStr.begin(),
            [](unsigned char c){ return tolower(c); });
        return lowerStr;
    }

    void loadExclusions(const string& filePath) {
        ifstream file(filePath);
        if (!file.is_open()) {
            cout << "[ContextFilter] No exclusion file found at " << filePath 
                 << ", using defaults." << endl;
            excludedApps = {"code.exe", "cmd.exe", "powershell.exe", "windowsterminal.exe"};
            return;
        }

        int count = 0;
        string line;
        while (getline(file, line)) {
            size_t start = line.find_first_not_of(" \t\r\n");
            size_t end = line.find_last_not_of(" \t\r\n");
            if (start != string::npos) {
                string app = toLower(line.substr(start, end - start + 1));
                if (!app.empty()) {
                    excludedApps.push_back(app);
                    count++;
                }
            }
        }
        cout << "[ContextFilter] Loaded " << count << " excluded apps." << endl;
    }

    bool isCurrentAppExcluded() {
        HWND fgWindow = GetForegroundWindow();
        if (!fgWindow) return false;

        DWORD pid = 0;
        GetWindowThreadProcessId(fgWindow, &pid);
        
        if (pid == 0) return false;

        if (pid == lastPid) {
            return lastResult;
        }

        auto it = pidCache.find(pid);
        if (it != pidCache.end()) {
            lastPid = pid;
            lastResult = it->second;
            return lastResult;
        }

        bool excluded = false;
        HANDLE hProcess = OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, FALSE, pid);
        if (hProcess) {
            char path[MAX_PATH] = {0};
            DWORD size = MAX_PATH;
            
            typedef BOOL (WINAPI *QueryFullProcImgNameA_t)(HANDLE, DWORD, LPSTR, PDWORD);
            static QueryFullProcImgNameA_t pQueryFullProcessImageNameA = 
                (QueryFullProcImgNameA_t)GetProcAddress(GetModuleHandleA("kernel32.dll"), "QueryFullProcessImageNameA");

            if (pQueryFullProcessImageNameA && pQueryFullProcessImageNameA(hProcess, 0, path, &size)) {
                string strPath(path);
                size_t lastSlash = strPath.find_last_of("\\/");
                string exeName = (lastSlash != string::npos) ? strPath.substr(lastSlash + 1) : strPath;
                exeName = toLower(exeName);

                for (const string& excludedApp : excludedApps) {
                    if (exeName == excludedApp) {
                        excluded = true;
                        break;
                    }
                }
            }
            CloseHandle(hProcess);
        }

        pidCache[pid] = excluded;
        lastPid = pid;
        lastResult = excluded;

        return excluded;
    }

}
