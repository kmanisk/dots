"""Wallpaper selection state; shared color matching is retired."""
from pathlib import Path
from functools import lru_cache

ROOT = Path.home() / ".local/share/theme/wallpapers"


@lru_cache(maxsize=1)
def read_index():
    """Legacy callers cannot load a shared matching index."""
    return {}


def path_key(path):
    p=Path(path).resolve()
    try:return p.relative_to(ROOT.resolve()).as_posix()
    except ValueError:return p.name


def remembered(paths, value):
    for p in paths:
        if path_key(p)==value:
            return p
    if "/" not in value:
        matches=[p for p in paths if p.name==value]
        if len(matches)==1:
            return matches[0]
    return None


def images(theme):
    """Compatibility: shared choices are always empty."""
    return []
