# Build notes

The app imports core modules directly and loads several optional modules behind feature checks. The default workflow installs the core runtime set and packages the application as a one-file, windowed executable.

For optional feature coverage, install `requirements-optional.txt` in the build environment and use the GUI's optional collection checkbox. PyInstaller's `--collect-all` option gathers package data, binaries, and submodules for those installed packages. Test the produced executable on a clean Windows machine before publishing.

If a native library fails to load in the packaged build, rebuild with the GUI's console option enabled and inspect the terminal output. Also inspect `%APPDATA%\HariOKE\crash.log`.
