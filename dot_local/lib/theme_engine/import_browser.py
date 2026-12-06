"""On-demand terminal browser for imported Omarchy palettes and the official catalog."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from . import picker_index
from .importer import (fetch_official_catalog, _catalog_entries_from_json,
                       _local_import_records, import_git_theme)

CATALOG = Path.home() / ".cache/theme/omarchy-catalog.json"
BIN = Path.home() / ".local/bin"
HEX = re.compile(r"#[0-9a-fA-F]{6}").fullmatch

def clean(value):
    # Catalog names are data, never terminal escape sequences or shell input.
    return "".join(c for c in str(value) if c.isprintable()).replace("\t"," ")

def load_catalog():
    try:
        return _catalog_entries_from_json(json.loads(CATALOG.read_text())["themes"])
    except (OSError, ValueError, KeyError, TypeError):
        return []

def refresh_catalog():
    print("Refreshing official Omarchy catalog...", file=sys.stderr)
    try:
        themes, source = fetch_official_catalog()
        themes = _catalog_entries_from_json(themes)
        if not themes:
            raise ValueError("empty catalog")
        CATALOG.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=CATALOG.parent, prefix=".omarchy-catalog-")
        try:
            with os.fdopen(fd,"w",encoding="utf-8") as f:
                json.dump({"source":source,"themes":themes},f)
            os.replace(tmp,CATALOG)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)
        print(f"Catalog: {len(themes)} entries",file=sys.stderr)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Catalog refresh failed; keeping previous cache: {exc}",file=sys.stderr)
    return load_catalog()

def rows(catalog):
    records = _local_import_records()
    installed = {str(repo).rstrip("/").lower() for _,_,repo in records if repo}
    try:
        payload = json.loads(Path(picker_index.INDEX).read_text())
        if payload.get("version") != picker_index.VERSION:
            raise ValueError("stale index")
        local = payload["themes"]
    except (OSError, ValueError, KeyError, TypeError):
        subprocess.run([str(BIN/"theme-sync"),"--refresh-picker"],check=True)
        local = json.loads(Path(picker_index.INDEX).read_text())["themes"]
    result = []
    for item in local:
        if "omarchy" not in item.get("meta","").split():
            continue
        name=item["name"]
        result.append({"kind":"local","name":name,"label":name.removeprefix("omarchy-"),
                       "meta":item.get("meta",""),"colors":item["swatches"]})
    from .retired import retired_repositories
    seen=set(installed) | retired_repositories()
    for item in catalog:
        repo=item["repo"]
        key=repo.rstrip("/").lower()
        if key in seen:
            continue
        seen.add(key)
        result.append({"kind":"remote","label":item["name"],"repo":repo,
                       "commit":item.get("commit"),"meta":"not imported"})
    return sorted(result,key=lambda x:(x["kind"]!="remote",clean(x["label"]).casefold()))

def palette(colors):
    return "".join("\033[38;2;{};{};{}m●\033[0m ".format(
        *(int(c[i:i+2],16) for i in (1,3,5))) for c in colors if HEX(c))

def render(items):
    lines=[]
    for i,item in enumerate(items):
        status="installed" if item["kind"]=="local" else "new"
        colors=palette(item.get("colors",[]))
        details=clean(item.get("meta","")) if item["kind"]=="local" else clean(item["repo"])
        lines.append(f"{i}\t{clean(item['label']):<28} {status:<9} {colors:<0} {details}")
    return "\n".join(lines)+"\n" if lines else ""

def browse(refresh=False):
    if not shutil.which("fzf"):
        print("fzf is required for the interactive browser.",file=sys.stderr)
        return 1
    catalog=refresh_catalog() if refresh else load_catalog()
    while True:
        items=rows(catalog)
        status=f"{len(items)} themes | Enter: apply/import | Ctrl-R: refresh catalog | Esc: exit"
        if not catalog:
            status += "\nNo catalog cache yet; Ctrl-R discovers new themes."
        env=dict(os.environ,FZF_DEFAULT_OPTS="",FZF_DEFAULT_OPTS_FILE="")
        p=subprocess.run(["fzf","--ansi","--no-sort","--layout=reverse",
                          "--height=85%","--border=sharp","--prompt=Omarchy > ",
                          "--header="+status,"--delimiter=\t","--with-nth=2..",
                          "--expect=ctrl-r"],input=render(items),
                         text=True,stdout=subprocess.PIPE,env=env)
        if p.returncode==130:
            return 0
        lines=p.stdout.splitlines()
        if lines and lines[0]=="ctrl-r":
            catalog=refresh_catalog()
            continue
        if p.returncode!=0 or len(lines)<2:
            return 0 if p.returncode in (0,1) else p.returncode
        try:
            idx=int(lines[1].split("\t",1)[0])
            if not 0<=idx<len(items):
                raise ValueError("invalid selection")
            item=items[idx]
        except ValueError:
            return 1
        if item["kind"]=="local":
            return subprocess.run([str(BIN/"theme-set"),item["name"]]).returncode
        # Import only the chosen repository; never reconcile/prune the catalog.
        # Do not automatically apply: imported variants can be deduplicated.
        try:
            ok=import_git_theme(item["repo"],commit=item.get("commit"))
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            print(f"Import failed: {exc}",file=sys.stderr)
            return 1
        if ok:
            print("Import complete. Reopen omarchy-import or the main theme picker to apply.")
        return 0 if ok else 1
