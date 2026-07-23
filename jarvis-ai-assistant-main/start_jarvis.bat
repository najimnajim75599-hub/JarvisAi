@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "PROJECT_ROOT=%SCRIPT_DIR%"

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

"%PYTHON_EXE%" -c "import eel" >nul 2>&1
if errorlevel 1 (
    echo Warning: selected Python cannot import eel. Jarvis may fail to start.
)

cd /d "%SCRIPT_DIR%"
if exist "%SCRIPT_DIR%register_apps.py" (
    "%PYTHON_EXE%" "%SCRIPT_DIR%register_apps.py"
)
if exist "%SCRIPT_DIR%run.py" (
    "%PYTHON_EXE%" "%SCRIPT_DIR%run.py"
) else (
    "%PYTHON_EXE%" "%SCRIPT_DIR%main.py"
)
