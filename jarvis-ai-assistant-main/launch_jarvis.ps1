# Jarvis AI Assistant PowerShell Launcher
# Run this script to start Jarvis: .\launch_jarvis.ps1

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  JARVIS AI ASSISTANT LAUNCHER" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = (Resolve-Path $scriptDir).Path
$venvPython = Join-Path $projectRoot '.venv/Scripts/python.exe'

if (-not (Test-Path (Join-Path $scriptDir 'main.py'))) {
    $parentDir = Resolve-Path (Join-Path $scriptDir '..')
    if (Test-Path (Join-Path $parentDir 'main.py')) {
        $scriptDir = $parentDir
    } else {
        Write-Host "Error: main.py not found!" -ForegroundColor Red
        exit 1
    }
}

$pythonExe = $null
if (-not (Test-Path $venvPython)) {
    $parentRoot = Resolve-Path (Join-Path $projectRoot '..')
    $parentVenv = Join-Path $parentRoot '.venv/Scripts/python.exe'
    if (Test-Path $parentVenv) {
        $projectRoot = $parentRoot
        $venvPython = $parentVenv
    }
}
if (Test-Path $venvPython) {
    try {
        & $venvPython -c "import eel" | Out-Null
        if ($LASTEXITCODE -eq 0) { $pythonExe = $venvPython }
    } catch {}
}
if (-not $pythonExe) {
    try {
        & python -c "import eel" | Out-Null
        if ($LASTEXITCODE -eq 0) { $pythonExe = 'python' }
    } catch {}
}
if (-not $pythonExe) {
    $pythonExe = 'python'
}

Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = & $pythonExe --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python is not installed or not in PATH!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Updating app registry..." -ForegroundColor Yellow
if (Test-Path (Join-Path $scriptDir 'register_apps.py')) {
    & $pythonExe (Join-Path $scriptDir 'register_apps.py')
}

Write-Host ""
Write-Host "Initializing Jarvis AI Assistant..." -ForegroundColor Yellow
Write-Host ""

Set-Location $scriptDir
& $pythonExe (Join-Path $scriptDir 'main.py')

Read-Host "Press Enter to exit"
