# NEURO APPMAN

Portable-first Windows technician toolkit for Windows 10 and Windows 11.

## Project specification
- **Name:** NEURO APPMAN
- **Targets:** Windows 10 and Windows 11 (64-bit recommended)
- **Distribution:** Portable EXE and mountable data ISO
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

## Phase 3 — Hardware Test (initial module)
- Interactive keyboard key detection
- Full-screen solid-color display test (white, black, red, green, blue)
- Battery charge and power-state report when supported
- Camera device enumeration through Qt Multimedia when available
- Short speaker test tone on Windows
- Hardware tests run locally; visual/audio results require user confirmation

## Planned modules
1. Driver Center
2. Expand Hardware Test (camera preview, ports, Bluetooth, WiFi)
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

## Build portable application locally
```powershell
build.bat
```
Output: `dist\NEURO_APPMAN\`

## Build mountable Portable ISO
The GitHub Actions workflow builds a standalone Windows application and packages it into a mountable data ISO. This is **not a bootable operating-system image**.

1. Open the repository's **Actions** tab.
2. Select **Build NEURO APPMAN Portable ISO**.
3. Select **Run workflow** (or wait for an automatic build after relevant source changes).
4. Download the `NEURO_APPMAN_Portable_ISO` artifact and extract the ISO from the downloaded ZIP.
5. In Windows 10/11, right-click the ISO and choose **Mount**.
6. Open the virtual DVD drive and run `start_neuro.bat`.

The ISO contains `App`, `Software`, `Drivers`, `Tools`, and `Docs` folders. The application runs from the mounted image and is not installed into Windows. AutoRun is not relied upon; start it manually. Windows may still show security prompts.

The frozen application stores its Software Center database and imported packages in `%LOCALAPPDATA%\NEURO_APPMAN\data\software_center`, because a mounted ISO is read-only.

## Safety
- System information and installed-app discovery are read-only.
- Installers are never run automatically; the user must select one and confirm.
- Removing an item from the catalog does not delete its source file.
- ZIP import checks archive paths before extraction to reduce path traversal risk.
- Only import software from sources you trust. The application does not certify installer safety.

## Roadmap
- **Phase 1:** Core system and dashboard
- **Phase 2:** Software Center
- **Phase 3:** Hardware Test (initial module)
- **Phase 4:** Driver Center, Maintenance and Network Tools
- **Phase 5:** Portable ISO release hardening and offline package library
