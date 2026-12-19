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
- **Packaging:** PyInstaller

## Phase 1 — Core System

Included:
- Dark desktop application shell
- Sidebar navigation
- Dashboard showing detected OS, CPU, RAM, machine name
- System Information page
- RAM and disk usage information
- Refresh system information
- Placeholder navigation for future modules
- Portable build scripts

## Planned modules
1. Software Center
2. Driver Center
3. Hardware Test
4. Maintenance
5. Network Tools
6. Settings

## Requirements
- Windows 10 or Windows 11
- Python 3.10–3.13 recommended for development
- 64-bit Windows recommended

The packaged application is designed to run locally. Internet is only needed to download development dependencies or optional application installers.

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

## Project structure

```text
neuroappman/
├── app/
│   ├── __init__.py
│   ├── main_window.py
│   ├── system_info.py
│   └── theme.py
├── assets/
├── scripts/
├── .gitignore
├── LICENSE
├── README.md
├── build.bat
├── main.py
├── requirements.txt
└── run.bat
```

## Safety

Phase 1 is read-only. It displays local system information and does not modify Windows settings, install drivers, uninstall applications, or delete files. Future maintenance actions will use explicit confirmation and logging.

## Roadmap

- **Phase 1:** Core system and dashboard
- **Phase 2:** Software Center
- **Phase 3:** Driver Center and hardware diagnostics
- **Phase 4:** Maintenance and network tools
- **Phase 5:** Portable release hardening and offline package library
- **Phase 6:** Optional bootable technician environment