#!/usr/bin/env bash
# Fresh Arch/CachyOS bootstrap. Run as the intended desktop user.
set -euo pipefail
repo=https://github.com/kmanisk/dots.git
profile=generic-linux
apply=0
hardware=0
while (($#)); do
    case "$1" in
        --profile) profile="${2:?missing profile}"; shift ;;
        --apply|-a) apply=1 ;;
        --hardware) hardware=1 ;;
        --help|-h) echo "Usage: ./install.sh [--profile generic-linux|generic-gaming|asus-tuf-f16] [--hardware] [--apply]"; exit 0 ;;
        *) echo "Unknown argument: $1" >&2; exit 2 ;;
    esac
    shift
done
[[ $profile = generic-linux || $profile = generic-gaming || $profile = asus-tuf-f16 ]] || { echo "Invalid profile" >&2; exit 2; }
[[ $hardware = 0 || $profile = asus-tuf-f16 ]] || { echo "--hardware requires asus-tuf-f16" >&2; exit 2; }
[[ $EUID != 0 && -f /etc/arch-release && $(uname -m) = x86_64 ]] || { echo "Run as a non-root Arch/CachyOS user." >&2; exit 1; }
# Never refresh just the package database (pacman -Sy). The base installation
# must already be fully upgraded; this bootstrap does not choose a kernel.
sudo pacman -S --needed git base-devel chezmoi age
export DOTS_MACHINE="$profile" DOTS_HARDWARE_SETUP="$hardware"
if [[ -e "${XDG_CONFIG_HOME:-$HOME/.config}/chezmoi/chezmoi.toml" ]]; then
    echo "Existing chezmoi configuration detected; preserving it. Review its machine/profile, then use chezmoi apply." >&2
    exit 0
fi
if ((apply)); then
    exec chezmoi init --apply "$repo"
fi
exec chezmoi init "$repo"
