import os
import sys

os.environ["QT_LOGGING_RULES"] = (
    "qt.multimedia.*=false;"
    "qt.ffmpeg.*=false"
)

from PySide6.QtWidgets import QApplication


from src.ui.setup_window import SetupWindow

def run():
    app = QApplication(sys.argv)

    with open("assets/themes/tokyo_night.qss") as stylesheet:
        app.setStyleSheet(stylesheet.read())


    window = SetupWindow()
    window.show()

    sys.exit(app.exec())