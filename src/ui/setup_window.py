from pathlib import Path

from PySide6.QtCore import Qt, QSize
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QApplication,
    QHBoxLayout,
    QFileDialog,
    QFrame,
    QLineEdit,
    QDialog
)
from PySide6.QtGui import QShortcut, QKeySequence

from src.services.shortcut_service import ShortcutService
from src.core.settings import (
    load_config,
    save_config
)
from src.database.models import initialize_database
from src.database.queries import (
    insert_song,
    song_exists,
    clear_library
)
from src.music.metadata import read_metadata
from src.music.scanner import scan_music_directory
from src.services.library_service import validate_assignments, restore_assignments
from src.ui.main_window import MainWindow
from src.ui.widgets.drop_frame import DropFrame
from src.services.music_directory_validator import (
    find_audio_files,
    is_drive_root
)
from src.ui.progress_dialog import ProgressDialog
from src.services.directory_recovery import find_similar_directory
from src.utils.icons import (
    pixmap,
    icon,
    TEXT,
)
from src.ui.widgets.echo_dialog import EchoDialog


class SetupWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.config = load_config()

        self.setWindowTitle("echoBox")
        self.setFixedSize(1050, 620)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(20)

        # ---------- Widgets ----------

        self.music_path = self.create_path_edit(
            self.config["music_directory"]
        )

        music_browse = self.create_browse_button()

        self.playlist_path = self.create_path_edit(
            self.config["playlist_directory"]
        )

        playlist_browse = self.create_browse_button()

        self.continue_btn = QPushButton("Continue")

        # ---------- Validation ----------

        self.validation_icon = QLabel()
        self.validation_icon.setPixmap(
            pixmap(
                "warning",
                size=16,
                colored=True,
            )
        )

        self.validation_label = QLabel()
        self.validation_label.setObjectName("validationLabel")

        validation_layout = QHBoxLayout()
        validation_layout.setSpacing(6)
        validation_layout.setContentsMargins(0, 0, 0, 0)
        validation_layout.setAlignment(
            Qt.AlignLeft | Qt.AlignVCenter
        )

        validation_layout.addWidget(self.validation_icon)
        validation_layout.addWidget(self.validation_label)

        self.validation_widget = QWidget()
        self.validation_widget.setLayout(validation_layout)
        self.validation_widget.setFixedHeight(42)
        self.validation_widget.hide()

        self.continue_btn.setIcon(
            icon(
                "right_arrow",
                color="#1A1B26",
            )
        )
        self.continue_btn.setLayoutDirection(
            Qt.RightToLeft
        )

        self.continue_btn.setIconSize(QSize(18, 18))
        self.continue_btn.setObjectName("successButton")
        self.continue_btn.setEnabled(False)

        exit_btn = QPushButton("Exit")
        exit_btn.setObjectName("secondaryButton")

        # ---------- Left Panel ----------

        left_frame = self.create_directory_panel(
            title="Music Library",
            logo="music_folder",
            line_edit=self.music_path,
            browse_button=music_browse,
        )

        # ---------- Center ----------

        center_layout = QVBoxLayout()

        and_label = QLabel("AND")
        and_label.setObjectName("andBadge")
        and_label.setFixedSize(46, 46)
        and_label.setAlignment(Qt.AlignCenter)

        center_layout.addStretch()
        center_layout.addWidget(and_label)
        center_layout.addStretch()

        # ---------- Right Panel ----------

        right_frame = self.create_directory_panel(
            title="Playlists",
            logo="playlist_folder",
            line_edit=self.playlist_path,
            browse_button=playlist_browse,
        )

        # ---------- Main Content ----------
        content_layout = QHBoxLayout()
        content_layout.setSpacing(40)
        content_layout.setStretch(0, 1)
        content_layout.setStretch(1, 0)
        content_layout.setStretch(2, 1)

        content_layout.addWidget(left_frame)
        content_layout.addLayout(center_layout)
        content_layout.addWidget(right_frame)

        # ---------- Bottom Buttons ----------
        buttons = QHBoxLayout()

        buttons.setSpacing(14)
        buttons.setContentsMargins(0, 0, 6, 0)

        buttons.addSpacing(10)
        buttons.addWidget(self.validation_widget)

        buttons.addStretch(2)
        buttons.addWidget(exit_btn)
        buttons.addWidget(self.continue_btn)

        self.continue_btn.setFixedSize(150, 42)
        exit_btn.setFixedSize(120, 42)

        # ---------- Final ----------
        main_layout.addLayout(content_layout)
        main_layout.addSpacing(8)

        main_layout.addLayout(buttons)
        main_layout.addSpacing(6)

        music_browse.clicked.connect(
            lambda: self.select_directory(
                self.music_path,
                "Select Music Directory",
            )
        )

        playlist_browse.clicked.connect(
            lambda: self.select_directory(
                self.playlist_path,
                "Select Playlist Directory",
            )
        )

        self.continue_btn.clicked.connect(self.open_main_window)
        exit_btn.clicked.connect(QApplication.quit)

        # ---------- Keyboard Shortcuts ----------

        self.enter_shortcut = QShortcut(
            QKeySequence(Qt.Key_Return),
            self,
        )
        self.enter_shortcut.activated.connect(
            lambda: (
                    self.continue_btn.isEnabled()
                    and self.continue_btn.click()
            )
        )

        self.numpad_enter_shortcut = QShortcut(
            QKeySequence(Qt.Key_Enter),
            self,
        )
        self.numpad_enter_shortcut.activated.connect(
            lambda: (
                    self.continue_btn.isEnabled()
                    and self.continue_btn.click()
            )
        )

        self.escape_shortcut = QShortcut(
            QKeySequence(Qt.Key_Escape),
            self,
        )
        self.escape_shortcut.activated.connect(
            exit_btn.click
        )

        self.music_path.textChanged.connect(self.validate_inputs)
        self.playlist_path.textChanged.connect(self.validate_inputs)

        left_frame.folderDropped.connect(
            lambda path: self.set_directory(self.music_path, path)
        )

        right_frame.folderDropped.connect(
            lambda path: self.set_directory(self.playlist_path, path)
        )

        self.validate_saved_directories()

    def create_directory_panel(self, title, logo, line_edit, browse_button, ):

        frame = DropFrame()
        frame.setObjectName("setupCard")
        frame.setMinimumSize(420, 470)
        frame.setFrameShape(QFrame.Box)

        layout = QVBoxLayout(frame)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(14)
        layout.setContentsMargins(25, 25, 25, 25)

        image = QLabel()
        image.setFixedSize(260, 260)
        image.setAlignment(Qt.AlignCenter)

        image.setPixmap(
            pixmap(
                logo,
                240,
                colored=True,
            )
        )

        layout.addStretch()
        layout.addWidget(image, alignment=Qt.AlignCenter)
        layout.addStretch()

        heading = QLabel(title)
        heading.setAlignment(Qt.AlignCenter)

        layout.addWidget(heading)
        layout.addSpacing(8)
        layout.addSpacing(10)

        path_layout = QHBoxLayout()
        path_layout.addStretch()
        path_layout.addWidget(line_edit)
        path_layout.addStretch()

        layout.addLayout(path_layout)

        layout.addLayout(
            self.create_divider()
        )

        browse_layout = QHBoxLayout()
        browse_layout.addStretch()
        browse_layout.addWidget(browse_button)
        browse_layout.addStretch()

        layout.addLayout(browse_layout)

        return frame

    def create_divider(self):

        layout = QHBoxLayout()
        layout.setSpacing(10)

        left = QFrame()
        left.setFrameShape(QFrame.HLine)

        label = QLabel("OR")
        label.setObjectName("dividerLabel")

        right = QFrame()
        right.setFrameShape(QFrame.HLine)

        layout.addWidget(left, 1)
        layout.addWidget(label)
        layout.addWidget(right, 1)

        return layout

    def create_browse_button(self):

        button = QPushButton("   Choose Folder")

        button.setIcon(
            icon(
                "folder_search",
                color="#1A1B26",
            )
        )

        button.setObjectName("primaryButton")
        button.setFixedSize(200, 42)
        button.setIconSize(QSize(22, 22))

        return button

    def create_path_edit(self, path):

        line_edit = QLineEdit()

        line_edit.addAction(
            icon(
                "folder",
                color=TEXT,
            ),
            QLineEdit.LeadingPosition,
        )

        line_edit.setAcceptDrops(True)
        line_edit.setFixedHeight(36)
        line_edit.setMinimumWidth(320)
        line_edit.setText(path)

        return line_edit

    def set_directory(self, line_edit, path):

        line_edit.setText(path)
        self.validate_inputs()

    def directories_overlap(self):

        music = Path(self.music_path.text()).resolve()
        playlist = Path(self.playlist_path.text()).resolve()

        if music == playlist:
            return True

        if music in playlist.parents:
            return True

        if playlist in music.parents:
            return True

        return False

    def validate_inputs(self):

        music_text = self.music_path.text().strip()
        playlist_text = self.playlist_path.text().strip()

        # Empty music field
        if not music_text:
            self.validation_label.setText(
                "Select a Music Library."
            )
            self.validation_widget.show()
            self.continue_btn.setEnabled(False)
            return

        # Empty playlist field
        if not playlist_text:
            self.validation_label.setText(
                "Select a Playlists folder."
            )
            self.validation_widget.show()
            self.continue_btn.setEnabled(False)
            return

        music = Path(music_text)
        playlists = Path(playlist_text)

        # Invalid music folder
        if not music.exists() or not music.is_dir():
            self.validation_label.setText(
                "Choose a valid Music Library."
            )
            self.validation_widget.show()
            self.continue_btn.setEnabled(False)
            return

        # Invalid playlist folder
        if not playlists.exists() or not playlists.is_dir():
            self.validation_label.setText(
                "Choose a valid Playlists folder."
            )
            self.validation_widget.show()
            self.continue_btn.setEnabled(False)
            return

        # Overlapping folders
        if self.directories_overlap():
            self.validation_label.setText(
                "Music Library and Playlists must be separate folders."
            )
            self.validation_widget.show()
            self.continue_btn.setEnabled(False)
            return

        # Everything valid
        self.validation_widget.hide()
        self.validation_label.clear()
        self.continue_btn.setEnabled(True)

    def recover_directory(self, line_edit, title, missing_message, moved_title,):

        directory = Path(line_edit.text().strip())

        if directory.exists():
            return

        dialog = EchoDialog(
            title=title,
            subtitle="The previously selected folder couldn't be found.",
            message=missing_message,
            icon="folder_warning",
            confirm_text="Choose Another Folder",
            confirm_style="primaryButton",
            parent=self,
        )

        dialog.exec()

        suggestion = find_similar_directory(str(directory))

        if suggestion:

            dialog = EchoDialog(
                title=moved_title,
                subtitle="A similar folder was found.",
                message=(
                    f"EchoBox found a folder with a similar name:\n\n"
                    f"{suggestion}\n\n"
                    "Would you like to use it?"
                ),
                icon="folder_search",
                confirm_text="Use This Folder",
                confirm_style="successButton",
                cancel_text="Choose Manually",
                parent=self,
            )

            if dialog.exec() == QDialog.DialogCode.Accepted:
                line_edit.setText(str(suggestion))
            else:
                line_edit.clear()

        else:
            line_edit.clear()

    def validate_saved_directories(self):

        self.recover_directory(
            self.music_path,
            "Music Folder Missing",
            (
                "Your previously selected music directory "
                "couldn't be found.\n\n"
                "Please choose another folder."
            ),
            "Music Folder Moved",
        )

        self.recover_directory(
            self.playlist_path,
            "Playlist Folder Missing",
            (
                "Your previously selected playlist directory "
                "couldn't be found.\n\n"
                "Please choose another folder."
            ),
            "Playlist Folder Moved",
        )

        self.validate_inputs()

    def save_configuration(self):

        config = self.config

        old_music = config["music_directory"]
        new_music = self.music_path.text().strip()

        new_playlist = self.playlist_path.text().strip()

        if old_music != new_music:

            dialog = EchoDialog(
                title="Music Library Changed",
                subtitle="The selected music library has changed.",
                message=(
                    "EchoBox needs to rebuild its library before "
                    "continuing.\n\n"
                    "Your music files won't be modified."
                ),
                icon="warning",
                confirm_text="Rescan Library",
                confirm_style="primaryButton",
                cancel_text="Cancel",
                parent=self,
            )

            if dialog.exec() != QDialog.DialogCode.Accepted:
                return False

        config["music_directory"] = new_music
        config["playlist_directory"] = new_playlist

        save_config(config)

        return True

    def scan_library(self):

        config = self.config
        music_directory = config["music_directory"]
        last_scanned_directory = config["last_scanned_directory"]

        if last_scanned_directory == music_directory:
            return True

        audio_files = find_audio_files(music_directory)

        if not audio_files:
            dialog = EchoDialog(
                title="No Music Found",
                subtitle="No supported audio files were found.",
                message=(
                    "EchoBox searched the selected folder but couldn't "
                    "find any supported music files.\n\n"
                    "Supported formats:\n"
                    "• MP3\n"
                    "• FLAC\n"
                    "• WAV\n"
                    "• OGG\n"
                    "• M4A\n"
                    "• AAC\n"
                    "• OPUS\n"
                    "• WMA"
                ),
                icon="music_off",
                confirm_text="Choose Another Folder",
                confirm_style="primaryButton",
                parent=self,
            )

            dialog.exec()
            return False

        clear_library()
        songs = scan_music_directory(music_directory)

        progress = ProgressDialog()
        progress.show()

        imported = 0
        skipped = []

        total = len(songs)

        for index, file in enumerate(songs, start=1):

            progress.update_progress(index, total)
            QApplication.processEvents()
            if progress.cancelled:
                break

            try:
                if song_exists(file):
                    continue

                metadata = read_metadata(file)

                if metadata:
                    insert_song(metadata)
                    imported += 1
                else:
                    skipped.append(file)

            except Exception:
                skipped.append(file)

        progress.close()

        if progress.cancelled:
            clear_library()
            config["last_scanned_directory"] = ""
            save_config(config)

            dialog = EchoDialog(
                title="Scan Cancelled",
                subtitle="The library scan was cancelled.",
                message=(
                    "The partially imported library has been discarded.\n\n"
                    "Run the scan again when you're ready."
                ),
                icon="cancel",
                confirm_text="OK",
                confirm_style="primaryButton",
                parent=self,
            )

            dialog.exec()
            return False

        if not progress.cancelled:
            restore_assignments(config["playlist_directory"])
            config["last_scanned_directory"] = music_directory
            save_config(config)

        report_text = ""

        if skipped:

            report_path = Path("data/logs/scan_report.txt")
            report_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with report_path.open("w", encoding="utf-8") as report:

                report.write("echoBox Scan Report\n")
                report.write("===================\n\n")

                report.write(f"Imported : {imported}\n")
                report.write(f"Skipped  : {len(skipped)}\n\n")

                report.write("Unreadable / Unsupported files:\n\n")

                for file in skipped:
                    report.write(f"{file}\n")

            report_text = (
                "\n\nA detailed report has been saved to:\n"
                "data/logs/scan_report.txt"
            )

        message = (
            f"Imported: {imported} song(s)\n"
            f"Skipped: {len(skipped)} file(s)"
            f"{report_text}"
        )

        dialog = EchoDialog(
            title="Library Scan Complete",
            subtitle="Your music library is ready.",
            message=message,
            icon="success",
            confirm_text="Open Library",
            confirm_style="successButton",
            parent=self,
        )

        dialog.exec()
        return True

    def launch_main_window(self):

        ShortcutService().refresh(
            self.config,
            self.config["playlist_directory"],
        )

        self.main_window = MainWindow(
            self.config["playlist_directory"]
        )

        self.main_window.show()
        self.close()

    def open_main_window(self):

        config = self.config

        if not self.save_configuration():
            return

        initialize_database()

        if is_drive_root(self.music_path.text().strip()):

            dialog = EchoDialog(
                title="Large Scan",
                subtitle="You've selected the root of a drive.",
                message=(
                    "Scanning an entire drive may take a while.\n\n"
                    "Continue anyway?"
                ),
                icon="warning",
                confirm_text="Start Scan",
                confirm_style="primaryButton",
                cancel_text="Cancel",
                parent=self,
            )

            if dialog.exec() != QDialog.DialogCode.Accepted:
                return

        # Check assignments
        validate_assignments(config["playlist_directory"])

        if not self.scan_library():
            return

        self.launch_main_window()

    def select_directory(self, line_edit, title):

        folder = QFileDialog.getExistingDirectory(
            self,
            title
        )

        if folder:
            line_edit.setText(folder)
            self.validate_inputs()