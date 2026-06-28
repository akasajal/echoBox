from pathlib import Path
import json

CONFIG_PATH = Path("data/config.json")

DEFAULT_CONFIG = {
    "version": 1,
    "music_directory": "",
    "playlist_directory": "",
    "last_scanned_directory": "",
    "theme": "tokyo_night",
    
    "shortcuts":{
        "1": "",
        "2": "",
        "3": "",
        "4": "",
        "5": "",
        "6": "",
        "7": "",
        "8": "",
        "9": "",
    },
}


def config_exists():
    return CONFIG_PATH.exists()


def load_config():
    if not config_exists():
        return DEFAULT_CONFIG.copy()

    with open(CONFIG_PATH, "r") as file:
        config = json.load(file)

    # Add any missing keys
    for key, value in DEFAULT_CONFIG.items():
        config.setdefault(key, value)

    config.setdefault("shortcuts", {})
    for key, value in DEFAULT_CONFIG["shortcuts"].items():
        config["shortcuts"].setdefault(key, value)

    return config


def save_config(config):
    CONFIG_PATH.parent.mkdir(exist_ok=True)

    with open(CONFIG_PATH, "w") as file:
        json.dump(config, file, indent=4)