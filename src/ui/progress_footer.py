from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)
from src.ui.widgets.progress_bar import ProgressBar

class ProgressFooter(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("card")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedHeight(72)

        self.counter = QLabel("0 of 0 Songs Processed")
        self.counter.setObjectName("progressCounter")

        self.progress = ProgressBar()
        self.progress.setValue(0)
        self.progress.setTextVisible(False)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(8)

        layout.addWidget(self.counter)
        layout.addWidget(self.progress)

    def update_progress(self, done, total):

        self.counter.setText(f"{done} of {total} Songs Processed")

        if total > 0:
            self.progress.setValue(int(done / total * 100))
        else:
            self.progress.setValue(0)