from pathlib import Path

from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import (
    QColor,
    QIcon,
    QPainter,
    QPixmap,
)
from PySide6.QtSvg import QSvgRenderer

from resource import resource_path


ICON_DIR = resource_path("assets", "icons")


# --------------------------------------------------
# Theme Colors
# --------------------------------------------------

TEXT = "#C0CAF5"
PRIMARY = "#7AA2F7"
MUTED = "#7E88B0"
DANGER = "#F7768E"
SUCCESS = "#9ECE6A"
WARNING = "#E0AF68"
DARK = "#1A1B26"


def pixmap(
        name: str,
        size: int = 24,
        color: str = TEXT,
        *,
        colored: bool = False,
) -> QPixmap:
    # Loads an SVG icon and returns a tinted QPixmap.

    renderer = QSvgRenderer(str(ICON_DIR / f"{name}.svg"))

    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)

    renderer.render(
        painter,
        QRectF(0, 0, size, size),
    )

    if not colored:
        painter.setCompositionMode(
            QPainter.CompositionMode.CompositionMode_SourceIn
        )

        painter.fillRect(
            pixmap.rect(),
            QColor(color),
        )

    painter.end()

    return pixmap

def icon(
        name: str,
        size: int = 24,
        color: str = TEXT,
        *,
        colored: bool = False,
) -> QIcon:
    # Loads an SVG icon and returns a tinted QIcon.

    return QIcon(
        pixmap(
            name=name,
            size=size,
            color=color,
            colored=colored,
        )
    )