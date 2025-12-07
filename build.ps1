#!/usr/bin/env pwsh
# Simple PowerShell build script to create a Windows single-file exe using PyInstaller

$here = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $here

Write-Host "Building PersonDetailsApp from: $here"

if (-not (Get-Command pyinstaller -ErrorAction SilentlyContinue)) {
    Write-Host "PyInstaller not found. Installing pyinstaller into the active Python environment..."
    python -m pip install --upgrade pip
    python -m pip install pyinstaller
}

# --- Prepare icon: decode base64 png, convert to .ico using Pillow ---
if (Test-Path .\icon.b64) {
    Write-Host "Decoding icon.b64 to icon.png..."
    $iconB64 = Get-Content -Raw .\icon.b64
    [IO.File]::WriteAllBytes('.\icon.png', [Convert]::FromBase64String($iconB64))
    Write-Host "Installing Pillow (PIL) to convert PNG -> ICO if needed..."
    python -m pip install --upgrade pip
    python -m pip install pillow
$py = "from PIL import Image; Image.open('icon.png').save('PersonDetailsApp.ico')"
python -c $py
    if (Test-Path .\PersonDetailsApp.ico) {
        Write-Host "Icon created: PersonDetailsApp.ico"
        $iconArg = "--icon=PersonDetailsApp.ico"
    } else {
        Write-Host "Failed to create ICO; continuing without custom icon." -ForegroundColor Yellow
        $iconArg = ""
    }
} else {
    Write-Host "No icon.b64 found — building without a custom icon."
    $iconArg = ""
}

pyinstaller --onefile --windowed $iconArg --name PersonDetailsApp person_details_app.py

if ($LASTEXITCODE -eq 0) {
    Write-Host "Build succeeded. Check the 'dist' directory for PersonDetailsApp.exe"
} else {
    Write-Host "Build failed with exit code $LASTEXITCODE"
}

Write-Host "Done."