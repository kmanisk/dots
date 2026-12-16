#!/usr/bin/env python3
"""Regression tests for local-only, serialized wallpaper cycling."""
import contextlib
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import Mock, patch

SCRIPT = Path(__file__).resolve().parents[1] / "dot_config/scripts/appearance/executable_theme-wallpaper"


class CycleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.a, self.b, self.copy = [self.root / n for n in ("a.png","b.png","copy.png")]
        self.a.write_bytes(b"first")
        self.b.write_bytes(b"other")
        self.copy.write_bytes(b"first")
        self.pointer = self.root / "current"
        self.pointer.write_text(str(self.a))
        self.state = self.root / "state"
        self.state.write_text(str(self.b.name))
        self.ns = runpy.run_path(str(SCRIPT))["cycle_local"].__globals__
        self.locked = False
        self.applied = []
        self.active = "demo"
        self.paths = [self.a,self.b]
        self.theme = {"name":"demo"}
        def apply(name, path, pos, total):
            self.assertTrue(self.locked)
            self.applied.append(path)
            self.pointer.write_text(str(path))
        @contextlib.contextmanager
        def lock():
            self.assertFalse(self.locked)
            self.locked = True
            try:
                yield
            finally:
                self.locked = False
        def cached(*args):
            self.assertTrue(self.locked)
            return self.paths
        self.fetch = Mock(side_effect=AssertionError("cycling must not fetch"))
        self.patcher = patch.dict(self.ns, {"CURRENT_WALLPAPER":self.pointer,
            "state_file":lambda n:self.state, "active_theme_name":lambda:self.active,
            "load_theme":lambda n:(n,self.theme), "cached_images":cached,
            "theme_apply_lock":lock,"apply":apply,"ensure_images":self.fetch})
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def cycle(self,cmd="next"):
        self.assertEqual(self.ns["cycle_local"]("demo",cmd),0)
        self.fetch.assert_not_called()

    def test_displayed_over_stale_state_and_wrap(self):
        self.cycle()
        self.cycle()
        self.cycle("prev")
        self.assertEqual(self.applied,[self.b,self.a,self.b])

    def test_zero_one_and_duplicate_only_noop(self):
        for paths in ([],[self.a],[self.a,self.a],[self.a,self.copy]):
            self.paths=paths
            for cmd in ("next","prev","random"):
                self.cycle(cmd)
        self.assertEqual(self.applied,[])

    def test_duplicate_alias_of_current_is_skipped(self):
        self.paths=[self.a,self.copy,self.b]
        self.pointer.write_text(str(self.copy))
        self.cycle()
        self.assertEqual(self.applied,[self.b])

    def test_random_never_current(self):
        for _ in range(8):
            self.cycle("random")
        self.assertEqual(self.applied,[self.b,self.a]*4)

    def test_solid_and_theme_change_noop(self):
        self.theme["assets"]={"background_mode":"solid"}
        self.cycle()
        self.theme={}
        self.active="different"
        self.cycle()
        self.assertEqual(self.applied,[])

    def test_equal_size_distinct_bytes_preserved(self):
        unique, aliases=self.ns["unique_images"]([self.a,self.b,self.copy])
        self.assertEqual(unique,[self.a,self.b])
        self.assertEqual(aliases[self.copy],self.a)

    def test_unknown_display_ignores_stale_state(self):
        self.pointer.write_text(str(self.root/"external.png"))
        self.cycle()
        self.assertEqual(self.applied,[self.a])

if __name__=="__main__":
    unittest.main(verbosity=2)
