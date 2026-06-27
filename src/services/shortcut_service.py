from pathlib import Path
from src.core.settings import (
    load_config,
    save_config,
)


class ShortcutService:

    def __init__(self):

        self.config = load_config()
        self.shortcuts = self.config["shortcuts"]

    def playlist(self, key):

        return self.shortcuts.get(str(key), "")

    def shortcut_for(self, playlist):

        for key, value in self.shortcuts.items():

            if value == playlist:
                return int(key)

        return None

    def assign(self, key, playlist):

        key = str(key)

        # Remove duplicate bindings
        for shortcut, value in self.shortcuts.items():

            if value == playlist:
                self.shortcuts[shortcut] = ""

        self.shortcuts[key] = playlist

        save_config(self.config)

    def clear(self, key):

        self.shortcuts[str(key)] = ""

        save_config(self.config)

    def all(self):

        return self.shortcuts.copy()

    def refresh(self, config, playlist_directory):
        playlist_directory = Path(playlist_directory)

        if not playlist_directory.exists():
            return

        playlists = sorted(
            folder.name
            for folder in playlist_directory.iterdir()
            if folder.is_dir()
        )

        shortcuts = config["shortcuts"]

        shortcuts.clear()

        for i in range(1, 10):
            shortcuts[str(i)] = ""

        for key, playlist in enumerate(playlists[:9], start=1):
            shortcuts[str(key)] = playlist

        save_config(config)