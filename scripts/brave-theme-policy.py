#!/usr/bin/python3 -IS
"""Publish only the managed Brave theme seed; no caller-controlled paths."""
import os
import stat
import sys

POLICY = "/etc/brave/policies/managed/color.json"
PREFIX = b'{"BrowserThemeColor":"#'
SUFFIX = b'"}\n'
HEX = "0123456789abcdef"


def valid_seed(value, uppercase=False):
    return (isinstance(value, str) and len(value) == 6
            and all(ch in (HEX + "ABCDEF" if uppercase else HEX) for ch in value))


def valid_previous(old):
    # Canonical files are the usual path. Keep JSON validation for legacy
    # formatting, without importing the parser during every theme change.
    if (len(old) == len(PREFIX) + 6 + len(SUFFIX)
            and old.startswith(PREFIX) and old.endswith(SUFFIX)):
        return all(ch in b"0123456789abcdefABCDEF" for ch in old[len(PREFIX):-len(SUFFIX)])
    import json
    previous = json.loads(old)
    return (isinstance(previous, dict) and set(previous) == {"BrowserThemeColor"}
            and isinstance(previous["BrowserThemeColor"], str)
            and previous["BrowserThemeColor"].startswith("#")
            and valid_seed(previous["BrowserThemeColor"][1:], uppercase=True))


def main():
    if os.geteuid() != 0 or len(sys.argv) != 2 or not valid_seed(sys.argv[1]):
        raise ValueError("expected root and exactly six lowercase hex digits")
    parent = os.path.dirname(POLICY)
    directory = parent
    while True:
        info = os.lstat(directory)
        if not stat.S_ISDIR(info.st_mode) or (info.st_uid, info.st_gid) != (0, 0) or info.st_mode & 0o022:
            raise ValueError(f"unsafe policy directory: {directory}")
        if directory == "/":
            break
        directory = os.path.dirname(directory)
    content = PREFIX + sys.argv[1].encode("ascii") + SUFFIX
    try:
        info = os.lstat(POLICY)
    except FileNotFoundError:
        pass
    else:
        if not stat.S_ISREG(info.st_mode) or (info.st_uid, info.st_gid) != (0, 0) or stat.S_IMODE(info.st_mode) != 0o644:
            raise ValueError("refusing unsafe existing policy file")
        if info.st_size > 1024:
            raise ValueError("refusing oversized existing policy file")
        with open(POLICY, "rb") as source:
            old = source.read(1025)
        if old == content:
            print("unchanged")
            return
        if not valid_previous(old):
            raise ValueError("refusing to overwrite unrelated browser policy")
    # Same-directory exclusive creation, unpredictable name and atomic rename.
    # No caller-controlled names, symlink following or weaker write permissions.
    staged = os.path.join(parent, ".foto-color-" + os.urandom(16).hex())
    fd = os.open(staged, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, "wb") as output:
            os.fchmod(output.fileno(), 0o644)
            os.fchown(output.fileno(), 0, 0)
            output.write(content)
            output.flush()
            os.fsync(output.fileno())
        os.replace(staged, POLICY)
        print("changed")
    finally:
        try:
            os.unlink(staged)
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"foto-brave-theme-policy: {exc}", file=sys.stderr)
        sys.exit(1)
