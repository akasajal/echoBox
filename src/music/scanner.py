from pathlib import Path


def scan_music_directory(directory):
    music_files = []

    for extension in ("*.mp3", "*.flac", "*.wav", "*.m4a"):
        music_files.extend(Path(directory).rglob(extension))

    return music_files