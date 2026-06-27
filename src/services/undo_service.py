from pathlib import Path


class UndoService:

    def __init__(self):
        self.last_action = None

    def remember(self, song, playlists, playlist_directory):

        if isinstance(playlists, str):
            playlists = [playlists]

        self.last_action = {
            "song": song,
            "playlists": playlists.copy(),
            "playlist_directory": Path(playlist_directory),
        }

    def pop(self):

        action = self.last_action
        self.last_action = None

        return action

    def has_action(self):

        return self.last_action is not None

    def clear(self):

        self.last_action = None