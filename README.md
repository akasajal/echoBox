# EchoBox

> A fast, keyboard-first desktop application for organizing large local music libraries into playlists.

EchoBox is designed for people with thousands of local songs who want a fast, distraction-free way to organize their music.

It isn't a music library manager or a streaming client.

There are no cloud services, no metadata editing, and no unnecessary features.

Just choose your music library, preview a song, press a key, and move on.

---
# Screenshots

<table>
<tr>
<td align="center"><b>Setup</b></td>
<td align="center"><b>Main Window</b></td>
</tr>
<tr>
<td><img src="assets/screenshots/setup.png" width="450"></td>
<td><img src="assets/screenshots/main_window.png" width="450"></td>
</tr>
</table>

---

## Features

### Library Setup

* Select a Music Library and Playlist Directory
* Drag & Drop folder support
* Automatic folder validation
* Missing folder recovery
* Detects moved directories
* Prevents overlapping folders
* Custom setup workflow with inline validation
* Theme system with interchangeable color palettes

---

### Library Scanning

* Recursive music scanning
* Automatic rescanning when the music library changes
* Cancelable scanning with progress tracking
* Import reports for skipped files
* Ignores unsupported files

#### Supported Formats

* MP3
* FLAC
* WAV
* M4A
* AAC
* OGG
* OPUS
* WMA

---

### Music Sorting

* Single-click playlist assignment
* Keyboard-first workflow
* Single Mode
* Multi Mode
* Temporary Shift Multi Mode
* Playlist counters
* Undo last assignment
* Skip current song

---

### Music Preview

* Album artwork
* Song metadata

  * Title
  * Artist
  * Album
  * Genre
  * Duration

Built-in audio player featuring:

* Play / Pause
* Seek bar
* Rewind 10 seconds
* Forward 10 seconds
* Elapsed & Remaining time

---

### Keyboard Shortcuts

| Shortcut        | Action                 |
|-----------------|------------------------|
| **1–9**         | Assign to playlist     |
| **Shift + 1–9** | Temporary Multi Assign |
| **Enter**       | Commit Multi Assign    |
| **Esc**         | Clear Multi Selection  |
| **0**           | Skip Song              |
| **Ctrl + Z**    | Undo Last Assignment   |

---

## Workflow

```text
Choose Music Library
        │
        ▼
   Scan Library
        │
        ▼
   Preview Song
        │
        ▼
 Assign to Playlist
        │
        ▼
     Next Song
```

---

## Project Structure

```text
echoBox
│
├── assets/
│   ├── icons/
│   └── themes/
│       ├── dark/
│       │   └── *.json
│       ├── light/
│       │   └── *.json
│       └── template.qss 
│       
│
├── src/
│   ├── core/
│   ├── database/
│   ├── music/
│   ├── services/
│   ├── ui/
│   └── utils/
│
├── tests/
│
├── config.json
├── LICENSE
├── requirements.txt
└── main.py
```

---

## Technology

* Python 3
* PySide6 (Qt)
* SQLite
* Mutagen
* Qt Multimedia

---

## Design Philosophy

EchoBox focuses on doing one thing exceptionally well:

> **Organizing large local music collections as quickly as possible.**

The interface minimizes distractions and keeps your hands on the keyboard, making it easy to sort entire libraries with speed and consistency.
The application is also designed around a reusable, template-driven theme system, allowing new visual themes to be created without modifying the UI layout.

---

## Roadmap

### v0.1

* Initial prototype

### v0.2

* Song copying
* Playlist detection
* Progress footer
* Undo
* Skip
* Album artwork
* Metadata support

### v0.3

* Keyboard shortcuts
* Multi Assign
* Audio preview
* Improved setup workflow

### v0.4

* Drag & Drop setup
* Folder recovery
* Automatic rescanning
* Scan reports
* Custom SVG icon system
* Custom dialog system
* Refactored architecture


### v0.5
* Theme Support
* Grouped Dark / Light theme selector with smooth animated dropdown sections
* New light and dark themes

### v1.0 Goals

* Windows executable
* Installer
* Playlist search
* Favorites
* Statistics
* Faster database operations
* Comprehensive testing

---

## Getting Started

Clone the repository:

```bash
git clone https://github.com/akasajal/echoBox.git
cd echoBox
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run EchoBox:

```bash
python main.py
```

---

## Contributing

Feedback and issue reports are welcome.

EchoBox is open — you're free to use, view, and study the code. However, code changes (pull requests, patches, or any modified/redistributed version) require explicit written permission from the maintainer before they can be accepted or published.

---

## License

EchoBox is open software — free to use, view, and run. Modifications, contributions, and redistribution of changed code require the maintainer's written permission.

See [LICENSE](LICENSE) for full terms.

---

## Author

Built with ❤️ by **Sajal**.