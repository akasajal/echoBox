from PySide6.QtCore import Signal, QSize, Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
)
from src.utils.icons import icon
from src.utils.icons import (
    icon,
    pixmap,
    WARNING
)

class Header(QWidget):

    undo_clicked = Signal()
    skip_clicked = Signal()

    single_mode_clicked = Signal()
    multi_mode_clicked = Signal()

    assign_clicked = Signal()

    settings_clicked = Signal()

    def __init__(self):
        super().__init__()

        self.logo = QLabel()
        self.logo.setObjectName("logo")

        self.logo.setPixmap(
            pixmap(
                "logo",
                size=28,
                colored=True,
            )
        )

        self.title = QLabel("EchoBox")
        self.title.setObjectName("title")

        # ---------- Mode ----------

        self.single = QPushButton("Single")
        self.single.setObjectName("modeButton")
        self.single.setCheckable(True)
        self.single.setChecked(True)

        self.multi = QPushButton("Multi")
        self.multi.setObjectName("modeButton")
        self.multi.setCheckable(True)

        self.single.clicked.connect(self.enable_single)
        self.multi.clicked.connect(self.enable_multi)

        # ---------- Assign ----------

        self.assign = QPushButton("Assign (0)")
        self.assign.setObjectName("assignButton")
        self.assign.hide()

        self.assign.clicked.connect(
            self.assign_clicked.emit
        )

        # ---------- Actions ----------

        self.skip = QPushButton()
        self.skip.setObjectName("skipButton")
        self.skip.setIcon(
            icon(
                "skip",
                color=WARNING,
            )
        )
        self.skip.setIconSize(QSize(18, 18))
        self.skip.setObjectName("skipButton")

        self.undo = QPushButton()
        self.undo.setObjectName("undoButton")
        self.undo.setIcon(
            icon(
                "undo",
                color=WARNING,
            )
        )
        self.undo.setIconSize(QSize(18, 18))
        self.undo.setObjectName("undoButton")
        self.undo.setEnabled(False)

        self.settings = QPushButton()
        self.settings.setObjectName("settingsButton")
        self.settings.setIcon(
            icon(
                "settings",
                color=WARNING,
            )
        )
        self.settings.setIconSize(QSize(18, 18))
        self.settings.setObjectName("settingsButton")

        self.settings.clicked.connect(
            self.settings_clicked.emit
        )

        self.skip.clicked.connect(
            self.skip_clicked.emit
        )

        self.undo.clicked.connect(
            self.undo_clicked.emit
        )

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        layout.addWidget(self.logo)
        layout.addWidget(self.title)

        layout.addStretch()

        layout.addWidget(self.single)
        layout.addWidget(self.multi)

        layout.addWidget(self.assign)

        layout.addSpacing(16)

        layout.addWidget(self.skip)
        layout.addWidget(self.undo)
        layout.addWidget(self.settings)

    def enable_single(self):

        self.single.setChecked(True)
        self.multi.setChecked(False)

        self.single_mode_clicked.emit()

    def enable_multi(self):

        self.multi.setChecked(True)
        self.single.setChecked(False)

        self.multi_mode_clicked.emit()

    def set_undo_enabled(self, enabled):

        self.undo.setEnabled(enabled)

    def set_assign_count(self, count):

        if count == 0:
            self.assign.hide()
            return

        self.assign.setText(f"Assign • {count}")
        self.assign.show()

    def show_single(self):
        self.single.setChecked(True)
        self.multi.setChecked(False)

    def show_multi(self):
        self.single.setChecked(False)
        self.multi.setChecked(True)