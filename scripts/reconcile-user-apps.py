#!/usr/bin/env python3
"""Checksum-pinned user-local release restoration. No upstream installer execution."""
import argparse
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tarfile
import tempfile
import tomllib
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apply", action="store_true")
    p.add_argument("--cache-dir", type=Path, default=Path.home()/".cache/dots/releases")
    args = p.parse_args()
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise SystemExit("Pinned user apps support Linux x86_64 only.")
    home = Path.home()
    apps = tomllib.loads((ROOT/"packages/user-apps.toml").read_text())["app"]
    failed = False
    for app in apps:
        pending = []
        for member in app["members"]:
            target = home/member["target"]
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise SystemExit(f"Refusing unexpected target: {target}")
            if target.exists():
                if digest(target) != member["sha256"]:
                    if member.get("mutable", False) and int(member["mode"], 8) & 0o111 == 0:
                        print(f"CUSTOM {target}: non-executable local asset preserved.")
                    else:
                        print(f"DRIFT {target}: existing version differs; preserved.")
                        failed = True
                else:
                    print(f"OK {target}")
            else:
                pending.append(member)
                print(f"MISSING {target}")
        if not pending:
            continue
        if not args.apply:
            failed = True
            continue
        args.cache_dir.mkdir(parents=True, exist_ok=True)
        archive = args.cache_dir/Path(urlparse(app["url"]).path).name
        if not archive.exists():
            with tempfile.NamedTemporaryFile(dir=args.cache_dir, delete=False) as tmp:
                tmp_path = Path(tmp.name)
            try:
                subprocess.run(["curl", "--proto", "=https", "--tlsv1.2", "-fLsS", "--max-time", "180", "-o", str(tmp_path), app["url"]], check=True)
                if digest(tmp_path) != app["sha256"]:
                    raise ValueError("Release archive checksum mismatch")
                os.replace(tmp_path, archive)
            finally:
                tmp_path.unlink(missing_ok=True)
        if digest(archive) != app["sha256"]:
            raise SystemExit(f"Checksum mismatch: {archive}; no installation.")
        with tempfile.TemporaryDirectory(prefix="dots-app-") as td, tarfile.open(archive, "r:gz") as tar:
            staged = []
            for i, member in enumerate(pending):
                entry = tar.getmember(member["path"])
                if not entry.isfile() or entry.size > 256*1024*1024:
                    raise SystemExit(f"Unsafe archive member: {entry.name}")
                temp = Path(td)/str(i)
                with tar.extractfile(entry) as f, temp.open("wb") as out:
                    shutil.copyfileobj(f, out)
                if digest(temp) != member["sha256"]:
                    raise SystemExit(f"Member checksum mismatch: {entry.name}")
                staged.append((temp, member))
            for temp, member in staged:
                target = home/member["target"]
                target.parent.mkdir(parents=True, exist_ok=True)
                if not target.parent.resolve().is_relative_to(home.resolve()):
                    raise SystemExit(f"Refusing target outside home: {target}")
                # Publish atomically, without replacing an unexpected concurrent install.
                with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as out:
                    staged_path = Path(out.name)
                    try:
                        with temp.open("rb") as f:
                            shutil.copyfileobj(f, out)
                        out.flush()
                        os.fsync(out.fileno())
                        staged_path.chmod(int(member["mode"], 8))
                        os.link(staged_path, target)
                    finally:
                        staged_path.unlink(missing_ok=True)
                print(f"Installed {app['name']} {app['version']}: {target}")
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
