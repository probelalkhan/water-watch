@echo off
cd /d "%~dp0"
set "PYCMD="
py -3 -c "import sys" >nul 2>nul && set "PYCMD=py -3"
if not defined PYCMD python -c "import sys" >nul 2>nul && set "PYCMD=python"
if defined PYCMD goto run
echo Python is not installed on this computer. Installing Python 3.12 with winget.
winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
if errorlevel 1 goto manual
echo.
echo Python is installed. Close this window and double-click get_ready.bat again.
pause
exit /b 0
:manual
echo.
echo Could not install Python automatically.
echo Install it from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
echo Then double-click get_ready.bat again.
pause
exit /b 1
:run
%PYCMD% get_ready.py %*
echo.
pause
