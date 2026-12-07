#!/usr/bin/env bash
# Read-only workstation closure check. Does not execute provisioning or restart anything.
set -uo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
umask 022
failed=0
if [[ $(chezmoi source-path) != "$root" ]]; then
    echo "Run this from the active chezmoi source repository." >&2
    exit 2
fi
printf '\n== Package requirements ==\n'
tmp=$(mktemp)
trap 'rm -f -- "$tmp"' EXIT
if chezmoi execute-template < "$root/run_onchange_before_00-reconcile-packages.sh.tmpl" > "$tmp"; then
    DOTS_PACKAGE_MODE=--check bash "$tmp" || failed=1
else
    failed=1
fi
printf '\n== Pinned user applications ==\n'
python3 "$root/scripts/reconcile-user-apps.py" || failed=1
printf '\n== Managed file drift (scripts excluded) ==\n'
if ! chezmoi status --exclude=scripts; then failed=1; fi
chezmoi verify --exclude=scripts || failed=1
printf '\n== Service residency ==\n'
if command -v system-residency-audit >/dev/null; then
    system-residency-audit || failed=1
fi
exit "$failed"
