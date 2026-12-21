@echo off
setlocal
cd /d "%~dp0"
if not exist "NEURO_APPMAN.exe" (
  echo NEURO_APPMAN.exe belum ada. Jalankan build_vb6.bat terlebih dahulu.
  pause
  exit /b 1
)
if not exist "dist\NEURO_APPMAN" mkdir "dist\NEURO_APPMAN"
copy /Y "NEURO_APPMAN.exe" "dist\NEURO_APPMAN\NEURO_APPMAN.exe" >nul
if exist "Software" xcopy "Software" "dist\NEURO_APPMAN\Software\" /E /I /Y >nul
echo Portable folder tersedia di vb6\dist\NEURO_APPMAN
pause
