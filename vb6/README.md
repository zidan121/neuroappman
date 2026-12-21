# NEURO APPMAN — VB6 Edition

A separate Visual Basic 6.0 Standard EXE implementation. The original Python edition remains on `main`; this work is isolated on `vb6-rebuild`.

## Open and run

1. Open Microsoft Visual Basic 6.0.
2. Choose **Existing** and open `NEUROAPPMAN.vbp`.
3. Press **F5** to run, or run `build_vb6.bat` to compile.
4. If VB6 is installed in a non-default location, set `VB6_PATH` to the full path of `VB6.EXE`.

## Included modules

- **Dashboard:** Windows edition/version, computer name, processor, RAM usage and system-drive free space (via local WMI).
- **Software Center:** recursively scans `Software` for EXE/MSI installers and launches the selected installer only after confirmation.
- **Hardware Test:** keyboard key detection, display color cycling, battery information when WMI exposes it, and speaker beep test.
- **Network Tools:** opens Windows command-line tools for IP configuration and ping; DNS flush requires confirmation.
- **Maintenance:** DISM CheckHealth and SFC /scannow with confirmation.
- **Settings:** shows offline software and local application-data locations.

## Portable packaging

- Put approved offline installers under `vb6\Software\`.
- Compile the project.
- Run `package_portable.bat` to create `vb6\dist\NEURO_APPMAN\`.
- Keep `Software` beside the EXE. The ISO packaging step can be added after the VB6 build is validated.

## Important limitations

This source has not yet been compiled or executed with the VB6 IDE in this environment. Build and test it on Windows with the VB6 compiler before treating it as a release. The project uses late-bound Windows Management Instrumentation (WMI) and Windows Script Host; those components must be available on the target system.

The current hardware checks are basic diagnostics, not full certification tests. Camera preview, port loopback, WiFi/Bluetooth detailed diagnostics, driver management, backup/restore and advanced repair workflows are not yet implemented. No proprietary software installers are included.
