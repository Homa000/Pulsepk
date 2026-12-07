@echo off
cd /d "%~dp0"
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m pip install pyinstaller
py -m PyInstaller --noconfirm --clean --windowed --name "Pulse massage" main.py
echo.
echo Build finished. EXE: dist\Pulse massage.exe
pause
