"""Retired palette sources: prevent automatic reinstallation, not picker filtering."""
import json
from pathlib import Path

def policy():
    path = Path.home() / ".config/theme/removed-palettes.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("version") == 1:
            return data
    except FileNotFoundError:
        pass
    return {}

def repository_key(url):
    return str(url or "").rstrip("/").removesuffix(".git").lower()

def retired_repositories():
    return {repository_key(url) for url in policy().get("omarchy_repositories", {}).values()}
