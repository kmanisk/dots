"""Cache effective palette previews from the same compiler used by theme-set."""
import json
import os
import runpy
import fcntl
import tempfile
from contextlib import contextmanager
from functools import lru_cache
from .legibility import swatches

VERSION = 2
INDEX = os.path.expanduser("~/.cache/theme/picker-index.json")

@lru_cache(maxsize=1)
def compiler():
    return runpy.run_path(os.path.expanduser("~/.local/bin/theme-set"))

def effective(name, data=None):
    c = compiler()
    if data is None:
        name, data = c["resolve_theme_data"](name)
    else:
        data = c["merge_upstream_apps_overlay"](name, data)
    return c["normalize_palette"](data, name)[0]

def entry(name, data):
    r = effective(name, data)
    source = data.get("source") or {}
    meta = " ".join(filter(None, [str(source.get("provider") or ""), str(r["type"]),
                   " ".join(str(tag) for tag in (source.get("tags") or []))]))
    return {"name": name, "meta": meta, "swatches": swatches(r)}

@contextmanager
def locked_index():
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    with open(INDEX+".lock","a",encoding="utf-8") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        yield

def write(entries):
    payload = json.dumps({"version":VERSION,"themes":entries},separators=(",",":"),sort_keys=True)
    try:
        with open(INDEX,encoding="utf-8") as f:
            if f.read()==payload:
                return
    except OSError:
        pass
    fd,tmp=tempfile.mkstemp(dir=os.path.dirname(INDEX),prefix=".picker-index-")
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            f.write(payload)
        os.replace(tmp,INDEX)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def refresh(name, r):
    """After a successful apply, converge the row if a lazy app overlay changed."""
    with locked_index():
        try:
            with open(INDEX,encoding="utf-8") as f:
                payload=json.load(f)
        except (OSError,ValueError):
            return
        if payload.get("version")!=VERSION:
            return
        rows=payload.get("themes",[])
        for row in rows:
            if row.get("name")==name:
                colors=swatches(r)
                if row.get("swatches")!=colors:
                    row["swatches"]=colors
                    write(rows)
                return
