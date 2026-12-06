"""On-demand native Wayland theme picker. Mutations belong to existing backend."""
import configparser
from menu_search import ranked
import fcntl
import html
import json
import os
import re
import subprocess
import sys
import threading
from pathlib import Path

import gi
gi.require_version("Gtk", "3.0")
gi.require_version("GtkLayerShell", "0.1")
from gi.repository import Gtk, Gdk, GLib, Pango, GtkLayerShell

HEX = re.compile(r"#[0-9a-fA-F]{6}").fullmatch
HOME = Path.home()


def chrome():
    p = configparser.ConfigParser()
    p.read(HOME / ".local/state/theme/fuzzel.ini")
    colors = p["colors"] if p.has_section("colors") else {}
    defaults = {"background": "1b1d1e", "text": "a7a8a3", "match": "fcef0c",
                "selection": "353738", "selection-text": "a7a8a3", "border": "fcef0c"}
    return {k: v if HEX(v := "#" + str(colors.get(k, default))[:6]) else "#" + default
            for k, default in defaults.items()}


def matches(item, query):
    # Ordered subsequence fuzzy matching, with multi-word metadata search.
    hay = (item["name"] + " " + item.get("meta", "")).casefold()
    for token in query.casefold().split():
        it = iter(hay)
        if not all(any(c == ch for c in it) for ch in token):
            return False
    return True


def label(text="", cls=None, wrap=False):
    w = Gtk.Label(label=text, xalign=0)
    if cls:
        w.get_style_context().add_class(cls)
    if wrap:
        w.set_line_wrap(True)
        w.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
        w.set_max_width_chars(25)
    else:
        w.set_ellipsize(Pango.EllipsizeMode.END)
    return w


class Picker:
    def __init__(self, backend, test=False):
        self.b = backend
        self.test = test
        self.current = backend["get_current_theme"]()
        self.entries = []
        self.visible = []
        self.busy = False
        self.inspect = False
        self.closed = False
        self.colors = chrome()
        self.window = Gtk.Window()
        self.window.set_title("Theme picker")
        self.window.set_decorated(False)
        self.window.set_resizable(False)
        self.window.set_default_size(650, 380)
        GtkLayerShell.init_for_window(self.window)
        GtkLayerShell.set_namespace(self.window, "theme-picker")
        GtkLayerShell.set_layer(self.window, GtkLayerShell.Layer.OVERLAY)
        GtkLayerShell.set_keyboard_mode(self.window, GtkLayerShell.KeyboardMode.EXCLUSIVE)
        # No anchors: centered layer-shell surface, not a tiled window.
        self.window.connect("destroy", self.destroy)
        self.window.connect("key-press-event", self.key)
        css = Gtk.CssProvider()
        c = self.colors
        css.load_from_data(("""
            * { font-family: "Iosevka Nerd Font Mono"; font-size: 16px; }
            window { background-color: %(background)s; color: %(text)s; border: 1px solid %(border)s; border-radius: 0; }
            entry { background: %(background)s; color: %(text)s; border: 1px solid %(selection)s; border-radius: 0; min-height: 25px; padding: 3px 7px; box-shadow: none; }
            entry:focus { border-color: %(match)s; }
            label { color: %(text)s; }
            .muted { opacity: 0.85; font-size: 13px; }
            .heading { color: %(match)s; font-size: 19px; font-weight: bold; }
            .detail { background: %(background)s; border-left: 1px solid %(selection)s; padding-left: 12px; }
            treeview.view { background: %(background)s; color: %(text)s; border: none; }
            treeview.view:selected { background: %(selection)s; color: %(selection-text)s; }
            treeview.view:selected:focus { background: %(selection)s; color: %(selection-text)s; }
            scrollbar { background: %(background)s; }
            scrollbar slider { background: %(selection)s; border-radius: 0; min-width: 3px; }
            separator { background: %(selection)s; min-height: 1px; }
        """ % c).encode())
        Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        root.set_border_width(8)
        self.window.add(root)
        self.search = Gtk.SearchEntry()
        self.search.set_placeholder_text("Search themes...")
        self.search.set_tooltip_text("Search themes by name, provider or mode")
        self.search.connect("changed", self.filter)
        self.search.connect("activate", lambda *_: self.apply())
        searchbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=7)
        searchbar.pack_start(label("Theme:", "heading"), False, False, 0)
        searchbar.pack_start(self.search, True, True, 0)
        root.pack_start(searchbar, False, False, 0)
        self.hint = label("", "muted")
        root.pack_start(self.hint, False, False, 0)
        root.pack_start(Gtk.Separator(), False, False, 0)
        body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=9)
        root.pack_start(body, True, True, 0)
        self.store = Gtk.ListStore(str, str)
        self.tree = Gtk.TreeView(model=self.store)
        self.tree.set_headers_visible(False)
        self.tree.set_enable_search(False)
        self.tree.set_fixed_height_mode(True)
        self.tree.set_can_focus(True)
        cell = Gtk.CellRendererText()
        cell.set_property("ellipsize", Pango.EllipsizeMode.END)
        cell.set_property("ypad", 5)
        column = Gtk.TreeViewColumn("Themes", cell, text=0)
        column.set_sizing(Gtk.TreeViewColumnSizing.FIXED)
        column.set_fixed_width(335)
        self.tree.append_column(column)
        self.selection = self.tree.get_selection()
        self.selection.connect("changed", self.preview)
        self.tree.connect("row-activated", lambda *_: self.apply())
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_size_request(335, 290)
        scroll.add(self.tree)
        body.pack_start(scroll, True, True, 0)
        detail = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        detail.get_style_context().add_class("detail")
        detail.set_size_request(265, -1)
        body.pack_start(detail, False, False, 0)
        self.title = label("", "heading", True)
        detail.pack_start(self.title, False, False, 0)
        self.mode = label("", "muted")
        detail.pack_start(self.mode, False, False, 0)
        self.swatches = Gtk.Label(xalign=0)
        detail.pack_start(self.swatches, False, False, 0)
        detail.pack_start(Gtk.Separator(), False, False, 0)
        self.metadata = label("", None, True)
        detail.pack_start(self.metadata, False, False, 0)
        self.more = label("", "muted", True)
        detail.pack_start(self.more, False, False, 0)
        self.reload()
        self.window.show_all()
        self.search.grab_focus()
        if test:
            GLib.timeout_add(1800, self.test_selection)
            GLib.timeout_add(4000, self.test_close)

    def reload(self):
        self.current = self.b["get_current_theme"]()
        self.entries = self.b["sort_picker_entries"](self.current, self.b["load_picker_entries"]())
        self.filter()

    def filter(self, *_):
        q = self.search.get_text()
        self.visible = ranked(self.entries, q, lambda x:x["name"].removeprefix("omarchy-"), lambda x:x.get("meta",""))
        self.store.clear()
        for item in self.visible:
            name = item["name"]
            self.store.append([("› " if name == self.current else "  ") + name.removeprefix("omarchy-"), name])
        self.hint.set_text(f"{len(self.visible)}/{len(self.entries)} themes  |  Enter Apply  Ctrl+I Info  Ctrl+R Sync  Ctrl+D Delete")
        if self.visible:
            self.select(0)
        else:
            self.preview()

    def select(self, i):
        if not self.visible:
            return
        path = Gtk.TreePath.new_from_indices([i % len(self.visible)])
        self.tree.set_cursor(path)
        self.tree.scroll_to_cell(path, None, False, 0, 0)

    def chosen(self):
        model, it = self.selection.get_selected()
        return model[it][1] if it is not None else None

    def preview(self, *_):
        name = self.chosen()
        item = next((x for x in self.visible if x["name"] == name), None)
        if item is None:
            self.title.set_text("No matching themes")
            self.mode.set_text("")
            self.swatches.set_text("")
            self.metadata.set_text("")
            self.more.set_text("")
            return
        meta = item.get("meta", "").split()
        mode = next((x for x in meta if x in ("dark", "light")), "unknown")
        self.title.set_text(name.removeprefix("omarchy-"))
        self.mode.set_text(mode + ("  ·  active" if name == self.current else ""))
        colors = [x for x in item.get("swatches", []) if isinstance(x, str) and HEX(x)]
        self.swatches.set_markup(" ".join(f'<span foreground="{x}" size="large">●</span>' for x in colors[:8]))
        data = {}
        try:
            path = self.b["get_theme_cache_path"](name)
            if path:
                data = json.loads(Path(path).read_text())
        except (OSError, ValueError):
            pass
        source = data.get("source") or {}
        self.metadata.set_text("Mode:    " + mode + "\nSource:  " + str(source.get("provider") or "Unknown") + "\nAuthor:  " + str(source.get("author") or "Unknown"))
        self.more.set_text("")
        if self.inspect:
            try:
                from . import picker_index
                p = picker_index.effective(name)
                palette = [p[f"base0{i:x}"] for i in range(16)]
                dots = lambda values: " ".join(f'<span foreground="{x}">●</span>' for x in values if HEX(x))
                values = "BG " + p["bg"] + "\nFG " + p["fg"] + "\nAccent " + p["accent"] + "\nSelection " + p["sel"]
                self.more.set_markup(html.escape(values) + "\n" + dots(palette[:8]) + "\n" + dots(palette[8:]))
            except Exception as e:
                self.more.set_text("Preview unavailable: " + str(e)[:100])

    def apply(self):
        name = self.chosen()
        if self.test or self.busy or not name or not self.b["get_theme_cache_path"](name):
            return
        try:
            self.b["spawn_theme_apply"](name)
        except Exception as e:
            self.hint.set_text("Apply failed: " + str(e)[:150])
            return
        self.window.destroy()

    def key(self, widget, event):
        key = event.keyval
        ctrl = bool(event.state & Gdk.ModifierType.CONTROL_MASK)
        if key == Gdk.KEY_Escape:
            self.window.destroy()
            return True
        if self.busy:
            return True
        if key in (Gdk.KEY_Up, Gdk.KEY_Down, Gdk.KEY_Page_Up, Gdk.KEY_Page_Down, Gdk.KEY_Tab, Gdk.KEY_ISO_Left_Tab):
            _, it = self.selection.get_selected()
            i = self.store.get_path(it).get_indices()[0] if it is not None else 0
            delta = {Gdk.KEY_Up:-1,Gdk.KEY_Down:1,Gdk.KEY_Page_Up:-7,Gdk.KEY_Page_Down:7,Gdk.KEY_Tab:1,Gdk.KEY_ISO_Left_Tab:-1}[key]
            self.select(i+delta)
            self.search.grab_focus()
            return True
        if key in (Gdk.KEY_Return, Gdk.KEY_KP_Enter):
            self.apply()
            return True
        if ctrl and key in (Gdk.KEY_i, Gdk.KEY_I):
            self.inspect = not self.inspect
            self.preview()
            return True
        if ctrl and key in (Gdk.KEY_r, Gdk.KEY_R):
            self.action("11")
            return True
        if ctrl and key in (Gdk.KEY_d, Gdk.KEY_D):
            if self.chosen() and not self.test:
                self.action("10")
            return True
        return False

    def action(self, code):
        if self.test or self.busy:
            return
        self.busy = True
        name = self.chosen() or ""
        self.hint.set_text("Synchronizing…" if code == "11" else "Deleting " + name + "…")
        self.search.set_sensitive(False)
        self.tree.set_sensitive(False)
        def work():
            env = dict(os.environ, ROFI_RETV=code, ROFI_INFO=name, ROFI_DATA="")
            try:
                p = subprocess.run([sys.executable, self.b["__file__"], name], env=env,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False)
                msg = next((line.split("\x1f",1)[1] for line in p.stdout.splitlines() if line.startswith("\x00message\x1f")), "")
                msg = html.unescape(re.sub("<[^>]*>", "", msg)) or ("Operation finished" if p.returncode == 0 else "Operation failed")
            except Exception as exc:
                msg = str(exc)
            GLib.idle_add(self.finished, msg[:250])
        threading.Thread(target=work, daemon=False).start()

    def finished(self, msg):
        if self.closed:
            return False
        self.busy = False
        self.reload()
        self.search.set_sensitive(True)
        self.tree.set_sensitive(True)
        self.search.grab_focus()
        self.hint.set_text(msg)
        return False

    def destroy(self, *_):
        self.closed = True
        Gtk.main_quit()

    def test_selection(self):
        assert len(self.entries) > 0
        self.search.set_text("aetheria")
        assert self.chosen() and "aetheria" in self.chosen()
        assert self.title.get_text() and self.metadata.get_text()
        self.search.set_text("")
        self.select(1)
        assert self.chosen() == self.visible[1]["name"]
        print("PASS: filter, selected-row preview, keyboard selection model", flush=True)
        self.select(0)
        self.inspect = True
        self.preview()
        assert "Accent" in self.more.get_text()
        self.inspect = False
        self.preview()
        print("PASS: effective palette inspection", flush=True)
        return False

    def test_close(self):
        self.window.destroy()
        return False


def run(backend, test=False):
    ok, _ = Gtk.init_check([])
    if not ok or not GtkLayerShell.is_supported():
        return None
    runtime = Path(os.environ.get("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}"))
    # The lock exists only for the lifetime of the picker process.
    with open(runtime / "theme-split-picker.lock", "a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        if not backend["load_picker_entries"]():
            return None  # existing Rofi fallback handles empty-cache recovery
        Picker(backend, test)
        Gtk.main()
    return 0
