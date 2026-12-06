# Storage Reclamation & Disk Cleanup Runbook

Operational reference and diagnostic history for recovering disk capacity on the workstation's NVMe Btrfs partition (`/dev/nvme0n1p6`).

---

## 1. Context & Architecture

- **Host Hardware:** ASUS TUF Gaming F16 (i5-13450HX, RTX 5050 Mobile, 16GB RAM).
- **Filesystem Topology:**
  - `/dev/nvme0n1p6` (150 GB NVMe partition) hosts Btrfs subvolumes for root (`@`), home (`@home`), package cache (`@cache`), and snapshots (`@snapshots`, `@home_snapshots`).
  - All Btrfs subvolumes share the same single pool; reclaiming space in `/var/cache` or `~` directly increases free space for both `/` and `/home`.
  - `/mnt/Games` is a separate 682 GB NTFS partition (`/dev/nvme0n1p5`).
- **Initial Failure Condition (2026-11-12):**
  - Disk utilization reached **99%** (148 GB used, only **1.8 GB available**).
  - High risk of Btrfs metadata exhaustion, write failures, and container stalls.

---

## 2. Multi-Stage Remediation Summary

Through systematic triage, root-cause isolation, and cleanup of orphaned gaming runtimes, development artifacts, and package caches, disk usage dropped from **99% down to 66-68%**, reclaiming **47.2 GB** of real capacity.

| Phase | Target Subsystems | Initial Size | Reclaimed | Post-Cleanup Free Space |
| :--- | :--- | :--- | :--- | :--- |
| **Baseline** | Initial full state | 148 GB used | — | 1.8 GB (99% full) |
| **Phase 1** | Steam orphaned prefixes, GTA IV shaders & mod dirs | 27.0 GB in Steam | +18.2 GB | 20.0 GB (87% full) |
| **Phase 2** | Rust project `target/` directories | 11.0 GB | +5.0 GB | 25.0 GB (84% full) |
| **Phase 3** | Historical Waydroid archives & stale downloads | 2.5 GB | +2.0 GB | 27.0 GB (83% full) |
| **Phase 4** | Pacman package cache (`/var/cache/pacman/pkg`) | 12.0 GB | +12.0 GB | 39.0 GB (73% full) |
| **Phase 5** | Go, NPM, Rclone, Makepkg & Brave caches, micstudio | 20.0 GB | +10.0 GB | 49.0 GB (66-68% full) |
| **Total** | **Combined system & user space** | | **+47.2 GB** | **49.0 GB Available** |

---

## 3. Detailed Root Causes & Actions Taken

### 3.1 Steam & Proton Leftovers (+18.2 GB)

#### Root Cause
Steam uninstalls remove game binaries from `common/`, but **never automatically delete** Proton prefixes (`steamapps/compatdata/<appid>`) or Vulkan pipeline caches (`steamapps/shadercache/<appid>`). Furthermore, because `/mnt/Games` is NTFS, Proton prefixes and shaders were symlinked back onto the NVMe root partition (`~/.local/share/Steam/steamapps/`).

#### Action Taken
1. **Grand Theft Auto IV (`12210`):**
   - Game was uninstalled, but left behind `compatdata/12210` (1.4 GB) and `shadercache/12210` (2.0 GB).
   - Saved games (`F4BE52EC/SGTA*`) were verified and backed up before prefix removal.
   - Removed `compatdata/12210` and `shadercache/12210` (3.4 GB total).
   - Removed `~/gta4_mod_profiles/` (1.6 GB) and `~/backup_gta4_pre_three_mods/` (126 MB).
   - Removed dead `PlayGTAIV.exe` shortcut from `~/.local/share/Steam/userdata/875656642/config/shortcuts.vdf`.
   - Removed unused `GE-Proton11-7-x86_64` runner from `~/.local/share/Steam/compatibilitytools.d/` (1.6 GB).
2. **Counter-Strike 2 (`730`):**
   - Shader cache `shadercache/730` was consuming 6.7 GB on NVMe. Purged; Vulkan drivers recompile pipelines dynamically on modern NVIDIA Blackwell silicon.
3. **Orphaned Prefixes:**
   - Purged dead prefixes for uninstalled titles: Outlast (`239140`, 671 MB), Sleeping Dogs (`307690`, 584 MB), Hitman Blood Money (`6860`, 394 MB), Bloodborne (`bloodborne`, 338 MB), and dead non-Steam shortcuts (`3120932883`, `2637476442`, `4043243179`, `2560298692`, `3816262612`, `3210375099`, `3455291598`, `2497666815`, `0`).
   - Active titles preserved: Elden Ring (`2703476723` / `1245620`), Battlefield 1 (`1238840`), Wallpaper Engine (`431960`), Lossless Scaling (`993090`), Anger Foot (`anger-foot`), and Proton tool environments.

---

### 3.2 Rust Compilation Targets (+15.0 GB total)

#### Root Cause
Rust `target/` directories accumulate debug symbols, build scripts, incremental compilation artifacts, and dependency object files. Multiple local projects held large uncleaned target folders.

#### Action Taken
Cleaned `target/` directories across active projects (source code completely untouched):
- `~/micstudio/target`: **4.0 GB** (binary is installed to `~/.local/bin/micstudio`)
- `~/Projects/Downloader/app/target`: **4.8 GB**
- `~/.local/src/egs/target`: **3.0 GB**
- `~/Projects/ytui/target`: **2.3 GB**
- `~/Projects/Downloader/app/engine-check/target`: **505 MB**
- `~/Projects/partitionflow/target`: **204 MB**
- `~/Projects/gpuvm/target`: **200 MB**

---

### 3.3 Historical Waydroid Backups & Downloads (+2.4 GB)

#### Root Cause
- Historical cold backup archives existed in `~` from initial setup milestones.
- Live Waydroid executes from `/var/lib/waydroid` (system/vendor images) and `~/.local/share/waydroid/data` (Android runtime data). The home-directory tarballs were inert backups.

#### Action Taken
1. Verified Waydroid container architecture and verified the live runtime did not reference the backup paths.
2. Removed `~/waydroid-backup-pre-houdini-20261011` (1.8 GB).
3. Removed `~/waydroid-backup-pre-magisk-20261102` (208 MB).
4. Verified `waydroid status` remained clean and intact post-removal.
5. In `~/Downloads`:
   - Kept **`Atlas_v0.5.2_21H2.iso`** (1.6 GB) per user requirement.
   - Removed stale Windows runtime installer executables (`windowsdesktop-runtime-*.exe`, `NDP461*.exe`, `ReShade_Setup*.exe`, `idman*.exe`, old mod archives).

---

### 3.4 Pacman Package Cache (+12.0 GB)

#### Root Cause
Pacman stores every downloaded `.pkg.tar.zst` package in `/var/cache/pacman/pkg` and never deletes older versions automatically. The cache had accumulated 1,241 packages spanning multiple system upgrades.

#### Action Taken
- Purged all cached package archives via `sudo paccache -r -k 0`.
- Dropped `/var/cache/pacman/pkg` from 12.0 GB to 0 bytes.

---

### 3.5 Developer & Tool Caches (+10.0 GB)

#### Action Taken
- **Go Cache (9.5 GB):** Ran `go clean -cache -modcache` to clear `~/.cache/go-build` (5.1 GB) and `~/go/pkg/mod` (4.4 GB).
- **NPM Cache (2.2 GB):** Ran `npm cache clean --force` to purge downloaded package tarballs.
- **Rclone & Makepkg (3.2 GB):** Purged `~/.cache/rclone/*` (2.3 GB) and `~/.cache/makepkg/*` (870 MB).
- **Brave Browser (1.2 GB):** Cleared web cache from `~/.cache/BraveSoftware/*`.

---

## 2026-11-26: redundant BridgeDev crash-dump cleanup

Following the disk exhaustion incident, the user assigned Veyl cleanup to another agent. Do not clean Veyl as part of this system-cache task. The earlier incremental-cache removal process had already started before that scope correction and was confirmed no longer running; no subsequent Veyl modifications were performed.

Removed 78 redundant historical BridgeDev Node core dumps from `/var/lib/systemd/coredump/` (3593.5 MiB allocated), retaining the newest two per exact command/signal group and all dumps after 22:00 IST, including disk-exhaustion evidence. Journal entries were not removed. Receipt: `~/.local/state/disk-cleanup-20261126-bridge-coredumps.txt`. Coredump directory fell from 4.1 GiB to 550 MiB; free space was approximately 31 GiB after cleanup, with concurrent independent activity preventing precise attribution of the filesystem-wide change. Package cache dry run identified previous kernel/header rollback packages, so package cache, active browser cache, VM images, snapshots, project sources and agent conversation data were preserved. Repeated Node crashes warrant separate diagnosis, not disabling diagnostic collection blindly.

### Hermes Agent removal (2026-11-26)

User explicitly requested removal of unused Hermes Agent. Verified no live Hermes processes or system/user units, no Pacman package, and no managed application files. Removed `~/.hermes` (2.6 GiB reported by du, including local Hermes settings/history) and the three unmanaged launch wrappers `~/.local/bin/hermes`, `hermes-acp`, and `hermes-agent`. Commands and directory are absent; residency audit reports zero findings. The unrelated `hermes-blue` theme was preserved. Actual filesystem-wide space recovery may be delayed or affected by shared Btrfs extents and concurrent cleanup.

## 4. Routine Maintenance Checklist

To prevent the filesystem from reaching critical capacity (>85%), run the following periodic maintenance:

```bash
# 1. Prune package cache (keep 1 fallback version for safety)
sudo paccache -r -k 1

# 2. Check for orphaned packages
pacman -Qtdq

# 3. Clean Rust build artifacts in development projects
cargo clean --manifest-path ~/Projects/<project>/Cargo.toml

# 4. Clean Go build and module cache
go clean -cache -modcache

# 5. Clean NPM cache
npm cache clean --force

# 6. Audit Steam compatdata and shadercache against installed games
du -hd 1 ~/.local/share/Steam/steamapps/compatdata | sort -hr
du -hd 1 ~/.local/share/Steam/steamapps/shadercache | sort -hr
```

---

## 5. 2026-11-24 Debloat & Orphan Cleanup

After auditing packages, caches, and uninstalled-app remnants (explicitly preserving Helium browser, Emacs, and active `veyl` development trees):

- **Packages Removed (with Snapper pre/post snapshots 687–690):** `python-html2text` (orphan), `greetd`, `greetd-tuigreet`, `greetd-agreety`, `ly`, and `gammastep` (`7.14 MiB`).
- **Caches Pruned:** `paccache -r -k 1` and `paccache -r -uk0` (`1.73 GiB` freed in `/var/cache/pacman/pkg`), `~/.cache/makepkg`, `~/.cache/uv`, `~/.cache/ms-playwright`, `~/.cache/mongodb-binaries`, `~/.cache/yute`, `~/.cache/go-build`, `~/.cache/pip`, `~/.cache/golangci-lint`, `~/.cache/staticcheck`, `~/.cache/prisma`, `npm cache clean --force`, `~/.local/share/Trash`, and stale user temp directories in `/tmp` older than 60 minutes.
- **Uninstalled App Configs & Dead Wine Prefixes:** `~/.config/vesktop`, `~/.config/heroic`, `~/Games/Heroic`, `~/.config/mozilla`, `~/.config/google-chrome`, `~/.config/zen`, `~/.config/qutebrowser` (plus cache/share), `~/.local/share/lutris`, `~/.claude-server-commander`, and Steam `compatdata/431960` and `compatdata/0`.
- **Dark Souls III Remnants:** `~/.wine-ds3rando`, `~/Games/CYCLES`, `~/Games/DS3Randomizer`, `~/.config/AmethystModManager`, `~/.local/bin/me3`, `~/.local/bin/me3-manager`, and `~/backups/DS3_audit_backup-20261011-024044`.
- **Archived Consolidation Backups:** `~/.local/state/projects-cleanup-20261120-192301`, `~/.local/state/media-consolidation-20261111`, historical `tele-*` audit directories, `~/.local/share/fonts-backup-orig`, and superseded `.backup`/`~/backups` config archives (active game saves preserved).
- **Result:** `/dev/nvme0n1p6` usage dropped from `108G` (`42G` free, 73%) to `103G` (`47G` free, 69%), `~/.cache` dropped from `11G` to `5.7G`, `/var/cache/pacman/pkg` dropped from `3.8G` to `2.1G`, `/tmp` dropped from `921M` to `404M`, and `pacman -Qtdq` reports zero orphans.

## 2026-12-01 — Meetingly retirement and scoped artifact cleanup

Removed user-local Meetingly AppImage/extracted application (580 MiB), its configuration and downloaded model (536 MiB), wrapper, desktop entry and icon. Preserved the exported text in Documents/Meetingly and historical documentation. Removed Meetingly-specific Sway rules and presentation helper references from source/live files; generic wl-mirror presentation support retained. Shell syntax, source/live parity and sway-check (0 failures/warnings) passed; no compositor reload. Ran Kbuild clean only on the historical i915 SR-IOV test checkout under ~/.local/state/i915-sriov-kernel-7.3.6-20261125 (1.3 GiB to 20 MiB), preserving source/patch and installed current kernel DKMS modules; modinfo and DKMS status verified. Removed Chat-On-Steroids AppImage from Trash plus its trashinfo (176 MiB), leaving active installation intact. Removed EA Desktop downloaded update ZIP/signature (265 MiB) from Proton prefix 1238860; kept MSI caches used for Windows Installer repair/uninstall, installed EA versions and saves. Android WebView belongs to Waydroid and remains installed. Codex v0.172.0 selected in both standalone/daemon; previous v0.171.0 copies retained pending explicit request. Final Btrfs free 36.72 GiB, 4 GiB unallocated, metadata 73.6%, guard healthy and residency audit zero findings. No kernel/module removal, VM change, restart or Steam launch.

## 2026-12-01 — Emacs retirement (configuration retained)

Verified prior pacman transaction in Snapper root snapshots 760/761 removed `emacs`, `libgccjit`, `libotf`, `libxaw`, and `libxpm`. No Emacs executable, process, or package manifest reference found. At user request removed only untracked, ignored `~/.config/emacs/elpa` (216 MiB) and `eln-cache` (29 MiB). Configuration repository, local edits, package declarations and small session/recovery state retained; directory reduced from 246 MiB to 1.1 MiB. No separate Emacs cache/data/state directory existed. No Steam files modified. Future reinstall requires Emacs and regenerating ELPA/native compilation caches.

## 2026-12-01 — Foto experiment artifact cleanup

User authorized cleanup of the oversized `~/.local/state/theme/foto-cpu-pass.XeIgrA/` experiment tree. Audited exact Cargo roots, checked user process cwd/exe/argv/fd references (none), and matched all 1,109 private benchmark font copies against installed originals using SHA-256. Removed only 11 generated `target/` trees and `cold-start/private-fonts` (23,247,380,480 directory-reported bytes). Preserved source trees, patches, benchmark evidence and deployed/rollback binaries; live/canonical Foto SHA-256 remained `f281d8e88a27af5d75895d97ee9459acb018cec080a5f0a07748cb3e7c26443b`. Experiment tree reduced from 23,631,613,952 to 384,233,472 bytes (367 MiB), entire theme state 943 MiB. Actual immediate free-space increase was about 1.17 GiB, not the nominal 21.65 GiB removed; after filesystem sync statfs free 35.59 GiB, unallocated 4 GiB, metadata 73.79%. Btrfs shared extents and concurrent activity prevent precise attribution; quotas disabled. Cleanup process `mx3or84r-bgni55` exited 0; script `~/.local/state/foto-cleanup-20261201.py`. No other project, installed font, conversation, game, snapshot or VM data deleted. Future Foto experiment backups should exclude generated Cargo targets and private test font copies, preserving rebuild recipes and rollback evidence instead.

## 2026-12-01 — Preventive allocation headroom guard

Installed root-owned `/usr/local/sbin/btrfs-headroom-guard` and `/etc/systemd/system/snapper-cleanup.service.d/headroom-guard.conf`, maintained in `scripts/systemd/btrfs-headroom-guard.py` and `scripts/systemd/snapper-headroom-guard.conf`. The existing hourly Snapper timer invokes the guard after successful cleanup (`ExecStopPost`); no new timer or resident daemon. It inherits idle CPU/I/O scheduling, checks root Btrfs unallocated space and metadata usage in bytes, skips at >=4 GiB unallocated (or >=2 GiB and metadata <75%), defers noncritical work at load >=4, warns instead of balancing below 8 GiB statfs free, and skips if another balance exists. A needed run is limited to three data chunks below 30% utilization; no metadata conversion, unfiltered balance, or manual snapshot deletion. Root lock prevents duplicate guard runs. It cannot guarantee prevention if allocation changes rapidly or no eligible chunks exist.

Validation: six threshold cases and parser test passed; systemd verification passed; actual Snapper service hook exited 0 and increased unallocated space from 2 to 4 GiB; subsequent check reports healthy and metadata ~76%. Source/live copies compared; root ownership and permissions verified; timer active/enabled, cleanup service inactive after exit, zero residency findings. Zoxide write succeeded. At latest check statfs free was 34.42 GiB (concurrent activity may affect this). Manual check: `sudo /usr/local/sbin/btrfs-headroom-guard --check`. Restore on a fresh machine using `sudo install -o root -g root -m 0755 scripts/systemd/btrfs-headroom-guard.py /usr/local/sbin/btrfs-headroom-guard`, `sudo install -D -o root -g root -m 0644 scripts/systemd/snapper-headroom-guard.conf /etc/systemd/system/snapper-cleanup.service.d/headroom-guard.conf`, and `sudo systemctl daemon-reload` from the repo. Rollback: remove only this drop-in and installed guard, then daemon-reload; do not disable Snapper.

Storage audit (nonexclusive `du` sizes): home ~100 GiB, `/usr` 18 GiB, `/var` 5.8 GiB. Largest home outlier: `~/.local/state/theme/foto-cpu-pass.XeIgrA` ~23 GiB, duplicated Foto source/build trees and test font copies. Steam ~13 GiB including 7 GiB compatdata; Veyl development 8 GiB; Waydroid ~6 GiB user data plus 3.3 GiB system data; Brave ~5.4 GiB profile and 1.8 GiB cache; Antigravity CLI ~6.1 GiB including brain/conversations. These were inventoried, not deleted; snapshots/compression/shared extents affect actual reclaimable bytes.

## 2026-12-01 — Btrfs ENOSPC despite reported free space

Zoxide and remote job-result writes failed despite 31.92 GiB statfs free. The 150 GiB Btrfs device had only 1 MiB unallocated, with metadata DUP 2.67/3.01 GiB used (88.81%). Filtered data balances at usage 0 and 10 relocated no chunks; `sudo btrfs balance start -dusage=30,limit=5 /` completed, relocating five chunks. Unallocated space rose to 2 GiB and metadata capacity to 3.51 GiB (75.92% used immediately afterward). Pacman cache cleanup `paccache -r -k 0` removed 10 archives (112.1 MiB). Root/home Snapper number and empty-pre-post cleanup completed but removed no snapshots; manual rollback snapshots retained. Final statfs free 30.98 GiB and metadata usage 76.01%; actual zoxide database write as onyx with `/home/onyx/.local/bin/zoxide add /home/onyx` exited 0. Avoid full/unfiltered balance or filesystem repair for this condition; check unallocated device and metadata space first. No Emacs packages or files removed.

## 2026-11-30 — Package cache, core dumps and GOverlay payload cleanup

At explicit user request, removed all 309 cached package archives (paccache -r -k0, 3.62 GiB reported) and all 67 remaining regular core dump files (2353.54 MiB allocated). Journal and coredump collection policy unchanged. Previous cached kernel/header rollback packages were included in the purge; installed kernel and headers remain intact. Removed GOverlay's downloaded FSR4, bgmod, DLSS Enabler, OptiScaler stable/edge and ReShade component trees and duplicated DLLs/component scripts within gameconfig. Preserved 13 profile configuration files with checksum parity, benchmark logs and GOverlay itself. Data directory reduced from 1.4 GiB to 7.8 MiB. No live game/GOverlay process or external game symlink into that directory found in checked paths. Component downloads/setup may be needed again if those features are reused. No game installation, VM, shader cache or active Veyl compilation touched. Filesystem free space increased from 35018240000 to 38908993536 bytes (~3.62 GiB net at immediate observation); Btrfs shared snapshot extents and concurrent workloads prevent equating nominal file removal with net free space.
