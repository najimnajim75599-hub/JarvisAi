# JARVIS Mobile Companion Server Launcher (PowerShell)
# Starts the WebSocket server for Android app connectivity

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ScriptDir = Join-Path $ScriptDir ""

# Check if main.py exists
if (-not (Test-Path "$ScriptDir\main.py")) {
    $ParentDir = Split-Path -Parent $ScriptDir
    if (Test-Path "$ParentDir\main.py") {
        $ScriptDir = $ParentDir
    }
}

# Find Python executable
$PythonExe = $null

if (Test-Path "$ScriptDir\.venv\Scripts\python.exe") {
    $PythonExe = "$ScriptDir\.venv\Scripts\python.exe"
} elseif (Test-Path "$ScriptDir\..\venv\Scripts\python.exe") {
    $PythonExe = "$ScriptDir\..\venv\Scripts\python.exe"
}

if (-not (Test-Path $PythonExe)) {
    Write-Host "ERROR: Python virtual environment not found!" -ForegroundColor Red
    Write-Host "Expected .venv in: $ScriptDir" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Display header
Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  JARVIS Mobile Companion Server" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

# Get PC IP address
Write-Host "Finding your PC IP address..." -ForegroundColor Yellow
$IPAddress = (Get-NetIPAddress -AddressFamily IPv4 -InterfaceAlias * | Where-Object { $_.IPAddress -match "^192\.168|^10\." } | Select-Object -First 1).IPAddress

if ($IPAddress) {
    Write-Host "  Server IP: $IPAddress" -ForegroundColor Green
    Write-Host "  Use in app: $($IPAddress):8765" -ForegroundColor Green
} else {
    Write-Host "  Could not determine IP - use ipconfig to find IPv4 address" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Starting server..." -ForegroundColor Cyan
Write-Host ""
Write-Host "[ Mobile Server running on 0.0.0.0:8765 ]" -ForegroundColor Green
Write-Host "[ Enter in app: YourPCIP:8765 ]" -ForegroundColor Green
Write-Host "[ Pairing password shown below ]" -ForegroundColor Green
Write-Host ""

Set-Location $ScriptDir
& $PythonExe jarvis_mobile_server.py

Read-Host "Press Enter to exit"
