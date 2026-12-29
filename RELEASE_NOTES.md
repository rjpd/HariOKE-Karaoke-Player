## HariOKE v1.0.2 “Katana”

### New
- KJ Console for host control
- New formats: CDG, Chorused MIDI, and MPX video karaoke with key and tempo control
- Song format and type icons (Duet, Chorus, MPX, MP3+LRC, MTV+LRC, CDG)
- Reserve limit up to 1000 songs, Replay, Repeat and Shuffle
- Four-line lyrics, lyrics animation and Teleprompter view
- Scoring method options and Scoreboard
- Guitar chords panel with PDF export and full Songbook list
- YouTube downloader (with LRC lyrics), MIDI downloader, AI-assisted MTV+LRC maker and Multiplex creator
- MIDI monitor, direct output to hardware synths and wider USB MIDI support through winmm.dll
- Full installer and Linux support
- “Songs without a song code” panel: assigns codes from 60000, keeps linked lyric and graphics files paired, and writes renamed.log
- Built-in icons and boot banner

### Improved
- Moved from Tkinter to PySide6 for a more responsive interface
- Player picture fills the whole window; top and bottom bars removed
- Text sizing follows window width in taller windows
- Single Video settings page, now including hardware acceleration
- Channel Monitor rebuilt as four columns of 8 channels
- Display settings: live preview, pixel-based sizes, hold-to-repeat buttons
- Interlude size now 20% to 300%
- VoxRadar uses only MIDI channel 1 on port A

### Fixed
- 32-channel MIDI playback
- Black bars at the top and bottom of the player
- Interlude images vanishing while being resized
- Outdated settings page name in the help text
