@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python -X utf8 launcher.py
) else (
  py -3 -X utf8 launcher.py
)
if errorlevel 1 pause
