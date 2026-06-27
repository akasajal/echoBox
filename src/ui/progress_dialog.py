from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QVBoxLayout,
    QPushButton,
)
from src.ui.widgets.progress_bar import ProgressBar

class ProgressDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Scanning Library")
        self.setFixedSize(420, 140)

        layout = QVBoxLayout(self)

        self.status_label = QLabel("Preparing scan...")
        self.progress = ProgressBar()

        self.cancelled = False

        self.cancel_button = QPushButton("Cancel")
        self.cancel_button.clicked.connect(self.cancel_scan)

        self.progress.setMinimum(0)

        layout.addWidget(self.status_label)
        layout.addWidget(self.progress)
        layout.addWidget(self.cancel_button)

    def update_progress(self, current, total):

        self.progress.setMaximum(total)
        self.progress.setValue(current)

        self.status_label.setText(
            f"Scanning {current} of {total}..."
        )

    def cancel_scan(self):
        self.cancelled = True