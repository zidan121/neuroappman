@echo off
setlocal
set "VB6_EXE=%VB6_PATH%"
if "%VB6_EXE%"=="" set "VB6_EXE=C:\Program Files (x86)\Microsoft Visual Studio\VB98\VB6.EXE"
if not exist "%VB6_EXE%" (
  echo Visual Basic 6 compiler tidak ditemukan.
  echo Atur environment variable VB6_PATH ke lokasi VB6.EXE.
  pause
  exit /b 1
)
"%VB6_EXE%" /make "%~dp0NEUROAPPMAN.vbp"
if errorlevel 1 (
  echo Build gagal. Periksa pesan error di Visual Basic 6.
  pause
  exit /b 1
)
echo Build selesai.
pause
