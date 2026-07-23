@echo off
REM JARVIS Mobile Companion Server Launcher
REM Starts the WebSocket server for Android app connectivity

setlocal enabledelayedexpansion

REM Get script directory
set SCRIPT_DIR=%~dp0
if not "%SCRIPT_DIR:~-1%"=="\" set SCRIPT_DIR=%SCRIPT_DIR%\

REM Check if main.py exists in current directory
if not exist "%SCRIPT_DIR%main.py" (
    if exist "%SCRIPT_DIR%..\main.py" (
        set SCRIPT_DIR=%SCRIPT_DIR%..\
    )
)

REM Find .venv in current directory or parent
set PYTHON_EXE=
if exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    set PYTHON_EXE=%SCRIPT_DIR%.venv\Scripts\python.exe
) else if exist "%SCRIPT_DIR%..\venv\Scripts\python.exe" (
    set PYTHON_EXE=%SCRIPT_DIR%..\venv\Scripts\python.exe
) else if exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    set PYTHON_EXE=%SCRIPT_DIR%.venv\Scripts\python.exe
)

if not exist "%PYTHON_EXE%" (
    echo ERROR: Python virtual environment not found!
    echo Expected .venv in: %SCRIPT_DIR%
    pause
    exit /b 1
)

REM Display connection info
echo.
echo =========================================
echo   JARVIS Mobile Companion Server
echo =========================================
echo.
echo Finding your PC IP address...
for /f "tokens=2 delims=:" %%A in ('ipconfig ^| findstr /C:"IPv4 Address"') do (
    for /f "tokens=1-4 delims=. " %%B in ("%%A") do (
        if not "%%D"=="" (
            echo   Server IP: %%B.%%C.%%D
            echo   Use in app: %%B.%%C.%%D:8765
        )
    )
)

echo.
echo Starting server...
echo.
echo [ Mobile Server running on 0.0.0.0:8765 ]
echo [ Enter in app: YourPCIP:8765 ]
echo [ Pairing password shown below ]
echo.

cd /d "%SCRIPT_DIR%"
"%PYTHON_EXE%" jarvis_mobile_server.py

pause
