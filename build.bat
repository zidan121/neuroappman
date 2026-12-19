@echo off
cd /d "%~dp0"
py -m pip install -r requirements.txt pyinstaller
py -m PyInstaller --noconfirm --clean --windowed --name NEURO_APPMAN --onedir main.py
echo.
echo Build complete: dist\NEURO_APPMAN\
pause