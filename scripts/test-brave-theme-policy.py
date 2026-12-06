#!/usr/bin/env python3
"""Isolated user-side Brave adapter tests: no policy or browser mutation."""
import importlib.util
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

source = Path(__file__).resolve().parents[1] / "dot_local/lib/theme_engine/brave_policy.py"
spec = importlib.util.spec_from_file_location("brave_policy", source)
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


class AdapterTests(unittest.TestCase):
    def setUp(self):
        # Use real path constants and mock their existence check.
        self.exists = patch.object(Path, "is_file", return_value=True)
        self.exists.start()
        self.matches = patch.object(adapter, "policy_matches")
        self.matches = self.matches.start()
        self.addCleanup(patch.stopall)
        self.running = patch.object(adapter, "running_default_profile")
        self.running = self.running.start()
        self.run = patch.object(adapter.subprocess, "run")
        self.run = self.run.start()

    def test_same_color_no_process_scan_or_write(self):
        self.matches.return_value = True
        adapter.apply("#A1B2C3")
        self.matches.assert_called_once_with("a1b2c3")
        self.run.assert_not_called()
        self.running.assert_not_called()

    def test_changed_color_refreshes_only_running_browser(self):
        self.matches.side_effect = [False, True]
        self.run.return_value = subprocess.CompletedProcess([], 0, "changed\n", "")
        self.running.return_value = True
        adapter.apply("#35244e")
        self.assertEqual(self.run.call_count, 2)
        self.assertEqual(self.run.call_args_list[0].args[0],
                         ["/usr/bin/sudo", "-n", str(adapter.HELPER), "35244e"])
        self.assertEqual(self.run.call_args_list[1].args[0],
                         [str(adapter.LAUNCHER), "--ozone-platform=wayland",
                          "--refresh-platform-policy", "--no-startup-window"])

    def test_closed_browser_is_not_started(self):
        self.matches.side_effect = [False, True]
        self.run.return_value = subprocess.CompletedProcess([], 0, "changed\n", "")
        self.running.return_value = False
        adapter.apply("#35244e")
        self.assertEqual(self.run.call_count, 1)

    def test_invalid_color_is_not_written(self):
        adapter.apply("#invalid")
        self.run.assert_not_called()

    def test_bad_readback_does_not_refresh(self):
        self.matches.return_value = False
        self.run.return_value = subprocess.CompletedProcess([], 0, "changed\n", "")
        adapter.apply("#35244e")
        self.assertEqual(self.run.call_count, 1)
        self.running.assert_not_called()


if __name__ == "__main__":
    unittest.main()
