"""Final text contrast policy, after imported application profiles are merged."""
import colorsys
import re
from functools import lru_cache

HEX = re.compile(r"#[0-9a-fA-F]{6}").fullmatch

@lru_cache(maxsize=8192)
def luminance(color):
    rgb = [int(color[i:i+2],16)/255 for i in (1,3,5)]
    rgb = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in rgb]
    return sum(x*y for x,y in zip(rgb,(.2126,.7152,.0722)))

def contrast(fg,bg):
    a,b = sorted((luminance(fg),luminance(bg)))
    return (b+.05)/(a+.05)

@lru_cache(maxsize=32768)
def readable(fg,bg,floor=4.5):
    if contrast(fg,bg)>=floor:
        return fg
    h,l,s = colorsys.rgb_to_hls(*(int(fg[i:i+2],16)/255 for i in (1,3,5)))
    for step in range(1,101):
        options=[]
        for light in (max(0,l-step/100),min(1,l+step/100)):
            c="#"+ "".join(f"{round(v*255):02x}" for v in colorsys.hls_to_rgb(h,light,s))
            if contrast(c,bg)>=floor:
                options.append(c)
        if options:
            return max(options,key=lambda c:contrast(c,bg))
    return max(("#000000","#ffffff"),key=lambda c:contrast(c,bg))

def selection_colors(colors):
    """Menu-only focus roles; never mutate the authored palette."""
    result = dict(colors)
    selected = readable(result["selection"], result["background"], 3.0)
    result["selection"] = selected
    for role in ("selection-text", "selection-match"):
        result[role] = readable(result[role], selected, 4.5)
    return result

TEXT = ("fg","white","muted","base03","base04","grey_fg","grey_fg2","accent",
        "red","orange","yellow","sun","green","vibrant_green","cyan","teal",
        "blue","nord_blue","purple","dark_purple","pink","baby_pink")
TERMINALS = (("foot","foot_bg","foot_fg"),("alacritty","alacritty_bg","alacritty_fg"),
             ("kitty","kitty_background","kitty_foreground"))
BTOP = ("btop_main_fg","btop_title","btop_hi_fg","btop_inactive_fg","btop_graph_text","btop_proc_misc")

def pairs(r):
    yield from ((k,"bg",4.5) for k in TEXT)
    for prefix,bg,fg in TERMINALS:
        yield fg,bg,4.5
        # ANSI black (0) is also used as a background. Keep it authored.
        # ANSI bright black (8) is the usual CLI muted-text role.
        yield from ((f"{prefix}_color{i}",bg,4.5) for i in range(1,16))
        yield prefix+"_cursor",bg,3.0
        yield prefix+"_cursor_text",prefix+"_cursor",4.5
        yield prefix+"_selection_fg",prefix+"_selection_bg",4.5
    yield "foot_url","foot_bg",4.5
    yield "kitty_url","kitty_background",4.5
    for role in ("active_tab","inactive_tab","mark1","mark2","mark3"):
        yield "kitty_"+role+"_fg","kitty_"+role+"_bg",4.5
    yield from ((k,"foot_bg",4.5) for k in BTOP)
    yield "btop_selected_fg","btop_selected_bg",4.5
    yield from ((k,"foot_bg",3.0) for k in r if k.startswith("btop_") and k.endswith(("_start","_mid","_end","_box")))
    yield "mako_fg","mako_bg",4.5
    yield "surface_fg","one_bg",4.5
    yield "surface_accent","one_bg",4.5
    yield "surface_muted","one_bg",4.5
    yield "surface_selection_fg","one_bg2",4.5
    yield "selection_text","sel",4.5
    yield "selection_accent","sel",4.5
    yield "deep_surface_fg","darker_black",4.5

def valid_pair(r,k,b):
    return all(isinstance(r.get(x),str) and HEX(r[x]) for x in (k,b))

def populate_surface_roles(r):
    """Fill missing UI roles from the palette; never modify a supplied color."""
    r.update(surface_fg=r["fg"],surface_accent=r["accent"],surface_muted=r["muted"],
             surface_selection_fg=r["selection_text"],deep_surface_fg=r["fg"])


def failures(r):
    return [f"{k} on {b}: contrast {contrast(r[k],r[b]):.3f}:1 < {floor}:1"
            for k,b,floor in pairs(r) if valid_pair(r,k,b) and contrast(r[k],r[b])<floor]

def swatches(r):
    """Eight effective primary-terminal colors, preserving the row geometry."""
    return [r["foot_bg"],*(r[f"foot_color{i}"] for i in range(1,7)),r["foot_fg"]]
