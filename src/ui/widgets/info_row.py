from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class InfoRow(QWidget):

    def __init__(self, label: str):
        super().__init__()

        self.label = QLabel(label)
        self.label.setObjectName("infoLabel")
        self.label.setFixedWidth(80)

        self.value = QLabel("-")
        self.value.setObjectName("infoValue")
        self.value.setWordWrap(True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        layout.addWidget(self.label)
        layout.addWidget(self.value, 1)

    def set_value(self, value):
        self.value.setText(str(value))