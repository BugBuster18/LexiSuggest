# ============================================================
#  Build script for LexiSuggest (PowerShell)
#  
#  Requirements: g++ (MinGW) or cl.exe (MSVC)
#  Usage: .\build.ps1
# ============================================================

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Building LexiSuggest...     " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Create output directory
$buildDir = Join-Path $PSScriptRoot "build"
if (-not (Test-Path $buildDir)) {
    New-Item -ItemType Directory -Path $buildDir | Out-Null
}

$srcDir     = Join-Path $PSScriptRoot "src"
$includeDir = Join-Path $PSScriptRoot "include"
$dataDir    = Join-Path $PSScriptRoot "data"
$outputExe  = Join-Path $buildDir "LexiSuggest.exe"

$sourceFiles = @(
    (Join-Path $srcDir "main.cpp"),
    (Join-Path $srcDir "trie.cpp"),
    (Join-Path $srcDir "dictionary_loader.cpp"),
    (Join-Path $srcDir "buffer_manager.cpp"),
    (Join-Path $srcDir "autocomplete_engine.cpp"),
    (Join-Path $srcDir "keyboard_hook.cpp"),
    (Join-Path $srcDir "suggestion_ui.cpp"),
    (Join-Path $srcDir "app_filter.cpp")
)

# Helper: copy resources to build folder
function Copy-Resources {
    $dictSrc = Join-Path $dataDir "dictionary.txt"
    $dictDst = Join-Path $buildDir "dictionary.txt"
    if (Test-Path $dictSrc) {
        Copy-Item -Path $dictSrc -Destination $dictDst -Force
        Write-Host "[OK] Copied dictionary.txt to build folder." -ForegroundColor Green
    } else {
        Write-Host "[WARN] dictionary.txt not found in data folder - skipping copy." -ForegroundColor Yellow
    }

    $exclSrc = Join-Path $dataDir "excluded_apps.txt"
    $exclDst = Join-Path $buildDir "excluded_apps.txt"
    if (Test-Path $exclSrc) {
        Copy-Item -Path $exclSrc -Destination $exclDst -Force
        Write-Host "[OK] Copied excluded_apps.txt to build folder." -ForegroundColor Green
    } else {
        Write-Host "[WARN] excluded_apps.txt not found in data folder - skipping copy." -ForegroundColor Yellow
    }

    $marathiSrc = Join-Path $dataDir "marathi.txt"
    $marathiDst = Join-Path $buildDir "marathi.txt"
    if (Test-Path $marathiSrc) {
        Copy-Item -Path $marathiSrc -Destination $marathiDst -Force
        Write-Host "[OK] Copied marathi.txt to build folder." -ForegroundColor Green
    } else {
        Write-Host "[WARN] marathi.txt not found in data folder - skipping copy." -ForegroundColor Yellow
    }
}

# Try g++ (MinGW)
$gpp = Get-Command g++ -ErrorAction SilentlyContinue
if ($gpp) {
    Write-Host "[*] Found g++ (MinGW)" -ForegroundColor Green
    Write-Host "[*] Compiling..." -ForegroundColor Yellow

    $srcList = ($sourceFiles | ForEach-Object { """$_""" }) -join ' '
    $cmd = "g++ -std=c++17 -O2 ""-I$includeDir"" $srcList -o ""$outputExe"" -lgdi32 -luser32 -lmsimg32 -mwindows -static -static-libgcc -static-libstdc++"
    Write-Host $cmd -ForegroundColor DarkGray
    Write-Host ""

    & g++ -std=c++17 -O2 "-I$includeDir" @sourceFiles -o "$outputExe" -lgdi32 -luser32 -lmsimg32 -mwindows -static -static-libgcc -static-libstdc++ 2>&1

    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "[OK] Build successful!" -ForegroundColor Green
        Copy-Resources
        Write-Host ""
        Write-Host "Run with:" -ForegroundColor Cyan
        Write-Host "  .\build\LexiSuggest.exe" -ForegroundColor White
    } else {
        Write-Host ""
        Write-Host "[FAIL] Build failed!" -ForegroundColor Red
    }
    return
}

# Try cl.exe (MSVC)
$cl = Get-Command cl -ErrorAction SilentlyContinue
if ($cl) {
    Write-Host "[*] Found cl.exe (MSVC)" -ForegroundColor Green
    Write-Host "[*] Compiling..." -ForegroundColor Yellow

    & cl /std:c++17 /EHsc /O2 "/I$includeDir" @sourceFiles "/Fe:$outputExe" /link user32.lib gdi32.lib msimg32.lib /SUBSYSTEM:WINDOWS 2>&1

    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "[OK] Build successful!" -ForegroundColor Green
        Copy-Resources
        Write-Host ""
        Write-Host "Run with:" -ForegroundColor Cyan
        Write-Host "  .\build\LexiSuggest.exe" -ForegroundColor White
    } else {
        Write-Host ""
        Write-Host "[FAIL] Build failed!" -ForegroundColor Red
    }
    return
}

# No compiler found
Write-Host "[ERROR] No C++ compiler found!" -ForegroundColor Red
Write-Host ""
Write-Host "Install one of:" -ForegroundColor Yellow
Write-Host "  - MinGW-w64 (g++): https://www.mingw-w64.org/" -ForegroundColor White
Write-Host "  - Visual Studio Build Tools: https://visualstudio.microsoft.com/downloads/" -ForegroundColor White
Write-Host ""
Write-Host "Or install CMake and use:" -ForegroundColor Yellow
Write-Host "  mkdir build; cd build" -ForegroundColor White
Write-Host "  cmake .." -ForegroundColor White
Write-Host "  cmake --build . --config Release" -ForegroundColor White