"""One-shot Brave Origin managed color update, with no resident process."""
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

POLICY = Path("/etc/brave/policies/managed/color.json")
HELPER = Path("/usr/local/libexec/foto-brave-theme-policy")
LAUNCHER = Path("/usr/bin/brave-origin")
BINARY = "/opt/brave-origin-bin/brave"


def policy_matches(seed):
    try:
        info = POLICY.lstat()
        if not stat.S_ISREG(info.st_mode) or (info.st_uid, info.st_gid) != (0, 0) or stat.S_IMODE(info.st_mode) != 0o644:
            return False
        expected = json.dumps({"BrowserThemeColor": "#" + seed}, separators=(",", ":")) + "\n"
        return POLICY.read_text() == expected
    except OSError:
        return False


def running_default_profile():
    # Do not launch a new browser just to refresh a policy. Custom isolated
    # profiles are not targeted by a default-profile command.
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit():
            continue
        try:
            if proc.stat().st_uid != os.getuid() or os.readlink(proc / "exe") != BINARY:
                continue
            args = (proc / "cmdline").read_bytes().split(b"\0")
            if any(a.startswith((b"--type=", b"--user-data-dir=")) for a in args):
                continue
            if b"--user-data-dir" in args:
                continue
            return True
        except OSError:
            continue
    return False


def apply(seed_color):
    """Called under theme-set's existing lock, after successful promotion."""
    if not LAUNCHER.is_file() or not HELPER.is_file():
        return
    seed = seed_color.removeprefix("#").lower()
    if not re.fullmatch(r"[0-9a-f]{6}", seed):
        print("[WARN] Brave: invalid theme seed", file=sys.stderr)
        return
    if policy_matches(seed):
        return
    try:
        result = subprocess.run(
            ["/usr/bin/sudo", "-n", str(HELPER), seed],
            capture_output=True, text=True, timeout=3, check=True,
        )
        if not policy_matches(seed):
            raise RuntimeError("policy readback mismatch")
        if result.stdout.strip() == "changed" and running_default_profile():
            subprocess.run(
                [str(LAUNCHER), "--ozone-platform=wayland",
                 "--refresh-platform-policy", "--no-startup-window"],
                capture_output=True, text=True, timeout=5, check=True,
            )
    except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
        print(f"[WARN] Brave palette: {exc}", file=sys.stderr)
