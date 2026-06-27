from pathlib import Path
from mutagen import File


def _get_tag(audio, *keys, fallback=""):
    """Try multiple tag key names, return first match."""
    for key in keys:
        val = audio.tags.get(key) if audio.tags else None
        if val is None:
            continue
        # Raw ID3 frames have a .text list; Vorbis comments are plain lists
        if hasattr(val, "text"):
            return str(val.text[0]).strip() if val.text else fallback
        if isinstance(val, list):
            return str(val[0]).strip() if val else fallback
        return str(val).strip()
    return fallback


def read_metadata(file_path):

    file_path = Path(file_path)

    # Load WITHOUT easy=True so we get raw frames (including APIC artwork)
    audio = File(file_path)

    if audio is None:
        return None

    # ID3 (MP3/AIFF) uses TIT2, TPE1, TALB, TCON
    # Vorbis (FLAC/OGG) uses lowercase title, artist, album, genre
    title  = _get_tag(audio, "TIT2", "title",  fallback=file_path.stem)
    artist = _get_tag(audio, "TPE1", "artist", fallback="Unknown Artist")
    album  = _get_tag(audio, "TALB", "album",  fallback="Unknown Album")
    genre  = _get_tag(audio, "TCON", "genre",  fallback="Unknown Genre")

    # Artwork — APIC for ID3, METADATA_BLOCK_PICTURE for Vorbis
    artwork = None
    if audio.tags:
        for tag in audio.tags.values():
            cls = tag.__class__.__name__
            if cls == "APIC":
                artwork = tag.data
                break
            if cls == "METADATA_BLOCK_PICTURE":
                artwork = tag.data
                break
            if isinstance(tag, list) and tag and \
               tag[0].__class__.__name__ == "METADATA_BLOCK_PICTURE":
                artwork = tag[0].data
                break

    return {
        "path": str(file_path),
        "title": title,
        "artist": artist,
        "album": album,
        "genre": genre,
        "duration": int(audio.info.length),
        "artwork": artwork,
    }