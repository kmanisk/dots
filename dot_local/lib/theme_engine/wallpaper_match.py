"""Strict shared wallpaper index. Runtime performs no image decoding or network."""
import hashlib
import json
import math
import os
from pathlib import Path
from functools import lru_cache
from .curated_artwork import lab, signature as _palette_signature
from . import wallpaper_policy as policy

ROOT = Path.home()/".local/share/theme/wallpapers"
INDEX = Path.home()/".cache/theme/wallpaper-matches.json"
VERSION = 2
MAX_SHARED = 10
SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}


def chroma(c):
    return math.hypot(c[1], c[2])


def hue_delta(a, b):
    return abs((math.degrees(math.atan2(a[2], a[1])-math.atan2(b[2], b[1]))+180)%360-180)


def signature(theme):
    s = _palette_signature(theme)
    if s is None:
        return None
    colors = theme.get("base_16") or (theme.get("palette") or {}).get("base_16") or {}
    try:
        secondary = lab(colors["BASE0D"])
    except (ValueError, KeyError, TypeError):
        secondary = s[2]
    return (*s, secondary)


def fingerprint(theme):
    s = signature(theme)
    if s is None:
        return None
    return hashlib.sha256(json.dumps(s, separators=(",", ":")).encode()).hexdigest()


def score(sig, profile):
    """Return None for a mismatch. No compensating a hue clash with brightness."""
    mode, bg, accent, _syntax, secondary = sig
    if mode != profile["mode"]:
        return None
    sw = profile["swatches"]
    tone = profile["tone"]
    avg_c = profile["chroma"]
    ac = chroma(accent)
    bc = chroma(bg)
    # A pale warm paper is appropriate for warm surfaces with restrained
    # earth/sage accents, not bright white or cool/pink/violet palettes.
    paper = mode=="light" and avg_c < 4.5 and tone[2] >= 1.8
    secondary_c = chroma(secondary)
    earthy_secondary = secondary_c < 4 or hue_delta(secondary,(0,0,1)) <= 70
    muted_earth = paper and ac < 4 and bg[2] >= 1.4 and earthy_secondary and secondary_c <= 14
    if paper and ac < 4 and not muted_earth:
        return None
    if ac < 4 and secondary_c >= 6 and not muted_earth:
        accent = secondary
        ac = secondary_c
    # Background chromatic tone (not syntax rainbow). Neutral gray is allowed,
    # but an explicitly warm/cool base must not be replaced by the opposite.
    if bc >= 2.8 and chroma(tone) >= 2.8 and hue_delta(bg, tone) > 90:
        return None
    if math.hypot(bg[1]-tone[1], bg[2]-tone[2]) > 12:
        return None
    if abs(bg[0]-tone[0]) > (39 if mode=="dark" else 30):
        return None
    if ac >= 4:
        compatible = 0.
        clash = 0.
        for c,w in sw:
            cc=chroma(c)
            if cc < max(2.5, ac*.25):
                continue
            delta=hue_delta(accent,c)
            if delta <= 38:
                compatible += w
            elif delta >= 75:
                clash += w
        if compatible < (.16 if ac >= 8 else .12):
            return None
        if clash > min(.48, compatible*1.5+.09):
            return None
        # Vivid palettes need real chromatic support; incidental colored pixels
        # and beige/gray scans cannot pass as a saturated pink or blue match.
        if ac >= 12 and avg_c < 3.5:
            return None
        affinity = (1-compatible)*9 + clash*13
    else:
        # Muted/neutral UI accents can use soft parchment, sage, or gray art.
        # Compare the base and accent undertones, not incidental syntax hues.
        if avg_c > 8.5:
            return None
        tint = accent if ac >= 1.8 else bg
        if chroma(tint)>=1.8:
            bad=sum(w for c,w in sw if chroma(c)>=4 and hue_delta(tint,c)>85)
            if bad > .24:
                return None
        affinity=avg_c*.55
    # Reject wildly different saturation even if a few hue clusters agree.
    if avg_c > max(9, ac*1.7+4):
        return None
    value=(affinity + .18*abs(bg[0]-tone[0])
           + .65*math.hypot(bg[1]-tone[1],bg[2]-tone[2])
           + .30*abs(ac-avg_c))
    return value if value <= 23 else None


@lru_cache(maxsize=1)
def read_index():
    try:
        d=json.loads(INDEX.read_text(encoding="utf-8"))
        return d if (d.get("version")==VERSION and d.get("exclusive_policy")==policy.EXCLUSIVE_POLICY_TOKEN) else {}
    except (OSError, ValueError, AttributeError):
        return {}


def path_key(path):
    p=Path(path).resolve()
    try:return p.relative_to(ROOT.resolve()).as_posix()
    except ValueError:return p.name


def remembered(paths, value):
    for p in paths:
        if path_key(p)==value:
            return p
    if "/" not in value:
        matches=[p for p in paths if p.name==value]
        if len(matches)==1:
            return matches[0]
    return None


def images(theme):
    if policy._exclusive_wallpaper_owner(theme.get("name", ""), theme):
        return []
    fp=fingerprint(theme)
    if not fp:
        return []
    d=read_index()
    row=d.get("themes",{}).get(theme.get("name"),{})
    if row.get("fingerprint")!=fp:
        return []
    result=[]
    for key in row.get("paths",[])[:MAX_SHARED]:
        if not isinstance(key,str):
            continue
        parts=Path(key).parts
        if (len(parts) not in (2,3) or parts[0] not in ("upstream","artistic","assets")
                or any(x in (".","..") for x in parts)
                or (parts[0]=="upstream" and (len(parts)!=3 or policy._exclusive_wallpaper_owner(parts[1], {})))
                or (parts[0]!="upstream" and len(parts)!=2)):
            continue
        p=ROOT/key
        meta=d.get("files",{}).get(key,{})
        try:
            if p.suffix.lower() not in SUFFIXES or p.resolve()!=p or not p.is_file():
                continue
            st=p.stat()
            if [st.st_size,st.st_mtime_ns]!=meta.get("stamp"):
                continue
        except OSError:
            continue
        result.append(p)
    return result
