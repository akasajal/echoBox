from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame


class DropFrame(QFrame):

    folderDropped = Signal(str)

    def __init__(self):
        super().__init__()

        self.setAcceptDrops(True)
        self.default_style = ""

    def dragEnterEvent(self, event):

        if event.mimeData().hasUrls():

            urls = event.mimeData().urls()

            if urls:

                path = Path(urls[0].toLocalFile())

                if path.is_dir():
                    self.setStyleSheet("""
                    DropFrame {
                        border: 2px solid #7aa2f7;
                    }
                    """)
                    event.acceptProposedAction()
                    return

        event.ignore()

    def dragMoveEvent(self, event):
        self.dragEnterEvent(event)

    def dropEvent(self, event):

        urls = event.mimeData().urls()

        if not urls:
            return

        path = Path(urls[0].toLocalFile())

        if path.is_dir():
            self.folderDropped.emit(str(path))

        self.setStyleSheet(self.default_style)
        event.acceptProposedAction()

    def dragLeaveEvent(self, event):

        self.setStyleSheet(self.default_style)
        event.accept()