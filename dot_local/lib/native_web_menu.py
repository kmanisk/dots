#!/usr/bin/env python3
"""One-shot native bookmark and web search menus; no resident process."""
import configparser
from menu_search import ranked
import fcntl
import json
import os
import re
import subprocess
import sys
import threading
import urllib.parse
import urllib.request
from pathlib import Path

HOME = Path.home()
ENGINES = {
    "google": ("Google", "https://www.google.com/search?q={}", "g google"),
    "youtube": ("YouTube", "https://www.youtube.com/results?search_query={}", "yt youtube"),
    "archwiki": ("ArchWiki", "https://wiki.archlinux.org/index.php?search={}", "aw arch archwiki"),
    "github": ("GitHub", "https://github.com/search?q={}", "gh git github"),
    "wikipedia": ("Wikipedia", "https://en.wikipedia.org/wiki/Special:Search?search={}", "w wiki wikipedia"),
    "reddit": ("Reddit", "https://www.reddit.com/search/?q={}", "rd r reddit"),
    "stackoverflow": ("StackOverflow", "https://stackoverflow.com/search?q={}", "so stackoverflow"),
    "amazon": ("Amazon", "https://www.amazon.com/s?k={}", "a amz amazon"),
    "protondb": ("ProtonDB", "https://www.protondb.com/search?q={}", "pdb proton protondb"),
    "duckduckgo": ("DuckDuckGo", "https://duckduckgo.com/?q={}", "ddg duck duckduckgo"),
    "steamdb": ("SteamDB", "https://steamdb.info/search/?a=all&q={}", "sdb steamdb"),
    "fitgirl": ("FitGirl Repacks", "https://fitgirl-repacks.site/?s={}", "fg fitgirl fitgirlrepacks"),
    "steamrip": ("SteamRIP", "https://steamrip.com/?s={}", "sr steamrip"),
}
ALIASES = {a: k for k, (_, _, aliases) in ENGINES.items() for a in aliases.split()}
HEX = re.compile(r"#[0-9a-fA-F]{6}").fullmatch


def parse_query(text, default="google"):
    text = text.strip()
    if text.startswith(("https://", "http://")):
        return default, text
    if text.startswith("r/ "):
        return "reddit", text[3:].strip()
    first, _, rest = text.partition(" ")
    token = first.casefold().removeprefix("!").removesuffix(":")
    if token in ALIASES:
        return ALIASES[token], rest.strip()
    return default, text


def url_for(engine, text):
    text = text.strip()
    if text.startswith(("http://", "https://")):
        return text
    if text.startswith("www.") or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]*\.(?:com|org|io|net|edu|dev|gov|app)(?:/[^\s]*)?", text):
        return "https://" + text
    return ENGINES[engine][1].format(urllib.parse.quote(text, safe="")) if text else ""


def bookmarks():
    rows = []
    for line in (HOME / ".config/rofi/favorites.list").read_text().splitlines():
        fields = [v.strip() for v in line.split("|", 2)]
        if len(fields) < 2 or not fields[0] or not fields[1].startswith(("https://", "http://")):
            continue
        rows.append((fields[0], fields[1], fields[2] if len(fields) == 3 else "web-browser"))
    return rows


def fuzzy(text, query):
    for token in query.casefold().split():
        it = iter(text.casefold())
        if not all(any(c == ch for c in it) for ch in token):
            return False
    return True


SUGGESTION_ENGINES = frozenset(("google", "youtube", "archwiki", "wikipedia", "duckduckgo"))


def suggestions(engine, query):
    if engine not in SUGGESTION_ENGINES or not 2 <= len(query.strip()) <= 256:
        return []
    q = urllib.parse.quote(query, safe="")
    if engine == "youtube":
        url = "https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=" + q
    elif engine == "archwiki":
        url = "https://wiki.archlinux.org/api.php?action=opensearch&format=json&search=" + q
    elif engine == "wikipedia":
        url = "https://en.wikipedia.org/w/api.php?action=opensearch&format=json&search=" + q
    elif engine == "duckduckgo":
        url = "https://duckduckgo.com/ac/?q=" + q + "&type=list"
    else:
        url = "https://suggestqueries.google.com/complete/search?client=firefox&q=" + q
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=1.5) as response:
        data = json.loads(response.read(128 * 1024))
    values = data[1] if isinstance(data, list) and len(data) > 1 and isinstance(data[1], list) else []
    if engine == "duckduckgo" and isinstance(data, list) and data and isinstance(data[0], dict):
        values = [v.get("phrase") for v in data if isinstance(v, dict)]
    return list(dict.fromkeys(v.strip() for v in values if isinstance(v, str) and v.strip() and len(v) <= 256 and all(ord(c) >= 32 and ord(c) != 127 for c in v)))[:8]


def colors():
    p = configparser.ConfigParser()
    p.read(HOME / ".local/state/theme/fuzzel.ini")
    raw = p["colors"] if p.has_section("colors") else {}
    defaults = {"background":"1b1d1e","text":"a7a8a3","match":"fcef0c","selection":"353738","selection-text":"a7a8a3","border":"fcef0c"}
    return {k: v if HEX(v := "#" + str(raw.get(k,d))[:6]) else "#" + d for k,d in defaults.items()}


def main(mode, test=False, floating=False):
    if not os.environ.get("WAYLAND_DISPLAY"):
        return 75
    # Preserve existing menu guard: do not intrude on gaming workspace.
    if os.environ.get("SWAYSOCK"):
        try:
            w = json.loads(subprocess.check_output(["swaymsg","-t","get_workspaces","-r"], timeout=1))
            if any(x.get("focused") and x.get("name") == "4" for x in w) and not test:
                return 0
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    try:
        import gi
        gi.require_version("Gtk","3.0")
        gi.require_version("GtkLayerShell","0.1")
        from gi.repository import Gtk,Gdk,GdkPixbuf,GLib,Pango,GtkLayerShell
    except (ImportError,ValueError):
        return 75
    if not Gtk.init_check([])[0] or not GtkLayerShell.is_supported():
        return 75
    lockpath = Path(os.environ.get("XDG_RUNTIME_DIR",f"/run/user/{os.getuid()}")) / ("native-web-"+mode+".lock")
    with open(lockpath,"a") as lock:
        try:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return 0

        class Menu:
            def __init__(self):
                self.result = ""
                self.closed = False
                self.engine = None
                self.engine_selected = False
                self.suggestion_rows = False
                self.items = []
                self.serial = 0
                self.pending = False
                self.icon_cache = {}
                self.all = bookmarks() if mode=="bookmarks" else []
                self.win = Gtk.Window()
                self.win.set_decorated(False)
                self.win.set_resizable(False)
                self.win.set_title("Bookmarks" if mode=="bookmarks" else "Web search")
                self.win.set_default_size(640 if mode=="bookmarks" else 600,-1)
                GtkLayerShell.init_for_window(self.win)
                GtkLayerShell.set_namespace(self.win,"native-"+mode)
                GtkLayerShell.set_layer(self.win,GtkLayerShell.Layer.OVERLAY)
                GtkLayerShell.set_keyboard_mode(self.win,GtkLayerShell.KeyboardMode.EXCLUSIVE)
                if mode=="search" and not floating:
                    GtkLayerShell.set_anchor(self.win,GtkLayerShell.Edge.BOTTOM,True)
                    GtkLayerShell.set_margin(self.win,GtkLayerShell.Edge.BOTTOM,5)
                c=colors()
                css=Gtk.CssProvider()
                css.load_from_data(("""
                * {font-family: "Iosevka Nerd Font Mono"; font-size: BOOKMARK_FONTpx;}
                window {background-color:%(background)s;color:%(text)s;border:1px solid %(border)s;border-radius:0;}
                entry,combobox button {background:%(background)s;color:%(text)s;border:1px solid %(selection)s;border-radius:0;min-height:26px;padding:3px 6px;box-shadow:none;}
                entry:focus {border-color:%(match)s;}
                label {color:%(text)s;}
                .heading {color:%(match)s;font-weight:bold;}
                .muted {opacity:0.85;font-size:DETAIL_FONTpx;}
                list {background:%(background)s;color:%(text)s;}
                row {padding:3px 5px;border-radius:0;}
                row:selected {background:%(selection)s;color:%(selection-text)s;border-radius:0;}
                row:hover {background:%(selection)s;}
                separator {background:%(selection)s;min-height:1px;}
                .preview {border-left:1px solid %(selection)s;padding-left:9px;}
                scrollbar slider {background:%(selection)s;border-radius:0;min-width:3px;}
                """%c).replace("BOOKMARK_FONT", "16" if mode=="bookmarks" else "13").replace("DETAIL_FONT", "13" if mode=="bookmarks" else "11").encode())
                Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),css,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
                self.win.connect("destroy",self.destroy)
                self.win.connect("key-press-event",self.key)
                root=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=5)
                root.set_border_width(6)
                self.win.add(root)
                header=Gtk.Box(spacing=6)
                root.pack_start(header,False,False,0)
                if mode=="search":
                    self.engine_label=self.label("Search","heading")
                    header.pack_start(self.engine_label,False,False,0)
                else:
                    header.pack_start(self.label("Bookmarks","heading"),False,False,0)
                self.entry=Gtk.Entry()
                self.entry.set_placeholder_text("Find bookmark or enter URL" if mode=="bookmarks" else "Search or !yt query")
                header.pack_start(self.entry,True,True,0)
                self.entry.connect("changed",self.changed)
                self.entry.connect("activate",lambda *_:self.accept())
                self.hint=self.label("","muted")
                root.pack_start(self.hint,False,False,0)
                self.body=Gtk.Box(spacing=8)
                root.pack_start(self.body,True,True,0)
                self.list=Gtk.ListBox()
                self.list.set_selection_mode(Gtk.SelectionMode.SINGLE)
                self.list.set_activate_on_single_click(False)
                self.list.connect("row-selected",self.preview)
                self.list.connect("row-activated",self.row_activated)
                self.scroll=Gtk.ScrolledWindow()
                self.scroll.set_policy(Gtk.PolicyType.NEVER,Gtk.PolicyType.AUTOMATIC)
                self.scroll.set_kinetic_scrolling(True)
                self.scroll.set_size_request(365 if mode=="bookmarks" else 400,295 if mode=="bookmarks" else 150)
                self.scroll.add(self.list)
                self.body.pack_start(self.scroll,True,True,0)
                if mode=="bookmarks":
                    pane=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=8)
                    pane.get_style_context().add_class("preview")
                    pane.set_size_request(210,-1)
                    self.body.pack_start(pane,False,False,0)
                    self.image=Gtk.Image()
                    self.image.set_size_request(136,136)
                    pane.pack_start(self.image,False,False,0)
                    self.title=self.label("","heading")
                    self.title.set_line_wrap(True);self.title.set_max_width_chars(21)
                    pane.pack_start(self.title,False,False,0)
                    self.host=self.label("","muted")
                    self.host.set_line_wrap(True);self.host.set_max_width_chars(21)
                    pane.pack_start(self.host,False,False,0)
                self.win.show_all()
                self.changed()
                self.entry.grab_focus()
                if test: GLib.timeout_add(1200,self.selftest)

            def label(self,text,cls=None):
                w=Gtk.Label(label=text,xalign=0)
                if cls:w.get_style_context().add_class(cls)
                return w

            def icon(self,name,size):
                key=(name,size)
                if key not in self.icon_cache:
                    pix=None
                    # Local named logos only, never remote assets.
                    if re.fullmatch(r"[A-Za-z0-9_.-]+",name):
                        path=HOME/".local/share/icons/hicolor/scalable/apps"/(name+".svg")
                        try:
                            pix=GdkPixbuf.Pixbuf.new_from_file_at_scale(str(path),size,size,True)
                        except GLib.Error:pass
                    if pix is None:
                        for candidate in (name,"web-browser"):
                            try:
                                pix=Gtk.IconTheme.get_default().load_icon(candidate,size,Gtk.IconLookupFlags.FORCE_SIZE)
                                break
                            except GLib.Error:pass
                    self.icon_cache[key]=pix
                return self.icon_cache[key]

            def populate(self,items):
                self.items=items
                for child in self.list.get_children():self.list.remove(child)
                for title,url,icon in items:
                    row=Gtk.ListBoxRow()
                    line=Gtk.Box(spacing=7)
                    row.add(line)
                    if mode=="bookmarks":
                        image=Gtk.Image.new_from_pixbuf(self.icon(icon,24))
                        line.pack_start(image,False,False,0)
                    lab=self.label(title)
                    lab.set_ellipsize(Pango.EllipsizeMode.END)
                    line.pack_start(lab,True,True,0)
                    self.list.add(row)
                self.list.show_all()
                if items:
                    self.list.select_row(self.list.get_row_at_index(0))
                else:self.preview(self.list,None)
                self.engine_selected=False
                if mode=="search":self.body.set_visible(bool(items))

            def changed(self,*_):
                self.serial+=1
                self.pending=False
                q=self.entry.get_text()
                if mode=="bookmarks":
                    rows=ranked(self.all,q,lambda r:r[0],lambda r:urllib.parse.urlsplit(r[1]).netloc)
                    self.populate(rows)
                    self.hint.set_text(f"{len(rows)} bookmarks  |  Enter Open  ↑↓ Navigate")
                else:
                    self.suggestion_rows=False
                    engine,raw=(self.engine,q.strip()) if self.engine is not None else parse_query(q)
                    if self.engine is None:
                        choices=[(name+"  !"+aliases.split()[0],k,"") for k,(name,_,aliases) in ENGINES.items()]
                        # Engine matching is literal; unrelated query text should
                        # not accidentally select an engine through fuzzy matching.
                        query=q.strip().casefold().removeprefix("!").removesuffix(":")
                        choices=[r for r in choices if not query or query in r[0].casefold() or query in ENGINES[r[1]][2].split()]
                        choices=ranked(choices,query,lambda r:ENGINES[r[1]][0],lambda r:ENGINES[r[1]][2])
                        self.populate(choices)
                        self.hint.set_text("↑↓ / Tab Navigate  |  Enter Select  |  No matches: Google")
                    else:
                        self.populate([])
                        self.hint.set_text(ENGINES[engine][0]+"  |  Enter Search  Ctrl+Enter Suggestions  Esc Engines")

            def choose_engine(self,engine):
                self.engine=engine
                self.engine_label.set_text(ENGINES[engine][0])
                self.entry.set_placeholder_text("Type to search...")
                self.entry.set_text("")
                self.changed()
                self.entry.grab_focus()

            def reset_engine(self):
                self.engine=None
                self.engine_label.set_text("Search")
                self.entry.set_placeholder_text("Search or !yt query")
                self.entry.set_text("")
                self.changed()
                self.entry.grab_focus()

            def row_activated(self,_,row):
                if mode=="search":
                    self.engine_selected=True
                self.accept()

            def preview(self,_,row):
                if mode!="bookmarks" or not hasattr(self,"image"):return
                if row is None or row.get_index()>=len(self.items):
                    self.image.clear();self.title.set_text("No matches");self.host.set_text("");return
                title,url,icon=self.items[row.get_index()]
                self.image.set_from_pixbuf(self.icon(icon,120))
                self.title.set_text(title)
                self.host.set_text(urllib.parse.urlsplit(url).netloc)

            def accept(self):
                q=self.entry.get_text().strip()
                row=self.list.get_selected_row()
                if mode=="bookmarks":
                    self.result=self.items[row.get_index()][1] if row is not None else url_for("google",q)
                else:
                    if self.suggestion_rows and row is not None:
                        self.result=self.items[row.get_index()][1]
                    elif self.engine is None and row is not None:
                        self.choose_engine(self.items[row.get_index()][1])
                        return
                    else:
                        engine,raw=(self.engine,q.strip()) if self.engine is not None else parse_query(q)
                        if not raw and q:
                            self.choose_engine(engine)
                            return
                        if raw.endswith("?"):
                            self.request();return
                        self.result=url_for(engine,raw)
                if self.result and not test:self.win.destroy()

            def request(self):
                if test or self.pending:return
                query=self.entry.get_text().strip()
                engine,raw=(self.engine,query) if self.engine is not None else parse_query(query)
                raw=raw.rstrip("?").strip()
                if not raw:return
                self.pending=True
                serial=self.serial
                self.hint.set_text("Fetching suggestions…")
                def work():
                    try:
                        values=suggestions(engine,raw)
                    except Exception:values=[]
                    GLib.idle_add(self.received,serial,engine,raw,values)
                threading.Thread(target=work,daemon=True).start()

            def received(self,serial,engine,raw,values):
                if self.closed or serial!=self.serial:return False
                self.pending=False
                entries=list(dict.fromkeys([raw]+values))
                self.populate([(v,url_for(engine,v),"") for v in entries])
                self.suggestion_rows=True
                self.hint.set_text("Suggestions  |  Enter Open  ↑↓ Navigate" if values else "No suggestions  |  Enter Search")
                return False

            def key(self,_,event):
                key=event.keyval
                ctrl=bool(event.state&Gdk.ModifierType.CONTROL_MASK)
                if key==Gdk.KEY_Escape:
                    if mode=="search" and self.engine is not None:
                        self.reset_engine()
                    else:self.win.destroy()
                    return True
                if mode=="search" and (ctrl or event.state&Gdk.ModifierType.SHIFT_MASK) and key in (Gdk.KEY_Return,Gdk.KEY_KP_Enter):
                    self.request();return True
                if key in (Gdk.KEY_Up,Gdk.KEY_Down,Gdk.KEY_Tab,Gdk.KEY_ISO_Left_Tab,Gdk.KEY_Page_Up,Gdk.KEY_Page_Down):
                    if self.items:
                        row=self.list.get_selected_row()
                        i=row.get_index() if row else 0
                        delta={Gdk.KEY_Up:-1,Gdk.KEY_Down:1,Gdk.KEY_Tab:1,Gdk.KEY_ISO_Left_Tab:-1,Gdk.KEY_Page_Up:-7,Gdk.KEY_Page_Down:7}[key]
                        target=self.list.get_row_at_index((i+delta)%len(self.items))
                        self.list.select_row(target)
                        self.engine_selected=True
                        adj=self.scroll.get_vadjustment();a=target.get_allocation()
                        if a.y<adj.get_value():adj.set_value(a.y)
                        elif a.y+a.height>adj.get_value()+adj.get_page_size():adj.set_value(a.y+a.height-adj.get_page_size())
                    self.entry.grab_focus();return True
                if key in (Gdk.KEY_Return,Gdk.KEY_KP_Enter):self.accept();return True
                return False

            def destroy(self,*_):
                self.closed=True
                Gtk.main_quit()

            def selftest(self):
                if mode=="bookmarks":
                    self.entry.set_text("archwiki")
                    assert self.items and self.items[0][0]=="ArchWiki"
                    assert self.image.get_pixbuf() is not None
                    assert self.host.get_text()
                    self.entry.set_text("")
                    assert len(self.items)==len(self.all)
                else:
                    assert len(self.items)==len(ENGINES)
                    self.entry.set_text("linux")
                    self.accept()
                    assert self.result=="https://www.google.com/search?q=linux"
                    self.entry.set_text("yout")
                    assert len(self.items)==1 and self.items[0][1]=="youtube"
                    assert not self.engine_selected
                    self.accept()
                    assert self.engine=="youtube" and not self.entry.get_text()
                    self.entry.set_text("test video")
                    self.accept()
                    assert self.result=="https://www.youtube.com/results?search_query=test%20video"
                    self.entry.set_text("github")
                    self.accept()
                    assert self.result=="https://www.youtube.com/results?search_query=github"
                    self.reset_engine()
                    self.entry.set_text("!gh sway")
                    self.accept()
                    assert self.result=="https://github.com/search?q=sway"
                    self.reset_engine()
                    self.entry.set_text("git")
                    assert self.items[0][1]=="github"
                    assert not self.engine_selected
                    self.accept()
                    assert self.engine=="github"
                    self.reset_engine()
                    self.entry.set_text("https://example.com")
                    self.accept()
                    assert self.result=="https://example.com"
                    self.received(self.serial,"youtube","test",["test video","test gameplay"])
                    assert len(self.items)==3 and self.suggestion_rows
                    self.entry.set_text("linux")
                    assert not self.items and not self.suggestion_rows
                    self.result=""
                print("PASS "+mode,file=sys.stderr,flush=True)
                GLib.timeout_add(1000,lambda:(self.win.destroy(),False)[1])
                return False

        m=Menu()
        Gtk.main()
        if m.result and not test:print(m.result)
        return 0

if __name__=="__main__":
    sys.exit(main(sys.argv[1], "--test" in sys.argv, "--floating" in sys.argv))
