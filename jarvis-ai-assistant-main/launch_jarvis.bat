@echo off
setlocal
REM Jarvis AI Assistant Launcher

title Jarvis AI Assistant
echo.
echo =========================================
echo   JARVIS AI ASSISTANT LAUNCHER
echo =========================================
echo.

set "SCRIPT_DIR=%~dp0"
set "PROJECT_ROOT=%SCRIPT_DIR%"

if not exist "%SCRIPT_DIR%main.py" (
    rem Try parent folder if script was launched from a different location
    if exist "%SCRIPT_DIR%..\main.py" (
        set "SCRIPT_DIR=%SCRIPT_DIR%..\"
    ) else (
        echo Error: main.py not found at "%SCRIPT_DIR%main.py"
        pause
        exit /b 1
    )
)

set "PYTHON_EXE="
if exist "%PROJECT_ROOT%\.venv\Scripts\python.exe" (
    set "PYTHON_EXE=%PROJECT_ROOT%\.venv\Scripts\python.exe"
) else (
    set "PARENT_ROOT=%PROJECT_ROOT%..\"
    if exist "%PARENT_ROOT%\.venv\Scripts\python.exe" (
        set "PROJECT_ROOT=%PARENT_ROOT%"
        set "PYTHON_EXE=%PROJECT_ROOT%\.venv\Scripts\python.exe"
    )
)
if not defined PYTHON_EXE (
    for /f "usebackq delims=" %%I in (`where python 2^>nul`) do (
        set "PYTHON_EXE=%%I"
        goto :python_ready
    )
)
:python_ready
if not defined PYTHON_EXE (
    echo Error: Python is not installed or not available.
    pause
    exit /b 1
)

echo Using Python: %PYTHON_EXE%
"%PYTHON_EXE%" -c "import eel" >nul 2>&1
if errorlevel 1 (
    echo Warning: selected Python cannot import eel. Jarvis may fail to start.
)

echo Updating app registry...
if exist "%SCRIPT_DIR%register_apps.py" (
    "%PYTHON_EXE%" "%SCRIPT_DIR%register_apps.py"
)

echo Initializing Jarvis AI Assistant...
echo.
cd /d "%SCRIPT_DIR%"
if exist "%SCRIPT_DIR%run.py" (
    "%PYTHON_EXE%" "%SCRIPT_DIR%run.py"
) else (
    "%PYTHON_EXE%" "%SCRIPT_DIR%main.py"
)

pause
