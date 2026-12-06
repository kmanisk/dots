# System Reproducibility & Provisioning Guide

## 2026-12-06 source/live reconciliation

Audited the current workstation against the working chezmoi source, not just Git HEAD. Run the status check with a normal deployment umask (`umask 022; chezmoi status`); the remote agent's restrictive 077 umask otherwise creates misleading mode drift. Initial normal-umask file/symlink count was 121; final full status was empty. Backups, pre-existing staged/unstaged patches, and audit receipts are under `~/.local/state/chezmoi-reconcile.vE3dCR/`. The original staged patch remained unchanged. Do not treat a clean target status as a clean or publish-ready Git tree.

The documentation guard also had an intermittent false failure on large path lists: grep -q could close a pipe early, causing printf to return SIGPIPE under pipefail. Its exact and regex membership checks now use here-strings. The full manifest passed 12/12 runs, and removal of the required changelog still fails.

Portable preview paths were normalized in 80 palette sources; 150 live palette files reconciled without changing their colors. Another 37 hardcoded-home sources became templates with byte-identical rendering on this host. Bootstrap points at kmanisk/dots and derives the age identity path from HOME. The active application preferences were captured, including balanced speaker voicing, Cava, btop, Concord, Neovim, Qt, GTK2, xsettingsd, Zed, vibrance and Thunar. Concord and the existing private XFCE directory retain restrictive permissions. Runtime-generated selections can drift again during ordinary use; reconcile intentionally rather than overwriting an active session.

Game-save backups and incomplete theme-import scratch files remain local and are excluded from publication; source-only historical keyboard notes, the optional uninstalled cursor builder and Elden Ring build source are not deployed. The Anger Foot desktop entry is conditional on the game executable being present. The empty Epic registry and Bloodborne relative config symlink are represented explicitly. No service restart, package install, game launch, VM action, or full apply was performed.

The presentation-shortcut retirement already has its own verified entry in Sway documentation and the system changelog. Its persistent source/live file matched; only eDP-1 was present and workspace 2 was focused there. See also the GTK4 and xremap reconciliation entries in their owning documents.
**2026-12-02 audit:** Provisioning guide, not proof every manifest entry is installed. Live source is working kmanisk/dots repository. Foto is current managed launcher, Foot primary terminal; Alacritty and AeroFTP were removed from package manifests after live absence verification; no package transaction performed. No provisioning commands executed.

This document specifies the exact environment requirements, hardware assumptions, storage layout, package reconciliation pipeline, and recovery procedures required to reproduce this system deterministically from a fresh Arch Linux / CachyOS installation.

---

## 1. Target Hardware & Kernel Specifications

The primary profile (`asus-tuf-f16`) targets the following hardware configuration:

* **Chassis / Model:** ASUS TUF Gaming F16 (FX608J)
* **Processor (CPU):** Intel Core i5-13450HX (6 Performance cores / 12 threads + 4 Efficient cores / 4 threads = 16 total threads)
  - Launch scripts isolate latency-critical titles (e.g. CS2) specifically to P-cores 0–11 via `taskset -c 0-11`.
* **Integrated GPU (iGPU):** Intel Raptor Lake-S UHD Graphics (`LIBVA_DRIVER_NAME=iHD`, `intel-media-driver`, `vulkan-intel`)
* **Discrete GPU (dGPU):** NVIDIA GeForce RTX 5050 Mobile (GB207M Blackwell, 8GB GDDR6, `nvidia-open-dkms`)
* **Display Panel:** Internal eDP-1 1920×1200 @ 165Hz (native aspect ratio 16:10, adaptive sync / VRR disabled, output-level tearing disabled to mitigate observed edge artifacts (2026-11-27))
* **Operating System:** CachyOS rolling (x86-64-v3, BORE scheduler) or vanilla Arch Linux

---

## 2. Storage & Filesystem Architecture

### A. Root & Home Layout (Btrfs)
* Root (`/`) and home (`/home`) reside on high-speed NVMe storage formatted as **Btrfs**.
* Periodic TRIM is active via `fstrim.timer`.
* Btrfs periodic snapshot cleanup is handled via `snapper-cleanup.timer`.

### B. Machine-Specific Invariant: `/mnt/Games`
* **Non-negotiable machine requirement:** Dedicated partition mounted at `/mnt/Games`; verified filesystem is NTFS3, as is `/mnt/windows`.
* **Distinction:**
  - **Required for this specific gaming machine:** Paths in launcher scripts (`eldenring-run`, `cs2-launch`, Steam libraries) assume `/mnt/Games/SteamLibrary`.
  - **NOT required for chezmoi itself:** Chezmoi dotfile management operates independently of `/mnt/Games`, but games and Proton prefixes will fail to resolve if the mount is absent.
* **No-CoW:** The current Games NTFS3 volume does not use Btrfs CoW attributes. Apply no attribute changes based on historical Btrfs-only guidance. Verify filesystem and mount options before provisioning.

### Restore the Veyl build cache after boot

The canonical compilation target is a temporary bind mount of
`/mnt/Games/Development/BuildCache/veyl` at `~/Projects/veyl/target`.
After a reboot, restore it on demand before the first guarded build.
Run the following in Bash as the workstation operator. If the mount is
already correct, it only verifies the mount. Close any unguarded Cargo
builds that use this target before running it.

```bash
(
    set -eu
    state="$HOME/.local/share/veyl-development"
    target="$HOME/Projects/veyl/target"
    backing=/mnt/Games/Development/BuildCache/veyl
    exec 9<>"$state/guarded-cargo.lock"
    flock -n 9
    test "$(findmnt -rn -T "$backing" -o TARGET,FSTYPE,UUID,FSROOT)" = \
        '/mnt/Games ntfs3 26D298A8D2987DAD /'
    test -d "$backing" && test -d "$target"
    if ! mountpoint -q "$target"; then
        sudo mount --bind "$backing" "$target"
    fi
    test "$target" -ef "$backing"
    findmnt -n -T "$target" -o TARGET,FSTYPE,UUID,FSROOT
)
```

Expect NTFS3, UUID `26D298A8D2987DAD` and filesystem root
`/Development/BuildCache/veyl`. If the checks fail, stop and inspect
the mounts before retrying. Use `tests/guarded_cargo.py` for builds.
It validates the configured bind identity and free space again under
the shared lock. This procedure adds no boot dependency or service.

---

## On-demand recovery checks and encrypted backups (2026-11-27)

`system-recovery check` reports storage, Snapper configs, dirty chezmoi count, Sway health and service lifecycle audit. `system-recovery backup DIRECTORY [AGE_RECIPIENT]` archives the complete source tree including Git metadata and uncommitted changes, encrypts with age (interactive passphrase if no recipient), and prints SHA-256. Select an existing writable destination outside the source. `system-recovery verify ARCHIVE [AGE_IDENTITY_FILE]` decrypts and checks tar readability. To recover, decrypt into an empty staging directory using age -d ARCHIVE | tar -xf - -C STAGING_DIRECTORY (add -i IDENTITY for recipient encryption); inspect extracted source before restoring files or applying chezmoi. Keep the recovery identity/passphrase separately. This is a dotfiles backup, not a full system/home backup; local Snapper is not off-device protection. Live check and real fixture encryption/decryption with byte-exact extraction passed. No actual personal backup exported; user must choose off-device destination. No timer, service or automatic deletion.

## 3. Filesystem & Snapshot Prerequisites (Snapper)

The chezmoi package reconciliation hook (`run_onchange_linux-00-reconcile-packages.sh.tmpl`) is designed to create a safety snapshot before modifying system packages:

```bash
sudo snapper -c root create -d "chezmoi package reconciliation" -t pre
```

### Detection vs. Automatic Creation
* **Safety Invariant:** The reconciliation hook checks whether the root Snapper configuration exists via:
  ```bash
  command -v snapper >/dev/null 2>&1 && sudo snapper list-configs 2>/dev/null | grep -qw root
  ```
  If `root` does not exist, the hook skips snapshot creation gracefully without failing the package installation.
* **Manual Setup Prerequisite (Only if Snapper was not pre-configured during OS install):**
  ```bash
  sudo snapper -c root create-config /
  sudo systemctl enable --now snapper-cleanup.timer
  ```
  Do NOT blindly run `create-config` if your distribution installer (e.g. CachyOS installer) has already created a Snapper root configuration or subvolume layout.

---

## 4. GPU Power Management & Offloading Strategy

* **Desktop Session:** Sway (Wayland) runs exclusively on the **Intel iGPU** (`intel-media-driver`). All 2D surfaces, browsers, terminals, and light desktop applications execute on the iGPU to preserve battery life and minimize thermal footprint.
* **dGPU Runtime D3cold:** The NVIDIA RTX 5050 remains in lowest power state (D3cold) with 0W consumption until explicitly invoked.
* **Explicit Prime Offload:** Applications and games offload to the NVIDIA card using `prime-run`:
  ```bash
  prime-run <command>
  # For Steam launch options:
  gamemoderun prime-run %command%
  ```
* **GOverlay Pipe Overflow Protection:**
  * GOverlay's Pascal/LCL backend overflows its internal pipe buffer when executing synchronous `lsmod` on kernels with >200 modules.
  * System uses `~/.local/bin/goverlay` wrapping `~/.local/lib/goverlay-bin/lsmod` (a filtered grep) and applying custom Qt scaling (`QT_SCALE_FACTOR=1.35`).

---

## 5. Package Reconciliation Pipeline

The repository uses declarative package lists under `packages/` managed by `run_onchange_linux-00-reconcile-packages.sh.tmpl`:

| Manifest | Purpose | Provider / Source | Feature Flag |
|---|---|---|---|
| `common.txt` | Baseline terminal utilities (`git`, `ripgrep`, `btop`, `yazi`, `neovim`, `uv`, `age`) | Official (`pacman`) | Always |
| `linux-core.txt` | Core system stack (`base-devel`, `btrfs-progs`, `snapper`, `ufw`, `bluez`, `thunar`) plus KeePassXC and Syncthing | Official (`pacman`) | Linux |
| `gaming.txt` | Gaming tools (`steam`, `gamescope`, `gamemode`, `mangohud`, `goverlay`) | Official (`pacman`) | `features.gaming = true` |
| `nvidia.txt` | NVIDIA utilities and 32-bit Vulkan/OpenCL drivers | Official (`pacman`) | `gpu_strategy = "hybrid-optimus-d3cold"` |
| `asus.txt` | ASUS hardware management tools (`asusctl`, `supergfxctl`) | Official (`pacman`) | `features.asus_ctl = true` |
| `sway.txt` | Sway Wayland desktop stack, ImageMagick for curated wallpaper normalization, plus the Omarchy-compatible Nerd Font set (`JetBrainsMono`, Cascadia, Meslo, Fira Code, Victor Mono, Bitstream Vera Mono, Iosevka) | Official (`pacman` / `cachyos`) | `features.sway = true` |
| `audio.txt` | PipeWire, WirePlumber, and neural RNNoise DSP stack | Official (`pacman`) | `providers.audio = "pipewire-standard"` |
| `development.txt` | Runtimes/build tooling plus native on-demand virtualization tools (`nodejs`, `python`, `mold`, `ccache`, `qemu-system-x86`, `swtpm`, `freerdp`) | Official (`pacman`) | `features.development = true` |
| `aur-explicit.txt` | Explicit foreign/AUR packages (`antigravity-cli`, `bibata-cursor`, `xremap`, `vkbasalt`, `lib32-vkbasalt`) | AUR (`paru`) | AUR helper present |

* On change to any manifest, chezmoi automatically calculates hashes, takes a pre-reconciliation Snapper snapshot if packages need installing, and executes non-conflicting package installation.

### ASUS MUX deferred-shutdown service timeout (verified 2026-11-21)

On this ASUS TUF F16, `asusctl` 6.5 queues GPU MUX / dGPU-disable
firmware changes, which the already installed and running
`asus-shutdown.service` applies when logind announces shutdown. A
pre-existing unmanaged
`/etc/systemd/system/asus-shutdown.service.d/override.conf`
incorrectly set `TimeoutStopSec=5`, shorter than the deferred GPU
handler's normal safe shutdown interval. The prior dGPU switch failed:
`supergfxd` retained the desired `AsusMuxDgpu` setting while the
actual ASUS firmware MUX stayed in Hybrid mode, and systemd recorded
shutdown timeouts. The exact previous failing firmware write was not
logged.

The drop-in was reviewed, backed up as
`override.conf.pre-gpu-switch-20261121`, and restored to
`TimeoutStopSec=45s` (the packaged unit default) without restarting
the already active service. The reviewed canonical copy is
`scripts/systemd/asus-shutdown-override.conf`. On a fresh workstation,
**inspect existing local overrides first**, then explicitly install and
reload the unit definitions when authorized:

```sh
sudo install -o root -g root -m 0644 \
  ~/.local/share/chezmoi/scripts/systemd/asus-shutdown-override.conf \
  /etc/systemd/system/asus-shutdown.service.d/override.conf
sudo systemctl daemon-reload
systemctl show asus-shutdown.service -p TimeoutStopUSec -p ActiveState
```

The script `gpu-switch` refuses to reboot if `asusd` or
`asus-shutdown` is inactive, or the effective stop timeout is too
short. It does not enable any new persistent service. Real GPU MUX
acceptance still requires the next user-initiated mode transition and
firmware verification after boot. See `docs/display/gpu/gpu-switcher.md`.

### NVIDIA digital-vibrance update hook (verified 2026-11-21)

The workstation has a single root-owned local ALPM hook at
`/etc/pacman.d/hooks/95-nvibrant-rebuild.hook`. Its canonical editable copy is
`scripts/pacman-hooks/95-nvibrant-rebuild.hook`. It triggers once per NVIDIA
`nvidia-open-dkms`/`nvidia-utils` package transaction (install or upgrade),
**after** DKMS/package installation. Its action invokes
`/usr/bin/runuser -u onyx -- /home/onyx/.local/bin/nvibrant-post-update`;
there is no root native compilation or persistent service. The wrapper calls
`nvibrant-build-local --installed --offline`, validates the locally cached
pinned/SHA-256-verified C++ source, and compiles against matching **installed**
DKMS headers even with the NVIDIA module unloaded. A failed optional rebuild
prints a warning but does not abort the completed system upgrade. The verified
source cache lives in `~/.local/share/nvibrant-src/main.cpp`; if missing after
a fresh workstation rebuild, run `nvibrant-build-local` once with networking
available to seed it.

To install the hook on a *new* workstation after reviewing this source (the
present machine already has it installed):

```sh
sudo install -o root -g root -m 0644 \
  ~/.local/share/chezmoi/scripts/pacman-hooks/95-nvibrant-rebuild.hook \
  /etc/pacman.d/hooks/95-nvibrant-rebuild.hook
```

The user-owned helper at `~/.local/bin/nvibrant-post-update` is managed by
chezmoi along with `nvibrant-build-local`. Post-upgrade native NVKMS ioctl
success still requires display-side testing after switching to NVIDIA.

### Active-panel backlight access (verified 2026-11-21)

The canonical `scripts/udev/95-panel-backlight-video.rules` installs as
`/etc/udev/rules.d/95-panel-backlight-video.rules` (root-owned, mode `0644`).
It grants `video` group write access (`0664`) **only** to recognized panel
backlight sysfs brightness attributes (`intel_backlight`, `nvidia_0`,
`nvidia_wmi_ec_backlight`) when the corresponding device is added or changed.
The on-demand `change-brightness` script still selects the correct GPU-backed
node dynamically; it does not execute with root privileges.

On a new workstation, inspect and install the reviewed rule with
`sudo install -o root -g root -m 0644 scripts/udev/95-panel-backlight-video.rules /etc/udev/rules.d/95-panel-backlight-video.rules`,
then `sudo udevadm control --reload`. The udev action applies when device
initialization occurs, not merely when rules reload. Current-device access
requires an explicit narrow group/mode change or a future normal device event;
**do not** broadly trigger every backlight device just to apply rules to
an already-running desktop. See `docs/display/brightness-backlight.md`.

### Programming font set

`packages/sway.txt` carries the complete Omarchy-compatible Nerd Font choices so a rebuilt workstation can use the same theme/font menu without ad-hoc downloads: `ttf-jetbrains-mono-nerd`, `ttf-cascadia-code-nerd`, `ttf-meslo-nerd`, `ttf-firacode-nerd`, `ttf-victor-mono-nerd`, `ttf-bitstream-vera-mono-nerd`, and `ttf-iosevka-nerd`. Live verification on 2026-11-01 found all seven installed at `3.5.1-2`. This package set does not change the configured default font; Iosevka remains the current preferred UI/terminal family.

---

## 6. System & User Services

### System Daemons (Systemd)
Managed and reconciled via `run_onchange_linux-20-reconcile-services.sh.tmpl`:
* `ananicy-cpp.service`: Community rule-based auto-nice daemon for CPU process prioritization.
* `supergfxd.service` & `asusd.service`: ASUS hardware fan curves, battery charging thresholds (capped at 60%), and hybrid GPU controls.
* `bluetooth.service`: Bluetooth daemon.
* `fstrim.timer`: Weekly NVMe TRIM.
* `snapper-cleanup.timer`: Routine snapshot pruning.

### User Units (Systemd User)
* `xremap.service`: High-performance hardware keyboard remapping daemon running under user session.
* `bt-keyboard-reconnect.service`: Native C `sd-bus`/`sd-event` Katana S K2 reconnect daemon; the managed launcher compiles the source only when its hash changes, then execs the cached binary.
* `cliphist.service`: Wayland + XWayland persistent clipboard history watcher and auto-pruner (`cliphist-prune`).
* `dusky-audio-dsp.service`: Real-time PipeWire RNNoise microphone filter and DSP studio daemon.
* `sway-session-save.service`: Sway window state persistence on session shutdown.
* `nightlight-auto.timer`: Automated wlsunset circadian color temperature shifting.
* `syncthing.service`: Installed for private KeePassXC replication but intentionally disabled from `default.target`; `keepassxc-sync` starts it only for short pre/post sync windows.

---

## 7. Cold-Start Provisioning Procedure (Step-by-Step)

To bootstrap a new machine identically from bare metal:

### Step 1: Base System Installation & Drive Mounts
1. Install CachyOS or Arch Linux using Btrfs filesystem.
2. Verify existing Games/Windows partitions and mount definitions; preserve NTFS3 data and do not format or apply Btrfs attributes. Configure mount paths only after inspection.
3. Configure the intended local user and machine profile; avoid hardcoded personal usernames.

### Step 2: Secret Key Setup (age)
The age private key is an **external secret prerequisite** that MUST NEVER be committed to Git or stored in plaintext in the repository.

1. Install age if not present: `sudo pacman -S --needed age`
2. Securely provision your private age key from an external vault / secure backup:
   ```bash
   mkdir -p ~/.config/chezmoi
   # Copy private key to ~/.config/chezmoi/key.txt
   chmod 600 ~/.config/chezmoi/key.txt
   ```
3. Verify that the key exists before running chezmoi apply.

### Step 3: Run Bootstrap Script
```bash
curl -sL https://raw.githubusercontent.com/kmanisk/dots/master/install.sh | bash -s -- --apply
```

The bootstrap script will:
1. Verify system is Arch/CachyOS.
2. Install `git` and `base-devel`.
3. Build and install `paru`.
4. Install `chezmoi` and `age`.
5. Pre-seed `~/.config/chezmoi/chezmoi.toml` with `asus-tuf-f16` and age encryption parameters.
6. Verify that `~/.config/chezmoi/key.txt` exists before triggering `chezmoi init --apply`. If missing, it halts with a clear error prompt rather than crashing on decrypt.
7. Execute package reconciliation (`pacman` for official, `paru` for AUR).
8. Enable required system and user services. `run_onchange_linux-20-reconcile-services.sh.tmpl` restores the enabled state for user units including installed `bt-keyboard-reconnect.service` and `foot-server.service` (the legacy Desktop Commander unit is absent; the reconciliation script still lists it conditionally), rather than depending on ad-hoc Sway autostart commands.

### Step 4: Verification
Verify that the deployed configuration matches the repository perfectly:
```bash
chezmoi status
# Expected: empty (0 file drift)

chezmoi verify
# Expected: exit code 0

sway -c ~/.config/sway/config -C
# Expected: exit code 0 (valid syntax)
```

**Reader cleanup (2026-11-29):** Removed zathura, zathura-cb, zathura-djvu, zathura-pdf-mupdf, zathura-ps and libmupdf with a dependency-checked exact pacman transaction (57.98 MiB installed size); no broad orphan cleanup. Snap-pac root pre/post snapshots 748/749 verified. None of these packages was in the declarative package manifests. PdfCraft 0.22.0-1 preserved. No additional always-running service; pre/post service-residency audit reported zero lifecycle findings.

**Security-tool retirement (2026-11-30):** At user request, removed explicitly installed nmap and shortscan-git through pacman (38.15 MiB; snap-pac pre/post 750/751), nine standalone Go recon executables (dnsx, ffuf, gau, httpx, katana, naabu, nuclei, subfinder, waybackurls), and the isolated uv tool cve2poc. PHP2Shell checkout, including untracked work, and scanner configuration/template data were retired to private recovery storage at ~/.local/state/security-tools-retired.pebFmE/. No managed package manifest referenced the removed tools. Normal network utilities (including arp-scan), firewall, SSH, programming runtimes, shared Go cache and unrelated projects preserved. All twelve tool command names absent from the checked PATH; residency audit returned zero findings.

**PHP2Shell follow-up (2026-11-30):** At explicit user request, deleted the previously archived PHP2Shell checkout including its untracked files. Active and recovery checkout paths verified absent. Other archived scanner data retained.

**Terminal game cleanup (2026-11-30):** Removed explicitly installed snake-asm-bin (0.4.1-1). No managed package manifest reference found. Checked installed packages, standalone executables, Cargo/uv/npm tool inventories and application entries; no additional confirmed installed terminal games identified. Matrix animation tools are not games and are retained (theme integration for neo). Defensive security utilities and other applications retained.

**Unused terminal applications (2026-11-30):** Removed cmatrix, cmatrix-neo-git, arch-audit, youtube-tui-full-bin and nchat-bin via dependency-checked pacman. Removed obsolete YouTube TUI desktop entry, managed config and Sway rules, Neo shell alias and theme palette generation. User configuration and local app data retained privately at ~/.local/state/retired-terminal-apps.sI1dyv. Separate custom ytui/yute project and launchers preserved.

**Resource cleanup (2026-11-30):** Cleaned ignored /home/onyx/Projects/ytui/target via cargo clean (1974 files, 289.4 MiB), with no active build; separately installed yute and ytui-gui SHA-256 checksums unchanged. Project source and pre-existing untracked AGENTS.md preserved. Stopped 18 old, isolated Chromium test scopes (12 Veyl, 6 AGY) after exact profile, UID, cgroup membership, age, reparenting, graphical window and local socket checks. Primary Brave PID and both MCP gateways preserved. Snapshot observations: available RAM 8.8 to 9.2 GiB, zram swap 4.9 to 2.7 GiB, Brave process count 193 to 19. No pressure-driven cache drops, swap reset, service disabling, browser profile deletion or persistent monitoring. Browser teardown source suggests wrapper-child cleanup failure; exact launcher behavior not fixed in this task.
