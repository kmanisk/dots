"""Compatibility hook: shared wallpaper maintenance is retired."""


def refresh():
    """No profiling, subprocess, download or cache rebuild."""
    return True
