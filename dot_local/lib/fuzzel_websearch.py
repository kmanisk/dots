"""Google-first live search using Foto; explicit engine selection."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys

from native_web_menu import ENGINES, parse_query, url_for, suggestions, SUGGESTION_ENGINES

HOME = Path.home()
LABELS = {name + "  !" + aliases.split()[0]: engine
          for engine, (name, _, aliases) in ENGINES.items()}

def menu(label, rows=None, floating=False, query=""):
    # Live network requests are restricted to the selected supported provider.
    engine = next((k for k, (name, _, _) in ENGINES.items() if name == label), None)
    binary = HOME / ".local/libexec/foto-theme/foto"
    if label == "Engines" and rows is not None and os.environ.get("MENU_BACKEND", "foto") == "foto" and binary.is_file():
        args = [str(binary), "--desktop", "--dmenu", "--no-sort", "--no-icons",
                "--prompt", "Search ❯ ", "--width", "504", "--lines", str(len(rows)),
                "--mesg", "Google default | Select engine or type a query"]
        if not floating:
            args.append("--top")
        if query:
            args += ["--search", query]
        result = subprocess.run(args, input="\n".join(rows) + "\n", text=True, capture_output=True)
        if result.returncode != 75:
            return result.returncode, result.stdout.strip()
    if rows is None and engine and os.environ.get("MENU_BACKEND", "foto") == "foto" and binary.is_file():
        args = [str(binary), "--desktop", "--prompt-only", label + " ❯ ",
                "--no-icons", "--width", "504", "--custom-key=10:Ctrl+e",
                "--mesg", "Enter Search | Ctrl+E Engines | ↑↓ Suggestions"]
        if engine in SUGGESTION_ENGINES:
            args += ["--suggest-engine", engine, "--lines", "6"]
        if not floating:
            args.append("--top")
        if query:
            args += ["--search", query]
        result = subprocess.run(args, stdin=subprocess.DEVNULL, text=True, capture_output=True)
        if result.returncode != 75:
            return result.returncode, result.stdout.strip()
    args = [str(HOME / ".local/bin/foto-menu"), "--dmenu", "--no-sort",
            "--minimal-lines", "--width=54", "--lines=10",
            "--override=main.image-size-ratio=0",
            "--override=key-bindings.execute-input=none",
            "--override=key-bindings.custom-1=Control+Return Shift+Return"]
    if not floating:
        args += ["--anchor=bottom", "--y-margin=5"]
    args += ["--prompt-only=" + label + " ❯ "] if rows is None else ["--prompt=" + label + " ❯ "]
    if query:
        args += ["--search=" + query]
    result = subprocess.run(args, input="\n".join(rows or ()) + ("\n" if rows else ""),
                            text=True, capture_output=True)
    return result.returncode, result.stdout.strip()

def legacy_search(floating=False, choose=menu, fetch=suggestions):
    while True:
        code, text = choose("Search", list(LABELS), floating)
        if code not in (0, 10) or not text:
            return ""
        if text in LABELS:
            engine, query = LABELS[text], ""
        else:
            engine, query = parse_query(text)
        if not query:
            code, query = choose(ENGINES[engine][0], None, floating)
            if code in (1, 2):
                continue
            if code not in (0, 10) or not query:
                return ""
        request = code == 10 or query.endswith("?")
        if request:
            query = query.removesuffix("?").strip()
            if not query:
                return ""
            try:
                options = [query] + [s for s in fetch(engine, query) if s != query and "\n" not in s and "\0" not in s]
            except (OSError, ValueError):
                options = [query]
            if len(options) > 1:
                code, query = choose(ENGINES[engine][0], options, floating)
                if code not in (0, 10) or not query:
                    return ""
        return url_for(engine, query)

def search(floating=False, choose=menu):
    if os.environ.get("MENU_BACKEND", "foto") != "foto":
        return legacy_search(floating, choose)
    code, text = choose("Engines", list(LABELS), floating)
    if code != 0 or not text:
        return ""
    if text in LABELS:
        engine, query = LABELS[text], ""
    elif text.startswith("!"):
        engine, query = parse_query(text)
        if query:
            return url_for(engine, query)
    else:
        return url_for("google", text)
    while True:
        code, text = choose(ENGINES[engine][0], None, floating, query)
        if code == 10:
            # An explicit engine switch preserves the typed query.
            code, label = choose("Engines", list(LABELS), floating)
            if code in (0, 10) and label in LABELS:
                engine = LABELS[label]
            elif code not in (1, 2):
                return ""
            query = text
            continue
        if code != 0 or not text:
            return ""
        # Plain words always use the current engine; only explicit bangs change it.
        if text.startswith("!"):
            token = text.split(maxsplit=1)[0][1:].casefold()
            if any(token in aliases.split() for _, _, aliases in ENGINES.values()):
                engine, query = parse_query(text, default=engine)
                if not query:
                    continue
                return url_for(engine, query)
        return url_for(engine, text)


def main():
    if not os.environ.get("WAYLAND_DISPLAY"):
        return 75
    if os.environ.get("SWAYSOCK"):
        try:
            ws = json.loads(subprocess.check_output(["swaymsg", "-t", "get_workspaces", "-r"], timeout=1))
            if any(w.get("focused") and w.get("name") == "4" for w in ws):
                return 0
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    runtime = Path(os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"))
    with (runtime / "native-web-search.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        result = search(floating="--floating" in sys.argv or "-f" in sys.argv)
        if result:
            print(result)
        return 0

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--suggestions-json":
        try:
            query = sys.stdin.read(1024).strip()
            print(json.dumps(suggestions(sys.argv[2], query), ensure_ascii=False))
        except (OSError, ValueError):
            print("[]")
        sys.exit(0)
    sys.exit(main())
