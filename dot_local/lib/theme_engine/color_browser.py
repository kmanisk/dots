"""Cache-first color library discovery and explicit, individual imports."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path
from urllib.parse import urlparse, quote
from . import color_import as ci, picker_index, legibility
from .import_browser import palette

HOME=Path.home()
BIN=HOME/".local/bin"
CACHE=HOME/".cache/theme"
DEST=HOME/".config/theme/imported/colors"
SOURCES={
    "tinted":"https://raw.githubusercontent.com/tinted-theming/studio/main/data/schemes.json",
    "gogh":"https://raw.githubusercontent.com/Gogh-Co/Gogh/master/data/themes.json",
}
MAX_BYTES=16*1024*1024
FILE_LIMIT=1024*1024

def fetch(url,limit=MAX_BYTES):
    req=urllib.request.Request(url,headers={"User-Agent":"theme-import/1","Accept":"application/json" if "api.github.com" in url else "*/*"})
    with urllib.request.urlopen(req,timeout=15) as response:
        if urlparse(response.geturl()).hostname not in ("api.github.com","raw.githubusercontent.com"):
            raise ValueError("Unexpected download host")
        data=response.read(limit+1)
    if len(data)>limit:raise ValueError("Palette download exceeds size limit")
    return data.decode("utf-8-sig")

def atomic_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=".color-import-",dir=path.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:json.dump(data,f,indent=2,sort_keys=True)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def check(theme):
    m=picker_index.compiler()
    r,_=m["normalize_palette"](theme,theme["name"])
    errors=m["validate_normalized_palette"](r)
    if errors:raise ValueError("; ".join(errors))
    return legibility.swatches(r)

def catalog(source,refresh=False):
    path=CACHE/f"color-catalog-{source}.json"
    if refresh or not path.is_file():
        print(f"Fetching {source} color data...",file=sys.stderr)
        try:
            data=json.loads(fetch(SOURCES[source]))
            if not isinstance(data,list):raise ValueError("Invalid catalog")
            rows=[]; skipped=0
            for item in data:
                try:
                    if source=="tinted" and item.get("system") not in ("base16","base24"):continue
                    name=item.get("slug") or item.get("name")
                    if not name:raise ValueError("Missing palette name")
                    if source=="tinted" and item.get("system")=="base24":name+="-base24"
                    t=ci.canonical(item,name,source,SOURCES[source])
                    rows.append({"theme":t,"colors":check(t)})
                except (KeyError,TypeError,ValueError,AttributeError):
                    skipped+=1
            if not rows:raise ValueError("No valid palettes in catalog")
            atomic_json(path,{"version":2,"rows":rows})
            print(f"{source}: {len(rows)} validated palettes; {skipped} invalid entries skipped",file=sys.stderr)
        except (OSError,ValueError) as exc:
            if not path.is_file():raise
            print(f"Refresh failed; using existing cache: {exc}",file=sys.stderr)
    p=json.loads(path.read_text())
    if p.get("version") not in (1,2):raise ValueError("Unsupported catalog cache; refresh it")
    for row in p["rows"]:
        theme=row["theme"]
        source=theme["source"]
        source.setdefault("original_name",theme["display_name"])
        source.setdefault("palette_system","base24" if theme["name"].endswith("-base24") else "base16" if source["provider"]=="tinted" else "terminal")
    return p["rows"]

def choose(rows,title,ansi=False):
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise ValueError("Interactive selection requires a terminal")
    body="\n".join(f"{i}\t{label if ansi else ci.safe_text(label)}" for i,label in enumerate(rows))+"\n"
    p=subprocess.run(["fzf","--ansi","--no-sort","--layout=reverse","--height=85%",
                      "--border=sharp","--prompt="+title+" > ","--delimiter=\t","--with-nth=2.."],
                     input=body,text=True,stdout=subprocess.PIPE,
                     env=dict(os.environ,FZF_DEFAULT_OPTS="",FZF_DEFAULT_OPTS_FILE=""))
    if p.returncode in (1,130):return None
    if p.returncode:raise RuntimeError("FZF failed")
    index=int(p.stdout.split("\t",1)[0])
    if not 0<=index<len(rows):raise ValueError("Invalid selection")
    return index

def supported(name):
    p=Path(name)
    return p.suffix.lower() in (".yaml",".yml",".json",".toml",".colors",".conf",".ini",".theme",".xresources",".css") or p.name.lower() in ("xresources",".xresources","ghostty-theme")

def local_candidates(root):
    result=[]
    for base,dirs,files in os.walk(root,followlinks=False):
        dirs[:]=[d for d in dirs if d not in (".git","node_modules","target","build",".cache") and not (Path(base)/d).is_symlink()]
        for f in files:
            p=Path(base)/f
            if supported(f) and not p.is_symlink() and p.is_file() and p.stat().st_size<=FILE_LIMIT:
                result.append(p)
            if len(result)>=2000:raise ValueError("Too many candidate files; select a narrower directory")
    return sorted(result)

# Recognized primary files, ordered by the native importer's precedence.
PACK_PALETTES = (
    "colors.toml", "palette.toml", "theme.toml", "colorscheme.toml",
    "base16.yaml", "base16.yml", "base24.yaml", "base24.yml",
    "colors.yaml", "colors.yml", "palette.yaml", "palette.yml",
    "alacritty.toml", "alacritty.yml", "alacritty.yaml",
    "kitty.conf", "ghostty.conf", "ghostty-theme", "foot.ini", "btop.theme", "btop.conf",
)

def repository_context(value,pinned_commit=None):
    """Resolve a GitHub repository once; classify using its immutable tree."""
    u=urlparse(value)
    if u.scheme!="https" or u.hostname!="github.com" or u.username or u.password or u.port or u.query or u.fragment:
        raise ValueError("Use an HTTPS GitHub repository root")
    parts=u.path.strip("/").split("/")
    if len(parts)!=2 or any(not re.fullmatch(r"[A-Za-z0-9_.-]+",x) or x in (".","..") for x in parts):
        raise ValueError("Use a GitHub repository root or raw palette file URL")
    owner,repo=parts; repo=repo.removesuffix(".git")
    if not repo or repo in (".",".."):
        raise ValueError("Invalid repository name")
    commit=pinned_commit or json.loads(fetch(f"https://api.github.com/repos/{owner}/{repo}/commits/HEAD"))["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}",commit):raise ValueError("Invalid repository commit")
    tree=json.loads(fetch(f"https://api.github.com/repos/{owner}/{repo}/git/trees/{commit}?recursive=1"))
    if tree.get("truncated"):raise ValueError("Repository tree truncated; use an explicit raw file URL")
    files=sorted(x["path"] for x in tree["tree"] if x.get("type")=="blob" and x.get("mode") in ("100644","100755") and x.get("size",FILE_LIMIT+1)<=FILE_LIMIT)
    return owner,repo,commit,files

def primary_pack_file(files):
    # A root-level canonical palette anchors a single theme. Do not merge
    # unrelated schemes from a multi-theme repository into one arbitrary theme.
    root={p.lower():p for p in files if "/" not in p}
    for name in PACK_PALETTES:
        if name in root:return root[name]
    return None

def import_input(value,name=None,dry_run=False,apply=False):
    """Route complete theme packs directly, standalone palettes separately."""
    u=urlparse(value)
    context=None
    if u.hostname=="github.com":
        context=repository_context(value)
        owner,repo,commit,files=context
        if primary_pack_file(files):
            from .importer import import_git_theme, normalize_git_url
            from .retired import repository_key
            clean,_,_,slug=normalize_git_url(value)
            if name:
                raise ValueError("--name is for standalone palettes; repository themes keep their original identity")
            # Refuse accidental replacement of an unrelated installed theme.
            for existing in installed().values():
                if existing["name"] not in (slug,"omarchy-"+slug):continue
                src=existing.get("source") or {}
                if repository_key(src.get("repository"))!=repository_key(clean):
                    raise ValueError(f"Theme name conflict: {existing['name']}; existing theme preserved")
            print(f"Detected complete theme: {owner}/{repo} ({primary_pack_file(files)})")
            return 0 if import_git_theme(clean,commit=commit,dry_run=dry_run,
                                         apply_theme_flag=apply and not dry_run,installed_only=True) else 1
    theme=from_input(value,name,context=context)
    return 0 if theme is None else save(theme,dry_run,apply)

def from_input(value,name=None,pinned_commit=None,context=None):
    u=urlparse(value)
    if u.scheme:
        if u.scheme!="https" or u.username or u.password or u.port or u.query or u.fragment:
            raise ValueError("Use an HTTPS GitHub repository or raw palette URL")
        if u.hostname=="github.com":
            owner,repo,commit,files=context or repository_context(value,pinned_commit)
            paths=[p for p in files if supported(p) and Path(p).name.lower() not in
                   ("package.json","wallpapers.json","icons.theme","chromium.theme","shell.bar.toml")]
            if not paths:raise ValueError("No recognized palette files")
            i=0 if len(paths)==1 else choose(paths,"Choose palette variant")
            if i is None:return None
            filename=paths[i]
            url=f"https://raw.githubusercontent.com/{owner}/{repo}/{commit}/{quote(filename,safe='/')}"
        elif u.hostname=="raw.githubusercontent.com":
            url=value;filename=u.path.rsplit("/",1)[-1]
        else:raise ValueError("Only GitHub palette sources are supported")
        data=ci.parse_text(fetch(url,FILE_LIMIT),filename)
        if not isinstance(data,dict):raise ValueError("Expected one palette object, not a collection")
        return ci.canonical(data,name or data.get("name") or data.get("scheme") or Path(filename).stem,"external",url)
    p=Path(value).expanduser()
    if p.is_dir():
        files=local_candidates(p)
        if not files:raise ValueError("No recognized palette files")
        i=0 if len(files)==1 else choose([str(f.relative_to(p)) for f in files],"Choose palette file")
        if i is None:return None
        p=files[i]
    if not p.is_file() or p.stat().st_size>FILE_LIMIT:raise ValueError("Palette missing or larger than 1 MiB")
    data=ci.parse_text(p.read_text(encoding="utf-8-sig"),p.name)
    if not isinstance(data,dict):raise ValueError("Expected one palette object, not a collection")
    return ci.canonical(data,name or data.get("name") or data.get("scheme") or p.stem,"external","local:"+p.name)

def installed():
    result={}
    for root in (HOME/".config/theme/custom",HOME/".config/theme/imported",CACHE/"themes"):
        for path in root.rglob("*.json"):
            try:
                d=json.loads(path.read_text())
                if "base_16" in d and isinstance(d.get("name"),str):
                    result[d["name"]]=d
            except (OSError,ValueError,TypeError):continue
    return result

def save(theme,dry_run=False,apply=False):
    colors=check(theme)
    existing=installed()
    ident=ci.fingerprint(theme)
    for n,d in existing.items():
        if ci.fingerprint(d)==ident:
            print(f"Already available: {n}")
            return subprocess.run([str(BIN/"theme-set"),n]).returncode if apply and not dry_run else 0
    base=theme["name"][:26].rstrip("-")
    name=base
    if name in existing or (DEST/(name+".json")).exists():
        name=base[:17].rstrip("-")+"-"+ident[:8]
    if name in existing or (DEST/(name+".json")).exists():raise ValueError("Theme name conflict")
    theme["name"]=name
    print(f"{theme['display_name']} | {theme['type']} | {theme['source']['provider']}\n{palette(colors)}")
    print(f"Validated: {name}")
    if dry_run:return 0
    DEST.mkdir(parents=True,exist_ok=True)
    target=DEST/(name+".json")
    # Exclusive creation prevents concurrent imports from replacing a palette.
    # Store only canonical data; no upstream files, scripts or wallpaper assets.
    fd,tmp=tempfile.mkstemp(prefix=".color-import-",dir=DEST)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:json.dump(theme,f,indent=2,sort_keys=True)
        os.link(tmp,target)
    finally:
        os.unlink(tmp)
    try:
        subprocess.run(["chezmoi","add",str(target)],check=True,timeout=15)
    except (OSError,subprocess.SubprocessError):
        # Retain the new file for recovery; report incomplete source sync.
        print(f"Source synchronization failed; retained {target}",file=sys.stderr)
        raise
    subprocess.run([str(BIN/"theme-sync")],check=True)
    index=json.loads(Path(picker_index.INDEX).read_text())["themes"]
    if not any(row["name"]==name for row in index):
        print("Imported source retained; existing palette deduplication may hide this variant.")
        return 0
    print(f"Imported {name}. Available in your existing theme picker.")
    return subprocess.run([str(BIN/"theme-set"),name]).returncode if apply else 0

def browse_omarchy(refresh=False,apply=False,dry_run=False):
    from . import import_browser as ob
    data=ob.refresh_catalog() if refresh or not ob.load_catalog() else ob.load_catalog()
    if not data:
        raise ValueError("Omarchy catalog unavailable")
    from .retired import repository_key, retired_repositories
    excluded=retired_repositories()
    rows=sorted((row for row in data if repository_key(row.get("repo")) not in excluded),
                key=lambda row:ci.safe_text(row["name"]).casefold())
    # An Omarchy catalog row identifies an entire theme, not a palette file.
    # Reuse the native data-only importer for its authored terminal profiles,
    # supported app colors and wallpaper assets. Never open a file chooser.
    from .importer import import_git_theme
    i=choose([f"{ci.safe_text(row['name'])}  {ci.safe_text(row['repo'])}" for row in rows],"Omarchy themes")
    if i is None:return 0
    entry=rows[i]
    return 0 if import_git_theme(entry["repo"], dry_run=dry_run,
                                 apply_theme_flag=apply and not dry_run,
                                 commit=entry.get("commit"),installed_only=True) else 1

def browse(source,refresh=False,apply=False,dry_run=False):
    if source=="omarchy":return browse_omarchy(refresh,apply,dry_run)
    rows=catalog(source,refresh)
    # Effective swatches use the existing runtime compiler; no fabricated previews.
    rows=sorted(rows,key=lambda row:(row["theme"]["name"].removesuffix("-light"),row["theme"]["type"]=="light",row["theme"]["name"]))
    labels=[f"{ci.safe_text(row['theme']['name']):<32} {row['theme']['type']:<5} {palette(row['colors'])}" for row in rows]
    i=choose(labels,source,ansi=True)
    return 0 if i is None else save(rows[i]["theme"],dry_run,apply)

def main():
    p=argparse.ArgumentParser(description="Theme importer: palettes and supported Omarchy assets; never runs upstream configuration")
    p.add_argument("input",nargs="?",help="Local palette file/directory or GitHub repository/raw palette URL")
    p.add_argument("--source",choices=(*SOURCES,"omarchy"))
    p.add_argument("--wallpaper",metavar="IMAGE",help="Generate colors from a local image without installing it")
    p.add_argument("--refresh",action="store_true",help="Refresh chosen catalog")
    p.add_argument("--name",help="Override imported theme name")
    p.add_argument("--apply",action="store_true",help="Apply after importing")
    p.add_argument("--dry-run",action="store_true",help="Validate without installing a palette")
    a=p.parse_args()
    try:
        if sum(bool(x) for x in (a.input,a.source,a.wallpaper))>1:p.error("Choose one input, source or wallpaper")
        if a.wallpaper:
            image=Path(a.wallpaper).expanduser()
            theme=ci.canonical(ci.image_palette(image),a.name or image.stem,"external","image:"+image.name)
            return save(theme,a.dry_run,a.apply)
        if a.input:
            return import_input(a.input,a.name,a.dry_run,a.apply)
        source=a.source
        if source is None:
            i=choose(["Gogh (terminal / TUI colors)","Tinted Theming (Base16 / Base24)","Local file or GitHub URL","Generate palette from a local image","Omarchy (complete supported theme)"],"Theme import")
            if i is None:return 0
            if i==3:
                image=Path(input("Local image path: ").strip()).expanduser()
                return save(ci.canonical(ci.image_palette(image),a.name or image.stem,"external","image:"+image.name),a.dry_run,a.apply)
            if i==2:
                value=input("Palette path or GitHub URL: ").strip()
                if not value:return 0
                return import_input(value,a.name,a.dry_run,a.apply)
            source={0:"gogh",1:"tinted",4:"omarchy"}[i]
        return browse(source,a.refresh,a.apply,a.dry_run)
    except (OSError,ValueError,KeyError,TypeError,RuntimeError,subprocess.SubprocessError,yaml_error()) as exc:
        print(f"theme-import: {exc}",file=sys.stderr)
        return 1
    except (KeyboardInterrupt,EOFError):return 130

def yaml_error():
    return ci.yaml.YAMLError
