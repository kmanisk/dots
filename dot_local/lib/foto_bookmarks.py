"""On-demand bookmark picker using the shared native Foto renderer."""
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

from native_web_menu import bookmarks, url_for
from theme_engine.foto_picker import BIN, config_text

HOME = Path.home()

def rows():
    icons = HOME / ".local/share/icons/hicolor/scalable/apps"
    for title, url, icon in bookmarks():
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", icon):
            icon = "web-browser"
        path = icons / (icon + ".svg")
        row = (title, url, urlsplit(url).netloc, str(path) if path.is_file() else icon)
        if all(not any(c in field for c in "\t\n\r\0") for field in row):
            yield row

def config():
    return (config_text().replace('namespace "foto-theme-picker"', 'namespace "foto-bookmark-picker"')
            .replace('prompt "Theme: "', 'prompt "Bookmarks: "')
            .replace('placeholder "Search themes..."', 'placeholder "Search bookmarks..."')
            .replace('width 650', 'width 640').replace('icon-size 16', 'icon-size 24')
            .replace('row-height 29', 'row-height 32'))

def main():
    if not os.environ.get("WAYLAND_DISPLAY") or not BIN.is_file():
        return 75
    if os.environ.get("SWAYSOCK"):
        try:
            workspaces = json.loads(subprocess.check_output(["swaymsg","-t","get_workspaces","-r"],timeout=1))
            if any(w.get("focused") and w.get("name") == "4" for w in workspaces):
                return 0
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    runtime = Path(os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"))
    try:
        with (runtime/"native-web-bookmarks.lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return 0
            with tempfile.TemporaryDirectory(prefix="foto-bookmarks-",dir=runtime) as tmp:
                path = Path(tmp)/"config.kdl"
                path.write_text(config())
                result = subprocess.run([str(BIN),"--config",str(path),"--dmenu","--with-nth","1","--match-nth","1","--accept-nth","2"],input="".join("\t".join(row)+"\n" for row in rows()),capture_output=True,text=True)
            if result.returncode == 1 and (not result.stderr.strip() or "non-xkb compatible keymap" in result.stderr):
                return 0
            if result.returncode:
                print(result.stderr.strip(),file=sys.stderr)
                return 75
            url = url_for("google",result.stdout.strip())
            if url:
                print(url)
            return 0
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Foto bookmarks: {exc}",file=sys.stderr)
        return 75

if __name__ == "__main__":
    sys.exit(main())
