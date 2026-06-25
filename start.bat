@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Virtual environment not found. Please run setup first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" main_gui.py
pause
