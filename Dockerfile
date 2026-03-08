# Set up an Ubuntu builder
FROM ubuntu:22.04 AS builder

# Prevent tzdata prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install Mingw-w64 compiler
RUN apt-get update && apt-get install -y \
    g++-mingw-w64-x86-64 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy the source files mapped to the container
COPY ./include /app/include
COPY ./src /app/src

# Compile using the MinGW 64-bit cross-compiler toolchain
# The libraries MSIMG32, USER32, and GDI32 are explicitly built-in for the Win32 hooks/GUI
RUN x86_64-w64-mingw32-g++ -std=c++17 -O2 \
    -I/app/include \
    /app/src/main.cpp \
    /app/src/trie.cpp \
    /app/src/dictionary_loader.cpp \
    /app/src/buffer_manager.cpp \
    /app/src/autocomplete_engine.cpp \
    /app/src/keyboard_hook.cpp \
    /app/src/suggestion_ui.cpp \
    /app/src/app_filter.cpp \
    -o LexiSuggest.exe \
    -lgdi32 -luser32 -lmsimg32 -mwindows

# Expose the final generated executable
CMD ["echo", "The Windows Application was successfully cross-compiled. Use 'docker cp' to copy the .exe file back to the host machine!"]
