@echo off
REM ---- Is anything missing? ----
REM Double-click this when something does not work. It changes nothing.
cd /d "%~dp0"
python check-setup.py
echo.
pause
