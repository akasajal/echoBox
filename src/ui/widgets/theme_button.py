from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QPushButton,
    QLabel,
    QHBoxLayout,
    QSizePolicy,
)
from PySide6.QtGui import QPixmap, QPainter, QColor

from src.utils.theme_loader import theme_palette, theme_display_name


class ThemeButton(QPushButton):

    clicked_theme = Signal(str)

    def __init__(self, theme_name: str):
        super().__init__()

        self.theme_name = theme_name

        self.setObjectName("playlistButton")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.setMinimumHeight(52)

        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed,
        )

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 0, 14, 0)
        layout.setSpacing(12)

        # ---------- Swatch ----------

        palette = theme_palette(theme_name)

        swatch = QLabel()
        swatch.setObjectName("themeSwatch")
        swatch.setFixedSize(22, 22)
        swatch.setPixmap(
            self._swatch_pixmap(
                palette.get("PRIMARY", "#888888"),
                palette.get("BACKGROUND", "#222222"),
            )
        )

        layout.addWidget(swatch)

        # ---------- Theme Name ----------

        self.name = QLabel(theme_display_name(theme_name))
        self.name.setObjectName("playlistName")

        layout.addWidget(self.name)

        layout.addStretch()

        # ---------- Active Badge ----------

        self.badge = QLabel("Active")
        self.badge.setObjectName("playlistCount")
        self.badge.setFixedHeight(26)
        self.badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.badge.hide()

        layout.addWidget(
            self.badge,
            alignment=Qt.AlignmentFlag.AlignVCenter,
        )

        self.clicked.connect(self._clicked)

    @staticmethod
    def _swatch_pixmap(primary: str, background: str) -> QPixmap:

        size = 22
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(background))
        painter.drawEllipse(0, 0, size, size)

        painter.setBrush(QColor(primary))
        painter.drawPie(0, 0, size, size, 90 * 16, 180 * 16)

        painter.end()

        return pixmap

    def _clicked(self):
        self.clicked_theme.emit(self.theme_name)

    def set_active(self, active: bool):

        self.badge.setVisible(active)

        self.setProperty("selected", active)

        self.style().unpolish(self)
        self.style().polish(self)

        self.update()
