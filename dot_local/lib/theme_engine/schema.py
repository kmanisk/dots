"""
theme_engine.schema: Schema 1 definitions, semantic token derivation, and WCAG contrast validation.
"""
import re
import math
import colorsys

HEX_RE = re.compile(r"^#?[0-9a-fA-F]{6}$")

BASE16_KEYS = [
    "BASE00", "BASE01", "BASE02", "BASE03",
    "BASE04", "BASE05", "BASE06", "BASE07",
    "BASE08", "BASE09", "BASE0A", "BASE0B",
    "BASE0C", "BASE0D", "BASE0E", "BASE0F",
]

def clean_hex(h, default="#ffffff"):
    if not h or not isinstance(h, str):
        return default
    h = h.strip()
    if not h.startswith("#"):
        h = "#" + h
    if HEX_RE.match(h):
        return h.lower()
    return default

def hex_to_rgb(h):
    h = clean_hex(h).lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

def rgb_to_hex(r, g, b):
    return f"#{int(round(max(0, min(255, r)))):02x}{int(round(max(0, min(255, g)))):02x}{int(round(max(0, min(255, b)))):02x}"

def blend_colors(c1, c2, alpha):
    r1, g1, b1 = hex_to_rgb(c1)
    r2, g2, b2 = hex_to_rgb(c2)
    return rgb_to_hex(r1 + (r2 - r1) * alpha, g1 + (g2 - g1) * alpha, b1 + (b2 - b1) * alpha)

def hex_to_hls(h):
    r, g, b = hex_to_rgb(h)
    return colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)

def hls_to_hex(h, l, s):
    r, g, b = colorsys.hls_to_rgb(h % 1.0, max(0.0, min(1.0, l)), max(0.0, min(1.0, s)))
    return rgb_to_hex(r * 255, g * 255, b * 255)

def srgb_channel_to_linear(c):
    c_norm = c / 255.0
    if c_norm <= 0.04045:
        return c_norm / 12.92
    return math.pow((c_norm + 0.055) / 1.055, 2.4)

def relative_luminance(h):
    r, g, b = hex_to_rgb(h)
    r_lin = srgb_channel_to_linear(r)
    g_lin = srgb_channel_to_linear(g)
    b_lin = srgb_channel_to_linear(b)
    return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin

def contrast_ratio(h1, h2):
    """Calculate WCAG 2.1 contrast ratio between two hex colors."""
    l1 = relative_luminance(h1)
    l2 = relative_luminance(h2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def ensure_contrast(color, background, min_ratio=3.0):
    """Compatibility helper: authored colors are never contrast-adjusted."""
    return clean_hex(color)


def synthesize_derived(palette, theme_type="dark"):
    """
    Synthesize extended Base30 and Semantic tokens from pure Base16 + accent.
    Guards surfaces against polarity inversion and ensures clean, readable UI hierarchy.
    """
    b16 = palette.get("base_16", {})
    accent = palette.get("accent") or b16.get("BASE0D") or b16.get("BASE0A") or "#58a6ff"
    accent = clean_hex(accent)

    bg = clean_hex(b16.get("BASE00", "#181818"))
    l_bg = relative_luminance(bg)
    is_dark = (theme_type == "dark") and (l_bg < 0.40)

    darker_bg = clean_hex(b16.get("BASE01", bg))
    selection = clean_hex(b16.get("BASE02", bg))
    muted = clean_hex(b16.get("BASE03", bg))
    dark_fg = clean_hex(b16.get("BASE04", "#787878" if is_dark else "#888888"))
    fg = clean_hex(b16.get("BASE05", "#d8d8d8" if is_dark else "#333333"))
    light_fg = clean_hex(b16.get("BASE06", "#e8e8e8" if is_dark else "#222222"))
    bright_fg = clean_hex(b16.get("BASE07", "#f8f8f8" if is_dark else "#111111"))

    # Derived distinct surfaces for Base30:
    if is_dark:
        black2_val = blend_colors(bg, accent, 0.09)     # Tabfill, inactive tab background
        one_bg_val = darker_bg                          # Card background
        one_bg2_val = selection                         # Elevated surface, hover
        one_bg3_val = blend_colors(bg, accent, 0.20)    # Active hover, tertiary
        line_val = blend_colors(bg, accent, 0.15)       # Tab separators, split lines
        lightbg_val = blend_colors(bg, accent, 0.14)    # Line highlight, statusline ends
        pmenu_bg_val = blend_colors(bg, accent, 0.12)   # Popup menu background
        light_grey_val = blend_colors(dark_fg, fg, 0.3)  # Inactive tab text
    else:
        black2_val = blend_colors(bg, "#000000", 0.06)
        one_bg_val = darker_bg
        one_bg2_val = selection
        one_bg3_val = blend_colors(bg, "#000000", 0.15)
        line_val = blend_colors(bg, "#000000", 0.10)
        lightbg_val = blend_colors(bg, "#000000", 0.12)
        pmenu_bg_val = blend_colors(bg, "#000000", 0.08)
        light_grey_val = blend_colors(fg, bg, 0.4)

    c_red = clean_hex(b16.get("BASE08", "#e06c75"))
    c_orange = clean_hex(b16.get("BASE09", "#e78a4e"))
    c_yellow = clean_hex(b16.get("BASE0A", "#d6b676"))
    c_green = clean_hex(b16.get("BASE0B", "#89b482"))
    c_cyan = clean_hex(b16.get("BASE0C", "#82b3a8"))
    c_blue = clean_hex(b16.get("BASE0D", "#6d8dad"))
    c_magenta = clean_hex(b16.get("BASE0E", "#9385b4"))
    c_brown = clean_hex(b16.get("BASE0F", "#70432e"))

    # Synthesize Base30 UI dictionary
    base_30 = {
        "white": bright_fg,
        "darker_black": darker_bg,
        "black": bg,
        "black2": black2_val,
        "one_bg": one_bg_val,
        "one_bg2": one_bg2_val,
        "one_bg3": one_bg3_val,
        "grey": muted,
        "grey_fg": dark_fg,
        "grey_fg2": dark_fg,
        "light_grey": light_grey_val,
        "red": c_red,
        "baby_pink": c_magenta,
        "pink": c_magenta,
        "line": line_val,
        "green": c_green,
        "vibrant_green": c_green,
        "nord_blue": c_blue,
        "blue": c_blue,
        "yellow": c_yellow,
        "sun": c_yellow,
        "purple": c_magenta,
        "dark_purple": c_magenta,
        "teal": c_cyan,
        "orange": c_orange,
        "cyan": c_cyan,
        "statusline_bg": darker_bg,
        "lightbg": lightbg_val,
        "pmenu_bg": pmenu_bg_val,
        "folder_bg": accent,
    }

    # Synthesize first-class semantic tokens
    # Borders are structural affordances, so they need visible separation from
    # the window background while retaining the theme's own accent hue.
    border = accent
    semantic = {
        "background": bg,
        "surface": darker_bg,
        "surface_alt": selection,
        "foreground": fg,
        "muted": muted,
        "border": border,
        "accent": accent,
        "selection": selection,
        "error": c_red,
        "warning": c_yellow,
        "success": c_green,
        "info": c_cyan,
        "link": c_blue,
    }

    # Contrast evaluation (Non-destructive)
    cr = contrast_ratio(bg, fg)
    contrast_info = {
        "ratio": round(cr, 2),
        "wcag_aa": cr >= 4.5,
        "wcag_aaa": cr >= 7.0,
        "warning": None if cr >= 4.5 else f"Low text contrast: {cr:.2f}:1 (< 4.5:1 WCAG AA standard)",
    }

    return {
        "base_30": base_30,
        "semantic": semantic,
        "contrast": contrast_info,
    }

def synthesize_cava(palette, semantic, raw_cava=None):
    """Build Cava settings, preserving an authored upstream Cava profile when valid."""
    b16 = palette.get("base_16", {})
    accent = clean_hex(palette.get("accent") or b16.get("BASE0D") or b16.get("BASE0A") or "#58a6ff")

    if isinstance(raw_cava, dict) and raw_cava.get("source") == "cava_theme":
        colors = [clean_hex(str(value)) for value in (raw_cava.get("colors") or []) if HEX_RE.match(clean_hex(str(value)))]
        if colors:
            gradient = 1 if int(raw_cava.get("gradient") or 0) else 0
            count = min(len(colors), max(1, int(raw_cava.get("gradient_count") or len(colors))))
            foreground = raw_cava.get("foreground")
            background = raw_cava.get("background")
            return {
                "source": "cava_theme",
                "source_file": raw_cava.get("source_file"),
                "gradient": gradient,
                "gradient_count": count if gradient else 0,
                "colors": colors[:count] if gradient else colors[:1],
                "background": clean_hex(str(background)) if background and HEX_RE.match(clean_hex(str(background))) else "default",
                "foreground": clean_hex(str(foreground)) if foreground and HEX_RE.match(clean_hex(str(foreground))) else colors[0],
            }

    return {
        "source": "accent",
        "gradient": 0,
        "gradient_count": 0,
        "colors": [accent],
        "background": "default",
        "foreground": accent,
    }


def normalize_theme(raw, default_name=None, default_provider="custom"):
    """
    Normalizes any theme input (legacy flat Schema 0 or Schema 1) into canonical Schema 1.
    Preserves original author colors while synthesizing semantic and Base30 views.
    Maintains top-level aliases for zero-breakage backward compatibility.
    """
    schema_version = raw.get("schema", 1)
    canonical_input = (
        schema_version == 1
        and isinstance(raw.get("palette"), dict)
        and isinstance(raw.get("derived"), dict)
    )
    authored = raw.get("authored") if isinstance(raw.get("authored"), dict) else {}
    name = raw.get("name") or default_name or "unnamed-theme"
    display_name = raw.get("display_name") or raw.get("id") or name
    theme_type = raw.get("type", "dark")
    if theme_type not in ("dark", "light"):
        theme_type = "dark"

    # 1. Resolve source palette
    if "palette" in raw and isinstance(raw["palette"], dict):
        palette_dict = raw["palette"]
        b16_in = palette_dict.get("base_16", {})
        accent = palette_dict.get("accent") or raw.get("accent")
    else:
        b16_in = raw.get("base_16", {})
        accent = raw.get("accent")

    if canonical_input and isinstance(authored.get("base_16"), dict):
        b16_in = authored["base_16"]
    b16 = {}
    for k, v in b16_in.items():
        k_upper = k.upper()
        if k_upper in BASE16_KEYS:
            b16[k_upper] = clean_hex(str(v))

    if canonical_input and not authored.get("base_16") and (raw.get("source") or {}).get("provider") == "omarchy":
        sem = authored.get("semantic") or {}
        named = authored.get("base_30") or {}
        # Older importer records kept these values before schema normalization.
        for slot, keys in {
            "BASE00": ("background",), "BASE01": ("darker_background","darker_bg","dark_background","dark_bg"),
            "BASE02": ("selection","selection_background"), "BASE03": ("muted","readable_muted"),
            "BASE04": ("dark_foreground","dark_fg"), "BASE05": ("foreground",),
            "BASE06": ("light_foreground","light_fg"), "BASE07": ("bright_foreground","bright_fg"),
        }.items():
            value = next((sem[k] for k in keys if k in sem and HEX_RE.fullmatch(str(sem[k]))), None)
            if value is not None:
                b16[slot] = clean_hex(value)
        for slot, key in zip(("BASE08","BASE09","BASE0A","BASE0B","BASE0C","BASE0D","BASE0E","BASE0F"),
                             ("red","orange","yellow","green","cyan","blue","purple","pink")):
            if HEX_RE.fullmatch(str(named.get(key))):
                b16[slot] = clean_hex(named[key])

    # Determine dark vs light polarity early from theme_type or bg luminance
    bg_candidate = clean_hex(str(b16_in.get("BASE00") or b16_in.get("base00") or "#181818"))
    is_dark = (theme_type == "dark")
    if relative_luminance(bg_candidate) < 0.35:
        is_dark = True
    elif relative_luminance(bg_candidate) >= 0.45:
        is_dark = False
    # The palette is authoritative when upstream metadata is absent or wrong.
    # Several community themes label light palettes as dark; persisting that
    # stale label makes runtime contrast correction move in the wrong direction.
    theme_type = "dark" if is_dark else "light"

    # Fill any missing Base16 slots with polarity-aware sensible defaults
    if len(b16) < 16:
        defaults = {
            "BASE00": "#181818" if is_dark else "#fafafa",
            "BASE01": "#282828" if is_dark else "#f0f0f0",
            "BASE02": "#383838" if is_dark else "#e5e5e6",
            "BASE03": "#585858" if is_dark else "#d0d0d0",
            "BASE04": "#b8b8b8" if is_dark else "#888888",
            "BASE05": "#d8d8d8" if is_dark else "#333333",
            "BASE06": "#e8e8e8" if is_dark else "#222222",
            "BASE07": "#f8f8f8" if is_dark else "#111111",
            "BASE08": "#ab4642", "BASE09": "#dc9656", "BASE0A": "#f7ca88", "BASE0B": "#a1b56c",
            "BASE0C": "#86c1b9", "BASE0D": "#7cafc2", "BASE0E": "#ba8baf", "BASE0F": "#a16946"
        }
        for k, v in defaults.items():
            if k not in b16:
                b16[k] = v

    # Canonical Schema 1 files contain compatibility aliases (`base_30`,
    # `semantic`) generated by us. Re-consuming those aliases as authored input
    # makes normalization non-idempotent and gradually distorts a palette. Only
    # raw source inputs (Base46 or freshly parsed theme repos) may seed Base30.
    raw_b30 = {}
    if canonical_input and isinstance(authored.get("base_30"), dict):
        raw_b30 = authored.get("base_30", {})
    elif not canonical_input and isinstance(raw.get("base_30"), dict):
        raw_b30 = raw.get("base_30", {})

    # Priority for signature UI accent:
    # 1. folder_bg (brand UI color explicitly chosen by theme author)
    # 2. explicit accent if custom provider
    # 3. blue / nord_blue
    # 4. BASE0D / BASE0A
    if raw_b30.get("folder_bg"):
        if default_provider == "base46" or not accent:
            accent = raw_b30["folder_bg"]
    if not accent:
        accent = raw_b30.get("blue") or raw_b30.get("nord_blue") or b16.get("BASE0D", b16.get("BASE0A", "#58a6ff"))
    accent = clean_hex(accent)

    # Base16 and named UI roles are independent authored values.
    # Do not overwrite one with the other or enforce contrast.
    original_b16 = dict(b16)

    palette = {
        "accent": accent,
        "base_16": b16,
    }

    # 2. Derive synthesized Base30 and Semantic tokens
    derived = synthesize_derived(palette, theme_type=theme_type)

    # Fresh importer inputs can carry explicit semantic values from colors.toml.
    # Once normalized, those values live under `authored.semantic`; generated
    # compatibility aliases are never treated as authored input on the next sync.
    semantic_input = authored.get("semantic") if canonical_input else raw.get("semantic")
    if default_provider != "base46" and isinstance(semantic_input, dict):
        for k, v in semantic_input.items():
            if HEX_RE.match(str(v)):
                val = clean_hex(str(v))
                derived["semantic"][k] = val

    # Raw source Base30 values and explicitly preserved authored Base30 values
    # may override the synthesized view; generated compatibility aliases may not.
    if raw_b30:
        for k, v in raw_b30.items():
            if HEX_RE.match(str(v)):
                val = clean_hex(str(v))
                derived["base_30"][k] = val

    # 3. Resolve provenance / source
    source_meta = raw.get("source")
    if not isinstance(source_meta, dict):
        source_meta = {
            "provider": str(source_meta or default_provider),
            "registry": raw.get("registry"),
            "repository": raw.get("repo") or raw.get("repository"),
            "commit": raw.get("commit"),
            "author": raw.get("author") or "Unknown",
            "license": raw.get("license"),
            "added_at": raw.get("added_at"),
            "tags": raw.get("tags", []),
        }

    # 4. Resolve apps (including Cava)
    apps = raw.get("apps")
    if not isinstance(apps, dict):
        apps = {}

    raw_cava = apps.get("cava") or raw.get("cava")
    cava_data = synthesize_cava(palette, derived["semantic"], raw_cava)
    apps["cava"] = cava_data

    # 5. Resolve capabilities
    caps = raw.get("capabilities")
    if not isinstance(caps, dict):
        caps = {
            "palette": True,
            "wallpaper": bool(raw.get("wallpaper") or raw.get("assets", {}).get("wallpaper")),
            "icons": bool(raw.get("icons")),
            "terminal": True,
            "browser": bool(raw.get("browser")),
        }
    caps["cava"] = True

    # 6. Resolve assets
    assets = raw.get("assets")
    if not isinstance(assets, dict):
        assets = {
            "wallpaper": raw.get("wallpaper"),
            "preview": raw.get("preview"),
        }

    # Construct canonical Schema 1
    normalized = {
        "schema": 1,
        "name": name,
        "display_name": display_name,
        "type": theme_type,
        "accent": accent,
        "source": source_meta,
        "authored": {
            "base_16": original_b16,
            **({"semantic": dict(semantic_input)} if isinstance(semantic_input, dict) and semantic_input else {}),
            **({"base_30": dict(raw_b30)} if raw_b30 else {}),
        },
        "capabilities": caps,
        "palette": palette,
        "derived": derived,
        "apps": apps,
        "assets": assets,
        # Backward-compatibility aliases for existing templates/tools:
        "base_16": b16,
        "base_30": derived["base_30"],
        "semantic": derived["semantic"],
        "cava": cava_data,
    }

    return normalized
