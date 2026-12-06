#!/usr/bin/python3
"""Bounded Btrfs root allocation headroom maintenance; no resident process."""
import argparse
import fcntl
import os
import re
import subprocess
import sys

GIB = 1024**3
ENV = dict(os.environ, LC_ALL="C")
BTRFS = "/usr/bin/btrfs"


def run(*args):
    return subprocess.check_output(args, text=True, env=ENV).strip()


def parse_usage(text):
    def field(pattern):
        match = re.search(pattern, text, re.M)
        if not match:
            raise ValueError("missing allocation metric: " + pattern)
        return int(match.group(1))
    unallocated = field(r"^\s*Device unallocated:\s*(\d+)")
    free = field(r"^\s*Free \(statfs, df\):\s*(\d+)")
    metadata = re.findall(r"^Metadata,[^:]+:\s*Size:(\d+), Used:(\d+)", text, re.M)
    if len(metadata) != 1:
        raise ValueError("expected one metadata profile")
    size, used = map(int, metadata[0])
    if not 0 <= used <= size or not size:
        raise ValueError("invalid metadata usage")
    return unallocated, free, size, used


def decision(unallocated, free, size, used, load):
    if free < 8 * GIB:
        return "low-free"
    if unallocated >= 4 * GIB or (unallocated >= 2 * GIB and used * 100 < size * 75):
        return "healthy"
    if load >= 4 and unallocated >= GIB:
        return "busy"
    return "balance"


def usage():
    return parse_usage(run(BTRFS, "filesystem", "usage", "-b", "/"))


def report(metrics):
    u, f, s, m = metrics
    print(f"unallocated={u/GIB:.2f}GiB statfs_free={f/GIB:.2f}GiB metadata={m/s:.1%}", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true")
    p.add_argument("--from-snapper", action="store_true")
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    if a.self_test:
        assert parse_usage("Device unallocated: 2147483648\nFree (statfs, df): 32212254720\nMetadata,DUP: Size:4294967296, Used:3221225472 (75%)") == (2*GIB,30*GIB,4*GIB,3*GIB)
        assert decision(4*GIB,30*GIB,4*GIB,3*GIB,0) == "healthy"
        assert decision(2*GIB,30*GIB,4*GIB,2*GIB,0) == "healthy"
        assert decision(2*GIB,30*GIB,4*GIB,3*GIB,0) == "balance"
        assert decision(GIB,7*GIB,4*GIB,3*GIB,0) == "low-free"
        assert decision(2*GIB,30*GIB,4*GIB,3*GIB,5) == "busy"
        assert decision(0,30*GIB,4*GIB,3*GIB,5) == "balance"
        print("PASS: parser and six threshold cases")
        return 0
    if a.from_snapper and os.environ.get("SERVICE_RESULT") != "success":
        print("skip: Snapper did not finish successfully")
        return 0
    if run("/usr/bin/findmnt", "-n", "-o", "FSTYPE", "--target", "/") != "btrfs":
        return 0
    metrics = usage()
    action = decision(*metrics, os.getloadavg()[0])
    report(metrics)
    print("decision=" + action, flush=True)
    if a.check or action != "balance":
        if action == "low-free":
            print("warning: less than 8 GiB statfs free; reclaim files first", file=sys.stderr)
        return 0
    if os.geteuid() != 0:
        raise PermissionError("balance requires root")
    with open("/run/btrfs-headroom-guard.lock", "a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        if not run(BTRFS, "balance", "status", "/").startswith("No balance found"):
            print("skip: another balance exists")
            return 0
        metrics = usage()
        if decision(*metrics, os.getloadavg()[0]) != "balance":
            return 0
        # Only low-utilization data chunks; do not touch metadata profiles or full balance.
        subprocess.run([BTRFS, "balance", "start", "-dusage=30,limit=3", "/"], env=ENV, check=True)
        after = usage()
        report(after)
        if after[0] < GIB and after[3]*100 >= after[2]*80:
            print("warning: allocation headroom still critical; inspect manually", file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"btrfs-headroom-guard: {exc}", file=sys.stderr)
        sys.exit(1)
