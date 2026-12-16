import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).with_name("dedupe.py")
if not path.is_file():
    path = Path(__file__).resolve().parents[1] / "dot_local/lib/theme_engine/dedupe.py"
spec = importlib.util.spec_from_file_location("dedupe", path)
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)

def theme(mode, provider, shade, tags=()):
    return {"type": mode, "source": {"provider": provider, "tags": list(tags)},
            "base_16": {k: "#%02x%02x%02x" % (shade, shade, shade) for k in d.BASE16_KEYS}}

class FamilyTests(unittest.TestCase):
    def test_flexoki_one_per_polarity(self):
        themes = {"flex-light": theme("light","base46",255),
                  "flexoki-light": theme("light","base46",190),
                  "omarchy-flexoki-light": theme("light","custom",100),
                  "flexoki": theme("dark","base46",10),
                  "flexoki-dark": theme("dark","omarchy",80)}
        result = d.choose_survivors(themes)
        self.assertEqual({k:v["survivor"] for k,v in result.items()},
                         {"flex-light":"omarchy-flexoki-light",
                          "flexoki-light":"omarchy-flexoki-light",
                          "flexoki":"flexoki-dark"})
    def test_active_survives(self):
        t={"flex-light":theme("light","base46",255),
           "omarchy-flexoki-light":theme("light","custom",100)}
        self.assertEqual(d.choose_survivors(t,"flex-light")["omarchy-flexoki-light"]["survivor"],"flex-light")
    def test_separate_polarity(self):
        t={"nord":theme("dark","base46",20),"onenord_light":theme("light","base46",20)}
        self.assertEqual(d.choose_survivors(t),{})
    def test_unrelated_retained(self):
        t={"coffee-latte":theme("light","custom",200),
           "milkmatcha-light":theme("light","custom",201),
           "phosphor-red":theme("dark","custom",20),
           "phosphor-blue":theme("dark","custom",21)}
        self.assertEqual(d.choose_survivors(t),{})
    def test_explicit_variants(self):
        for a,b in [("catppuccin-frappe","omarchy-catppuccin"),("gruvbox-material","omarchy-gruvbox"),("ayu-mirage","ayu_dark"),("github-dark-dimmed","github_dark"),("solarized_osaka","solarized"),("kanagawa-dragon","omarchy-kanagawa")]:
            self.assertEqual(d.family_key(a),d.family_key(b))
    def test_color_only_named_family(self):
        t={"flexoki":theme("dark","external",10,["color-only"]),
           "flexoki-dark":theme("dark","omarchy",200)}
        self.assertEqual(d.choose_survivors(t)["flexoki"]["survivor"],"flexoki-dark")

if __name__=="__main__":
    unittest.main()
