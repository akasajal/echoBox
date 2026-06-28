from pathlib import Path
import json

THEMES_DIR = Path("assets/themes")

def load_theme(theme_name: str) -> str:
    template_path = THEMES_DIR / "template.qss"
    palette_path = THEMES_DIR / f"{theme_name}.json"

    template = template_path.read_text(encoding="utf-8")

    with open(palette_path, "r", encoding="utf-8") as f:
        palette = json.load(f)

    for key, value in palette.items():
        template = template.replace(f"{{{{{key}}}}}", value)

    return template