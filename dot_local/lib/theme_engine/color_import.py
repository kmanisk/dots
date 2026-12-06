"""Strict, data-only palette adapters. Never consume foreign app behavior."""
import configparser
import hashlib
import json
import re
import tomllib
from pathlib import Path
import yaml
from .schema import normalize_theme, BASE16_KEYS, relative_luminance, blend_colors
from .importer import colors_dict_to_base16

ANSI = ("black","red","green","yellow","blue","magenta","cyan","white")
HEX = re.compile(r"^#?([0-9a-fA-F]{6})$")
def color(value):
    if isinstance(value, dict):
        value=value.get("hex_str")
    m=HEX.fullmatch(str(value).strip())
    if not m:
        raise ValueError("Expected a six-digit RGB color")
    return "#"+m[1].lower()

def slug(value):
    return re.sub(r"[^a-z0-9]+","-",str(value).lower()).strip("-")[:58] or "palette"

def safe_text(value):
    return "".join(c for c in str(value) if c.isprintable())[:160]

def canonical(data, name, provider="external", origin="local", author="Unknown"):
    """Require actual palette data; never silently replace invalid input with white."""
    if not isinstance(data,dict):
        raise ValueError("Expected a palette object")
    label=safe_text(data.get("name") or data.get("scheme") or name)
    author=safe_text(data.get("author") or author)
    p=data.get("palette",data)
    if isinstance(p,dict) and isinstance(p.get("base_16"),dict):p=p["base_16"]
    if isinstance(p,dict) and all(k.lower() in {str(x).lower() for x in p} for k in BASE16_KEYS):
        p={str(k).upper():v for k,v in p.items()}
        b16={k:color(p[k]) for k in BASE16_KEYS}
        # Base24 extends Base16 with native bright colors.
        extras={k:color(p[k]) for k in ("BASE10","BASE11","BASE12","BASE13","BASE14","BASE15","BASE16","BASE17") if k in p}
        ansi=dict(zip(("background","foreground"),(b16["BASE00"],b16["BASE05"])))
        for i,k in enumerate(("BASE00","BASE08","BASE0B","BASE0A","BASE0D","BASE0E","BASE0C","BASE05","BASE03","BASE08","BASE0B","BASE0A","BASE0D","BASE0E","BASE0C","BASE07")):
            ansi[f"color{i}"]=b16[k]
        for i,k in enumerate(("BASE12","BASE13","BASE14","BASE15","BASE16","BASE17"),9):
            if k in extras:ansi[f"color{i}"]=extras[k]
    else:
        p=data
        if isinstance(data.get("colors"),dict):
            p=data["colors"]
        if "primary" in p:
            q={k:v for k,v in p["primary"].items() if k in ("background","foreground")}
            for offset,section in ((0,"normal"),(8,"bright")):
                for i,k in enumerate(ANSI):
                    if k in p.get(section,{}):q[f"color{i+offset}"]=p[section][k]
            for k,v in (("cursor",p.get("cursor",{}).get("cursor")),("cursor_text",p.get("cursor",{}).get("text")),("selection_background",p.get("selection",{}).get("background")),("selection_foreground",p.get("selection",{}).get("text"))):
                if v and HEX.fullmatch(str(v)):q[k]=v
            p=q
        p=dict(p)
        if all(f"color_{i:02}" in p for i in range(1,17)):
            p.update({f"color{i}":p[f"color_{i+1:02}"] for i in range(16)})
        for i,k in enumerate(ANSI):
            if k in p and f"color{i}" not in p:p[f"color{i}"]=p[k]
            if "bright_"+k in p and f"color{i+8}" not in p:p[f"color{i+8}"]=p["bright_"+k]
        if not all(k in p for k in ("background","foreground",*(f"color{i}" for i in range(8)))):
            raise ValueError("Need background, foreground and all eight normal ANSI colors, or a full Base16 palette")
        ansi={k:color(p[k]) for k in ("background","foreground","cursor","cursor_text","selection","selection_background","selection_foreground",*(f"color{i}" for i in range(16))) if k in p}
        for i in range(8,16):ansi.setdefault(f"color{i}",ansi[f"color{i-8}"])
        b16=colors_dict_to_base16(ansi)
    accent=color(data["accent"]) if "accent" in data else ansi["color4"]
    raw={"name":slug(name),"display_name":label,
         "type":"dark" if relative_luminance(b16["BASE00"])<.4 else "light",
         "source":{"provider":provider,"origin":origin,"author":author,
                   "original_name":label,"palette_system":safe_text(data.get("system") or "terminal-or-base16"),
                   "tags":["color-only"]},
         "palette":{"base_16":b16,"accent":accent},
         "apps":{"alacritty":{"colors":ansi},"kitty":{"colors":ansi}},
         "capabilities":{"palette":True,"terminal":True,"wallpaper":False,"icons":False,"browser":False},
         "assets":{}}
    return normalize_theme(raw,default_provider=provider)

def parse_text(text, filename):
    path=Path(filename)
    ext=path.suffix.lower()
    if ext in (".yaml",".yml"):return yaml.safe_load(text)
    if ext==".json":return json.loads(text)
    if ext==".toml":return tomllib.loads(text)
    if ext==".colors":
        cp=configparser.ConfigParser(interpolation=None,strict=False);cp.read_string(text)
        def rgb(section,key):
            vals=[int(v.strip()) for v in cp[section][key].split(",")]
            if len(vals)!=3 or any(not 0<=v<=255 for v in vals):raise ValueError("Invalid KDE RGB")
            return "#"+"".join(f"{v:02x}" for v in vals)
        bg,fg=rgb("Colors:View","BackgroundNormal"),rgb("Colors:View","ForegroundNormal")
        # KDE provides semantic roles rather than ANSI. Use the authored roles;
        # derive neutral/bright variants from those instead of importing CSS.
        p={"background":bg,"foreground":fg,"color0":bg,"color7":fg}
        for i,k in ((1,"ForegroundNegative"),(2,"ForegroundPositive"),(3,"ForegroundNeutral"),(4,"ForegroundLink"),(5,"ForegroundVisited"),(6,"ForegroundActive")):
            p[f"color{i}"]=rgb("Colors:View",k)
        p["selection_background"]=rgb("Colors:Selection","BackgroundNormal")
        p["selection_foreground"]=rgb("Colors:Selection","ForegroundNormal")
        p["color8"]=blend_colors(bg,fg,.45)
        p["name"]=cp.get("General","Name",fallback=path.stem)
        return p
    if ext==".css":
        # Only literal GTK named colors. Never load imports, CSS rules or URLs.
        named={k.lower():color(v) for k,v in re.findall(r"@define-color\s+([\w-]+)\s+(#[0-9a-fA-F]{6})\s*;",text)}
        def first(*keys):
            return next((named[k] for k in keys if k in named),None)
        bg=first("view_bg_color","theme_base_color","window_bg_color","theme_bg_color")
        fg=first("view_fg_color","theme_text_color","window_fg_color","theme_fg_color")
        accent=first("accent_color","accent_bg_color","theme_selected_bg_color")
        if not all((bg,fg,accent)):
            raise ValueError("GTK CSS needs literal background, foreground and accent named colors")
        # Derive a restrained, consistent set of ANSI hues when GTK lacks them.
        return semantic_palette(bg,fg,accent,named)
    if ext==".theme" and "theme[" in text:
        values={k:color(v) for k,v in re.findall(r'theme\[(\w+)\]\s*=\s*["\']?(#[0-9a-fA-F]{6})',text)}
        if not all(k in values for k in ("main_bg","main_fg","title")):
            raise ValueError("btop theme needs explicit main_bg, main_fg and title")
        return semantic_palette(values["main_bg"],values["main_fg"],values["title"],{
            "error_color":values.get("temp_end"),"success_color":values.get("free_end"),"warning_color":values.get("cpu_mid")})
    p={}
    for line in text.splitlines():
        line=line.strip()
        if not line or line.startswith(("#","!",";","[")):continue
        # Ghostty indexed palette, Foot INI, Kitty key/value, Xresources.
        m=re.fullmatch(r"palette\s*=\s*(\d+)\s*=\s*(#?[0-9a-fA-F]{6})",line)
        if m:p["color"+m[1]]=m[2];continue
        m=re.fullmatch(r"(?:[*.\w-]*[*.])?([\w-]+)\s*(?:=|:|\s)\s*(#?[0-9a-fA-F]{6})(?:\s+[#!;].*)?",line)
        if not m:continue
        k,v=m.groups();k=k.lower()
        if re.fullmatch(r"regular[0-7]",k):k="color"+k[-1]
        elif re.fullmatch(r"bright[0-7]",k):k="color"+str(8+int(k[-1]))
        k={"cursor-color":"cursor","cursorcolor":"cursor","selection-background":"selection_background","selection-foreground":"selection_foreground"}.get(k,k)
        if k in ("background","foreground","cursor","selection_background","selection_foreground") or re.fullmatch(r"color(?:[0-9]|1[0-5])",k):p[k]=v
    if not p:raise ValueError("Unrecognized palette format")
    return p

def semantic_palette(bg,fg,accent,named=None):
    """Generate ANSI colors when the source defines only UI semantics."""
    import colorsys
    named=named or {}
    h,l,s=colorsys.rgb_to_hls(*(int(accent[i:i+2],16)/255 for i in (1,3,5)))
    def tone(offset):
        return "#"+"".join(f"{round(v*255):02x}" for v in colorsys.hls_to_rgb((h+offset)%1,.58,max(.35,min(.8,s))))
    p={"background":bg,"foreground":fg,"accent":accent,"color0":bg,"color7":fg,"color8":blend_colors(bg,fg,.45)}
    for i,k,shift in ((1,"error_color",-.55),(2,"success_color",-.22),(3,"warning_color",-.42),(4,"accent_color",0),(5,"purple_color",.20),(6,"info_color",-.10)):
        p[f"color{i}"]=named.get(k) or (accent if i==4 else tone(shift))
    for i in range(9,16):p[f"color{i}"]=p[f"color{i-8}"]
    return p

def image_palette(path):
    """Extract colors only, from a bounded local image; do not install wallpaper."""
    from PIL import Image
    with Image.open(path) as im:
        if im.width*im.height>40_000_000:raise ValueError("Image exceeds 40 megapixels")
        im.thumbnail((160,160))
        quant=im.convert("RGB").quantize(colors=16)
        colors=quant.getpalette()
        samples=[]
        for count,i in sorted(quant.getcolors(),reverse=True):
            c="#"+"".join(f"{v:02x}" for v in colors[3*i:3*i+3])
            samples.append((count,c))
    bg=samples[0][1]
    fg=max(("#000000","#ffffff"),key=lambda c: abs(relative_luminance(c)-relative_luminance(bg)))
    def chroma(c):
        v=[int(c[i:i+2],16) for i in (1,3,5)]
        return max(v)-min(v)
    accent=max(samples,key=lambda pair:chroma(pair[1]))[1]
    return semantic_palette(bg,fg,accent)

def fingerprint(theme):
    """Effective identity of the authored Base16 and ANSI payload."""
    return hashlib.sha256(json.dumps([theme["base_16"],(theme.get("apps") or {}).get("alacritty",{}).get("colors",{})],sort_keys=True).encode()).hexdigest()
