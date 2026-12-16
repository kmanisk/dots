# System Reproducibility & Provisioning Guide

**2026-12-07 Stream Tube installation (deployed):** Installed upstream stable v1.0.5 Linux x86_64 user tarball from https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases/tag/v1.0.5; verified release SHA-256 06bec72aab659b63e98c4ae5e38c40358f231ddb50dd4c5d3f5da1db5a84d470. Reviewed upstream install.sh before executing unprivileged. Binary ~/.local/bin/streamtube (58825752 bytes), user icon and desktop entry; managed desktop template and streamtube scheme default synchronized, unrelated MIME entries preserved. Existing mpv 1:0.42.0-3.1/libmpv.so.2 and FFmpeg 2:9.1-2.1 reused; no system packages or services installed. Fish PATH, binary comparison, library resolution and desktop validation passed. Isolated transient startup produced native Wayland xdg_shell window app_id streamtube, Settings - Stream Tube, PID 258302; startup memory 366012 KiB RSS / 334680 KiB PSS. Test unit stopped, no remaining app process. Video playback and Google sign-in not tested; yt-dlp not installed (optional for downloads). Launch via app menu or streamtube; reinstall from verified upstream tarball. Archive and installer retained at ~/.local/state/streamtube-install-Hnl82Z/. No browser extension installed.

**2026-12-06 Termgram installation (deployed):** Installed upstream stable Termgram v0.1.50 (commit 67316e5), a Rust/Ratatui Telegram TUI, as the user-local executable ~/.local/bin/tg. Used the official Linux x86_64 release archive at https://github.com/iebb/termgram/releases/download/v0.1.50/termgram-0.1.50-linux.tar.gz, verified SHA-256 efeae0e66a385e3853d8c0ee6765d49f8ce8fd9b61d002652e9fc2d98f62f78a against GitHub release asset metadata, and extracted only tg. Static PIE binary, 12698680 bytes; no system dependencies or services installed. Fish PATH, --version, --help and isolated PTY startup/rendering passed; test exited, no account authenticated, sign-in flow not verified. Run tg to open and tg update --stable to update. Reproduce by downloading the pinned verified archive, extracting tg and installing it with mode 755 under ~/.local/bin; do not manage Telegram session data in chezmoi. User-local install, not a pacman package. Residency audit zero findings. Staged archive retained at ~/.local/state/termgram-install-RoBz9F/.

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

The canonical manifests under `packages/` are processed by
`run_onchange_before_00-reconcile-packages.sh.tmpl` and
`scripts/reconcile-packages.sh` before home configuration is applied. The
three profiles select portable desktop/development, optional gaming, or
the exact ASUS/CachyOS hardware set.

- `common.txt`, `linux-core.txt`, `sway.txt`, `audio.txt`, `development.txt`: portable workstation baseline.
- `gaming.txt`: generic-gaming or ASUS (multilib must already be enabled).
- `asus.txt`, `nvidia.txt`, `cachyos.txt`: exact ASUS FX608JH / CachyOS profile only.
- `aur-explicit.txt`, `aur-asus.txt`: explicitly allowed mixed repository/AUR packages; signed repository package preferred where available.
- `user-apps.toml`: pinned Termgram and Stream Tube upstream archives and member hashes.
- `live-explicit-reference.tsv`: read-only inventory of installed explicit package versions, not an auto-install manifest.

The hook includes hashes of the manifests and helper. It checks dependency
satisfaction with pacman -T, fails on unavailable required repository packages
before installation, installs only missing requirements, never removes packages,
and does not run pacman -Sy. AUR builds are unprivileged, with interactive
review; plain Arch may need to build paru after reviewing its PKGBUILD.
Do not set noninteractive mode unless the repository-package transaction has
been reviewed. Package versions are rolling-distribution versions, not immutable
Nix derivations.

A read-only package check (even when the hook hash has not changed):

```sh
chezmoi execute-template < "$(chezmoi source-path)/run_onchange_before_00-reconcile-packages.sh.tmpl" | DOTS_PACKAGE_MODE=--check bash
```

To repair missing requirements with unchanged manifests, explicitly rerun the
trusted local rendered package hook with DOTS_PACKAGE_MODE=--apply after
reviewing the check. Do not reset the entire chezmoi script-state database.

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
Managed and reconciled via `run_onchange_after_20-reconcile-services.sh.tmpl`:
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

## 7. Cold-Start Provisioning Procedure

### 7.1 Supported base and profile

Install a working, fully updated x86_64 Arch/CachyOS base with a non-root
user, network access and appropriate filesystem, bootloader, kernel and GPU
drivers. This repository does not partition disks, change fstab/UUIDs, install
a bootloader to the ESP, rebind GPUs, import VM disks or migrate credentials.

After the updated repository is reviewed and published:

```sh
sudo pacman -Syu --needed git chezmoi base-devel
DOTS_MACHINE=generic-linux chezmoi init --apply https://github.com/kmanisk/dots.git
```

| Profile | Scope |
|---|---|
| generic-linux | Portable Sway, desktop, input and development |
| generic-gaming | Portable profile plus gaming; enable multilib first |
| asus-tuf-f16 | Matching FX608JH on CachyOS, ASUS/NVIDIA/gaming packages and laptop-specific config |

The generic profiles do not hardcode the laptop's panel mode or force Intel
DRM selection. They exclude ASUS speaker DSP and Katana-specific service and
autostart. Generic xremap is permission-gated and retry-limited; provision
appropriate input/uinput access deliberately if remapping is required.
The application launcher defaults to Sway. The default theme is initialized
only when missing; scale starts at 1 (generic) or 1.35 (ASUS) without overriding
an existing scale.

The ASUS profile requires the matching hardware and CachyOS. Additional
machine-specific login, KVMFR and No-CoW setup is opt-in only:
`DOTS_MACHINE=asus-tuf-f16 DOTS_HARDWARE_SETUP=1 chezmoi init --apply ...`.
Review the existing hardware and virtualization runbooks first. Do not apply
this to a generic machine or an active VM host indiscriminately.

### 7.2 First initialization and lifecycle

The new .chezmoi.toml.tmpl prompts for Git identity, selects the profile, and
does not require age unless encrypted targets are present. Restore the private
age identity from a secure external backup only if needed, with mode 0600;
never commit it. The reviewed install.sh wrapper supports --profile and --apply
and preserves an existing chezmoi configuration. Do not regenerate an existing
config solely because chezmoi reports a changed config template; back up and
review the local configuration first.

The lifecycle is explicit:
- run_onchange_before_00: packages;
- managed files, symlinks and pinned Base46 external;
- run_onchange_after_05: repository hooks;
- after_10/35 and once_after_36: opt-in hardware steps;
- after_15: checksum-pinned user apps (existing differing executables preserved and reported);
- after_20: enable declared services for later startup, not --now or restart;
- after_30: KeePass browser integration and bounded Syncthing setup;
- after_40: missing theme/scale/chrome generation;
- after_50: missing bundled wallpaper seeding;
- after_90: agent-skill synchronization.

Termgram 0.1.50 and Stream Tube 1.0.5 restore from verified official release
archives. Stream Tube's upstream icon is pinned, but an existing customized
non-executable icon is explicitly preserved. Existing installed app binaries
must match their pins or the helper reports drift rather than downgrading.

### 7.3 Verify and update

```sh
chezmoi apply --dry-run
bash "$(chezmoi source-path)/scripts/dots-doctor.sh"
chezmoi verify --exclude=scripts
python3 "$(chezmoi source-path)/scripts/test-provisioning.py"
```

For actual package reconciliation after reviewing changes, use chezmoi apply.
The doctor checks package closure, pinned applications, managed file drift
and service residency; it does not apply changes. The test harness uses
temporary home directories, renders and syntax-checks hooks, and applies files
with scripts excluded. Optional --release-cache DIR tests pinned archives.

### 7.4 Audit result (2026-12-07 / 08, local source)

Live inventory: 1309 installed packages, 355 explicit at initial audit; 128
previously declared requirements, 10 initially missing. Revised manifests:
253 declared, 250 satisfied on the matching live laptop, with git-lfs,
starship and zoxide missing as repository packages (local starship/zoxide
binaries already exist); 119 installed explicit packages remain outside the
active manifests and are captured in the reference inventory. No unavailable
required repository packages in the current sync databases; explicit AUR names
queried and available. No package installation or broad apply performed.

Passed: all three clean-home profile init/render/apply-without-scripts/verify
tests, opt-in hardware hook syntax, exact pinned app extraction and repeat
installation without modifying files, Base46 checksum, isolated theme
generation (349 source / 331 unique themes), generated UI chrome and headless
Sway config validation. GTK live publication and Sway IPC warnings in the
namespace were expected without a real graphical session. The final corrected
test job is 1d776038591a2b67793b2ec6739d4180; theme job
bc5f04f8294be0f31079ac8d11c2aefc; Sway config job
e550240c2d12449bd76235e80ffb1181. Live package check job
f0bec86c8a6e5bb2c6c773ca454b91a1; residency findings zero.

Not yet proven: full fresh-OS boot, real package transactions on a clean
system, user/system service activation, AUR builds, login/GPU/device permissions,
root configuration closure, private credentials and external application data.
Custom local binaries, private/third-party tools, agent gateways, VM images,
game installs, browser sessions, data and hardware-specific /etc settings
are not automatically restored merely by running chezmoi init. Review the
explicit reference inventory and existing subsystem runbooks before promoting
additional packages or root files. The installed machine has pre-existing
source/live drift, deliberately preserved, and the new source changes are
not broadly applied. Publication of the validated source is separate from the full fresh-machine acceptance test.
Backup and test evidence: ~/.local/state/dots-repro-audit-D111w1/.

**Reader cleanup (2026-11-29):** Removed zathura, zathura-cb, zathura-djvu, zathura-pdf-mupdf, zathura-ps and libmupdf with a dependency-checked exact pacman transaction (57.98 MiB installed size); no broad orphan cleanup. Snap-pac root pre/post snapshots 748/749 verified. None of these packages was in the declarative package manifests. PdfCraft 0.22.0-1 preserved. No additional always-running service; pre/post service-residency audit reported zero lifecycle findings.

**Security-tool retirement (2026-11-30):** At user request, removed explicitly installed nmap and shortscan-git through pacman (38.15 MiB; snap-pac pre/post 750/751), nine standalone Go recon executables (dnsx, ffuf, gau, httpx, katana, naabu, nuclei, subfinder, waybackurls), and the isolated uv tool cve2poc. PHP2Shell checkout, including untracked work, and scanner configuration/template data were retired to private recovery storage at ~/.local/state/security-tools-retired.pebFmE/. No managed package manifest referenced the removed tools. Normal network utilities (including arp-scan), firewall, SSH, programming runtimes, shared Go cache and unrelated projects preserved. All twelve tool command names absent from the checked PATH; residency audit returned zero findings.

**PHP2Shell follow-up (2026-11-30):** At explicit user request, deleted the previously archived PHP2Shell checkout including its untracked files. Active and recovery checkout paths verified absent. Other archived scanner data retained.

**Terminal game cleanup (2026-11-30):** Removed explicitly installed snake-asm-bin (0.4.1-1). No managed package manifest reference found. Checked installed packages, standalone executables, Cargo/uv/npm tool inventories and application entries; no additional confirmed installed terminal games identified. Matrix animation tools are not games and are retained (theme integration for neo). Defensive security utilities and other applications retained.

**Unused terminal applications (2026-11-30):** Removed cmatrix, cmatrix-neo-git, arch-audit, youtube-tui-full-bin and nchat-bin via dependency-checked pacman. Removed obsolete YouTube TUI desktop entry, managed config and Sway rules, Neo shell alias and theme palette generation. User configuration and local app data retained privately at ~/.local/state/retired-terminal-apps.sI1dyv. Separate custom ytui/yute project and launchers preserved.

**Resource cleanup (2026-11-30):** Cleaned ignored /home/onyx/Projects/ytui/target via cargo clean (1974 files, 289.4 MiB), with no active build; separately installed yute and ytui-gui SHA-256 checksums unchanged. Project source and pre-existing untracked AGENTS.md preserved. Stopped 18 old, isolated Chromium test scopes (12 Veyl, 6 AGY) after exact profile, UID, cgroup membership, age, reparenting, graphical window and local socket checks. Primary Brave PID and both MCP gateways preserved. Snapshot observations: available RAM 8.8 to 9.2 GiB, zram swap 4.9 to 2.7 GiB, Brave process count 193 to 19. No pressure-driven cache drops, swap reset, service disabling, browser profile deletion or persistent monitoring. Browser teardown source suggests wrapper-child cleanup failure; exact launcher behavior not fixed in this task.


**2026-12-09 temporary NVIDIA package hold (applied):** At owner's request, /etc/pacman.conf IgnorePkg retains waydroid-nvidia-bin and waydroid and adds nvidia-open-dkms, nvidia-utils, lib32-nvidia-utils, opencl-nvidia, lib32-opencl-nvidia, nvidia-settings and libxnvctrl. All seven remain 620.73.04-1; loaded driver 620.73.04 unchanged. Prevents unattended uall/pacman -Syu from reinstalling 620.85.02, associated with earlier compositor crashes. This supersedes earlier unheld-driver policy. Root config is host-owned, not templated by chezmoi; reproduce only these exact additions, not a full config replacement. Temporary exception to full-upgrade policy: review before kernel/dependency upgrades, release all seven together once a suitable driver is verified; holding may delay security fixes or cause dependency conflicts. Do not force a transaction with dependency conflicts. Backup ~/.local/state/nvidia-package-hold-uq3VQ6/pacman.conf.before. pacman-conf parser and exact installed/live version parity passed; no upgrade or restart.

**2026-12-10 native WireGuard VPN tooling (installed):** Installed only wireguard-tools 1.0.20260223-1.1 (278.64 KiB), via signed existing CachyOS package inventory without refreshing databases or upgrading unrelated packages; snap-pac root pre/post 864/865. Added wireguard-tools to packages/linux-core.txt. Existing NetworkManager 1.58.1-3 supports native WireGuard; offline nmcli profile generation and real WireGuard interface creation/query/removal in an isolated network namespace passed (327f81c20ffbe2b7f59888f3e24924f2). No provider account profile found in Downloads, no live tunnel configured or activated, no wg-quick unit enabled. Existing USB metric 50, Wi-Fi metric 600, Tailscale and active NetworkManager profiles unchanged. Proton Free requires the user's own account-generated .conf; private keys must stay out of repository, agent logs and chat. Before activation verify coexistence with existing source-routing rules, Tailscale and remote control gateways, DNS and IPv6 leakage, handshake and rollback; manual WireGuard does not automatically supply provider app kill-switch or server selection. See docs/system/networking/wireguard-vpn.md. Install job c730b1812ba4708863bf4ddb1bef4704 exit 0, verification ec3960f73e04cc620d2ce08f6d935eee exit 0. No new resident service, unrelated restart, commit or push.
