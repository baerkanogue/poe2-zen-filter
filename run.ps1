$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

$VENV_PATH = ".\.venv"
$are_modules_installed = $true

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python not detected. Please install Python."
    exit 1
}

if (-not (Test-Path "$VENV_PATH\Scripts\python.exe")) {
    $are_modules_installed = $false
    Write-Host "Preparing Python's virtual environment..."
    python -m venv $VENV_PATH
}

if (-not $are_modules_installed) {
    & "$VENV_PATH\Scripts\python.exe" -m pip install -r requirements.txt
}

& "$VENV_PATH\Scripts\python.exe" zen.py
exit $LASTEXITCODEd