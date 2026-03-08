# ==========================================================
# CMakeLists.txt
# ==========================================================
# Build configuration for the LexiSuggest Typing Assistant.
#
# HOW TO BUILD:
#
#   1. Open a terminal in the project root directory
#   2. Create a build directory:   mkdir build_cmake && cd build_cmake
#   3. Generate build files:       cmake ..
#   4. Build the project:          cmake --build . --config Release
#   5. The executable will be in:  build_cmake/bin/LexiSuggest.exe
#
# IMPORTANT: Copy dictionary.txt to the same folder as the .exe
# ==========================================================

cmake_minimum_required(VERSION 3.16)

project(LexiSuggest
    VERSION 1.0
    DESCRIPTION "Windows Global Autocomplete Typing Assistant"
    LANGUAGES CXX
)

# Use C++17 standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Collect source files
set(SOURCES
    src/main.cpp
    src/trie.cpp
    src/dictionary_loader.cpp
    src/buffer_manager.cpp
    src/autocomplete_engine.cpp
    src/keyboard_hook.cpp
    src/suggestion_ui.cpp
    src/app_filter.cpp
)

# Collect header files (for IDE visibility)
set(HEADERS
    include/trie.h
    include/dictionary_loader.h
    include/buffer_manager.h
    include/autocomplete_engine.h
    include/keyboard_hook.h
    include/suggestion_ui.h
    include/app_filter.h
)

# Create the executable
# WIN32 flag makes it a Windows GUI application (uses WinMain entry point)
add_executable(${PROJECT_NAME} WIN32 ${SOURCES} ${HEADERS})

# Add include directory so #include "trie.h" works
target_include_directories(${PROJECT_NAME} PRIVATE include)

# Link required Windows libraries
# user32: for keyboard hooks, window creation, input simulation
# gdi32:  for drawing text and shapes in the popup window
# msimg32: for AlphaBlend and TransparentBlt (if used in UI)
target_link_libraries(${PROJECT_NAME} PRIVATE user32 gdi32 msimg32)

# Set static linking options for MinGW to make the executable standalone
if(MINGW)
    target_link_options(${PROJECT_NAME} PRIVATE -static -static-libgcc -static-libstdc++)
endif()

# Set the output directory so we know where the .exe goes
set_target_properties(${PROJECT_NAME} PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin"
)

# Copy required resource files to the output directory after building
# This ensures dictionaries and config files are next to the executable
add_custom_command(TARGET ${PROJECT_NAME} POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy_if_different
        "${CMAKE_SOURCE_DIR}/data/dictionary.txt"
        "$<TARGET_FILE_DIR:${PROJECT_NAME}>/dictionary.txt"
    COMMAND ${CMAKE_COMMAND} -E copy_if_different
        "${CMAKE_SOURCE_DIR}/data/excluded_apps.txt"
        "$<TARGET_FILE_DIR:${PROJECT_NAME}>/excluded_apps.txt"
    COMMENT "Copying data resources (dictionaries, excluded apps) to output directory..."
)
