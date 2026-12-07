@echo off
REM Checks that everything the app needs is installed and in place.
REM This only looks around; it changes nothing.
cd /d "%~dp0"
python check-setup.py
if errorlevel 1 (
  echo.
  echo The check itself could not run. If the message above says python is
  echo not recognized, install Python from https://www.python.org/downloads/
  echo and tick "Add python.exe to PATH". See step 1 of README.md.
)
echo.
pause
