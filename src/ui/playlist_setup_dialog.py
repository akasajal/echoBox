from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout,
    QHBoxLayout,
)

from pathlib import Path
from PySide6.QtWidgets import QFileDialog

class PlaylistSetupDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Create Playlists")
        self.resize(450, 500)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Playlist name...")

        self.add_button = QPushButton("Add")

        self.playlist_list = QListWidget()

        self.create_button = QPushButton("Create")

        top = QHBoxLayout()
        top.addWidget(self.name_input)
        top.addWidget(self.add_button)

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Create your playlists"))
        layout.addLayout(top)
        layout.addWidget(self.playlist_list)
        layout.addWidget(self.create_button)

        self.add_button.clicked.connect(self.add_playlist)
        self.create_button.clicked.connect(self.create_playlists)

    def add_playlist(self):

        name = self.name_input.text().strip()

        if not name:
            return

        # Prevent duplicates
        for i in range(self.playlist_list.count()):
            if self.playlist_list.item(i).text().lower() == name.lower():
                self.name_input.clear()
                return

        self.playlist_list.addItem(name)
        self.name_input.clear()

    def create_playlists(self):

        parent_folder = QFileDialog.getExistingDirectory(
            self,
            "Select Playlist Parent Folder"
        )

        if not parent_folder:
            return

        parent_folder = Path(parent_folder)

        for i in range(self.playlist_list.count()):
            playlist = self.playlist_list.item(i).text()
            (parent_folder / playlist).mkdir(exist_ok=True)

        self.playlist_directory = str(parent_folder)
        self.accept()