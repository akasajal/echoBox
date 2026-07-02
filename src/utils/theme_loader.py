from pathlib import Path
import json

THEMES_DIR = Path("assets/themes")
THEME_GROUP_DIRS = {
    "dark": THEMES_DIR / "dark",
    "light": THEMES_DIR / "light",
}

LEGACY_THEME_NAMES = {
    "dracula": "dracula_dark",
}

def normalize_theme_name(theme_name: str) -> str:
    return LEGACY_THEME_NAMES.get(theme_name, theme_name)

def themes_in_group(group: str) -> list[str]:
    return sorted(
        path.stem
        for path in THEME_GROUP_DIRS[group].glob("*.json")
    )

def theme_group(theme_name: str) -> str:
    theme_name = normalize_theme_name(theme_name)

    for group, directory in THEME_GROUP_DIRS.items():
        if (directory / f"{theme_name}.json").exists():
            return group

    raise ValueError(f"Unknown theme: {theme_name}")

def theme_path(theme_name: str) -> Path:
    theme_name = normalize_theme_name(theme_name)
    return THEME_GROUP_DIRS[theme_group(theme_name)] / f"{theme_name}.json"

def load_theme(theme_name: str) -> str:
    theme_name = normalize_theme_name(theme_name)

    template_path = THEMES_DIR / "template.qss"
    palette_path = theme_path(theme_name)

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
        theme
        for group in THEME_GROUP_DIRS
        for theme in themes_in_group(group)
    )


def theme_palette(theme_name: str) -> dict:
    """
    Returns the raw color palette for a theme,
    useful for rendering previews/swatches.
    """

    palette_path = theme_path(theme_name)

    with open(palette_path, "r", encoding="utf-8") as f:
        return json.load(f)


def themes_by_group() -> dict[str, list[str]]:
    """
    Splits available themes into "dark" and "light" groups.
    """

    return {
        group: themes_in_group(group)
        for group in THEME_GROUP_DIRS
    }


def theme_display_name(theme_name: str) -> str:
    """
    Converts a theme file name (e.g. "tokyo_night")
    into a human-readable label (e.g. "Tokyo Night").
    """

    return normalize_theme_name(theme_name).replace("_", " ").title()
