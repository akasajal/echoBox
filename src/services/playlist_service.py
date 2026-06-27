from pathlib import Path
import shutil


def copy_song_to_playlist(song_path, playlist_name, playlist_directory):

    source = Path(song_path)

    destination = (
        Path(playlist_directory)
        / playlist_name
        / source.name
    )

    if destination.exists():
        return

    shutil.copy2(source, destination)