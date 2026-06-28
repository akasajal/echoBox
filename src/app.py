import os
import sys

os.environ["QT_LOGGING_RULES"] = (
    "qt.multimedia.*=false;"
    "qt.ffmpeg.*=false"
)

from PySide6.QtWidgets import QApplication

from src.utils.theme_loader import load_theme
from src.ui.setup_window import SetupWindow
from src.core.settings import load_config


def run():
    app = QApplication(sys.argv)
    config = load_config()

    app.setStyleSheet(load_theme(config["theme"]))


    window = SetupWindow()
    window.show()

    sys.exit(app.exec())