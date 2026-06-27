from pathlib import Path


def find_similar_directory(missing_path):

    missing = Path(missing_path)

    parent = missing.parent

    if not parent.exists():
        return None

    expected = missing.name.lower()

    for folder in parent.iterdir():

        if not folder.is_dir():
            continue

        name = folder.name.lower()

        if expected in name or name in expected:
            return folder

    return None