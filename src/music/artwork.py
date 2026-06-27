from functools import lru_cache

from mutagen import File


@lru_cache(maxsize=100)
def get_artwork(file_path):

    audio = File(file_path)

    if audio is None or audio.tags is None:
        return None

    # MP3
    for tag in audio.tags.values():
        if tag.__class__.__name__ == "APIC":
            return tag.data

    # FLAC
    if hasattr(audio, "pictures") and audio.pictures:
        return audio.pictures[0].data

    # MP4 / M4A
    if "covr" in audio.tags:
        return bytes(audio.tags["covr"][0])

    return None