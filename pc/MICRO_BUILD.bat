@echo off
setlocal
title Micro Build
cd /d "%~dp0"
set D=MicroBuild
echo ==== MICRO BUILD ====
where wsl >nul 2>nul
if not "%errorlevel%"=="0" goto nowsl
wsl --version >nul 2>nul
if not "%errorlevel%"=="0" goto nowsl
wsl -d %D% -u root -- true >nul 2>nul
if not "%errorlevel%"=="0" goto distro
goto run

:nowsl
echo Memasang WSL2 (sekali saja). Klik "Yes" pada jendela izin Windows.
powershell -NoProfile -Command "Start-Process wsl.exe -ArgumentList '--install --no-distribution' -Verb RunAs -Wait"
powershell -NoProfile -Command "Start-Process wsl.exe -ArgumentList '--update' -Verb RunAs -Wait"
echo.
echo RESTART PC, lalu klik dua kali file ini lagi.
pause
exit /b

:distro
echo Menyiapkan Linux khusus Micro Build di "%~dp0wsl" (sekali saja)...
wsl --install Ubuntu-24.04 --name %D% --location "%~dp0wsl" --no-launch
if not "%errorlevel%"=="0" (
 echo Memperbarui WSL dulu. Klik "Yes" pada jendela izin Windows.
 powershell -NoProfile -Command "Start-Process wsl.exe -ArgumentList '--update' -Verb RunAs -Wait"
 wsl --install Ubuntu-24.04 --name %D% --location "%~dp0wsl" --no-launch
)
wsl -d %D% -u root -- true
if not "%errorlevel%"=="0" (
 echo Gagal. Jalankan "wsl --update" di PowerShell, restart PC, lalu coba lagi.
 pause
 exit /b
)

:run
curl.exe -fsSL -o "%~dp0run.sh" https://raw.githubusercontent.com/ryofficeics-pixel/Micro-build-/ccr-1b6e8146-lxehy7/pc/run.sh
if not exist "%~dp0run.sh" (
 echo Tidak bisa mengunduh skrip. Cek internet.
 pause
 exit /b
)
wsl -d %D% -u root --cd "%~dp0." -- bash ./run.sh %*
echo.
echo Selesai atau berhenti. Klik dua kali lagi untuk melanjutkan dari titik terakhir.
pause
