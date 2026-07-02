from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QScrollArea,
    QWidget,
)
from PySide6.QtGui import QShortcut, QKeySequence

from src.utils.icons import pixmap
from src.utils.theme_loader import (
    load_theme,
    normalize_theme_name,
    theme_palette,
    themes_by_group,
)
from src.core.settings import load_config, save_config
from src.ui.widgets.theme_button import ThemeButton
from src.ui.widgets.theme_group import ThemeGroup


class SettingsDialog(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.config = load_config()
        self.active_theme = normalize_theme_name(
            self.config.get("theme", "tokyo_night")
        )

        self.setWindowTitle("Settings")
        self.setModal(True)
        self.setWindowModality(
            Qt.WindowModality.ApplicationModal
        )
        self.setWindowFlag(
            Qt.WindowContextHelpButtonHint,
            False,
        )

        self.setMinimumWidth(440)
        self.setSizeGripEnabled(False)
        self.setObjectName("echoDialog")

        # ---------- Header ----------

        self.icon = QLabel()
        self.icon.setObjectName("settingsDialogIcon")
        self.icon.setFixedSize(44, 44)
        self.icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._set_header_icon()

        self.title = QLabel("Settings")
        self.title.setObjectName("dialogTitle")

        self.subtitle = QLabel("Choose a theme")
        self.subtitle.setObjectName("dialogSubtitle")
        self.subtitle.setWordWrap(True)

        header = QHBoxLayout()
        header.setSpacing(14)

        header.addWidget(
            self.icon,
            alignment=Qt.AlignmentFlag.AlignTop,
        )

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        text_layout.addWidget(self.title)
        text_layout.addWidget(self.subtitle)

        header.addLayout(text_layout, 1)

        # ---------- Theme List ----------

        self.theme_buttons = {}
        self.theme_groups = {}

        list_container = QWidget()
        list_layout = QVBoxLayout(list_container)
        list_layout.setContentsMargins(0, 0, 0, 0)
        list_layout.setSpacing(12)

        groups = themes_by_group()
        active_group = (
            "light" if self.active_theme in groups.get("light", [])
            else "dark"
        )

        group_titles = {
            "dark": "Dark",
            "light": "Light",
        }

        for group_key in ("dark", "light"):

            theme_names = groups.get(group_key, [])

            if not theme_names:
                continue

            group = ThemeGroup(
                group_titles[group_key],
                expanded=(group_key == active_group),
            )

            for theme_name in theme_names:

                button = ThemeButton(theme_name)
                button.set_active(theme_name == self.active_theme)

                button.clicked_theme.connect(self.apply_theme)

                self.theme_buttons[theme_name] = button

                group.add_widget(button)

            self.theme_groups[group_key] = group

            list_layout.addWidget(group)

        list_layout.addStretch()

        scroll = QScrollArea()
        scroll.setWidget(list_container)
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setMaximumHeight(360)

        # ---------- Close Button ----------

        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.close_btn = QPushButton("Close")
        self.close_btn.setObjectName("secondaryButton")
        self.close_btn.clicked.connect(self.accept)

        button_layout.addWidget(self.close_btn)

        # ---------- Layout ----------

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(16)

        layout.addLayout(header)
        layout.addWidget(scroll)
        layout.addSpacing(4)
        layout.addLayout(button_layout)

        # ---------- Keyboard ----------

        self.escape_shortcut = QShortcut(
            QKeySequence(Qt.Key.Key_Escape), self
        )
        self.escape_shortcut.activated.connect(
            self.close_btn.click
        )

        self.close_btn.setDefault(True)
        self.close_btn.setAutoDefault(True)
        self.close_btn.setFocus()

        if parent:
            self.layout().activate()
            self.adjustSize()
            self.move(
                parent.frameGeometry().center()
                - self.rect().center()
            )

    def apply_theme(self, theme_name: str):

        if theme_name == self.active_theme:
            return

        self.config["theme"] = theme_name
        save_config(self.config)

        self.active_theme = theme_name
        self._set_header_icon()

        QApplication.instance().setStyleSheet(
            load_theme(theme_name)
        )

        for name, button in self.theme_buttons.items():
            button.set_active(name == theme_name)

        new_group_key = (
            "light" if self._theme_in_group(theme_name, "light")
            else "dark"
        )

        for group_key, group in self.theme_groups.items():
            group.set_expanded(group_key == new_group_key)

    def _theme_in_group(self, theme_name: str, group_key: str) -> bool:
        groups = themes_by_group()
        return theme_name in groups.get(group_key, [])

    def _set_header_icon(self):
        palette = theme_palette(self.active_theme)

        self.icon.setPixmap(
            pixmap(
                "settings",
                size=24,
                color=palette.get("PRIMARY", "#7AA2F7"),
            )
        )
