"""On-demand Foto theme frontend; existing theme backend owns all mutations."""
import configparser
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from theme_engine import legibility

HOME = Path.home()
DETAIL_CACHE = HOME / ".cache/theme/foto-preview-details-v1.json"
BIN = HOME / ".local/libexec/foto-theme/foto"
HEX = re.compile(r"#[0-9a-fA-F]{6}").fullmatch

def safe(value):
    return " ".join(str(value or "").replace("\t", " ").split())

def color(value):
    return value if isinstance(value, str) and HEX(value) else "#777777"

def _read_detail_cache():
    try:
        if DETAIL_CACHE.stat().st_size > 4 * 1024 * 1024:
            return {}
        data = json.loads(DETAIL_CACHE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}

def _write_detail_cache(cache):
    try:
        DETAIL_CACHE.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".foto-details-", dir=DETAIL_CACHE.parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as out:
                json.dump(cache, out, separators=(",", ":"))
            os.replace(tmp, DETAIL_CACHE)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
    except OSError:
        pass  # Cache failure must not prevent the picker from opening.

def _details(path, cache):
    p = Path(path)
    try:
        st = p.stat()
        signature = [st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns]
        cached = cache.get(str(p))
        if (isinstance(cached, list) and len(cached) == 5
                and cached[0] == signature
                and all(isinstance(v, str) for v in cached[1:])
                and cached[4].count(";Authored accent ") == 1):
            return cached
        d = json.loads(p.read_text(encoding="utf-8"))
        source = d.get("source") or {}
        b16 = d.get("base_16") or {}
        detail = ",".join(color(b16.get(f"BASE0{i:X}")) for i in range(16))
        detail += ";Authored accent " + color(d.get("accent"))
        return [signature, safe(d.get("type")) or "unknown",
                safe(source.get("provider") or "custom"),
                safe(source.get("author") or "Unknown"), detail]
    except (OSError, ValueError, TypeError, AttributeError):
        return None

def rows(backend):
    current = backend["get_current_theme"]()
    entries = backend["sort_picker_entries"](current, backend["load_picker_entries"]())
    old = _read_detail_cache()
    fresh = {}
    result = []
    for item in entries:
        name = item.get("name")
        if not isinstance(name, str) or not name or safe(name) != name:
            continue
        path = backend["get_theme_cache_path"](name)
        if not path:
            continue
        data = _details(path, old)
        if data is None:
            continue
        fresh[str(Path(path))] = data
        _, fallback_mode, provider, author, authored = data
        sw = [color(c) for c in item.get("swatches", [])[:8]]
        if len(sw) != 8:
            continue
        mode = next((v for v in safe(item.get("meta")).split() if v in ("dark", "light")), fallback_mode)
        meta = mode + (" · active" if name == current else "") + " · " + provider
        b16, accent = authored.split(";Authored accent ", 1)
        detail = b16 + ";Terminal BG " + sw[0] + ";Terminal FG " + sw[-1] + ";Authored accent " + accent
        title = ("› " if name == current else "") + name.removeprefix("omarchy-")
        result.append((title, name, meta, ",".join(sw), provider, author, detail))
    if fresh != old:
        _write_detail_cache(fresh)
    return result

def selection_colors(colors):
    """Keep palette identity, but make keyboard focus visibly distinct."""
    result = dict(colors)
    background = result["background"]
    selected = legibility.readable(result["selection"], background, 3.0)
    result["selection"] = selected
    for role in ("selection-text", "selection-match"):
        result[role] = legibility.readable(result[role], selected, 4.5)
    return result


def config_text():
    cp = configparser.ConfigParser()
    cp.read(HOME / ".local/state/theme/fuzzel.ini")
    c = cp["colors"]
    roles = {"background":"background","background-2":"background","accent":"match","text":"text","prompt":"match","input":"text","placeholder":"text","match":"match","selection":"selection","selection-text":"selection-text","selection-match":"selection-match","border":"border","counter":"text","message":"text","icon-tile":"background"}
    colors = {}
    for name,role in roles.items():
        v = c[role].lstrip("#")
        if not re.fullmatch(r"[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?", v):
            raise ValueError("Invalid active theme color: " + role)
        colors[name] = "#" + v[:6].lower()
    colors = selection_colors(colors)
    lines = [f'    {name} "{value[1:]}ff"' for name, value in colors.items()]
    return '''config-version 1
font "Iosevka Nerd Font Mono" size=17
theme "tokyo-night"
namespace "foto-theme-picker"
use-bold #false
window {
    width 650
    height 380
    position "center"
    padding 8
    radius 0
    border-width 1
    icon-size 16
    row-height 29
    gap 2
    selection-radius 0.01
    selection-bar #false
    auto-height #false
    icon-background #false
    close-on-focus-loss #true
    animations #true
    prompt "Theme: "
    placeholder "Search themes..."
}
effects {
    gradient #false
    fade #false
    selection-glow #false
    top-highlight #false
}
search {
    mode "substring"
    smart-case #false
    fields "name"
    history #false
}
colors {
'''+ "\n".join(lines)+'''
}
wallpaper {
    backend "command"
    command "/usr/bin/true" "{}"
}
'''

def pick(backend, binary=BIN, test=False, extra=()):
    if not os.environ.get("WAYLAND_DISPLAY") or not binary.is_file():
        return None
    runtime = Path(os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"))
    try:
        with (runtime/"theme-split-picker.lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return 0
            while True:
                entries = rows(backend)
                if not entries:
                    return None
                names = {row[1] for row in entries}
                with tempfile.TemporaryDirectory(prefix="foto-theme-", dir=runtime) as tmp:
                    cfg = Path(tmp)/"config.kdl"
                    cfg.write_text(config_text())
                    result = subprocess.run([str(binary),"--config",str(cfg),"--dmenu","--only-match","--no-icons","--with-nth","1","--match-nth","1","--accept-nth","2",*extra],input="".join("\t".join(row)+"\n" for row in entries),capture_output=True,text=True)
                if result.returncode == 1 and not result.stderr.strip():
                    return 0
                # Wayland keyboard warnings are harmless on some simulated inputs.
                if result.returncode == 1 and "non-xkb compatible keymap" in result.stderr:
                    return 0
                if result.returncode:
                    print(result.stderr.strip(),file=sys.stderr)
                    return None
                command, _, name = result.stdout.strip().partition("\t")
                if test:
                    print(command, name, sep="\t")
                    return 0
                if command == "apply" and name in names and backend["get_theme_cache_path"](name):
                    backend["spawn_theme_apply"](name)
                    return 0
                if command not in ("sync","delete") or (command=="delete" and name not in names):
                    return 0
                # Keep the existing audited backend; no new deletion logic.
                env=dict(os.environ, ROFI_RETV="11" if command=="sync" else "10", ROFI_INFO=name, ROFI_DATA="")
                action = subprocess.run([sys.executable,backend["__file__"],name],env=env,capture_output=True,text=True)
                msg = next((line.split("\x1f",1)[1] for line in action.stdout.splitlines() if line.startswith("\x00message\x1f")), "")
                if msg:
                    import html
                    msg=html.unescape(re.sub("<[^>]*>","",msg))
                    subprocess.run(["notify-send","Theme picker",msg[:400]],check=False)
                if action.returncode:
                    return 0
    except (OSError, ValueError, KeyError) as exc:
        print(f"Foto theme frontend: {exc}",file=sys.stderr)
        return None
