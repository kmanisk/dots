#!/usr/bin/env bash
# Manifest-driven, additive reconciliation. Never remove packages or refresh
# only the sync database. AUR packages are built as the desktop user.
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
mode="${1:---check}"
shift
case "$mode" in --check|--apply) ;; *) echo "Usage: $0 --check|--apply LIST... --mixed LIST..." >&2; exit 2;; esac
declare -a official=() mixed=() requested=() absent=() repo_missing=() aur_missing=() unavailable=()
declare -A seen=() allow_aur=() installed=() repo=()
kind=official
for arg; do
    if [[ $arg = --mixed ]]; then kind=mixed; continue; fi
    [[ $arg =~ ^[a-z0-9-]+\.txt$ && -f "$root/packages/$arg" ]] || { echo "Invalid package manifest: $arg" >&2; exit 2; }
    while IFS= read -r line || [[ -n $line ]]; do
        line="${line%%#*}"
        read -r pkg extra <<< "$line"
        [[ -n ${pkg:-} ]] || continue
        [[ -z ${extra:-} && $pkg =~ ^[A-Za-z0-9@._+-]+$ ]] || { echo "Invalid package in $arg" >&2; exit 2; }
        if [[ $kind = mixed ]]; then allow_aur["$pkg"]=1; fi
        if [[ ! -v seen["$pkg"] ]]; then requested+=("$pkg"); seen["$pkg"]=1; fi
    done < "$root/packages/$arg"
done
(("${#requested[@]}" > 0)) || { echo "No packages selected" >&2; exit 2; }
# pacman -T reports unsatisfied dependency names with status 127.
missing_output=""
rc=0
missing_output=$(pacman -T "${requested[@]}") || rc=$?
[[ $rc = 0 || $rc = 127 ]] || { echo "pacman dependency check failed ($rc)" >&2; exit "$rc"; }
if [[ -n $missing_output ]]; then
    mapfile -t absent <<< "$missing_output"
fi
printf 'Declared requirements: %s; satisfied: %s; missing: %s\n' "${#requested[@]}" "$((${#requested[@]}-${#absent[@]}))" "${#absent[@]}"
(("${#absent[@]}" > 0)) || exit 0
sync_names="$(pacman -Slq)" || { echo "Cannot read package sync databases" >&2; exit 1; }
while IFS= read -r p; do [[ -z $p ]] || repo["$p"]=1; done <<< "$sync_names"
for pkg in "${absent[@]}"; do
    if [[ -v repo["$pkg"] ]]; then repo_missing+=("$pkg")
    elif [[ -v allow_aur["$pkg"] ]]; then aur_missing+=("$pkg")
    else unavailable+=("$pkg")
    fi
done
printf 'Missing repository packages: %s\n' "${repo_missing[*]:-(none)}"
printf 'Missing AUR candidates: %s\n' "${aur_missing[*]:-(none)}"
printf 'Unavailable required repository packages: %s\n' "${unavailable[*]:-(none)}"
[[ $mode = --apply ]] || exit 1
[[ $EUID != 0 && -f /etc/arch-release ]] || { echo "Run on Arch/CachyOS as non-root." >&2; exit 1; }
(("${#unavailable[@]}" == 0)) || { echo "Enable required repositories (e.g. multilib for gaming), or correct the manifest. No changes made." >&2; exit 1; }
helper=""
if (("${#aur_missing[@]}" > 0)); then
    for candidate in paru yay; do
        if command -v "$candidate" >/dev/null; then helper="$candidate"; break; fi
    done
    if [[ -z $helper ]]; then
        # CachyOS normally provides paru in its signed repositories.
        if [[ -v repo[paru] ]]; then
            repo_missing+=(paru)
            helper=paru
        else
            # Fresh Arch may not have a repository-provided AUR helper.
            # Require an actual terminal and explicit review before building.
            if ! ( : </dev/tty ) 2>/dev/null; then
                echo "AUR helper unavailable. Run interactively to review paru, or install a trusted helper first." >&2
                exit 1
            fi
            tmp=$(mktemp -d)
            trap 'rm -rf -- "$tmp"' EXIT
            git clone --depth 1 https://aur.archlinux.org/paru.git "$tmp/paru"
            printf '\nReview the following AUR PKGBUILD before approving its build.\n' >/dev/tty
            cat "$tmp/paru/PKGBUILD" >/dev/tty
            printf '\nBuild and install paru as your user? [y/N] ' >/dev/tty
            read -r answer </dev/tty
            case "$answer" in y|Y|yes|YES) ;; *) echo "AUR helper not approved; no build performed." >&2; exit 1;; esac
            sudo pacman -S --needed base-devel git
            (cd "$tmp/paru" && makepkg -si)
            command -v paru >/dev/null || { echo "paru installation incomplete" >&2; exit 1; }
            helper=paru
        fi
    fi
fi
flags=(--needed)
if [[ ${CHEZMOI_INSTALL_MODE:-interactive} = noninteractive ]]; then flags+=(--noconfirm); fi
if (("${#repo_missing[@]}" > 0)); then
    sudo pacman -S "${flags[@]}" -- "${repo_missing[@]}"
fi
if (("${#aur_missing[@]}" > 0)); then
    # Do not suppress the AUR helper's review prompts.
    "$helper" -S --needed -- "${aur_missing[@]}"
fi
pacman -T "${requested[@]}"
echo "Package closure satisfied."
