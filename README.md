# NEURO APPMAN

Portable-first Windows technician toolkit for Windows 10 and Windows 11.

## Project specification
- **Name:** NEURO APPMAN
- **Targets:** Windows 10 and Windows 11 (64-bit recommended)
- **Distribution:** Portable EXE / onedir
- **Design:** Dark 3D-inspired glassmorphism interface
- **Operation:** Offline-first
- **GUI:** Python + PySide6
- **System inspection:** psutil + Python standard library
- **Local catalog:** SQLite
- **Packaging:** PyInstaller

## Phase 1 — Core System
- Dark desktop application shell and sidebar navigation
- Dashboard with detected OS, CPU, RAM and device name
- System Information page with RAM and disk usage
- Refresh system information

## Phase 2 — Software Center
- Import EXE and MSI installers into a local library
- Import portable EXE applications
- Import portable ZIP archives and safely extract their contents
- Local SQLite catalog with name, category, type and file path
- Search applications and filter by category
- Launch portable applications
- Run EXE/MSI installers only after explicit user confirmation
- Read-only list of installed Windows applications from uninstall registry keys
- Remove a catalog entry without deleting its source file
- All catalog operations work offline

## Phase 3 — Hardware Test (initial module)\n- Interactive keyboard key detection\n- Full-screen solid-color display test (white, black, red, green, blue)\n- Battery charge and power-state report when supported\n- Camera device enumeration through Qt Multimedia when available\n- Short speaker test tone on Windows\n- Hardware tests run locally; visual/audio results require user confirmation\n\n## Planned modules
1. Driver Center
2. Hardware Test
3. Maintenance
4. Network Tools
5. Settings and backup

## Requirements
- Windows 10 or Windows 11
- Python 3.10–3.13 recommended for development
- 64-bit Windows recommended

## Run from source
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Build portable application
```powershell
build.bat
```
Output: `dist\NEURO_APPMAN\`

## Local data
Software Center stores its SQLite catalog and imported files under `data\software_center\` next to the application. Keep this folder with the portable application when moving it to another drive or USB disk.

## Safety
- System information and installed-app discovery are read-only.
- Installers are never run automatically; the user must select one and confirm.
- Removing an item from the catalog does not delete its source file.
- ZIP import checks archive paths before extraction to reduce path traversal risk.
- Only import software from sources you trust. The application does not certify installer safety.

## Roadmap
- **Phase 1:** Core system and dashboard
- **Phase 2:** Software Center
- **Phase 3:** Driver Center and hardware diagnostics
- **Phase 4:** Maintenance and network tools
- **Phase 5:** Portable release hardening and offline package library
- **Phase 6:** Optional bootable technician environment