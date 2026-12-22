# HariOKE

HariOKE is a MIDI karaoke jukebox by RJPD.

## Run from source

Use Python 3.11 on Windows for the most predictable dependency and native-wheel support.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python HariOKE.py
```

Optional features are listed in `requirements-optional.txt`. Install those packages only when you need the related media or plugin features:

```powershell
pip install -r requirements-optional.txt
```

## Build a Windows executable with the GUI

1. Install the runtime and build dependencies with `pip install -r requirements.txt`.
2. Run `python build_gui.py`.
3. Confirm the source file, executable name, output folder, and bundle mode.
4. Click **Build executable**.
5. Find the result in `dist/HariOKE.exe` for one-file mode, or `dist/HariOKE/` for one-folder mode.

The GUI uses PyInstaller installed in the selected Python environment. Choose the optional-package checkbox only when you have installed those optional packages. It increases build size.

Build on Windows to produce a Windows executable. PyInstaller does not cross-compile Windows executables from Linux or macOS.

## Command-line build

```powershell
python -m PyInstaller --noconfirm --clean --onefile --windowed --name HariOKE --hidden-import=mido.backends.rtmidi --hidden-import=PIL.ImageTk --hidden-import=PIL.ImageSequence HariOKE.py
```

Use `--console` instead of `--windowed` while diagnosing startup problems. HariOKE writes its crash log under the user's application data directory.

## GitHub Actions

The workflow in `.github/workflows/build-windows.yml` builds the executable on a Windows GitHub-hosted runner. Push to `main` or `master`, run the workflow manually, or push a version tag such as `v1.0.0`. The workflow uploads the build as an Actions artifact. Tag builds also create a GitHub Release containing the executable.

## GitHub deployment

Create a new GitHub repository, then run:

```powershell
git init
git add .
git commit -m "Prepare HariOKE for PyInstaller and GitHub"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your repository URL. To publish a release:

```powershell
git tag v1.0.0
git push origin v1.0.0
```

## Repository contents

- `HariOKE.py`: application source.
- `build_gui.py`: graphical PyInstaller build utility.
- `requirements.txt`: core runtime and build dependencies.
- `requirements-optional.txt`: optional media, WebRTC, and plugin dependencies.
- `.github/workflows/build-windows.yml`: automated Windows build and release workflow.

## Notes

- The app's SoundFont and BASS native DLL setup remains managed by HariOKE itself. Do not commit private or third-party SoundFonts or DLLs unless you have redistribution rights.
- Keep user libraries, song folders, SoundFonts, settings, and generated build output out of the Git repository.
- Review licenses for third-party packages and media codecs before distributing a compiled release.
