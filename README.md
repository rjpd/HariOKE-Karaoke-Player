# HariOKE

**A MIDI Karaoke Jukebox for Windows and Desktop**

HariOKE is a desktop karaoke application developed by RJPD. It combines MIDI karaoke playback, audio and video playback, song-code selection, custom sound configuration, singing feedback, and phone-based remote control in one application.

**Version:** 1.0.0  
**Codename:** Abra  
**Developer:** RJPD  
**Application:** HariOKE

---

## Overview

HariOKE is designed around a song-code karaoke system.

Instead of browsing through folders during playback, users enter a song code and press Enter to play a song or reserve it for later.

The application supports three main song types:

- MIDI karaoke files.
- Audio files.
- MTV music videos.

It also supports background videos, configurable sound engines, audio effects, custom drum samples, VST instruments, and microphone-based singing features.

## Features

### Karaoke Player

- Song-code-based song selection.
- Automatic song library scanning.
- Song title and artist display.
- Song reservation queue.
- Song playback and queue management.
- Automatic song-code assignment for audio and video files.
- Six-digit song-code display.
- Digit sound effects while entering song codes.

### MIDI Karaoke

- Standard MIDI playback.
- Karaoke MIDI lyrics support.
- KAR karaoke file support.
- External MIDI output devices.
- BASSMIDI SoundFont playback.
- SoundFont loading.
- MIDI synthesizer configuration.
- MIDI instrument and drum handling.
- Support for separate drum channels.
- MIDI output selection through available MIDI ports.

### Audio and Video Playback

HariOKE supports audio and video songs alongside MIDI karaoke.

Supported audio formats:

- MP3
- WAV
- OGG
- FLAC
- M4A
- WMA
- AAC

Supported video formats include:

- MP4
- MKV
- AVI
- MPEG
- MOV
- WMV
- FLV
- WebM
- VOB
- 3GP
- TS
- M2TS
- And other formats supported by the installed decoding engine.

Video playback uses PyAV or OpenCV. ModernGL provides optional GPU-based video scaling.

### Background Video

- Background video directory.
- Random background video selection.
- Background video playback behind songs.
- Separate background video configuration.

### Audio Enhancements

HariOKE includes configurable audio processing features, including:

- Equalizer.
- Compressor.
- Reverb.
- Chorus.
- Sidechain processing.
- De-essing.
- Clipper.
- Limiter.
- Automatic level adjustment.

### Custom Drums

- Custom drum sample loading.
- Individual drum pad configuration.
- Drum sample volume adjustment.
- Custom drum playback.
- CH10 and CH11 drum handling.
- Drum sample triggering from MIDI events.

### VST Instruments

HariOKE includes VST instrument hosting support through its audio plugin integration.

Features include:

- VST instrument loading.
- Instrument assignment to MIDI programs.
- Plugin-based instrument replacement.
- Drum instrument routing.
- Plugin testing and status information.

### VoxRadar

VoxRadar provides singing feedback for MIDI karaoke.

Features include:

- MIDI pitch guidance.
- Microphone-based singing input.
- Singing performance scoring.

### Phone Remote Control

HariOKE includes a built-in web-based remote control server.

Users can access the remote interface through a phone browser using the provided QR code.

Remote features include:

- Song search and selection.
- Song reservation.
- Queue management.
- Playback control.
- Remote microphone support through WebRTC when the required optional dependencies are installed.

### Settings and Configuration

HariOKE includes configurable settings for:

- MIDI output.
- SoundFont selection.
- Song directories.
- Audio directories.
- Video directories.
- Background video directories.
- Score sound directories.
- Digit sound directories.
- Graphics and video playback.
- Audio enhancements.
- Custom drums.
- VST instruments.

Settings are saved between sessions.

---

## Supported File Organization

### MIDI Karaoke Library

MIDI files should follow this naming format:

`CODE - TITLE - ARTIST.mid`

Example:

```text
100001 - Sample Song - Sample Artist.mid
100002 - Another Song - Another Artist.mid
100003 - Karaoke Track - Unknown Artist.kar
```

HariOKE scans the selected MIDI directory and its subdirectories.

Files without a valid numeric song code and title are ignored by the MIDI library scanner.

### Audio and MTV Library

Audio and video files support names such as:

```text
Sample Song - Sample Artist.mp3
Another Song - Another Artist.mp4
100004 - Song With Code - Artist.mp4
```

Files without an existing numeric code receive automatically assigned codes starting at 60000.

### Background Videos

Place background video files inside the configured BGV directory.

### Digit Sounds

Place audio files named after their corresponding digits inside the configured digit sound directory.

Example:

```text
0.mp3
1.mp3
2.wav
3.mp3
4.wav
5.mp3
6.mp3
7.wav
8.mp3
9.mp3
```

### Score Sounds

The score sound directory supports audio or MIDI files named according to a score or score range.

Example:

```text
85.mp3
80-89.wav
default.mp3
```

---

## Sound Engines

HariOKE supports two main MIDI sound output methods.

### External MIDI Output

Connect to an installed MIDI output device through the RtMidi backend.

Examples include:

- CoolSoft VirtualMIDISynth.
- Hardware MIDI synthesizers.
- Other available MIDI output devices.

### BASSMIDI

HariOKE supports SoundFont-based playback through BASSMIDI.

It uses SF2 SoundFont files and requires the BASS and BASSMIDI libraries.

The application provides SoundFont configuration and library setup options.

---

## Installation

### Requirements

- Windows or another desktop operating system with Python and Tk support.
- Python 3.11 recommended.
- MIDI output device or BASSMIDI configuration for MIDI playback.
- Required Python packages.

### Install Python Dependencies

Install the main dependencies:

```bash
python -m pip install mido python-rtmidi pillow numpy sounddevice pygame opencv-python imageio-ffmpeg soundfile
```

### Run HariOKE

```bash
python HariOKE.py
```

On first launch, configure the song directories and MIDI sound output.

---

## Optional Dependencies

Some features require additional packages.

### PyAV Video Engine

```bash
python -m pip install av numpy
```

### GPU Video Scaling

```bash
python -m pip install av moderngl numpy
```

### OpenCV Video Engine

```bash
python -m pip install opencv-python
```

### VST Instrument Hosting

```bash
python -m pip install pedalboard dawdreamer
```

### Remote Microphone

```bash
python -m pip install aiortc cryptography sounddevice numpy
```

Some optional features also require external libraries or compatible audio plugins.

---

## Application Data

HariOKE stores its configuration and user data separately from the application files.

On Windows, the application data directory is:

```text
%APPDATA%\HariOKE
```

This directory stores application settings and other persistent data.

The application also maintains song-code information and playback configuration.

---

## Building the Windows Executable

HariOKE supports packaging with PyInstaller.

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build a standalone Windows executable:

```bash
python -m PyInstaller --noconfirm --clean --onefile --windowed --name HariOKE HariOKE.py
```

The generated executable will appear in:

```text
dist/HariOKE.exe
```

For a more complete distribution, include any required external libraries and resources that are not bundled automatically.

---

## Project Structure

```text
HariOKE/
│
├── HariOKE.py
├── README.md
├── requirements.txt
├── requirements-optional.txt
├── .gitignore
│
├── .github/
│   └── workflows/
│       └── build-windows.yml
│
└── dist/
    └── HariOKE.exe
```

The `dist` directory is generated during the build process and is not required in the source repository.

---

## Development

HariOKE is developed in Python using Tkinter for its desktop interface.

Main technologies include:

- Python
- Tkinter
- Mido
- RtMidi
- BASSMIDI
- NumPy
- Pillow
- Pygame
- OpenCV
- PyAV
- ModernGL
- SoundDevice
- SoundFile
- FFmpeg
- DawDreamer
- Pedalboard
- aiortc

---

## Credits

Developed by **RJPD**.

HariOKE uses third-party open-source libraries and external audio technologies. Refer to their respective projects for licensing and attribution information.

---

## License

No license has been specified for this repository yet.

All rights and permissions remain with their respective owners until a license is added.

---

**HariOKE, Select A Song. Ready to sing!**
