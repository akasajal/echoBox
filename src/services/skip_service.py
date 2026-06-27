class SkipService:

    def __init__(self):
        self.skipped = set()

    def skip(self, song_id):
        self.skipped.add(song_id)

    def should_skip(self, song):

        if song is None:
            return False

        return song[0] in self.skipped

    def reset(self):
        self.skipped.clear()