"""Regression coverage for shared menu focus colors."""
import configparser
from pathlib import Path
import re
import runpy
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "dot_local/lib"))
from theme_engine import foto_picker, legibility


class SelectionContrast(unittest.TestCase):
    def verify(self, colors):
        result = legibility.selection_colors(colors)
        self.assertGreaterEqual(legibility.contrast(result["selection"], result["background"]), 3)
        for role in ("selection-text", "selection-match"):
            self.assertGreaterEqual(legibility.contrast(result[role], result["selection"]), 4.5)
        self.assertEqual(result, foto_picker.selection_colors(result))
        for key in colors.keys() - {"selection", "selection-text", "selection-match"}:
            self.assertEqual(colors[key], result[key])
        return result

    def test_monochrome_dark(self):
        self.verify({"background": "#121212", "selection": "#0d0d0d",
                     "selection-text": "#e0e0e0", "selection-match": "#626262"})

    def test_monochrome_light(self):
        self.verify({"background": "#fafafa", "selection": "#ffffff",
                     "selection-text": "#111111", "selection-match": "#777777"})

    def test_identical_colors(self):
        for bg in ("#000000", "#777777", "#ffffff"):
            self.verify({key: bg for key in ("background", "selection", "selection-text", "selection-match")})

    def test_preserves_readable_colors(self):
        colors = {"background": "#000000", "selection": "#666666",
                  "selection-text": "#ffffff", "selection-match": "#ffffff",
                  "text": "#cccccc", "accent": "#aabbcc"}
        self.assertEqual(colors, self.verify(colors))


    def test_compiled_menu_palettes(self):
        engine = runpy.run_path(
            str(ROOT / "dot_config/scripts/appearance/executable_theme-set"),
            run_name="__menu_test__",
        )
        names = engine["get_available_themes"]()
        if not names:
            self.skipTest("no installed theme library")
        templates = ROOT / "dot_config/theme/templates"
        pattern = re.compile(r"\{\{(\w+)\}\}")
        for name in names:
            with self.subTest(palette=name):
                resolved, data = engine["resolve_theme_data"](name)
                palette, _ = engine["normalize_palette"](data, resolved)
                def render(filename):
                    return pattern.sub(
                        lambda match: str(palette[match[1]]),
                        (templates / filename).read_text(),
                    )
                cp = configparser.ConfigParser()
                cp.read_string(render("fuzzel.ini"))
                colors = {k: "#" + v[:6] for k, v in cp["colors"].items()}
                self.assertEqual(colors, self.verify(colors))
                rofi = render("rofi.rasi")
                for prop, role in (("background", "selection"),
                                   ("foreground", "selection-text"),
                                   ("match", "selection-match")):
                    self.assertRegex(
                        rofi, rf"selected-{prop}:\s*{colors[role]};"
                    )

    def test_rofi_selection_overrides_use_shared_roles(self):
        for path in (ROOT / "dot_config/rofi").glob("*.rasi"):
            text = path.read_text()
            for block in re.findall(r"(?m)^element selected(?:\.normal)?\s*\{[^}]+\}", text):
                with self.subTest(layout=path.name):
                    self.assertRegex(block, r"background-color:\s*@selected-background;")
                    self.assertRegex(block, r"text-color:\s*@selected-foreground;")
            self.assertNotRegex(text, r"selected-background:\s*@accent;")


if __name__ == "__main__":
    unittest.main()
