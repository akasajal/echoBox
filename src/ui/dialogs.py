from PySide6.QtWidgets import QFileDialog


def select_music_directory():
    return QFileDialog.getExistingDirectory(
        None,
        "Select Music Folder"
    )