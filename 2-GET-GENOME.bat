@echo off
REM ---- Step 2: download a genome (about 800 MB, once per species) ----
REM Double-click this file. You can leave it running.
cd /d "%~dp0"
python get-genome.py
if errorlevel 9009 goto nopython
goto end
:nopython
echo.
echo Windows could not find Python. Run 1-SETUP.bat first,
echo or install Python from https://www.python.org/downloads/
:end
echo.
pause
