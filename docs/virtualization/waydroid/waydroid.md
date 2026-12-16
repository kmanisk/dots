# Waydroid Environment & Integration Guide

**Current operational reference (2026-12-03):** [Shared-media operating contract](shared-media.md) records the verified mappings, relocated helper sources, cold-start requirements, cleanup regression and separate backup stall. Waydroid is currently stopped with binds detached; the accepted ID-mapped design remains installed. Earlier runtime counts and ACL-only procedures below are dated history, not instructions to replace the current design.

**2026-12-02 evening launch repair (live verified):** Root-owned mode-0600 menu-start/restart logs blocked shell redirection before the helper ran. Dispatcher now refuses root invocation, atomically replaces stale log paths with fresh private files, and pipes helper output through unprivileged tee so privileged/LXC children never inherit the regular log fd. Actual cold desktop start exited 0; Android boot completed, Venus active, all four private media binds restored with gid 1023 and zero ACL repairs. Eight dispatcher checks passed including real read-only LXC output, cancellation/failure status and symlink safety. Existing Android data unchanged. Google Photos: 10,777 indexed images and 991 videos matched host files and sizes; three empty indexed media files, 1,570 pending and eight failed as displayed. Backup job refresh did not reduce queue; backup toggled off/on and 79 folders plus auto-add preference preserved. No sustained upload verified; do not assume repaired. No files or app data removed.


**Latest live audit (2026-12-02):** Waydroid package 0.2.0-1, NVIDIA 620.73.04, container and Venus active/boot-disabled; running session preserved. Accepted private GID 1023 media mapping and managed Foto lifecycle are documented in sections 5.C and 6. Earlier vendor/root evidence is dated; no fresh root or cloud-backup completion test performed.

This document is the technical reference for configuring, running, maintaining, and integrating the Waydroid Android container on this workstation. It covers container runtime architecture, Magisk root, the Google Photos Pixel XL tier configuration, host storage integration, and APK management.

---

## 1. Executive Summary & Verified Live State

**Newest live evidence (2026-11-11, after user-driven vendor OTA):** Waydroid Updater installed the MAINLINE vendor build `eng.aleast.20261022.130727` at 02:48 IST while preserving the official system image, root overlay and Venus selection. Before the update a fresh screenshot showed Android painting only ~65% of the Sway tiled window at output scale 1.30; forcing a Sway window configure did not fix it. After the vendor update and its container restart, live screenshots showed the full window rendered, including a workspace 2->1->2 round-trip. Exact causation (new build vs restart) is not isolated. Post-update `waydroid-driver-ensure --check` and `waydroid-subsurface-ensure --check` pass; Android boot, ANGLE-on-NVIDIA-Venus GLES, guest IP, Photos/Kitsune packages and disabled-at-boot services were verified. The user-visible display-size issue is currently absent; no manual `wm size`, Sway scaling, graphics-mode, reinstall or userdata change was applied by the assistant. See `docs/virtualization/waydroid/waydroid-guide.md` for screenshot sequence and checks.

- **Container Status**: Operates strictly on-demand via `waydroid-launcher` / `waydroid-stop`.
- **GPU Acceleration (verified 2026-11-10)**: NVIDIA RTX 5050 Mobile via `waydroid-nvidia-bin` in `venus` fallback mode (ANGLE over NVIDIA Virtio-GPU Venus/Vulkan). The older `nvidia-prolapse` native vendor image is incompatible with host NVIDIA `620.70.06` until an exact ABI profile is released.
- **ARM Translation**: `libhoudini` translation layer enabled for ARM64/ARMv7 binaries.
- **Root Management**: Kitsune Mask (Magisk Delta) `v27.2-Waydroid:MAGISKSU` integrated systemlessly.
- **Google Photos Configuration**: Google Pixel XL (2016) device profile spoofing active, granting Google Photos original-quality backup exemption without quota consumption.
- **Quota Exemption Status (last independently verified 2026-11-02)**: Google Photos previously displayed the Pixel unlimited-backup badge. This entitlement was not rechecked after the 2026-11-10 graphics fallback; do not present it as a freshly verified result.
- **Host Integration**: POSIX ACLs configured for host file manager access to emulated `/sdcard/`, and double-click APK installation bound via `.desktop` entry.

---

## 2. Workstation Architecture & Components

### Host System
- **OS**: CachyOS Linux x86_64 (`linux-cachyos`).
- **Desktop**: Sway 1.12 Wayland (`wayland-1`).
- **GPU Path**: Intel iGPU and NVIDIA RTX 5050 Mobile 8GB are installed; the live Sway display is in dGPU-only mode. Waydroid graphics use the NVIDIA RTX 5050 through Venus with driver `620.70.06`.
- **Dotfiles & Config Authority**: Chezmoi (`~/.local/share/chezmoi`).

### Android Guest Environment
- **Waydroid Version**: 1.6.3 (`waydroid-nvidia-bin` 0.2.0-1).
- **Android Image**: LineageOS 20 GAPPS (Android 13, `x86_64`), build `TQ3A.230901.001`.
- **ARM Translation**: `libhoudini` installed via audited `casualsnek/waydroid_script`.

### Root & Spoofing Framework
- **Root Manager**: Kitsune Mask (Magisk Delta) `v27.2-Waydroid:MAGISKSU` (package `io.github.huskydg.magisk`).
  - Deployed systemlessly into `/var/lib/waydroid/overlay/system/etc/init/magisk/` and initialized via `bootanim.rc`.
  - Configuration (`/data/adb/magisk.db`): `zygisk=1`, `magiskhide=1`, `denylist=0`. Google Photos is excluded from `hidelist`.
- **Target Application**: Google Photos (`com.google.android.apps.photos`), target `versionCode=49953386`, `versionName=7.24.0.747539053`.
- **Active Magisk Module**: Hardened `gphotos-unlimited` (`id=gphotos-unlimited`, `version=v49953386`) located at `~/.local/share/waydroid/data/adb/modules/gphotos-unlimited/`.

---

## 3. Google Photos Pixel XL Tier Mechanism

The storage quota exemption uses five coordinated layers to ensure Google Photos and Google Play Services (GMS) consistently detect the environment as a genuine 2016 Pixel XL:

### Layer 1: Patched Application Binary
- The module provides a patched `Photos.apk` located at `~/.local/share/waydroid/data/adb/modules/gphotos-unlimited/Photos.apk`.
- This APK is bind-mounted directly over the installed application's base binary (`/data/app/*/com.google.android.apps.photos*/base.apk`).
- It unlocks the internal Pixel storage entitlement routines and Pixel-exclusive editing tools.

### Layer 2: Early Boot Mount (post-fs-data)
- Rather than deferring the mount to late boot, `post-fs-data.sh` executes during early initialization before Zygote or application processes start:
  ```bash
  target=$(find /data/app -path "*/com.google.android.apps.photos*/base.apk" 2>/dev/null | head -n 1)
  chcon u:object_r:apk_data_file:s0 "$MODDIR/Photos.apk"
  mount -o bind "$MODDIR/Photos.apk" "$target"
  ```
- This prevents Google Photos from launching with the unmodified base APK during system startup.

### Layer 3: System Property Injection (system.prop)
- The module provides `/data/adb/modules/gphotos-unlimited/system.prop` containing:
  ```properties
  ro.product.model=Pixel XL
  ro.product.brand=google
  ro.product.manufacturer=Google
  ro.product.device=marlin
  ro.product.name=marlin
  ```
- Magisk loads these properties at early boot via `resetprop`, ensuring `Build.MODEL`, `Build.MANUFACTURER`, and `Build.BRAND` report as Google Pixel XL to any framework query.

### Layer 4: System Feature Declarations (pixel_2016_exclusive.xml)
- The module injects `/system/etc/sysconfig/pixel_2016_exclusive.xml` into Android's framework configuration:
  ```xml
  <?xml version="1.0" encoding="utf-8"?>
  <config>
      <feature name="com.google.android.apps.photos.NEXUS_PRELOAD" />
      <feature name="com.google.android.apps.photos.nexus_preload" />
  </config>
  ```
- Android's Package Manager exposes these flags (`pm list features`), satisfying Google Photos' entitlement check for preloaded Pixel hardware.

### Layer 5: Store Detachment (gphotos-detach)
- The module ships `/system/bin/gphotos-detach`, executed during `service.sh`.
- It removes `com.google.android.apps.photos` from Google Play Store's local SQLite database (`Finsky`), preventing Google Play Store or Aurora Store from automatically overwriting the patched APK with upstream releases.

---

## 4. Boot Persistence & Regression Fix

### Root Cause of Initial Reboot Loss
In unhardened module setups:
1. `post-fs-data.sh` called `umount -l` without remounting during early boot.
2. `service.sh` waited through a boot-complete polling loop and sleep interval before running `bind_apk`.
3. Early background start of Google Photos executed against the unmodified base APK.
4. Google Play Services detected default container identity (`ro.product.model = WayDroid x86_64 Device`) without `NEXUS_PRELOAD` feature declarations, revoked the tier, and wrote `unlimited_reason = -1` into `accounts.xml`.
5. Once `service.sh` eventually mounted `Photos.apk`, the unpatched code remained resident in memory because `service.sh` did not kill the running process.

### Hardening Implementation
1. **Immediate Mount**: `post-fs-data.sh` mounts `Photos.apk` at early boot prior to Zygote initialization.
2. **Property Injection**: Added `system.prop` with Pixel XL properties to satisfy early GMS check-ins.
3. **Feature Injection**: Added `pixel_2016_exclusive.xml` under `/system/etc/sysconfig/`.
4. **Process Cleanup**: `service.sh` runs `am force-stop com.google.android.apps.photos` following detachment checks, ensuring any transient process restarts with the spoofed tier.

---

## 5. Host & Desktop Integration

### A. Host Media Storage Permissions
Waydroid maps `/sdcard/` to `~/.local/share/waydroid/data/media/0/` on the Linux host. Android creates this directory under UID/GID `1023:1023` (`media_rw`) with mode `0770`, leading to host permission errors in non-root tools (e.g. Yazi, Thunar).

Recursive POSIX ACLs provide the host user access without altering Android internal file ownership:
```bash
sudo setfacl -R -m u:onyx:rwx,d:u:onyx:rwx ~/.local/share/waydroid/data/media
```

### B. Double-Click & Drag-Drop APK Installation
1. **Direct Window Drag-and-Drop**: Waydroid Wayland client surfaces do not implement data-device drag-and-drop from the host compositor. Dropping files onto the Waydroid window has no effect.
2. **Terminal Drag-and-Drop**: Run `waydroid app install ` in a terminal and drag the `.apk` file into the terminal window to populate the path, then press Enter.
3. **Double-Click Handler**:
   - Helper script: `~/.local/bin/waydroid-apk-install` (staged in chezmoi at `~/.local/share/chezmoi/dot_local/bin/executable_waydroid-apk-install`). Checks container and session status, starts Waydroid in the background if stopped, waits for the client bridge, runs `waydroid app install`, and dispatches desktop notifications.
   - Desktop entry: `~/.local/share/applications/waydroid-apk-install.desktop` registers MIME type `application/vnd.android.package-archive`.
   - MIME default: `application/vnd.android.package-archive=waydroid-apk-install.desktop` set in `~/.config/mimeapps.list` and chezmoi.
   - Thunar context menu: Registered `Install in Waydroid` custom action in `~/.config/Thunar/uca.xml`.

### C. Host-to-Guest Media Directories


**Protected accepted baseline — Waydroid shared-media ID mapping (2026-12-01, user accepted after live restart):** Preserve the current implementation as the stable shared-storage contract. Canonical scripts: `dot_local/bin/executable_waydroid-launcher`, `executable_waydroid-media-bind`, `executable_waydroid-media-permissions`, `executable_waydroid-windows-share` (same directory). Linux `/mnt/Games/Other/Media` and the optional Windows Pictures, Videos and Movies bind only their existing approved media roots, with private, writable, ID-mapped mounts; source GID 1000 appears as media_rw GID 1023 in the Android view. Keep original source ownership, protected mountpoint parents, and both original NTFS3 volume options unchanged. Do not revert to ACL-only sharing, ordinary shared-propagation binds, global permission changes, or a resident permission watcher. Keep pre-start owning-group permission reconciliation and non-activating systemd/LXC stopped-state checks; never query the auto-activating Waydroid D-Bus status API before cold mount migration. Validate exact mount identities, private propagation, absence of source-tree Windows aliases, and GID 1023 in both guest backing views before scanning. Do not unmount an active backup session. Preserve Photos account/database state and scoped media-management access; do not manually delete unverified originals. No new persistent service. Use managed `waydroid-restart` for clean restart. Any proposed change to this baseline requires explicit user approval and equivalent regression evidence. Earlier ACL-only and migration-pending notes below are historical, superseded by the successful 23:58 cold-start verification. Root cause of ACL disappearance itself remains unproven; observed consequences were scanner AccessDeniedException and 11,493 pruned index rows. D-Bus autoactivation and propagated Windows aliases were independently identified migration blockers. Accepted live result: four private rw ID-mapped mounts, zero source aliases, 10,741 images + 966 videos retained, zero unexpected missing files, zero scanner access-denied/fatal/invalid-URI errors; 15 startup index deletions restored by reconciliation (not physical file deletions). For future regression checks use `findmnt -R -M ~/.local/share/waydroid/data/media/0/Shared -o TARGET,SOURCE,PROPAGATION,VFS-OPTIONS`, verify GID 1023 in host mapped and both guest views, compare MediaStore counts with current files, and inspect startup logcat and `~/.local/state/waydroid/media-startup.log`. Do not hardcode historical file counts as a future requirement after legitimate additions/deletions. Cloud backup completion, three failed items and long-term retention remain separate outstanding checks. This is a documentation baseline lock, not immutable filesystem attributes or a new daemon.

**Live cold-start verification (2026-12-01, 23:58 IST):** User restarted using the managed menu. New container PID 639269; startup log records gid=1023. All four host binds are private, rw and idmapped; all corresponding raw and pass-through guest paths report GID 1023 and matching source identities. Original Games media root retains GID 1000; zero propagated Windows aliases. Phone index retained 10,741 images and 966 videos; zero unexpected missing imported files. REASON_MOUNTED recorded 15 index deletions, REASON_DEMAND restored 15 with zero deletions; net index count retained. No AccessDeniedException, fatal exception or Invalid Uri in inspected startup logcat. Google Photos running; screenshot shows 1,656 pending and three unable to back up. Real cold-start migration/phone-index retention verified; cloud backup completion and long-term retention not yet established. No further runtime changes during verification.


**ID-map migration guard correction (2026-12-01, 23:54 IST):** The stopped-state test previously queried `waydroid status`, whose D-Bus `get_object(id.waydro.Container)` can activate the container daemon via its installed D-Bus service. Replaced cold-state checks with non-activating systemd ActiveState/MainPID and LXC `lxc-info`; guard stale-session detection before D-Bus status. Cold launch refuses legacy GID 1000; a verified already-running legacy session may continue until stopped. Isolated migration initially exposed three read-only propagated Windows aliases under the original Games media tree. Validate exact bind identities and detach only those known aliases while systemd and LXC are stopped. New scoped ID-mapped binds are private; verify GID 1023, private propagation, exact identities and absent source-tree aliases. Do not make global mounts private or alter partition mount options. Real-mount private-namespace test with mocked daemon/LXC states passed twice: no cold D-Bus call, ambiguous daemon state rejected, running legacy preserved, four shares migrated to 1023 with no source aliases, repeat preparation idempotent, recursive raw and nonrecursive backing bind simulation retained GID 1023. Test evidence and prechange scripts: `~/.local/state/waydroid/waydroid-idmap-guard-b76hke1p/`. Three changed scripts installed with syntax and source/live parity checks; 13,878-object legacy permission audit zero defects; both source volumes writable; container PID 624444 preserved and residency findings zero. Current running session still uses legacy GID 1000 by design. Next user-initiated clean restart is required for real Android startup/index-retention acceptance. Check systemd without activating D-Bus during cold migration; inspect logcat after service is running. Startup log `~/.local/state/waydroid/media-startup.log`. No media deletion, service restart, global mount change, broad apply, commit or push.


**Cold-start follow-up (2026-12-01, 23:42 IST):** User restarted via the managed desktop entry. New container PID 624444, all 10,741 phone images and 966 videos retained; all 13,013 expected imported files remain present. Startup REASON_MOUNTED: 39 inserts, 16 deletes; REASON_DEMAND: 16 inserts, zero deletes. One scanner AccessDeniedException at Shared/Windows/Pictures; no fatal exception or Invalid Uri in inspected logs. Host and both guest Shared views still reported GID 1000, not the intended mapped GID 1023; the ID-map migration did not take effect. Legacy permission audit returned zero defects. Source/live launcher parity verified. This is successful phone-index retention on a legacy mount, not acceptance of the permanent ID-mapped configuration. Determine why the stopped-container migration guard skipped before another controlled restart. No restart, mount changes or database modifications during this check.


**Shared-media restart hardening (2026-12-01, 23:37 IST; deployed, cold-start acceptance pending):** Named media_rw access ACLs disappeared again while the guest was running, even though the share mount stayed intact. Host and guest chmod probes preserved ACLs, so the exact ACL-loss trigger remains unknown. Replaced dependence on named ACLs with a scoped NTFS3 group-only ID-mapped bind: host GID 1000 and Android media GID 1023 are swapped in the bind view; UID mapping and other GIDs remain unchanged. Host source paths, volume mount options and file contents are unchanged. The launcher reconciles owning-group permissions before startup and again before scanning, migrates only known legacy binds with the container fully stopped, pre-mounts optional Windows roots, verifies guest mount identity including GID, extends early backing-bind readiness, and forces a new index scan after permission repairs. Existing root/Windows mountpoint parents stay non-writable to media_rw. Added `waydroid-media-bind` and `waydroid-media-permissions`; updated `waydroid-launcher` and `waydroid-windows-share`. Current legacy session kept running, retaining compatibility ACLs. Audited 13,878 objects; repaired 13,289 owning-group/default or compatibility permissions; follow-up check zero defects. Isolated NTFS3 ID-map fixture verified read/create/delete without named ACL and protected root; real-tree private-namespace access audit passed 13,638 files and 239 directories across Linux and Windows. All four scripts installed with exact canonical/live byte parity and syntax checks; residency audit zero findings. No service restart, broad chezmoi apply, new service, cloud/Android DB modification or media deletion. The live share still uses legacy mapping until the user's next clean `waydroid-restart`. Full Android cold-start mapping and MediaStore retention remain unverified; check counts and startup scan after restart before accepting permanent resolution. Rollback scripts: `~/.local/state/waydroid/waydroid-idmap-sjirtzzz/`; ACL rollback: `~/.local/state/waydroid/media-acl-before-nqrkl4ot`.


**Phone import restart regression (2026-12-01, 23:21 IST):** All 13,013 remaining imported files (26,969,766,588 bytes) were present under `/mnt/Games/Other/Media/phone_photos` after the user-authorized removal of 16 recycle-bin videos. The 23:03 startup scan pruned 11,493 MediaStore entries; phone-media counts fell from 10,741 images / 966 videos to 503 / 104. Mount identities and guest Shared visibility were intact, but ModernMediaScanner reported AccessDeniedException on imported directories. Host ACL audit of manifest-backed files and their parents plus GSR Desktop found 15 directories and eight files missing effective media_rw group 1023 ACLs. Restored only those access/default ACLs, saved prior ACLs in `~/.local/state/phone-media-import-20261201/restart-acl-repair-20261201.before`, and verified zero remaining defects in the audited scope. Live Shared rescan inserted 11,435 rows with zero deletions and restored 10,741 images / 966 videos. No media contents, private Photos database, launcher, service or session were changed. Cause of ACL loss and retention on another cold start remain unverified; do not infer backup completion from a reduced queue until the MediaStore count and cloud status are checked.

**Optional Windows media share (2026-12-01):** `waydroid-launcher` invokes `waydroid-windows-share` after the main Games share is ready. It exposes `/mnt/windows/Users/Administrator/{Pictures,Videos}` and `/mnt/windows/Movies` under `/sdcard/Shared/Windows/{Pictures,Videos,Movies}` using writable bind mounts (user explicitly authorized write/delete on 2026-12-01). Checks exact mount identity and writable flags in both Android views, refuses nonempty/foreign targets, and skips an unavailable Windows partition. Windows source directories receive scoped media_rw ACLs; Pictures and Videos/Captures owner write permission restored. No system directories exposed. All three live guest paths, both mount layers, repeated helper execution, source/live parity and a PNG SHA-256 passed. Existing Linux media access retained, residency audit zero findings. No new service, no restart, no copy. Cold-start retest pending. Prior launcher backup: `~/.local/state/waydroid-windows-share-backup.RAGvHuO9/`.

**Google Photos Free up space crash (2026-12-01):** Live logcat showed repeated fatal `IllegalArgumentException: Invalid Uri: content://media/external/images/media/1000000097` at `MediaStore.createWriteRequest`. Queries of both external and external_primary returned no matching item. MediaStore had only three image rows and no videos before repair; filesystem read/write and disposable MediaStore deletion had already passed. Force-stopped Photos, cleared its cache only (`pm clear --user 0 --cache-only com.google.android.apps.photos`), and scanned the mounted Shared tree with `sudo -n waydroid shell -- content call --uri content://media --method scan_file --arg /storage/emulated/0/Shared`. Scan completed successfully: 2,513 image rows and 48 video rows; Photos relaunched and three appops remain allow. Account data, media originals and other apps preserved. Follow-up: the 13:41 cold-start MediaProvider REASON_MOUNTED scan discarded 2,511 image and 48 video index rows while the nested share was not yet visible. Google Photos retained a stale device_mgmt_batch of 2,519 entries / 7,968,293,105 bytes, including the missing URI. Cache-only clearing was insufficient. With Photos stopped, a SQLite backup of gphotos1.db was created and quick_check passed, then only that generated batch and its batch_type=2 mapping were invalidated transactionally as the Photos UID. No backup history, account data or media files were deliberately deleted. Database integrity passed; rescan restored 2,513 images and 48 videos; stale batch count became zero. Backup in guest `/data/local/tmp/waydroid-photos-cleanup-repair-20261201/gphotos1.db` (private, do not publish). The user reported success and showed Nothing to free up; accepted this working baseline on 2026-12-01. That screen alone does not prove the original 7.97 GB was deleted or that every file is backed up. Do not manually delete files using the stale batch or inferred cloud matches. Use Photos Free up space for confirmed backed-up items only. Follow-up 2026-12-01 at 19:56 IST: Photos regenerated a 2,531-item / 7,629,117,179-byte cleanup batch with all IDs resolvable. After restarting only Photos, user invoked Free up space and app reported 7.63 GB freed. MediaProvider logs attribute deletion to com.google.android.apps.photos; cleanup batch count zero. Host Screenshots 1,706 -> 3, Recordings 20 -> 1, Surya 1,377 -> 590; previously checked screenshot absent. Approximately 7.61 GB of logical host file bytes removed across these Linux directories; Games partition 387 GiB available. Actual user-driven cleanup and host deletion verified; independent cloud-copy verification and full cold-start retention remain pending. No manual real-media deletion, database reset or new service during follow-up.

**Dedicated Games media share (2026-12-01):** `/mnt/Games/Other/Media` is bind-mounted onto `~/.local/share/waydroid/data/media/0/Shared` (Android `/sdcard/Shared`). The obsolete `~/Shared` symlink was removed. `waydroid-launcher` ensures this exact bind mount before container startup, refuses unexpected mounts, nonempty unmounted targets, or an unavailable Games partition. No fstab entry, daemon or copy. Host mount source is NTFS3 `/dev/nvme0n1p5[/Other/Media]`. On 2026-12-01 the guest raw `/data/media/0/Shared` was populated but `/sdcard/Shared` was empty: vold creates a non-recursive bind at `/mnt/pass_through/0/emulated`. A second scoped bind from `/data/media/0/Shared` to `/mnt/pass_through/0/emulated/0/Shared` immediately exposed the folders in the FUSE view. The launcher now attempts this second mount early during cold start, before waiting for the app bridge, with a vold-parent identity guard, bounded retry, lock and nonempty/foreign-mount protection; it verifies the public view again after bridge readiness. After both Linux and optional Windows shares are ready, it scans Shared once per verified mount generation using a runtime stamp and lock. Skips scan on missing/unverified media mounts or absent expected Windows volume. No background watcher or automatic private Photos database edits. Source/live parity, shell syntax, warm launch, scan stamp and database integrity passed; cold-start index retention after this change remains pending. Prior launcher backup: `~/.local/state/waydroid-media-index-launcher-backup.ijSQGJxQ/`. Android media group 1023 received read/traverse ACLs on the media library; default read ACLs were set on capture directories. Four AndroidMedia directories already owned by 1023:1023 rejected ACL changes and were left unchanged. A screenshot read through `/sdcard/Shared` matched the host SHA-256 after the ACL fix. Later on 2026-12-01 the user explicitly authorized write/delete of original Linux and Windows shared media. Added group 1023 write ACLs to 72 directories and 3,123 files and inheritable directory ACLs; four already media_rw-owned directories preserved. Windows Pictures, Videos and Movies mounts converted to rw live. Disposable create/edit/delete as media_rw through /data/media/0/Shared passed in all six Linux media trees and Windows Videos/Movies; create/delete also passed for Windows Pictures and Captures after restoring owner write. Direct /sdcard writes from synthetic UID 1023 were denied by Android storage policy. Follow-up 2026-12-01: Android MediaStore scan and deletion through shell UID 2000 removed disposable PNGs on both Linux Screenshots and Windows Pictures, confirming the provider can delete host files. Google Photos package com.google.android.apps.photos had WRITE_MEDIA_IMAGES/VIDEO denied and MANAGE_MEDIA default; user explicitly requested deletion support, so only these three appops were set to allow and verified. No global scoped-storage bypass or all-files grant. Repaired missing/effectively restricted ACLs on 36 directories and 1,338 files (audit 72 dirs, 3,123 files); backup ~/.local/state/waydroid-media-acl-repair-olnjpx77/acl.before. The user subsequently accepted the repaired cleanup screen; actual bulk deletion of the former 7.97 GB was not independently verified. Top-level share/mountpoint parents remain protected. Google Photos Free up space may permanently delete host originals. ACL backup: ~/.local/state/waydroid-media-write-35_y7t46/acl.before; launcher backup: ~/.local/state/waydroid-write-launcher-backup.R7N8ucP7/. No restart or actual media deletion. Source/live launcher syntax and parity passed; Waydroid was stopped before a full cold-start retest. ACL rollback files and prior launcher are in `~/.local/state/media-share-config-backup-20261201/`. Only the media library is exposed, not the whole Games partition.
Host media directories map directly to Android emulated storage:
- `~/.local/share/waydroid/data/media/0/DCIM/Camera/` -> `/sdcard/DCIM/Camera/` (Scanned and backed up by default).
- `~/.local/share/waydroid/data/media/0/Pictures/` -> `/sdcard/Pictures/` (Configured under "Back up device folders" in Google Photos settings).
- `~/.local/share/waydroid/data/media/0/Download/` -> `/sdcard/Download/`.

To force an immediate media library indexing scan for a newly copied file:
```bash
sudo waydroid shell -- am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file:///sdcard/DCIM/Camera/<filename>
```

---

## 6. Container Lifecycle Commands

**Managed desktop menu routing (2026-12-02):** The Foto application menu's Waydroid, Restart Waydroid and Stop Waydroid entries (including main desktop actions) invoke the on-demand `waydroid-menu {start,restart,stop}` dispatcher, which calls the existing protected lifecycle helpers and reports nonzero exits through a desktop notification. Latest per-action output: `~/.local/state/waydroid/menu-{start,restart,stop}.log`. Stop avoids the auto-activating D-Bus API when the service is inactive and verifies systemd/LXC stopped state before reporting success. The APK installer previously bypassed media/driver preparation by directly starting the container; it now validates readable APK paths before any startup, calls `waydroid-launcher --ensure-only`, and refuses installation on failed shared-media readiness/index refresh. `Install in Waydroid` is a MIME-only handler (`NoDisplay=true`), not a standalone app-menu action; file-manager APK opening remains supported. No Foto binary, appearance, share mapping, media content or resident service changed. 14 isolated mocked dispatch/refusal/stop/notification cases and desktop validation passed; actual stop/restart/install not exercised while the user backup is running. Auto-generated per-Android-app desktop entries are separate and may still invoke upstream Waydroid directly; use the managed lifecycle entries for cold startup. Rollback/test evidence: `~/.local/state/waydroid/waydroid-menu-docs-o_q3turi/`.


Waydroid operates strictly on-demand on this workstation. Do not enable `waydroid-container.service` at system boot.

- **Launch Full UI**:
  ```bash
  waydroid-launcher       # or fish alias: wd
  ```
- **Stop Session & Container**:
  ```bash
  waydroid-stop           # or fish alias: wds
  ```
- **Clean Full Restart**:
  ```bash
  waydroid-restart        # or fish alias: wdr
  ```
- **Launch Google Photos Directly**:
  ```bash
  waydroid app launch com.google.android.apps.photos
  ```

---

### Crash-loop correction: direct subsurfaces disabled (2026-11-10)

Repeated compositor and SurfaceFlinger SIGABRT core dumps, with `hwcomposer.waydroid.so` frames at +0x52854/+0x557f3, were observed under Venus on Sway while the driver verifier passed. The persisted option `persist.waydroid.use_subsurface = true` routed Android buffers through direct Wayland subsurfaces. An upstream issue documents this same hwcomposer-to-SurfaceFlinger crash cascade on another non-KWin compositor: https://github.com/Shiro836/waydroid-nvidia/issues/21. Exact crash symbolization on Sway is outstanding.

The targeted repair is `persist.waydroid.use_subsurface = false` in `/var/lib/waydroid/waydroid.cfg`, followed **with Waydroid stopped** by offline `waydroid upgrade -o` to regenerate `waydroid_base.prop`, then ordinary `waydroid-launcher`. Backup: `/var/lib/waydroid/waydroid.cfg.before-sway-subcomp-20261110-225354`. Runtime property, generated config, guest IP, Waydroid UI, Settings and Play Store were verified; compositor process IDs stayed constant through multiple app switches and no new core dumps were observed over the short test window. Long-term stability still needs observation.

Upstream `waydroid-nvidia-setup` writes the default true value on graphics-mode changes, so the managed `waydroid-driver-ensure` now calls `waydroid-subsurface-ensure` after such setup. The latter checks/repairs only this property (polkit when required), never resets Android data and refuses to rewrite the config while an Android session is active. Read-only audit: `waydroid-subsurface-ensure --check` or `waydroid-driver-ensure --check`. No new daemon or autostart service.

### Stale running-session detection and recovery (2026-11-10)

After the Venus compatibility repair, an Android session remained RUNNING and its app bridge responded, but the guest IP became UNKNOWN and the Sway Waydroid surface was missing. Calling `show-full-ui` returned success without opening Android. A managed `waydroid-restart` recovered the window, DHCP and installed apps without an Android-data reset. The earlier SurfaceFlinger crashes were observed, but a precise causal connection is not established.

`waydroid-launcher` now checks this specific triple condition on explicit launch only: running session, unknown guest IP and no Sway Waydroid window. After a second check two seconds later, it runs the preexisting `waydroid-stop` and resumes normal startup. No intervention happens with a visible window, valid guest IP or inaccessible Sway state; no background polling service is installed. Log: `~/.local/state/waydroid/session-recovery.log`. Five mock scenarios and a healthy real no-restart test passed; natural recurrence is not yet reverified.

### NVIDIA driver updates (on-demand self-repair, 2026-11-10)

`waydroid-launcher` now invokes `waydroid-driver-ensure --ensure` before starting the container. Healthy configurations remain untouched; failed checks invoke the installed upstream setup through graphical polkit, retry the selected mode, and fall back to Venus if native NVIDIA ABI compatibility is unavailable. This may require approving a polkit authentication dialog. After setup the container unit is disabled at boot again, and the launcher re-reads the driver mode so it starts the correct user renderer. No persistent startup service, timer, Android reset or automatic switch back to native mode is used.

```bash
waydroid-driver-ensure --check          # read-only active-driver verification
waydroid-launcher                       # normal on-demand launch (self-checking)
waydroid-stop                           # cleanly stop both Waydroid services
waydroid-driver-ensure --prefer-native  # opt-in retry after new upstream NVIDIA support
```

Recovery log: `~/.local/state/waydroid/driver-recovery.log`. Previous native setup retained at `/var/lib/waydroid/before-source-native-20261110-190400/`. The 2026-11-10 driver repair itself and the healthy-launch check passed; the automated fallback branch is pending a future real driver mismatch.

## 7. Maintenance & Operation Contracts

1. **Keep Google Photos detached from Play Store auto-updates**:
   `zygisk-detach` (`v1.24.0`, plus companion GUI app `com.jhc.detach` `v1.4`) detaches `com.google.android.apps.photos` from Play Store without modifying Play Store SQLite triggers.
2. **Keep `waydroid_gphotos_pixel` enabled (and Photos off MagiskHide / DenyList)**:
   The module `waydroid_gphotos_pixel` in Kitsune Mask provides process-scoped Pixel XL spoofing for the official Google Photos APK (`8.2.1.1033886229`). Do not add Photos to MagiskHide / DenyList (`FORCE_DENYLIST_UNMOUNT` / unmount breaks LXC process attach).
3. **Do NOT execute `waydroid init -f`**:
   Overwriting the container destroys `/data` and systemless overlays. Host package updates (`pacman -Syu` / `paru`) and NVIDIA setup reruns (`waydroid-nvidia-setup`) do not touch `/data` and are safe.
4. **Update locks (pacman + Android OTA + NVIDIA driver resilience)**:
   - `/etc/pacman.conf` sets `IgnorePkg = waydroid-nvidia-bin waydroid` (backup: `~/.local/state/waydroid/pacman-lock-backup/pacman.conf.before`) so rolling upgrades do not silently replace `/usr/bin/waydroid` or `/usr/lib/waydroid-nvidia/` (`nvidia-*` packages remain un-ignored to avoid partial-upgrade kernel/GPU breaks).
   - `org.lineageos.waydroidupdater` inside Android is disabled (`pm disable-user --user 0 org.lineageos.waydroidupdater`, `enabled=3`) so OTA `system.img`/`vendor.img` updates do not overwrite the rooted overlay base. (`waydroid upgrade -o` offline property regeneration still works.)
   - `nvidia_driver_mode = venus` decouples Waydroid from host NVIDIA kernel driver versions, and `waydroid-launcher` runs `waydroid-driver-ensure --ensure` on launch to verify `venus` and `persist.waydroid.use_subsurface=false` without stalling across host NVIDIA updates.
5. **Preserve Overlay Architecture**:
   Root and system customizations are contained in `/data/adb/modules/` and `/var/lib/waydroid/overlay/system/`. Base system images (`system.img`, `vendor.img`) remain pristine.

---

## 8. Verification & Diagnostic Checklist

Run these commands to verify the complete runtime chain:

```bash
# 1. Verify container and session status
waydroid status

# 2. Verify global Waydroid device model is preserved (spoofing is scoped to Photos only)
sudo waydroid shell getprop ro.product.model
# Expected output: WayDroid x86_64 Device

# 3. Verify NEXUS_PRELOAD system features
sudo waydroid shell pm list features | grep -i nexus
# Expected output: feature:com.google.android.apps.photos.NEXUS_PRELOAD

# 4. Run full module + runtime verification (reproducible ZIP, Zygisk readback, shared media, Venus)
~/Projects/waydroid-gphotos-pixel/tests/verify_module.sh

# 5. Verify Google Photos package version and zygisk-detach status
sudo waydroid shell dumpsys package com.google.android.apps.photos | grep versionCode
# Expected output: versionCode=52722177 (official 8.2.1.1033886229)
sudo waydroid shell /data/adb/modules/zygisk-detach/detach list
# Expected output: com.google.android.apps.photos

# 6. Verify non-root host media directory access
ls -la ~/.local/share/waydroid/data/media/0/Download/
# Expected: listings without 'Permission denied'
```

**2026-12-09 Google Photos desktop launcher (deployed):** Added the managed Google Photos desktop entry and standalone icon for Foto and other desktop menus. Exec=waydroid-menu photos dispatches the fixed package com.google.android.apps.photos through the existing waydroid-launcher, retaining driver, media, session readiness and error notification behavior. Output is recorded in ~/.local/state/waydroid/menu-photos.log. Desktop file validation, Bash syntax and source/live parity passed. Tested from the actual Sway session with Waydroid initially stopped: container/session started, guest IP became valid, package was present and the focused Sway surface was waydroid.com.google.android.apps.photos. The existing startup helper repaired one media ACL (rollback ~/.local/state/waydroid/media-acl-before-6s8ke6hj); subsequent audit found zero repairs needed. Waydroid remains running for user use, disabled at boot; residency audit has zero findings. No new service, package or GPU configuration change. Menu discovery was checked through desktop entry metadata, not a physical Foto keypress. Backup: ~/.local/state/google-photos-launcher-n4aWpiT6/.
