from pathlib import Path
import os

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
)

from src.database.queries import (
    get_next_song,
    assign_song,
    unassign_song,
    get_total_songs,
    get_processed_songs,
)

from PySide6.QtCore import Qt

from src.ui.header import Header
from src.ui.song_card import SongCard
from src.ui.playlist_grid import PlaylistGrid
from src.ui.progress_footer import ProgressFooter
from src.services.mode_service import ModeService
from src.services.multi_assign_service import MultiAssignService
from src.services.shortcut_service import ShortcutService
from src.services.playlist_service import copy_song_to_playlist
from src.services.undo_service import UndoService
from src.services.skip_service import SkipService
from src.ui.widgets.settings_dialog import SettingsDialog


class MainWindow(QMainWindow):

    def __init__(self, playlist_directory):
        super().__init__()

        self.setWindowTitle("EchoBox")
        self.resize(1200, 720)

        self.undo_service = UndoService()
        self.skip_service = SkipService()
        self.mode_service = ModeService()
        self.multi_assign = MultiAssignService()
        self.shortcut_service = ShortcutService()

        self.header = Header()
        self.song_card = SongCard()
        self.playlist_grid = PlaylistGrid(playlist_directory)
        self.footer = ProgressFooter()

        self.playlist_grid.playlist_selected.connect(
            self.assign_current_song
        )

        self.header.undo_clicked.connect(
            self.undo_last_assignment
        )

        self.header.skip_clicked.connect(
            self.skip_current_song
        )

        self.header.single_mode_clicked.connect(
            self.mode_service.set_single
        )

        self.header.multi_mode_clicked.connect(
            self.mode_service.set_multi
        )

        self.header.assign_clicked.connect(
            self.commit_multi_assignment
        )

        self.header.settings_clicked.connect(
            self.open_settings
        )

        self.build_ui()

        self.load_next_song()
        self.update_progress()

    def build_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        content = QHBoxLayout()
        content.setSpacing(16)

        content.addWidget(self.song_card)
        content.addWidget(self.playlist_grid)

        content.setStretch(0, 45)
        content.setStretch(1, 55)

        main_layout.addWidget(self.header)
        main_layout.addLayout(content)
        main_layout.addWidget(self.footer)

    def load_current_song(self):

        if self.current_song:
            self.song_card.load_song(self.current_song)

    def load_next_song(self):

        self.current_song = get_next_song(
            exclude_ids=self.skip_service.skipped
        )

        if self.current_song:
            self.song_card.load_song(self.current_song)
            return

        self.song_card.title.setText("Library Complete")
        self.song_card.artist.set_value("-")
        self.song_card.album.set_value("-")
        self.song_card.genre.set_value("-")
        self.song_card.duration.set_value("-")

    def update_progress(self):

        processed = get_processed_songs()
        total = get_total_songs()

        self.footer.update_progress(processed, total)

    def open_settings(self):

        dialog = SettingsDialog(self)
        dialog.exec()

    def assign_current_song(self, playlist):

        if not self.current_song:
            return

        # ----------------------------------
        # Keyboard Shift temporarily enables
        # Multi Mode
        # ----------------------------------

        multi_mode = (
                self.mode_service.is_multi()
                or self.mode_service.shift()
        )

        if multi_mode:
            selected = self.multi_assign.toggle(playlist)

            self.playlist_grid.set_selected(
                playlist,
                selected
            )

            self.header.set_assign_count(
                self.multi_assign.count()
            )

            return

        # ---------- Single Mode ----------
        song_id = self.current_song[0]
        song_path = self.current_song[1]

        self.undo_service.remember(
            self.current_song,
            playlist,
            self.playlist_grid.playlist_directory,
        )

        self.header.set_undo_enabled(True)

        copy_song_to_playlist(
            song_path=song_path,
            playlist_name=playlist,
            playlist_directory=self.playlist_grid.playlist_directory,
        )

        assign_song(song_id, playlist)
        self.playlist_grid.load_playlists()

        self.update_progress()

        self.load_next_song()

    def undo_last_assignment(self):

        if not self.undo_service.has_action():
            return

        action = self.undo_service.pop()

        self.header.set_undo_enabled(False)

        song = action["song"]
        playlists = action["playlists"]
        playlist_directory = action["playlist_directory"]

        song_id = song[0]
        song_path = Path(song[1])

        for playlist in playlists:

            destination = (
                    playlist_directory
                    / playlist
                    / song_path.name
            )

            if destination.exists():
                os.remove(destination)

            unassign_song(song_id, playlist)

        self.playlist_grid.load_playlists()

        self.current_song = song
        self.song_card.load_song(song)

        self.update_progress()

        self.header.set_undo_enabled(
            self.undo_service.has_action()
        )

    def skip_current_song(self):

        if not self.current_song:
            return

        self.skip_service.skip(self.current_song[0])

        self.load_next_song()

    def commit_multi_assignment(self):

        if not self.current_song:
            return

        if not self.multi_assign.has_selection():
            return

        song_id = self.current_song[0]
        song_path = self.current_song[1]

        self.undo_service.remember(
            self.current_song,
            self.multi_assign.playlists(),
            self.playlist_grid.playlist_directory,
        )

        for playlist in self.multi_assign.playlists():
            copy_song_to_playlist(
                song_path=song_path,
                playlist_name=playlist,
                playlist_directory=self.playlist_grid.playlist_directory,
            )
            assign_song(song_id, playlist)

        self.multi_assign.clear()
        self.playlist_grid.clear_selection()
        self.header.set_assign_count(0)
        self.playlist_grid.load_playlists()
        self.update_progress()
        self.load_next_song()

    def keyPressEvent(self, event):



        # Prevent auto-repeat while holding keys
        if event.isAutoRepeat():
            return

        modifiers = event.modifiers()

        # ----------------------------
        # Ctrl + Z
        # ----------------------------
        if (
                modifiers & Qt.KeyboardModifier.ControlModifier
                and event.key() == Qt.Key.Key_Z
        ):
            self.undo_last_assignment()
            return

        # ----------------------------
        # Shift
        # ----------------------------
        if event.key() == Qt.Key.Key_Shift:
            self.mode_service.shift_down()
            self.header.show_multi()
            return

        # ----------------------------
        # Esc
        # ----------------------------
        if event.key() == Qt.Key.Key_Escape:
            self.multi_assign.clear()
            self.playlist_grid.clear_selection()
            self.header.set_assign_count(0)
            return

        # ----------------------------
        # Enter
        # ----------------------------
        if event.key() in (
                Qt.Key.Key_Return,
                Qt.Key.Key_Enter,
        ):

            if self.mode_service.is_multi():
                self.commit_multi_assignment()

            return

        # ----------------------------
        # 0 = Skip
        # ----------------------------

        if event.text() == "0":
            self.skip_current_song()

            return

        # ----------------------------
        # 1-9 (works with Shift too)
        # ----------------------------

        KEYBOARD_MAP = {
            "1": 1,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,

            "!": 1,
            "@": 2,
            "#": 3,
            "$": 4,
            "%": 5,
            "^": 6,
            "&": 7,
            "*": 8,
            "(": 9,
        }

        text = event.text()

        number = KEYBOARD_MAP.get(text)

        if number is not None:

            playlist = self.shortcut_service.playlist(number)

            if playlist:
                self.assign_current_song(playlist)
                return

        super().keyPressEvent(event)

    def keyReleaseEvent(self, event):
        if event.isAutoRepeat():
            return

        if event.key() == Qt.Key.Key_Shift:
            self.mode_service.shift_up()

            if self.mode_service.is_single():
                self.header.show_single()
            else:
                self.header.show_multi()

            if self.multi_assign.has_selection():
                self.commit_multi_assignment()

            return

        super().keyReleaseEvent(event)