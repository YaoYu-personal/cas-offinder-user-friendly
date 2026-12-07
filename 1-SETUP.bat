@echo off
REM ---- Step 1: get the search program and check this computer ----
REM Double-click this file. It needs the internet once.
cd /d "%~dp0"
python first-run.py
if errorlevel 9009 goto nopython
if errorlevel 1 goto problem
echo.
echo Setup finished. Next, double-click 2-GET-GENOME.bat.
goto end
:nopython
echo.
echo Windows could not find Python.
echo Install it from https://www.python.org/downloads/ and tick
echo "Add python.exe to PATH" on the first screen, then run this again.
goto end
:problem
echo.
echo Something above needs fixing. The lines above say what.
:end
echo.
pause
