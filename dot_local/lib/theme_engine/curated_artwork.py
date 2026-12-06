"""Color-matched local art; only precomputed pixel profiles are read at runtime."""
import json
import math
import os
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(os.path.expanduser("~/.local/share/theme/wallpapers/artistic"))
MANIFEST = Path(os.path.expanduser("~/.config/theme/curated-artwork.json"))
MATCH_VERSION = 1
MAX_CHOICES = 3


@lru_cache(maxsize=4096)
def lab(color):
    """sRGB to OKLab, scaled to 0-100 for interpretable distances."""
    if not isinstance(color, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError("invalid RGB")
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    l = (0.4122214708*r+0.5363325363*g+0.0514459929*b)**(1/3)
    m = (0.2119034982*r+0.6806995451*g+0.1073969566*b)**(1/3)
    s = (0.0883024619*r+0.2817188376*g+0.6299787005*b)**(1/3)
    return (100*(.2104542553*l+.7936177850*m-.0040720468*s),
            100*(1.9779984951*l-2.4285922050*m+.4505937099*s),
            100*(.0259040371*l+.7827717662*m-.8086757660*s))


def distance(a, b, lightness=.45):
    return math.sqrt(lightness*(a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2)


def signature(theme):
    if (theme.get("assets") or {}).get("background_mode") == "solid":
        return None
    mode = theme.get("type")
    if mode not in ("dark", "light"):
        return None
    colors = theme.get("base_16") or (theme.get("palette") or {}).get("base_16") or {}
    try:
        bg = lab(colors["BASE00"])
        accent = lab(theme.get("accent") or colors["BASE0D"])
        syntax = tuple(dict.fromkeys(lab(colors[k]) for k in
                       ("BASE08", "BASE09", "BASE0A", "BASE0B", "BASE0C", "BASE0D", "BASE0E", "BASE0F")
                       if k in colors))
        return mode, bg, accent, syntax or (accent,)
    except (KeyError, ValueError, TypeError):
        return None


def score(sig, item):
    """Lower is closer. Actual pixel clusters, not filenames or tags."""
    mode, bg, accent, syntax = sig
    profile = item["visual"]
    swatches = [(tuple(c["lab"]), c["weight"]) for c in profile["swatches"]]
    # Accent comparison discounts differences in lightness, but not hue/chroma.
    accent_cost = min(distance(accent, c, .12) + 2*(1-w) for c,w in swatches)
    # Dominant image colors should fit the theme, not just one incidental pixel.
    dominant_cost = sum(w * min(distance(c, p, .18) for p in (bg, accent, *syntax))
                        for c,w in swatches)
    tone = profile["dark_tone"] if mode == "dark" else profile["light_tone"]
    background_cost = distance(bg, tone, .6)
    return .52*accent_cost + .28*dominant_cost + .20*background_cost


def ranked(theme, data):
    sig = signature(theme)
    if not sig or data.get("match_version") != MATCH_VERSION:
        return []
    matches = []
    for item in data.get("assets", []):
        if not isinstance(item, dict) or item.get("polarity") != sig[0]:
            continue
        name = item.get("file")
        if not isinstance(name, str) or not re.fullmatch(r"art-[a-z0-9-]+[.](jpg|webp)", name):
            continue
        try:
            value = score(sig, item)
            if value <= float(item["match_cutoff"]):
                matches.append((value, name))
        except (KeyError, ValueError, TypeError, IndexError):
            continue
    return sorted(set(matches))


def images(theme):
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        if data.get("version") != 1:
            return []
    except (OSError, ValueError, AttributeError):
        return []
    result = []
    for _, name in ranked(theme, data):
        path = ROOT / name
        if not path.is_symlink() and path.is_file():
            result.append(path)
        if len(result) == MAX_CHOICES:
            break
    return result


def remembered(theme, filename):
    return next((p for p in images(theme) if p.name == filename), None)
