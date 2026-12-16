#!/usr/bin/env python3
"""Isolated checks of own-only wallpaper resolution and recoverable picker deletion."""
import contextlib
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dot_local/lib"))
from theme_engine import theme_delete, wallpaper_policy, wallpaper_match, wallpaper_maintenance


class RetirementTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.config = self.home / ".config/theme"
        self.state = self.home / ".local/state/theme"
        self.cache = self.home / ".cache/theme/themes"
        self.root = self.home / ".local/share/theme/wallpapers/upstream"
        self.name = "retired-test"
        self.owner = self.root / self.name
        self.other = self.root / "keep-test"
        for p in (self.config/"imported", self.config/"custom", self.state/"wallpaper",
                  self.cache, self.owner, self.other):
            p.mkdir(parents=True)
        for p, n in ((self.owner, self.name),(self.other,"keep-test")):
            (p/"manifest.json").write_text(json.dumps({"theme":n}))
            (p/"original.png").write_bytes(b"test wallpaper")
        self.selection = self.state/"wallpaper"/self.name
        self.selection.write_text("upstream/retired-test/original.png")
        self.source = self.config/"custom"/(self.name+".json")
        self.data = {"name":self.name,"source":{"provider":"omarchy","repository":"https://github.com/example/retired-test"},"assets":{"wallpapers":["backgrounds/original.png"]}}
        self.source.write_text(json.dumps(self.data))
        (self.cache/(self.name+".json")).write_text(json.dumps(self.data))
        (self.cache/"keep-test.json").write_text(json.dumps({"name":"keep-test"}))
        self.policy = self.config/"removed-palettes.json"
        self.policy.write_text('{"version":1,"reasons":{}}')
        self.canonical = self.home/"managed"
        self.canonical.mkdir()
        for p in (self.source,self.policy):
            (self.canonical/p.name).write_bytes(p.read_bytes())
        self.index = self.home/"index.json"
        self.write_index([self.name,"keep-test"])
        self.pointer = self.home/".config/current_wallpaper"
        self.pointer.write_text(str(self.other/"original.png"))

    def write_index(self,names):
        self.index.write_text(json.dumps({"themes":[{"name":n} for n in names]}))

    def delete(self):
        c={"theme_mutation_lock":contextlib.nullcontext,"get_current_theme":lambda:"keep-test"}
        def sync(*args,**kwargs):
            if self.source.exists():
                (self.cache/(self.name+".json")).write_text(json.dumps(self.data))
                self.write_index([self.name,"keep-test"])
            else:
                (self.cache/(self.name+".json")).unlink(missing_ok=True)
                self.write_index(["keep-test"])
            return subprocess.CompletedProcess(args,0)
        with patch.object(Path,"home",return_value=self.home), \
             patch.object(theme_delete.picker_index,"INDEX",str(self.index)), \
             patch.object(theme_delete.picker_index,"compiler",return_value=c), \
             patch.object(theme_delete,"managed_source",side_effect=lambda p:self.canonical/p.name), \
             patch.object(theme_delete.retired,"policy",side_effect=lambda:json.loads(self.policy.read_text())), \
             patch.object(theme_delete.subprocess,"run",side_effect=sync):
            return theme_delete.delete_theme(self.name)

    def test_own_only(self):
        info=wallpaper_policy.resolve_omarchy_wallpaper_source_info(self.name,self.data,self.cache)
        self.assertEqual(info["source_name"],self.name)
        for d in ({"name":"keep-test"}, dict(self.data,assets={"background_mode":"solid","wallpapers":["backgrounds/original.png"]})):
            self.assertEqual(wallpaper_policy.resolve_omarchy_wallpaper_source_info(d["name"],d,self.cache)["kind"],"none")
        self.assertEqual(wallpaper_match.images(self.data),[])
        self.assertEqual(wallpaper_match.read_index(),{})
        self.assertTrue(wallpaper_maintenance.refresh())

    def test_delete_owns_wallpaper_and_state(self):
        fallback, backup=self.delete()
        self.assertIsNone(fallback)
        self.assertFalse(self.owner.exists())
        self.assertFalse(self.selection.exists())
        self.assertFalse(self.source.exists())
        self.assertTrue((self.other/"original.png").is_file())
        self.assertEqual(self.pointer.read_text(),str(self.other/"original.png"))
        saved=json.loads((backup/"receipt.json").read_text())["wallpapers"]
        self.assertTrue((Path(saved[str(self.owner)])/"original.png").is_file())
        self.assertTrue(Path(saved[str(self.selection)]).is_file())

    def test_busy_fetch_rolls_back(self):
        with (self.owner/".fetch.lock").open("a") as lock:
            fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            with self.assertRaises(BlockingIOError):
                self.delete()
        self.assertTrue(self.source.is_file())
        self.assertTrue((self.canonical/self.source.name).is_file())
        self.assertTrue(self.owner.is_dir())
        self.assertTrue(self.selection.is_file())
        self.assertTrue((self.cache/(self.name+".json")).is_file())
        self.assertEqual(json.loads(self.policy.read_text())["reasons"],{})

    def test_display_pointer_guard(self):
        self.pointer.write_text(str(self.owner/"original.png"))
        with self.assertRaises(RuntimeError):
            self.delete()
        self.assertTrue(self.source.is_file())

    def test_explicit_reference_guard(self):
        (self.cache/"keep-test.json").write_text(json.dumps({"assets":{"wallpaper":str(self.owner/"original.png")}}))
        with self.assertRaises(RuntimeError):
            self.delete()
        self.assertTrue(self.source.is_file())

    def test_wrong_manifest_owner(self):
        (self.owner/"manifest.json").write_text('{"theme":"keep-test"}')
        with self.assertRaises(ValueError):
            self.delete()
        self.assertTrue(self.source.is_file())

    def test_symlink_guard(self):
        import shutil
        shutil.rmtree(self.owner)
        self.owner.symlink_to(self.other,target_is_directory=True)
        with self.assertRaises(ValueError):
            self.delete()
        self.assertTrue((self.other/"original.png").is_file())

if __name__=="__main__":
    unittest.main(verbosity=2)
