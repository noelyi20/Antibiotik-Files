@echo off
title MediLens - Akses Multi Perangkat (Wi-Fi & Cloudflare)
cd /d "%~dp0"
cls

echo =====================================================================
echo         MEDILENS - PANDUAN AKSES MULTI PERANGKAT
echo =====================================================================
echo.

:: 1. Deteksi Alamat IP Lokal (LAN / Wi-Fi)
set "LOCAL_IP=127.0.0.1"
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4 Address" /c:"Alamat IPv4"') do (
    set "LOCAL_IP=%%a"
    goto :found_ip
)
:found_ip
set "LOCAL_IP=%LOCAL_IP: =%"

:: 2. Deteksi PHP Executable
set "PHP_EXE=php"
where php.exe >nul 2>&1
if errorlevel 1 (
    if exist "C:\laragon\bin\php\php-8.5\php.exe" (
        set "PHP_EXE=C:\laragon\bin\php\php-8.5\php.exe"
    )
)

:: 3. Deteksi Cloudflared Executable
set "CF_EXE="
if exist "C:\Program Files (x86)\cloudflared\cloudflared.exe" (
    set "CF_EXE=C:\Program Files (x86)\cloudflared\cloudflared.exe"
) else if exist "C:\Program Files\cloudflared\cloudflared.exe" (
    set "CF_EXE=C:\Program Files\cloudflared\cloudflared.exe"
) else (
    where cloudflared.exe >nul 2>&1 && set "CF_EXE=cloudflared.exe"
)

:: 4. Cek & Jalankan Server Lokal (Port 8000)
netstat -ano | findstr ":8000" | findstr "LISTENING" >nul 2>&1
if errorlevel 1 (
    echo [*] Menyalakan server lokal MediLens di port 8000...
    start "MediLens Backend" /B "%PHP_EXE%" artisan serve --host=0.0.0.0 --port=8000
    timeout /t 2 /nobreak >nul
) else (
    echo [*] Server lokal MediLens sudah aktif di port 8000.
)

echo.
echo =====================================================================
echo   PILIHAN AKSES DI HP / TABLET / LAPTOP LAIN:
echo.
echo   [OPSI A] SATU JARINGAN WI-FI (Sangat Cepat & Tanpa Kuota):
echo   👉 Buka di browser perangkat Anda: http://%LOCAL_IP%:8000
echo.
echo   [OPSI B] BEDA JARINGAN / INTERNET LUAR (Cloudflare Tunnel):
echo   👉 Salin tautan HTTPS yang muncul di bawah (...trycloudflare.com)
echo =====================================================================
echo.
echo Menghubungkan ke Cloudflare Tunnel (tunggu 3-5 detik)...
echo.

if not "%CF_EXE%"=="" (
    "%CF_EXE%" tunnel --url http://127.0.0.1:8000
) else (
    echo [!] Cloudflared tidak ditemukan di sistem.
    echo     Anda tetap bisa menggunakan OPSI A: http://%LOCAL_IP%:8000
)

pause
