"""Original-resolution wallpaper policy; no resizing or re-encoding.

Legacy derivatives remain inert on disk for rollback. No new conversion workers.
"""
from pathlib import Path

ACTIVE = Path.home() / ".local/state/theme/wallpaper-render-active"

def choose(source):
    return str(source), None

def mark_active(path):
    """Clear the marker left by the former derivative renderer."""
    try:
        ACTIVE.unlink(missing_ok=True)
    except OSError:
        pass

def queue(task):
    """Compatibility no-op: original artwork needs no warm task."""
    return None
