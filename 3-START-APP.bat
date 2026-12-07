@echo off
REM ---- Step 3: start the app ----
REM Double-click this file, then use the browser page that opens.
REM Leave this window open while you work: it IS the app.
REM To stop the app, close this window or press Ctrl+C.
cd /d "%~dp0offinder-web"
python server.py
if errorlevel 9009 goto nopython
echo.
echo The app has stopped. You can close this window.
goto end
:nopython
echo.
echo Windows could not find Python. Run 1-SETUP.bat first,
echo or install Python from https://www.python.org/downloads/
:end
echo.
pause
