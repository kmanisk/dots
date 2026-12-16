#!/usr/bin/env python3
"""Read-only synthetic process-picker regression tests (no real signals)."""
import importlib.machinery
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch, Mock

source = Path(__file__).resolve().parents[1] / "dot_config/scripts/desktop/executable_rofi-pkill"
loader = importlib.machinery.SourceFileLoader("picker", str(source))
spec = importlib.util.spec_from_loader(loader.name, loader)
p = importlib.util.module_from_spec(spec)
loader.exec_module(p)


def record(pid, parent, comm, args=None, cgroup="0::/user.slice/app.slice"):
    return (pid + 100, parent, comm, args or comm, cgroup, 1024)


def fixture():
    table = {
        81001: record(81001, 1, "steam"),
        81002: record(81002, 81001, "steamwebhelper", "steamwebhelper --type=renderer"),
        81003: record(81003, 81001, "steamwebhelper"),
        81004: record(81004, 81001, "chrome", "chrome --no-startup-window"),
        81005: record(81005, 81004, "chrome", "chrome --type=zygote"),
        81006: record(81006, 81005, "chrome", "chrome --type=renderer"),
        81007: record(81007, 1, "chrome", "chrome --headless"),
        81008: record(81008, 81007, "chrome", "chrome --type=renderer"),
        81009: record(81009, 1, "helium", "helium --no-startup-window"),
        81010: record(81010, 81009, "helium", "helium --type=renderer"),
        81011: record(81011, 1, "chrome", "chrome --type=renderer"),
        81012: record(81012, 1, "chrome_crashpad", "chrome_crashpad_handler"),
        81013: record(81013, 1, "python3", "python3 independent_a.py"),
        81014: record(81014, 1, "python3", "python3 independent_b.py"),
        81015: record(81015, 1, "veyl"),
        81016: record(81016, 81015, "chrome"),
        81017: record(81017, 1, "chrome"),
        81018: record(81018, 81017, "chrome", "chrome --type=renderer"),
        81019: record(81019, 81004, "xremap"),
        81020: record(81020, 1, "other-app", "other-app --type=worker"),
    }
    exe = {}
    for pid, info in table.items():
        comm = info[2]
        exe[pid] = "/usr/bin/" + comm
        if comm == "chrome":
            exe[pid] = "/mnt/Games/Other/Browsers/Chrome/app/current/chrome"
        if comm == "helium":
            exe[pid] = "/opt/helium-browser-bin/chrome"
    exe[81017] = exe[81018] = "/opt/another-chrome/chrome"
    tree = {"nodes": [
        {"app_id": "Steam", "pid": 81001, "name": "Steam"},
        {"app_id": "Steam", "pid": 81002, "name": "Store"},
    ]}
    return table, exe, tree


class PickerTests(unittest.TestCase):
    def test_background_and_groups(self):
        table, exe, tree = fixture()
        fg, bg = p.collect(tree, table, {}, exe.get)
        self.assertEqual(len(fg), 1)
        steam = next(iter(fg.values()))
        self.assertEqual(steam["wins"], 2)
        self.assertEqual(set(steam["pids"]), {81001, 81002, 81003})
        chrome = bg[("chrome", exe[81004])]
        self.assertEqual(set(chrome["pids"]), {81004, 81005, 81006})
        self.assertEqual(set(bg[("chrome", exe[81017])]["pids"]), {81017, 81018})
        self.assertEqual(set(bg[("helium", exe[81009])]["pids"]), {81009, 81010})
        self.assertEqual(len([g for g in bg.values() if g["label_key"] == "python3"]), 2)
        self.assertIn(("other-app", "pid:81020"), bg)
        listed = set().union(*(set(g["pids"]) for g in [*fg.values(), *bg.values()]))
        self.assertTrue({81007,81008,81011,81012,81015,81016,81019}.isdisjoint(listed))
        rows = p.build_rows(fg, bg, {})
        self.assertTrue(rows[0][0].startswith("Steam"))
        self.assertTrue(any(x[0].startswith("Google Chrome [BG]") for x in rows))
        self.assertTrue(any(x[0].startswith("Helium [BG]") for x in rows))

    def test_browser_window_canonical_group(self):
        table, exe, tree = fixture()
        tree["nodes"].append({"app_id": "google-chrome", "pid": 81006})
        fg, bg = p.collect(tree, table, {}, exe.get)
        self.assertEqual(set(fg[("chrome", exe[81004])]["pids"]), {81004,81005,81006})
        self.assertNotIn(("chrome", exe[81004]), bg)

    def test_pid_revalidation_and_protection(self):
        table, _, _ = fixture()
        data = {"pids": {81004:(table[81004][0],1024),
                         81005:(0,1024),
                         81019:(table[81019][0],1024),
                         81016:(table[81016][0],1024)}}
        with patch.object(p, "ps_table", return_value=table), \
             patch.object(p, "process_identity", side_effect=table.get), \
             patch.object(p.os, "pidfd_open", return_value=42), \
             patch.object(p.os, "close"), \
             patch.object(p.signal, "pidfd_send_signal") as send, \
             patch.object(p, "notify"):
            p.kill_group("test", "chrome", data, False)
            send.assert_called_once_with(42, p.signal.SIGTERM)

    def test_name_aliases(self):
        self.assertEqual(p.app_key("google-chrome-games"), "chrome")
        self.assertEqual(p.app_key("net.imput.helium"), "helium")
        self.assertEqual(p.executable_app("/opt/helium-browser-bin/chrome"), "helium")


if __name__ == "__main__":
    unittest.main()
