@echo off
echo === WINDOWS L2 SUPPORT DIAGNOSTICS ===
set /p TARGET="Enter domain to inspect (e.g. github.com): "
echo.
echo [1/3] Checking DNS Resolution...
nslookup %TARGET%
echo [2/3] Checking Live HTTP Headers...
curl -I https://%TARGET%
echo [3/3] Generating SHA-256 Hash of This Script...
certutil -hashfile "%~f0" SHA256
pause
