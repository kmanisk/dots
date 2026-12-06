"""Refresh shared matches only at existing wallpaper/palette maintenance boundaries."""
import os
from pathlib import Path
import subprocess
import sys


def refresh():
    """Best effort: retain the last atomic index on failure, never fail an import."""
    helper = Path.home()/".local/bin/theme-wallpaper-match"
    try:
        result = subprocess.run(
            ["nice", "-n", "15", str(helper), "--ensure"],
            check=False, timeout=120,
        )
        if result.returncode:
            print("Wallpaper index refresh deferred; previous valid matches retained.", file=sys.stderr)
        return result.returncode == 0
    except (OSError, subprocess.TimeoutExpired) as exc:
        print(f"Wallpaper index refresh deferred: {exc}", file=sys.stderr)
        return False
