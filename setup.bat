@echo off
setlocal enabledelayedexpansion

echo ========================================
echo   myvcs - Setting up PATH
echo ========================================
echo.

REM Get the directory where this script is located
set "SCRIPT_DIR=%~dp0"
set "SCRIPT_DIR=%SCRIPT_DIR:~0,-1%"

REM Find Python executable
set "PYTHON_EXE=python"
where python >nul 2>&1
if errorlevel 1 (
    set "PYTHON_EXE=py"
)

echo Found Python: %PYTHON_EXE%
echo.

REM Create a bin folder in user's home directory
set "BIN_DIR=%USERPROFILE%\myvcs_bin"

if not exist "%BIN_DIR%" (
    echo Creating bin directory: %BIN_DIR%
    mkdir "%BIN_DIR%"
)
echo.

REM Create a batch file wrapper that calls Python with the script
echo Creating myvcs command...
echo @echo off > "%BIN_DIR%\myvcs.bat"
echo python "%%~dp0myvcs.py" %%* >> "%BIN_DIR%\myvcs.bat"

REM Copy myvcs.py to bin directory
copy /Y "%SCRIPT_DIR%\myvcs.py" "%BIN_DIR%\myvcs.py" >nul
if errorlevel 1 (
    echo ERROR: Failed to copy myvcs.py
    pause
    exit /b 1
)

REM Copy vcs folder to bin directory
if exist "%BIN_DIR%\vcs" rmdir /s /q "%BIN_DIR%\vcs"
xcopy /E /I /Y "%SCRIPT_DIR%\vcs" "%BIN_DIR%\vcs" >nul
echo Done.
echo.

REM Get current user PATH
set "CURRENT_PATH="
setx PATH 2>nul | findstr /C:"PATH" >nul
for /f "tokens=2*" %%A in ('reg query "HKCU\Environment" /v Path 2^>nul') do set "CURRENT_PATH=%%B"

REM Check if already in PATH
echo "%CURRENT_PATH%" | findstr /C:"%BIN_DIR%" >nul
if not errorlevel 1 (
    echo myvcs_bin is already in PATH!
) else (
    echo Adding myvcs_bin to PATH...
    
    REM Add to user PATH using setx
    if defined CURRENT_PATH (
        setx PATH "%CURRENT_PATH%;%BIN_DIR%" >nul
    ) else (
        setx PATH "%BIN_DIR%" >nul
    )
    
    echo Done.
)

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo IMPORTANT: Please restart your terminal
echo for PATH changes to take effect.
echo.
echo Then you can use myvcs from any folder:
echo   myvcs init
echo   myvcs add .
echo   myvcs commit -m "message"
echo   myvcs log
echo   myvcs status
echo   myvcs checkout [hash]
echo.

pause
