from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel

class AlbumArt(QLabel):

    def __init__(self):
        super().__init__()

        self.setObjectName("albumArt")

        self.setFixedSize(200, 200)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setText("♪")

    def set_art(self, image_bytes):

        if not image_bytes:
            self.setPixmap(QPixmap())
            self.setText("♪")
            return

        pixmap = QPixmap()
        pixmap.loadFromData(image_bytes)

        self.setPixmap(
            pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

        self.setText("")