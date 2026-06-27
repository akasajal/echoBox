from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)

from src.ui.widgets.album_art import AlbumArt
from src.ui.widgets.info_row import InfoRow
from src.ui.widgets.player_bar import PlayerBar

from src.music.artwork import get_artwork


class SongCard(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("card")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self.album_art = AlbumArt()
        self.album_art.setFixedSize(200, 200)

        self.title = QLabel("No Song Loaded")
        self.title.setObjectName("songTitle")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setWordWrap(True)

        self.player_bar = PlayerBar()

        self.artist = InfoRow("Artist")
        self.album = InfoRow("Album")
        self.genre = InfoRow("Genre")
        self.duration = InfoRow("Length")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 24, 30, 24)
        layout.setSpacing(12)

        layout.addWidget(
            self.album_art,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addSpacing(8)

        layout.addWidget(self.title)
        layout.addWidget(self.player_bar)   # ← player sits right below title

        layout.addSpacing(8)

        layout.addWidget(self.artist)
        layout.addWidget(self.album)
        layout.addWidget(self.genre)
        layout.addWidget(self.duration)

        layout.addStretch()

    def load_song(self, song):
        _, path, title, artist, album, genre, duration = song

        self.title.setText(title)

        self.player_bar.load(path)          # ← load into player

        self.artist.set_value(artist or "-")
        self.album.set_value(album or "-")
        self.genre.set_value(genre or "-")

        minutes = duration // 60
        seconds = duration % 60

        self.duration.set_value(f"{minutes} : {seconds:02}")

        self.album_art.set_art(
            get_artwork(path)
        )