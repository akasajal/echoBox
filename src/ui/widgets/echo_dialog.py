from src.utils.icons import pixmap

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)
from PySide6.QtGui import (
    QShortcut,
    QKeySequence,
)


class EchoDialog(QDialog):

    def __init__(
            self,
            title: str,
            subtitle: str | None = None,
            message: str = "",
            confirm_text: str = "OK",
            cancel_text: str | None = None,
            confirm_style: str = "primaryButton",
            icon: str = "info",
            parent=None,
    ):
        super().__init__(parent)


        self.setWindowTitle(title)
        self.setModal(True)
        self.setWindowModality(
            Qt.WindowModality.ApplicationModal
        )
        self.setWindowFlag(
            Qt.WindowContextHelpButtonHint,
            False,
        )

        self.setMinimumWidth(460)
        self.setSizeGripEnabled(False)
        self.setObjectName("echoDialog")

        # ---------- Icon ----------

        self.icon = QLabel()
        self.icon.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.icon.setPixmap(
            pixmap(
                icon,
                size=42,
                colored=True,
            )
        )

        # ---------- Title ----------

        self.title = QLabel(title)
        self.title.setObjectName("dialogTitle")

        # ---------- Subtitle ----------

        self.subtitle = QLabel()

        if subtitle:
            self.subtitle.setText(subtitle)

        self.subtitle.setObjectName("dialogSubtitle")
        self.subtitle.setWordWrap(True)

        # ---------- Message ----------

        self.message = QLabel(message)
        self.message.setObjectName("dialogMessage")
        self.message.setWordWrap(True)
        self.message.setTextInteractionFlags(
            Qt.TextSelectableByMouse
        )

        # ---------- Layout ----------

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(16)

        content = QHBoxLayout()
        content.setSpacing(18)

        content.addWidget(
            self.icon,
            alignment=Qt.AlignmentFlag.AlignTop,
        )

        text_layout = QVBoxLayout()
        text_layout.setSpacing(6)

        text_layout.addWidget(self.title)

        if subtitle:
            text_layout.addWidget(self.subtitle)

        if message:
            text_layout.addWidget(self.message)

        content.addLayout(
            text_layout,
            1,
        )

        layout.addLayout(content)

        # ---------- Buttons ----------

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.cancel_btn = None

        if cancel_text:

            self.cancel_btn = QPushButton(cancel_text)
            self.cancel_btn.setObjectName("secondaryButton")

            self.cancel_btn.clicked.connect(
                self.reject
            )

            button_layout.addWidget(self.cancel_btn)

        self.confirm_btn = QPushButton(confirm_text)
        self.confirm_btn.setObjectName(confirm_style)

        self.confirm_btn.clicked.connect(
            self.accept
        )

        button_layout.addWidget(self.confirm_btn)

        layout.addSpacing(8)
        layout.addLayout(button_layout)

        # ---------- Keyboard ----------

        self.enter_shortcut = QShortcut(
            QKeySequence(Qt.Key_Return),
            self,
        )
        self.enter_shortcut.activated.connect(
            self.confirm_btn.click
        )

        self.numpad_enter_shortcut = QShortcut(
            QKeySequence(Qt.Key_Enter),
            self,
        )
        self.numpad_enter_shortcut.activated.connect(
            self.confirm_btn.click
        )

        if self.cancel_btn:
            self.escape_shortcut = QShortcut(
                QKeySequence(Qt.Key_Escape),
                self,
            )

            self.escape_shortcut.activated.connect(
                self.cancel_btn.click
            )

        self.confirm_btn.setDefault(True)
        self.confirm_btn.setAutoDefault(True)
        self.confirm_btn.setFocus()


        self.layout().activate()
        self.adjustSize()

        if parent:
            self.move(
                parent.frameGeometry().center()
                - self.rect().center()
            )