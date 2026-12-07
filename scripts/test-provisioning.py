#!/usr/bin/env python3
"""Isolated clean-home profile and pinned release tests; no real provisioning hooks run."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess as sp
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ("generic-linux", "generic-gaming", "asus-tuf-f16")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-cache", type=Path, help="Directory containing the two verified upstream tarballs; otherwise skip binary extraction tests.")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="dots-provisioning-") as td:
        root = Path(td)
        src = root/"source"
        shutil.copytree(ROOT, src, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__", ".nes.json*"))
        sp.run(["git", "init", "-q", str(src)], check=True)
        for profile in PROFILES:
            d = root/profile
            home = d/"home"
            home.mkdir(parents=True)
            cfg = d/"chezmoi.toml"
            env = {"HOME": str(home), "USER": os.environ.get("USER", "test"), "LOGNAME": os.environ.get("USER", "test"), "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "DOTS_MACHINE": profile, "DOTS_HARDWARE_SETUP": "0", "XDG_CONFIG_HOME": str(home/".config"), "XDG_CACHE_HOME": str(home/".cache"), "XDG_DATA_HOME": str(home/".local/share"), "XDG_STATE_HOME": str(home/".local/state")}
            cmd = ["chezmoi", "-S", str(src), "-D", str(home), "-c", str(cfg), "--cache", str(root/"cache"), "--persistent-state", str(d/"state.db"), "--no-pager"]
            def run(*opts, **kwargs):
                return sp.run(cmd+list(opts), env=env, cwd=d, check=True, **kwargs)
            run("init", "--config-path", str(cfg), "--promptString", "Git name=Provision Test,Git email=provision@example.invalid")
            data = tomllib.loads(cfg.read_text())["data"]
            assert data["machine"] == profile and not data["provisionHardware"]
            for f in sorted(src.glob("run_*.tmpl")):
                rendered = run("execute-template", input=f.read_bytes(), stdout=sp.PIPE).stdout
                if rendered.strip():
                    sp.run(["bash", "-n"], input=rendered, check=True)
                else:
                    assert any(x in f.name for x in ("login", "kvmfr", "nodatacow")), f.name
            run("apply", "--exclude=scripts", "--force")
            run("verify", "--exclude=scripts")
            assert (home/".config/sway/machine-profile").read_text().strip() == profile
            laptop = profile == "asus-tuf-f16"
            assert ("mode 1920x1200@165Hz" in (home/".config/sway/config.d/10-display.conf").read_text()) == laptop
            assert ("bt-katana" in (home/".config/sway/config.d/60-autostart.conf").read_text()) == laptop
            assert (home/".config/systemd/user/bt-keyboard-reconnect.service").exists() == laptop
            assert (home/".config/systemd/user/asus-speaker-dsp.service").exists() == laptop
            assert ("ExecCondition=/usr/bin/test -w /dev/uinput" in (home/".config/systemd/user/xremap.service").read_text()) != laptop
            if laptop:
                # Render and syntax-check opt-in hardware hooks, never execute.
                cfg.write_text(cfg.read_text().replace("provisionHardware = false", "provisionHardware = true"))
                for f in sorted(src.glob("run_*.tmpl")):
                    if any(x in f.name for x in ("login", "kvmfr", "nodatacow")):
                        rendered = run("execute-template", input=f.read_bytes(), stdout=sp.PIPE).stdout
                        assert rendered.strip()
                        sp.run(["bash", "-n"], input=rendered, check=True)
            if profile == "generic-linux" and args.release_cache:
                cache = root/"release-cache"
                cache.mkdir()
                apps = tomllib.loads((src/"packages/user-apps.toml").read_text())["app"]
                for app in apps:
                    name = app["url"].rsplit("/", 1)[1]
                    shutil.copy2(args.release_cache/name, cache/name)
                helper = ["python3", str(src/"scripts/reconcile-user-apps.py"), "--cache-dir", str(cache)]
                sp.run(helper+["--apply"], env=env, check=True)
                targets = [home/m["target"] for a in apps for m in a["members"]]
                timestamps = [p.stat().st_mtime_ns for p in targets]
                sp.run(helper+["--apply"], env=env, check=True)
                assert timestamps == [p.stat().st_mtime_ns for p in targets]
                sp.run(helper, env=env, check=True)
                print("PASS pinned releases and idempotence", flush=True)
            print("PASS", profile, "initialization, script rendering, clean-home apply and verify", flush=True)
    print("All clean-home tests passed; real package, root and service activation excluded.")

if __name__ == "__main__":
    main()
