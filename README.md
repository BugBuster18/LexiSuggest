# LexiSuggest

A blazing-fast, system-wide predictive typing and autocomplete assistant for Windows, built entirely in **C++17** using the underlying **Win32 API**. 

Running silently in the background, it provides intelligent, frequency-ranked word completions across almost any desktop application. It features a thoroughly optimized **Trie (Prefix Tree) + Levenshtein Automaton** engine for exact-prefix and fuzzy typo spell-correction, along with a custom, minimal Graphical User Interface (GUI) engineered to calculate physical screen bounds and intelligently dodge the user's cursor dynamically.

---

## ✨ Features

- **System-Wide Keyboard Hooking**: Leverages low-level Win32 hooks (`SetWindowsHookEx`) to transparently capture, buffer, and filter user keystrokes in real-time without stealing application focus.
- **Ultra-Fast Prefix Matching**: Implements a highly optimized **Trie (Prefix Tree)** data structure for `O(K)` time-complexity word lookups, handling dictionaries with tens of thousands of words instantly.
- **Typo-Tolerant "Fuzzy" Search**: Integrates a **Dynamic Programming Levenshtein Automaton** directly into the Trie's Depth-First Search (DFS) traversal. If you misspell a word (e.g., `"reciept"` instead of `"receipt"`), the algorithm calculates edit-distance bounds, prunes invalid paths dynamically, and resolves the correct spelling.
- **Frequency-Based Ranking**: Prioritizes suggestions based on real-world usage frequencies combined mathematically with edit-distance priority, ensuring the most statistically likely intent is always promoted to the top.
- **Adaptive UI with Collision Dodging**: The assistant's UI stays securely anchored but uses `GetGUIThreadInfo` to track the exact screen coordinates of the user's typing caret. If the user's typing approaches the widget, the UI calculates the collision and instantly dodges out of the way to prevent occlusion.
- **Application-Aware Filtering**: Implements a dynamic foreground process tracker (`GetForegroundWindow`, `QueryFullProcessImageNameA`) utilizing a local Process ID (PID) cache. Automatically suspends autocomplete logic when power apps (like VS Code, CMD, PowerShell) are focused.
- **Flicker-Free Rendering**: The custom UI is rendered purely via GDI (Graphics Device Interface). It utilizes double-buffering (`BitBlt` with Memory Device Contexts) to ensure complex UI redraws happen without a single frame of flickering.

---

## 🛠 Tech Stack & Algorithms

- **Language**: C++17
- **OS APIs**: Win32 API, GDI (Graphics Device Interface)
- **Compilers Supported**: MinGW-w64 (g++), MSVC (cl.exe)
- **Core Algorithms**: 
  - Trie (Prefix Tree) 
  - Depth-First Search (DFS) Graph Traversal
  - Dynamic Programming (Levenshtein Distance Automata)

---

## 🏗 Architecture / Core Modules

1. **`main.cpp` / `keyboard_hook`**: Core event loop and low-level system keyboard interrupt hooks. Captures input and injects processed completions back into the OS using `SendInput`.
2. **`trie`**: The algorithmic heart of the engine. Parses character inputs incrementally and performs DFS traversals to fetch exact matches. Also dynamically computes Levenshtein matrices against active graph branches to retrieve misspelled fuzzy suggestions.
3. **`buffer_manager`**: Maintains a rolling buffer of the user's currently typed word, safely handling backspaces, whitespace delimitations, and capitalization.
4. **`suggestion_ui`**: Manages a transparent `WS_EX_TOPMOST` layered window. Calculates complex screen metrics to render the suggestions aesthetically and adaptively.
5. **`app_filter`**: Listens to OS process swapping. Loads the `excluded_apps.txt` configuration and bypasses the assistant if the user switches to a blacklisted executable.

---

## 🚀 Building the Project

### Windows (Local Compilation)
Ensure you have **MinGW (g++)** or **MSVC (cl.exe)** installed.
```powershell
.\build.ps1
```
The compiled executable and dictionaries will automatically be output to the `build/` directory. Simply run `LexiSuggest.exe` from there. (The produced executable is fully statically linked and infinitely portable!)

### Docker (Cross-Compilation Build System)
Because this is a native Windows Win32 application, you cannot *run* it directly in standard Linux Docker. However, you can use the provided `Dockerfile` to create a clean, reproducible build environment that cross-compiles the Windows `.exe` using Ubuntu!
```bash
docker build -t autocomplete-builder .
# This compiles the source and extracts the final .exe to your host machine
docker run --rm -v ${PWD}:/app/out autocomplete-builder cp LexiSuggest.exe /app/out/
```

---

## 💼 Resume Bullet Points

If you are featuring this project on your resume, here are highly technical bullet points summarizing the engineering impact:

* **Engineered a blazing-fast, system-wide autocomplete assistant** for Windows in C++17, leveraging low-level Win32 API keyboard hooks (`SetWindowsHookEx`) to seamlessly intercept and process keystrokes across the OS in real-time.
* **Implemented an optimized Trie (Prefix Tree) data structure** integrated with a Depth-First Search (DFS) algorithm, achieving `O(K)` time-complexity to parse, rank, and serve word suggestions from a 50,000+ word dictionary instantly.
* **Developed a Typo-Tolerant "Fuzzy" Search Engine** utilizing a Dynamic Programming Levenshtein Automaton natively integrated into the Trie graph traversal, mathematically resolving misspelled user inputs with heavily-pruned $O(V+E)$ latency. 
* **Designed an "Adaptive Dodging" collision-detection system**, calculating real-time screen bounds and application caret coordinates (`GetGUIThreadInfo`) to dynamically reposition the UI and prevent visual overlap while typing.
* **Built an application-aware filtering engine** utilizing dynamic foreground thread process tracking (`QueryFullProcessImageNameA`) and PID caching to intelligently suspend the assistant during IDE or Terminal usage, ensuring zero interference with developer workflows.
