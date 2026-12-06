"""Exact-ID, recoverable palette deletion, serialized with theme application."""
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from . import picker_index, retired

def managed_source(path):
    result = subprocess.run(["chezmoi", "source-path", str(path)],
                            capture_output=True, text=True, timeout=5)
    if result.returncode:
        if "not managed" in result.stderr:
            return None
        raise RuntimeError(result.stderr.strip() or "Cannot resolve chezmoi source")
    source = Path(result.stdout.strip())
    if not source.is_file() or source.is_symlink():
        raise ValueError(f"Invalid managed source: {source}")
    return source

def atomic_write(path, content):
    fd, tmp = tempfile.mkstemp(prefix=".theme-delete-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(content)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def delete_theme(name):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
        raise ValueError("Invalid theme ID")
    home = Path.home()
    config = home / ".config/theme"
    state = home / ".local/state/theme"
    cache = home / ".cache/theme/themes"
    policy_path = config / "removed-palettes.json"
    c = picker_index.compiler()
    with c["theme_mutation_lock"]():
        index = json.loads(Path(picker_index.INDEX).read_text())
        names = {row["name"] for row in index["themes"]}
        if name not in names or not (cache / (name+".json")).is_file():
            raise ValueError("Selected theme is no longer installed")
        others = names - {name}
        if not others:
            raise ValueError("Cannot remove the last usable theme")
        # Identify exact canonical IDs; never strip a provider prefix.
        paths = []
        repositories = set()
        retained_repositories = set()
        for root in (config/"imported", config/"custom"):
            for path in root.rglob("*.json"):
                if path.is_symlink() or not path.is_file():
                    continue
                data = json.loads(path.read_text())
                repo = (data.get("source") or {}).get("repository")
                if (data.get("name") or path.stem) == name:
                    paths.append(path)
                    if repo and (data.get("source") or {}).get("provider") == "omarchy":
                        repositories.add(retired.repository_key(repo))
                elif repo:
                    retained_repositories.add(retired.repository_key(repo))
        upstream = config/"base46/lua/base46/themes"/(name+".lua")
        if not paths and not upstream.is_file():
            raise ValueError("No exact source found for selected theme")
        policy = retired.policy()
        policy.setdefault("version", 1)
        policy.setdefault("upstream_base46", [])
        policy.setdefault("omarchy_repositories", {})
        policy.setdefault("reasons", {})
        if upstream.is_file() and name not in policy["upstream_base46"]:
            policy["upstream_base46"].append(name)
        for repo in sorted(repositories-retained_repositories):
            key = name if name not in policy["omarchy_repositories"] else name+"-"+str(len(policy["omarchy_repositories"]))
            policy["omarchy_repositories"][key] = repo
        policy["reasons"][name] = "Deleted by user in theme picker"
        files = set(paths)
        for path in paths:
            source = managed_source(path)
            if source is not None:
                files.add(source)
        policy_source = managed_source(policy_path) if policy_path.is_file() else None
        if policy_source is None:
            raise RuntimeError("Retirement policy must be managed by chezmoi")
        files.update((policy_path, policy_source))
        if any(not f.is_file() or f.is_symlink() for f in files):
            raise ValueError("Theme source is missing or not a regular file")
        # Validate a fallback before touching any source. Existing theme-set lock
        # keeps queued applies from racing the removal.
        active = c["get_current_theme"]()
        fallback = None
        if active == name:
            choices = ["ash", "gruvchad", "default-dark"] + sorted(others)
            fallback = next((n for n in dict.fromkeys(choices)
                             if n in others and c["check_theme"](n, quiet=True)), None)
            if fallback is None:
                raise RuntimeError("No valid fallback theme")
            if c["apply_theme"](fallback) != 0 or c["get_current_theme"]() != fallback:
                raise RuntimeError("Fallback failed; theme was not removed")
        backup = Path(tempfile.mkdtemp(prefix="picker-delete-", dir=state))
        saved = {}
        for i, path in enumerate(sorted(files)):
            dest = backup/str(i)/path.name
            dest.parent.mkdir()
            shutil.copy2(path, dest)
            saved[path] = dest
        (backup/"receipt.json").write_text(json.dumps({"theme":name,"fallback":fallback,
            "files":{str(p):str(d) for p,d in saved.items()}},indent=2))
        try:
            payload = (json.dumps(policy, indent=2, sort_keys=True)+"\n").encode()
            atomic_write(policy_path, payload)
            atomic_write(policy_source, payload)
            for path in files-{policy_path,policy_source}:
                path.unlink()
            subprocess.run([str(home/".local/bin/theme-sync"),"--force"],check=True,timeout=45)
            final = json.loads(Path(picker_index.INDEX).read_text())
            final_names = {row["name"] for row in final["themes"]}
            if name in final_names or (cache/(name+".json")).exists() or not others <= final_names:
                raise RuntimeError("Recompile did not preserve the expected theme library")
        except Exception:
            for path,dest in saved.items():
                shutil.copy2(dest,path)
            subprocess.run([str(home/".local/bin/theme-sync"),"--force"],check=False,timeout=45)
            raise
        return fallback, backup
