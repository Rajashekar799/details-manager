# Person Details Desktop App

This repository contains `person_details_app.py`, a small Tkinter-based desktop app that stores and retrieves person details using SQLite.

Quick summary
- Run locally: requires Python 3.8+ (Tkinter and sqlite3 are in the standard library).
- Package for Windows: use PyInstaller to create a single-file executable.

Run locally
1. (Optional) Create and activate a virtual environment:

   powershell
   python -m venv .venv; .\.venv\Scripts\Activate

2. Install packaging tools (only needed for building an exe):

   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt

3. Run the app:

   python person_details_app.py

Build a Windows executable (single file)
1. From PowerShell (recommended):

   # Allow running this script if blocked
   powershell -ExecutionPolicy Bypass -File .\build.ps1

2. Or run PyInstaller manually:

   pyinstaller --onefile --windowed --name PersonDetailsApp person_details_app.py

After a successful build, look in the `dist` folder for `PersonDetailsApp.exe`.

Notes
- The app creates `person_details.db` in the current working directory. When running from the bundled executable, this file will be placed next to the exe unless you change the path in the code.
- If you want an installer (MSI or .exe installer), use Inno Setup or similar tools on the produced `dist\PersonDetailsApp.exe`.

If you want, I can:
- Add an AppIcon and create a PyInstaller spec that includes it.
- Create an Inno Setup script to produce an installer.
- Move the DB to per-user AppData automatically when packaged.