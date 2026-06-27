class MultiAssignService:

    def __init__(self):
        self.selected = set()

    def toggle(self, playlist):

        if playlist in self.selected:
            self.selected.remove(playlist)
            return False

        self.selected.add(playlist)
        return True

    def clear(self):
        self.selected.clear()

    def is_selected(self, playlist):
        return playlist in self.selected

    def count(self):
        return len(self.selected)

    def playlists(self):
        return list(self.selected)

    def has_selection(self):
        return bool(self.selected)