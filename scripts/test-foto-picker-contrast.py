"""Regression coverage for native Foto theme picker focus colors."""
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
        result = foto_picker.selection_colors(colors)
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


if __name__ == "__main__":
    unittest.main()
