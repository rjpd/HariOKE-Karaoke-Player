# HariOKE

A MIDI karaoke jukebox. Point it at a song folder, type a song code and press Enter to play or reserve.

Version 1.0.0 (codename *Abra*) by RJPD

## Features

- MIDI karaoke playback through an external MIDI port or BASSMIDI with a SoundFont (`.sf2`)
- Video backgrounds and MTV playback
- Phone remote control with PIN, including phone microphone support
- Microphone scoring
- VST instrument hosting

## Download (Windows)

Get `HariOKE-windows-x64.zip` from the **Releases** page, extract it, and run `HariOKE.exe`.

## Run from source

Requires Python 3.12 with Tkinter.

```bash
pip install -r requirements.txt
python HariOKE_Karaoke_Player.py
```

Add `--setup` to show the setup screen again.

## Songs

Name files `CODE - TITLE - ARTIST.mid`. No songs are included; use only music you have the right to use.

## Sound

- **External MIDI port:** for example CoolSoft VirtualMIDISynth, installed separately.
- **BASSMIDI:** the program can download `bass.dll` and `bassmidi.dll` from Settings. BASS is free for non-commercial use only; commercial use needs a license from [Un4seen](https://www.un4seen.com/).

## Phone remote

The remote is off by default. When enabled, it accepts connections from your local network. Change the default PIN (`0000`) in Settings, and don't expose the port to the internet.

## Build

Run `build_exe.bat` on Windows. Pushing a tag such as `v1.0.0` builds the program on GitHub Actions and publishes a release.

Errors are written to `%APPDATA%\HariOKE\crash.log`.

## License

[GPL-3.0](LICENSE). Third-party libraries keep their own licenses; they are listed on the program's About tab.
