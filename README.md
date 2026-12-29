<p align="center"><img src="assets/icon.png" alt="HariOKE icon" width="128"></p>

<h1 align="center">HariOKE</h1>
<p align="center"><b>v1.0.2 “Katana”</b> · Developed by RJPD</p>

HariOKE is a desktop karaoke jukebox that lets you sing along to your favorite songs with synchronized lyrics, custom video backgrounds, high-quality audio, and a built-in web remote so guests can browse and queue songs right from their phones.

## Features

- **Karaoke formats:** MIDI, Chorused MIDI, CDG, MPX (video karaoke with key and tempo control), MP3+LRC and MTV+LRC, with synchronized lyrics.
- **Audio and synths:** Standard MIDI playback, plus optional SoundFonts (BASSMIDI), VST plugins and external USB/hardware MIDI synths.
- **Video:** Video backgrounds, MTV playback and a Multiplex creator.
- **Phone remote:** Browse, reserve and control playback from a web browser on the same Wi-Fi network.
- **Tools:** KJ Console, Songbook, YouTube and MIDI downloaders, AI-assisted MTV+LRC maker, guitar chords with PDF export, Teleprompter view and Scoreboard.

## Requirements

- Windows (recommended for best timing and hardware MIDI performance) or Linux
- Wi-Fi / LAN, only for the phone remote
- Optional: `.sf2` SoundFonts, VST plugins, a hardware MIDI synth, background videos

## Installation

### Installer (Windows)

Download the latest installer from this repository’s **Releases** page and run it.

### From source (Windows or Linux)

You need 64-bit Python 3. From the project folder:

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Linux:    source .venv/bin/activate
pip install -r requirements.txt
python HariOKE.py
```

For video, AI tools, downloads, VST hosting and the phone microphone, also install the extras. This is a large download because of the AI packages:

```bash
pip install -r requirements-optional.txt
```

BASSMIDI is not included. You can download it from within HariOKE’s Settings.

## Getting started

1. **Load your songs.** Point HariOKE to your MIDI, MTV, Multiplex, CDG or Audio folders. Name files `CODE - TITLE - ARTIST` (for example, `.mid`).
2. **Choose your audio output.** Use the default device, a SoundFont or VST setup, or a hardware MIDI synth.
3. **Pick a background (optional)** on the Video settings page.
4. **Start singing!** Type a song code and press Enter to play or reserve.

Songs without a code can be assigned one (from 60000 upward) in the **Songs without a song code** panel. It renames the files, including linked `.lrc`, `.elrc` and `.cdg` files, and records old and new names in `renamed.log`. Back up your library first.

## Web remote

1. Enable the remote in Settings and **change the PIN from the default**.
2. Connect your phone to the same network as the computer.
3. Open the address (or scan the QR code) shown by HariOKE and enter the PIN.

> [!WARNING]
> Use the web remote only on a trusted home or venue network. Do not forward its ports to the internet.

## Troubleshooting

| Problem | What to try |
|---|---|
| No sound or quiet audio | Check the system volume and the selected MIDI, SoundFont or hardware output. |
| Remote won’t load | Confirm both devices are on the same network and that your firewall allows HariOKE. |
| Sluggish video backgrounds | Close heavy apps, check Hardware acceleration on the Video page, or use a lower-resolution video. |
| VST plugin window stops responding | Close the plugin window and reopen it. |

## Responsible use

No songs or videos are included. Only download, play and share content you have the right to use, and follow the terms of any site you download from. Public or commercial performance may require a license.

## Third-party software

HariOKE builds on many libraries. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). BASS/BASSMIDI is free for non-commercial use only.
