@echo off
REM Starts the off-target finder. Leave this window open while you use the app.
REM Double-click this file, then open http://127.0.0.1:8765 in your browser
REM if the browser does not open by itself.
cd /d "%~dp0offinder-web"
python server.py
if errorlevel 1 (
  echo.
  echo The app could not start. The message above says why.
  echo If it says python is not recognized, install Python from
  echo https://www.python.org/downloads/ and tick "Add python.exe to PATH".
  echo See step 1 of README.md.
)
echo.
echo The app has stopped. You can close this window.
pause
