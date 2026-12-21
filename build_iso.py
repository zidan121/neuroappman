from __future__ import annotations

import argparse
from pathlib import Path
import shutil

import pycdlib


def add_tree(iso: pycdlib.PyCdlib, source: Path, iso_root: str) -> None:
    """Add a directory tree using Joliet names for Windows-friendly filenames."""
    source = source.resolve()
    iso_root = iso_root.rstrip("/")
    iso.add_directory(joliet_path=iso_root)
    for item in sorted(source.rglob("*")):
        rel = item.relative_to(source).as_posix()
        target = f"{iso_root}/{rel}"
        if item.is_dir():
            iso.add_directory(joliet_path=target)
        elif item.is_file():
            iso.add_file(str(item), joliet_path=target)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", default="dist/NEURO_APPMAN")
    parser.add_argument("--output", default="release/NEURO_APPMAN_Portable.iso")
    args = parser.parse_args()

    root = Path("iso_staging")
    if root.exists():
        shutil.rmtree(root)
    (root / "Software").mkdir(parents=True)
    (root / "Drivers").mkdir(parents=True)
    (root / "Tools").mkdir(parents=True)
    (root / "Docs").mkdir(parents=True)

    app_dir = Path(args.app)
    if not app_dir.is_dir():
        raise SystemExit(f"PyInstaller output folder not found: {app_dir}")

    shutil.copytree(app_dir, root / "App")
    (root / "start_neuro.bat").write_text(
        '@echo off\ncd /d "%~dp0App"\nstart "" "NEURO_APPMAN.exe"\n',
        encoding="utf-8",
    )
    (root / "autorun.inf").write_text(
        "[AutoRun]\nlabel=NEURO APPMAN\nicon=App\\NEURO_APPMAN.exe\n",
        encoding="utf-8",
    )
    (root / "START_HERE.txt").write_text(
        "NEURO APPMAN - PORTABLE TECHNICIAN TOOLKIT\n\n"
        "1. Mount this ISO in Windows 10/11.\n"
        "2. Open the mounted NEURO APPMAN DVD drive.\n"
        "3. Double-click start_neuro.bat, or open App\\NEURO_APPMAN.exe.\n\n"
        "No Python installation is required. The app does not install itself.\n"
        "Software Center data and imported packages are stored in the current\n"
        "Windows user's LocalAppData\\NEURO_APPMAN folder because this ISO is read-only.\n"
        "Software, Drivers and Tools folders are reserved for trusted offline packages.\n"
        "Windows may show a security prompt. Only run software you trust.\n",
        encoding="utf-8",
    )
    (root / "Docs" / "PACKAGE_INFO.txt").write_text(
        "NEURO APPMAN Portable ISO\n"
        "Windows 10/11 x64 recommended.\n"
        "This is a mountable data ISO, not a bootable operating-system image.\n",
        encoding="utf-8",
    )
    source_software = Path("Software")
    if source_software.is_dir():
        shutil.copytree(source_software, root / "Software", dirs_exist_ok=True)
    (root / "Software" / "README.txt").write_text(
        "Offline software installers are staged from the repository Software folder.\n"
        "Only include installers you are authorized to redistribute.\n",
        encoding="utf-8",
    )
    (root / "Drivers" / "README.txt").write_text(
        "Place verified device drivers here in future ISO builds.\n",
        encoding="utf-8",
    )
    (root / "Tools" / "README.txt").write_text(
        "Place trusted portable technician tools here in future ISO builds.\n",
        encoding="utf-8",
    )

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    iso = pycdlib.PyCdlib()
    iso.new(joliet=3, rock_ridge="1.09")
    for folder in ("App", "Software", "Drivers", "Tools", "Docs"):
        add_tree(iso, root / folder, "/" + folder)
    for filename in ("start_neuro.bat", "autorun.inf", "START_HERE.txt"):
        iso.add_file(str(root / filename), joliet_path="/" + filename)
    iso.write(str(output))
    iso.close()
    print(f"ISO created: {output} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
