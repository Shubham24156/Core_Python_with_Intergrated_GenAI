@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" gui.py
) else (
    python gui.py
)
if errorlevel 1 (
    echo Check your Python installation and install requirements as described in README.md.
    pause
)
