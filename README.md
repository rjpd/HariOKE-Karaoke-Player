![HariOKE Digital Karaoke Player Banner](https://github.com/rjpd/HariOKE-Karaoke-Player/blob/main/assets/icon.ico)

# HariOKE Karaoke Player

[![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-blue)](#)
[![License](https://img.shields.io/badge/License-Free-brightgreen)](#)

**HariOKE Karaoke Player** is a customizable MIDI and media player for Windows 10 and 11, featuring a full-screen karaoke display and classic song-code selection inspired by traditional karaoke machines in the Philippines.

*Completely free—no strings attached.*

![HariOKE Full-Screen Karaoke Display](https://i.postimg.cc/7Z7FGWXm/dedacbfc-2b96-41fb-a48e-39496f91799b.jpg)

---

## Key Features

**Playback & Visuals**
* **Broad Format Support:** Play MIDI (`.mid`), Karaoke (`.kar`), video, and audio files with synchronized LRC lyrics.
* **Custom Background Videos (BGV):** Use background videos in any major video format.
* **Customizable Interface:** Tailor the look and feel of the player to match your setup.

**Controls & Navigation**
* **Smart Search:** Quickly find tracks by song code, title, or artist.
* **Web-Based Remote & Mic:** Control playback from any device on your local network using a web browser—complete with built-in microphone support.
* **Custom Shortcuts:** Set up personalized keyboard shortcuts for fast navigation.

**Audio & Vocal Enhancements**
* **Flexible MIDI Output:** Supports external MIDI hardware, BASSMIDI (SoundFonts), and multitimbral VSTi software synthesizers.
* **Custom Drums:** Swap out default drum tracks using your own custom drum samples.
* **VoxRadar:** Get real-time pitch guidance as you sing with real-time scoring.
* **Auto Key Adjustment:** Automatically shift song keys to match your vocal range.
* **Rhythm Modes:** Switch up styles for a customized singing experience.
* **Pro Audio Tweaks:** Built-in audio enhancements tailored for karaoke enthusiasts.

---

## Getting Started

### 1. Organize Your Files
Create separate folders for your MIDI files, MTV videos, audio files, background videos (BGV), score sounds, and digit sounds, then follow these naming conventions:

* **Songs (MIDI, Audio, and MTV):** Name your files using the format:  
  `CODE - TITLE - ARTIST.ext` *(replace `.ext` with the actual file extension).*
* **Score Sounds:** Name audio files by score range (e.g., `0-20.mp3`, `0-9.mp3`). Any audio file extension is supported.
* **Digit Sounds:** Name audio files sequentially by number (e.g., `0.mp3`, `1.mp3`, etc.).

Once your files are ready, open **Settings > Library settings** in HariOKE and link each folder to its corresponding directory.

### 2. Configure Your MIDI Output
Choose the MIDI engine that best fits your setup:
* **External MIDI Port:** Select a connected USB hardware synth or a virtual MIDI tool like *CoolSoft VirtualMIDIsynth* or *loopMIDI*. (Supports up to 32-channel MIDI output.)
* **BASSMIDI:** Browse and load your preferred SoundFont (`.sf2`/`.sfz`) file.
* **VSTi Synth:** Locate and load the `.dll` file for your multitimbral VST synthesizer (e.g., *Roland Sound Canvas* or *Purity*).
