from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QSizePolicy,
)

from src.database.queries import get_playlist_count
from src.ui.widgets.playlist_button import PlaylistButton
from src.services.shortcut_service import ShortcutService
from src.utils.icons import pixmap, TEXT

class PlaylistGrid(QWidget):

    playlist_selected = Signal(str)

    def __init__(self, playlist_directory):
        super().__init__()

        self.setObjectName("card")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.playlist_directory = Path(playlist_directory)
        self.shortcut_service = ShortcutService()

        self.buttons = {}

        from PySide6.QtGui import QPixmap

        header = QHBoxLayout()
        header.setContentsMargins(0, 0, 0, 0)
        header.setSpacing(20)

        icon = QLabel()
        icon.setStyleSheet("QLabel { background-color: transparent }")
        from src.utils.icons import pixmap, TEXT

        icon.setPixmap(
            pixmap(
                "keyboard",
                size=24,
                color=TEXT,
            )
        )

        self.title = QLabel("Playlists")
        self.title.setObjectName("sectionTitle")

        header.addSpacing(14)
        header.addWidget(icon)
        header.addWidget(self.title)
        header.addStretch()

        self.grid = QGridLayout()
        self.grid.setVerticalSpacing(10)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        layout.addLayout(header)
        layout.addLayout(self.grid)
        layout.addStretch()

        self.load_playlists()

    def load_playlists(self):

        self.buttons.clear()

        while self.grid.count():

            item = self.grid.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        playlists = [
            folder.name
            for folder in self.playlist_directory.iterdir()
            if folder.is_dir()
        ]

        playlists.sort(
            key=lambda name: (
                self.shortcut_service.shortcut_for(name) is None,
                self.shortcut_service.shortcut_for(name) or 999,
                name.lower(),
            )
        )

        for row, playlist in enumerate(playlists):

            button = PlaylistButton(
                playlist_name=playlist,
                song_count=get_playlist_count(playlist),
                shortcut=self.shortcut_service.shortcut_for(playlist),
            )

            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed,
            )

            button.clicked_playlist.connect(
                self.playlist_selected.emit
            )

            self.buttons[playlist] = button

            self.grid.addWidget(button, row, 0)

    def set_selected(self, playlist, selected):

        button = self.buttons.get(playlist)

        if button:
            button.set_selected(selected)

    def clear_selection(self):

        for button in self.buttons.values():
            button.set_selected(False)