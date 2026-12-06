"""One-shot GTK theme publication. Alternate two names to invalidate GTK caches."""
import fcntl
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = "org.gnome.desktop.interface"
NAMES = ("Foto-Native-A", "Foto-Native-B")


def get(key):
    return subprocess.check_output(
        ["gsettings", "get", SCHEMA, key], text=True, timeout=1
    ).strip().strip("'")


def set_setting(key, value):
    subprocess.run(["gsettings", "set", SCHEMA, key, value],
                   check=True, timeout=1, capture_output=True)


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, staged = tempfile.mkstemp(prefix=".foto-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            os.fchmod(f.fileno(), 0o644)
        os.replace(staged, path)
    finally:
        if os.path.exists(staged):
            os.unlink(staged)


def payloads(state, polarity):
    if polarity not in ("dark", "light"):
        raise ValueError("unknown theme polarity")
    base = Path("/usr/share/themes") / ("adw-gtk3-dark" if polarity == "dark" else "adw-gtk3")
    result = {}
    for version, filename in (("3.0", "gtk.css"), ("4.0", "gtk4.css")):
        css = (state / filename).read_bytes()
        if not css.strip():
            raise ValueError("empty generated GTK CSS")
        base_css = base / ("gtk-" + version) / "gtk.css"
        if not base_css.is_file():
            raise FileNotFoundError(base_css)
        data = ('@import url("' + base_css.as_uri() + '");\n').encode() + css
        for name in ("gtk.css", "gtk-dark.css"):
            result[Path("gtk-" + version) / name] = data
    return result


def apply(state_dir, polarity):
    state = Path(state_dir)
    try:
        data = payloads(state, polarity)
        root = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share") / "themes"
        current = get("gtk-theme")
        scheme = "prefer-" + polarity
        if get("color-scheme") != scheme:
            set_setting("color-scheme", scheme)
        if current in NAMES:
            active = root / current
            if all((active / rel).is_file() and (active / rel).read_bytes() == value
                   for rel, value in data.items()):
                return False
        next_name = NAMES[1] if current == NAMES[0] else NAMES[0]
        for rel, value in data.items():
            atomic_write(root / next_name / rel, value)
        set_setting("gtk-theme", next_name)
        if get("gtk-theme") != next_name:
            raise RuntimeError("GTK theme publication did not stick")
        return True
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"[WARN] GTK native palette: {exc}", file=sys.stderr)
        return False


if __name__ == "__main__":
    state = Path(sys.argv[1])
    with (state / ".lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        apply(state, (state / "type").read_text().strip())
