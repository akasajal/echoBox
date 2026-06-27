from pathlib import Path

SUPPORTED_AUDIO = {
    ".mp3",
    ".flac",
    ".wav",
    ".ogg",
    ".m4a",
    ".aac",
    ".opus",
    ".wma",
}


def find_audio_files(directory: str):

    root = Path(directory)

    if not root.exists():
        return []

    if not root.is_dir():
        return []

    return [
        file
        for file in root.rglob("*")
        if file.suffix.lower() in SUPPORTED_AUDIO
    ]

def is_drive_root(directory: str) -> bool:

    path = Path(directory)

    return path == path.anchor