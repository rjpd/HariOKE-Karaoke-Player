@echo off
rem Builds dist\HariOKE\HariOKE.exe (run from the project folder)
python -m pip install -r requirements.txt pyinstaller || exit /b 1
python -m pip install -r requirements-vst.txt || echo dawdreamer skipped
python -m PyInstaller --noconfirm --clean --windowed --name HariOKE ^
  --icon assets\icon.ico ^
  --hidden-import mido.backends.rtmidi --hidden-import rtmidi ^
  --collect-all av --collect-all aiortc --collect-all imageio_ffmpeg ^
  --collect-all moderngl --collect-all glcontext --collect-all pedalboard ^
  HariOKE_Karaoke_Player.py || exit /b 1
copy LICENSE dist\HariOKE\ >nul
