@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
for %%I in ("%SCRIPT_DIR%..") do set "PROJECT_ROOT=%%~fI"

set "PYTHON_EXE="
if exist "%PROJECT_ROOT%\.venv\Scripts\python.exe" (
    "%PROJECT_ROOT%\.venv\Scripts\python.exe" -c "import eel, gpt4all" >nul 2>&1
    if not errorlevel 1 (
        set "PYTHON_EXE=%PROJECT_ROOT%\.venv\Scripts\python.exe"
    ) else (
        "%PROJECT_ROOT%\.venv\Scripts\python.exe" -c "import eel" >nul 2>&1
        if not errorlevel 1 (
            set "PYTHON_EXE=%PROJECT_ROOT%\.venv\Scripts\python.exe"
            echo Warning: selected Python can import eel but not gpt4all.
        )
    )
)
if not defined PYTHON_EXE (
    for /f "usebackq delims=" %%I in (`where python 2^>nul`) do (
        "%%I" -c "import eel, gpt4all" >nul 2>&1
        if not errorlevel 1 (
            set "PYTHON_EXE=%%I"
            goto :python_ready
        )
    )
    for /f "usebackq delims=" %%I in (`where python 2^>nul`) do (
        "%%I" -c "import eel" >nul 2>&1
        if not errorlevel 1 (
            set "PYTHON_EXE=%%I"
            echo Warning: selected Python can import eel but not gpt4all.
            goto :python_ready
        )
    )
    set "PYTHON_EXE=python"
)
:python_ready

cd /d "%SCRIPT_DIR%"
if exist "%SCRIPT_DIR%register_apps.py" (
    "%PYTHON_EXE%" "%SCRIPT_DIR%register_apps.py"
)
start "Jarvis" "%PYTHON_EXE%" "%SCRIPT_DIR%main.py"