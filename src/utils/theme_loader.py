from pathlib import Path
import json

THEMES_DIR = Path("assets/themes")

# Themes that use a light color palette.
# Every other theme is treated as "dark".
LIGHT_THEMES = {
    "cherry_blossom"
}

DARK_THEMES = {
    "dracula",
    "gruvbox",
    "nord",
    "tokyo_night"
}

def load_theme(theme_name: str) -> str:
    template_path = THEMES_DIR / "template.qss"
    palette_path = THEMES_DIR / f"{theme_name}.json"

    template = template_path.read_text(encoding="utf-8")

    with open(palette_path, "r", encoding="utf-8") as f:
        palette = json.load(f)

    for key, value in palette.items():
        template = template.replace(f"{{{{{key}}}}}", value)

    return template


def list_themes() -> list[str]:
    """
    Returns the names of every available theme
    (every *.json palette in the themes directory).
    """

    return sorted(
        path.stem
        for path in THEMES_DIR.glob("*.json")
    )


def theme_palette(theme_name: str) -> dict:
    """
    Returns the raw color palette for a theme,
    useful for rendering previews/swatches.
    """

    palette_path = THEMES_DIR / f"{theme_name}.json"

    with open(palette_path, "r", encoding="utf-8") as f:
        return json.load(f)


def themes_by_group() -> dict[str, list[str]]:
    """
    Splits available themes into "dark" and "light" groups.
    """

    themes = list_themes()

    return {
        "dark": [t for t in themes if t in DARK_THEMES],
        "light": [t for t in themes if t in LIGHT_THEMES],
    }


def theme_display_name(theme_name: str) -> str:
    """
    Converts a theme file name (e.g. "tokyo_night")
    into a human-readable label (e.g. "Tokyo Night").
    """

    return theme_name.replace("_", " ").title()