from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QPushButton,
    QLabel,
    QHBoxLayout,
    QSizePolicy,
)


class PlaylistButton(QPushButton):

    clicked_playlist = Signal(str)

    def __init__(
        self,
        playlist_name: str,
        song_count: int,
        shortcut: int | None = None,
    ):
        super().__init__()

        self.playlist_name = playlist_name

        self.setObjectName("playlistButton")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.setMinimumHeight(52)

        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed,
        )

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 0, 14, 0)
        layout.setSpacing(8)

        # ---------- Shortcut Badge ----------

        if shortcut is not None:
            shortcut_badge = QLabel(f"️ {shortcut}")
            shortcut_badge.setObjectName("shortcutBadge")

            shortcut_badge.setFixedSize(24, 24)

            shortcut_badge.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            layout.addWidget(shortcut_badge)

        # ---------- Playlist Name ----------

        self.name = QLabel(playlist_name)
        self.name.setObjectName("playlistName")

        layout.addWidget(self.name)

        layout.addStretch()

        # ---------- Song Count ----------

        self.badge = QLabel(str(song_count))
        self.badge.setObjectName("playlistCount")

        self.badge.setFixedHeight(26)
        self.badge.setMinimumWidth(28)

        self.badge.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.badge,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        self.clicked.connect(self._clicked)

    def _clicked(self):
        self.clicked_playlist.emit(self.playlist_name)

    def set_selected(self, selected):

        self.setProperty("selected", selected)

        self.style().unpolish(self)
        self.style().polish(self)

        self.update()