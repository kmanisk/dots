#!/usr/bin/env python3
"""
Hook: 20-thunar-folder-color.py
Dynamically recolors Gruvbox-Plus-Dark folder icons to match the active system theme accent,
and enforces sharp, straight geometric edges (zero rounded corners).
Execution time: ~30-50ms on change, <1ms when cached. Zero resident processes / daemons.
"""
import os
import sys
import re
import fcntl
import subprocess
import tempfile
from pathlib import Path

THEME_STATE_DIR = os.path.expanduser("~/.local/state/theme")
COLORS_SH = os.path.join(THEME_STATE_DIR, "colors.sh")
STATE_ACCENT_FILE = os.path.join(THEME_STATE_DIR, "folder_accent")
STATE_PALETTE_FILE = os.path.join(THEME_STATE_DIR, "folder_palette_v3")
STATE_NAME_FILE = os.path.join(THEME_STATE_DIR, "name")
LOCK_FILE = os.path.join(THEME_STATE_DIR, ".folder-icon.lock")
ICON_THEME_DIR = os.path.expanduser("~/.local/share/icons/Gruvbox-Plus-Dark")

STRAIGHT_FOLDER_BODY = """  <!-- Back flap -->
  <path class="ColorScheme-Highlight" d="M14 22H96L112 38H242V234H14Z" fill="currentColor"/>
  <!-- Back flap shadow -->
  <path d="M14 22H96L112 38H242V234H14Z" fill="#000000" opacity=".28"/>
  <!-- Top tab highlight -->
  <path d="M14 22H96L112 38H242V40H111L95 24H14Z" fill="#ffffff" opacity=".2"/>
  <!-- Front flap -->
  <path class="ColorScheme-Highlight" d="M14 72H104L120 56H242V234H14Z" fill="currentColor"/>
  <!-- Front flap top edge highlight -->
  <path d="M14 72H104L120 56H242V59H119L103 75H14Z" fill="#ffffff" opacity=".25"/>
  <!-- Bottom shadow -->
  <path d="M14 231H242V235H14Z" fill="#000000" opacity=".3"/>"""

STRAIGHT_OPEN_FOLDER_BODY = """  <!-- Back flap -->
  <path class="ColorScheme-Highlight" d="M14 22H96L112 38H242V234H14Z" fill="currentColor"/>
  <!-- Back flap shadow -->
  <path d="M14 22H96L112 38H242V234H14Z" fill="#000000" opacity=".28"/>
  <!-- Top tab highlight -->
  <path d="M14 22H96L112 38H242V40H111L95 24H14Z" fill="#ffffff" opacity=".2"/>
  <!-- Interior paper sheet (sharp edges) -->
  <path d="M30 46H226V180H30Z" fill="#ebdbb2"/>
  <path d="M30 46H226V50H30Z" fill="#ffffff" opacity=".4"/>
  <!-- Front open flap -->
  <path class="ColorScheme-Highlight" d="M14 99H104L120 83H242V234H14Z" fill="currentColor"/>
  <!-- Front flap top edge highlight -->
  <path d="M14 99H104L120 83H242V86H119L103 102H14Z" fill="#ffffff" opacity=".25"/>
  <!-- Bottom shadow -->
  <path d="M14 231H242V235H14Z" fill="#000000" opacity=".3"/>"""

STRAIGHT_DESKTOP_BODY = """  <!-- Window frame (sharp straight edges) -->
  <path class="ColorScheme-Highlight" d="M14 38H242V218H14Z" fill="currentColor"/>
  <!-- Titlebar -->
  <path d="M14 38H242V60H14Z" fill="#000000" opacity=".28"/>
  <!-- Titlebar top highlight -->
  <path d="M14 38H242V40H14Z" fill="#ffffff" opacity=".2"/>
  <!-- Bottom shadow -->
  <path d="M14 215H242V218H14Z" fill="#000000" opacity=".3"/>
  <!-- Sharp titlebar dots -->
  <rect x="24" y="44" width="8" height="8" fill="#ffffff" opacity=".3"/>
  <rect x="38" y="44" width="8" height="8" fill="#ffffff" opacity=".3"/>
  <rect x="52" y="44" width="8" height="8" fill="#ffffff" opacity=".3"/>
  <!-- Bottom dock blocks (sharp straight edges) -->
  <rect x="58" y="194" width="16" height="12" fill="#000000" opacity=".25"/>
  <rect x="88" y="194" width="16" height="12" fill="#000000" opacity=".25"/>
  <rect x="118" y="194" width="16" height="12" fill="#000000" opacity=".25"/>
  <rect x="148" y="194" width="16" height="12" fill="#000000" opacity=".25"/>
  <rect x="178" y="194" width="16" height="12" fill="#000000" opacity=".25"/>"""

def get_target_accent():
    if os.path.exists(COLORS_SH):
        try:
            with open(COLORS_SH, "r", encoding="utf-8") as f:
                for line in f:
                    m = re.match(r'export THEME_ACCENT="([^"]+)"', line.strip())
                    if m:
                        return m.group(1).strip()
        except Exception:
            pass
    return None

def get_target_foreground():
    try:
        with open(COLORS_SH, encoding="utf-8") as f:
            for line in f:
                m = re.fullmatch(r'export THEME_FG="(#[0-9a-fA-F]{6})"', line.strip())
                if m:
                    return m.group(1)
    except OSError:
        pass
    return None


def get_current_theme():
    try:
        with open(STATE_NAME_FILE, "r", encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return ""


def still_current(expected_theme, expected_accent):
    current_accent = get_target_accent()
    return (
        get_current_theme() == expected_theme
        and isinstance(current_accent, str)
        and current_accent.lower() == expected_accent.lower()
    )


ICON_NAMES = ("Foto-Icons-A", "Foto-Icons-B")
BASE_ICON_NAME = "Gruvbox-Plus-Dark"
ICON_SCHEMA = "org.gnome.desktop.interface"


def publish_icon_theme(expected_theme, accent, foreground):
    """Invalidate GTK/libfm pixbuf caches only after the assets are ready."""
    current = subprocess.check_output(
        ["gsettings", "get", ICON_SCHEMA, "icon-theme"],
        text=True, timeout=2,
    ).strip().strip("'")
    if current not in (*ICON_NAMES, BASE_ICON_NAME):
        # Respect an explicitly selected unrelated icon theme.
        return
    root = Path(ICON_THEME_DIR).parent
    next_name = ICON_NAMES[1] if current == ICON_NAMES[0] else ICON_NAMES[0]
    wrapper = root / next_name
    (wrapper / "places/16").mkdir(parents=True, exist_ok=True)
    payload = (
        "[Icon Theme]\nName=" + next_name
        + "\nComment=Foto live palette cache invalidation wrapper"
        + "\nInherits=" + BASE_ICON_NAME
        + ",hicolor\nDirectories=places/16\n"
        + "\n[places/16]\nSize=16\nType=Fixed\nContext=Places\n"
    )
    index = wrapper / "index.theme"
    if not index.is_file() or index.read_text() != payload:
        fd, tmp = tempfile.mkstemp(prefix=".foto-", dir=wrapper)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(payload)
                os.fchmod(f.fileno(), 0o644)
            os.replace(tmp, index)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    if not still_current(expected_theme, accent) or get_target_foreground() != foreground:
        return
    subprocess.run(
        ["gsettings", "set", ICON_SCHEMA, "icon-theme", next_name],
        check=True, timeout=2,
    )


def main():
    expected_theme = sys.argv[1] if len(sys.argv) > 1 else get_current_theme()
    target_accent = get_target_accent()
    target_fg = get_target_foreground()
    if not target_accent or not re.fullmatch(r"#[0-9a-fA-F]{6}", target_accent) or not target_fg:
        return 0

    os.makedirs(THEME_STATE_DIR, exist_ok=True)
    with open(LOCK_FILE, "a+", encoding="utf-8") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        if (not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg):
            return 0

        # Avoid redundant I/O if the accent is already applied.
        stamp = f"{target_accent.lower()} {target_fg.lower()}"
        if os.path.exists(STATE_PALETTE_FILE):
            try:
                with open(STATE_PALETTE_FILE, "r", encoding="utf-8") as f:
                    current_accent = f.read().strip()
                    if current_accent == stamp:
                        return 0
            except Exception:
                pass

        pattern = re.compile(r'(\.ColorScheme-Highlight\s*\{\s*color:\s*)[^;]+(;)')
        text_pattern = re.compile(r"(\.ColorScheme-Text\s*\{\s*color:\s*)[^;]+(;)")
        updated = False

        scalable_dir = os.path.join(ICON_THEME_DIR, "places/scalable")
        if os.path.isdir(scalable_dir):
            for index, fname in enumerate(os.listdir(scalable_dir)):
                if index % 64 == 0 and (not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg):
                    return 0
                if not fname.endswith(".svg"):
                    continue
                fpath = os.path.join(scalable_dir, fname)
                if os.path.islink(fpath):
                    continue

                try:
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as fp:
                        content = fp.read()
                    file_changed = False

                    # Enforce straight geometric edges if file still has rounded curves.
                    if "m53 71c-36.338" in content:
                        defs_m = re.search(r'(<defs>.*?</defs>)', content, re.DOTALL)
                        defs = defs_m.group(1) if defs_m else f'<defs><style id="current-color-scheme" type="text/css">.ColorScheme-Text {{ color:#282828; }} .ColorScheme-Highlight {{ color:{target_accent}; }}</style></defs>'
                        is_open = fname.endswith("-open.svg") or "-drag-accept" in fname or "-visiting" in fname
                        body = STRAIGHT_OPEN_FOLDER_BODY if is_open else STRAIGHT_FOLDER_BODY
                        parts = content.split('<path ')
                        emblem_start = 7 if is_open else 6
                        emblem_paths = ['<path ' + part for part in parts[emblem_start:]]
                        emblem_content = ''.join(emblem_paths).replace('</svg>', '').strip()
                        if emblem_content:
                            content = f'<svg width="256" height="256" version="1.1" xmlns="http://www.w3.org/2000/svg">\n  {defs}\n{body}\n  {emblem_content}\n</svg>\n'
                        else:
                            content = f'<svg width="256" height="256" version="1.1" xmlns="http://www.w3.org/2000/svg">\n  {defs}\n{body}\n</svg>\n'
                        file_changed = True

                    elif fname == "user-desktop.svg" and "m16.833 39.881" in content:
                        defs_m = re.search(r'(<defs>.*?</defs>)', content, re.DOTALL)
                        defs = defs_m.group(1) if defs_m else f'<defs><style id="current-color-scheme" type="text/css">.ColorScheme-Text {{ color:#282828; }} .ColorScheme-Highlight {{ color:{target_accent}; }}</style></defs>'
                        content = f'<svg width="256" height="256" version="1.1" xmlns="http://www.w3.org/2000/svg">\n  {defs}\n{STRAIGHT_DESKTOP_BODY}\n</svg>\n'
                        file_changed = True

                    if ".ColorScheme-Highlight" in content:
                        new_content = pattern.sub(r'\g<1>' + target_accent + r'\2', content)
                        if new_content != content:
                            content = new_content
                            file_changed = True

                    if ".ColorScheme-Text" in content:
                        new_content = text_pattern.sub(r"\g<1>" + target_fg + r"\2", content)
                        if new_content != content:
                            content = new_content
                            file_changed = True
                    if file_changed:
                        with open(fpath, "w", encoding="utf-8") as fp:
                            fp.write(content)
                        updated = True
                except Exception:
                    pass

        places_base = os.path.join(ICON_THEME_DIR, "places")
        icon_sizes = ["16", "22", "24", "32", "48", "16@2x", "22@2x", "24@2x", "32@2x", "48@2x", "scalable@2x", "symbolic"]
        for size_dir_name in icon_sizes:
            s_dir = os.path.join(places_base, size_dir_name)
            if not os.path.isdir(s_dir):
                continue
            for index, fname in enumerate(os.listdir(s_dir)):
                if index % 64 == 0 and (not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg):
                    return 0
                if not fname.endswith(".svg"):
                    continue
                fpath = os.path.join(s_dir, fname)
                if os.path.islink(fpath):
                    continue
                try:
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as fp:
                        content = fp.read()
                    file_changed = False
                    if size_dir_name != "symbolic" and 'class="ColorScheme-Text"' in content and (fname.startswith("folder") or fname == "inode-directory.svg"):
                        content = content.replace('class="ColorScheme-Text"', 'class="ColorScheme-Highlight"')
                        file_changed = True
                    if ".ColorScheme-Highlight" in content:
                        new_content = pattern.sub(r'\g<1>' + target_accent + r'\2', content)
                        if new_content != content:
                            content = new_content
                            file_changed = True
                    if ".ColorScheme-Text" in content:
                        new_content = text_pattern.sub(r"\g<1>" + target_fg + r"\2", content)
                        if new_content != content:
                            content = new_content
                            file_changed = True
                    if file_changed:
                        with open(fpath, "w", encoding="utf-8") as fp:
                            fp.write(content)
                        updated = True
                except Exception:
                    pass

        # A newer theme may have taken over while the icon tree was scanned.
        # Leave state unstamped so its queued worker performs the final convergence.
        if (not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg):
            return 0

        # Rebuild the index-only cache after SVG changes. Merely touching an
        # old cache can leave clients reading stale image data or cached pixbufs.
        if os.path.isdir(ICON_THEME_DIR):
            os.utime(ICON_THEME_DIR, None)
            result = subprocess.run(
                ["gtk-update-icon-cache", "-f", "-i", "-q", ICON_THEME_DIR],
                check=False,
            )
            if result.returncode:
                return result.returncode
        if not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg:
            return 0
        try:
            publish_icon_theme(expected_theme, target_accent, target_fg)
        except (OSError, subprocess.SubprocessError) as exc:
            print(f"[WARN] GTK icon publication: {exc}", file=sys.stderr)
            return 1
        if not still_current(expected_theme, target_accent) or get_target_foreground() != target_fg:
            return 0
        with open(STATE_ACCENT_FILE, "w", encoding="utf-8") as f:
            f.write(target_accent + "\n")
        with open(STATE_PALETTE_FILE, "w", encoding="utf-8") as f:
            f.write(stamp + "\n")

    return 0

if __name__ == "__main__":
    sys.exit(main())
