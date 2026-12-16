# Waydroid shared media — operating contract

Status: 2026-12-03 11:29 IST. The accepted mount architecture is deployed; Waydroid and Venus are currently inactive and disabled at boot. Both original NTFS3 volumes are mounted, but no Waydroid media binds are attached. The unmounted Shared placeholder is on Btrfs, not the media library. Its GID 1023 alone is NOT proof that a share is mounted. Running-state evidence below is dated; do not start Android solely to refresh documentation.

## Canonical paths and ownership

| Original host directory | Android public path |
| --- | --- |
| /mnt/Games/Other/Media | /sdcard/Shared |
| /mnt/windows/Users/Administrator/Pictures | /sdcard/Shared/Windows/Pictures |
| /mnt/windows/Users/Administrator/Videos | /sdcard/Shared/Windows/Videos |
| /mnt/windows/Movies | /sdcard/Shared/Windows/Movies |

The Games library currently contains AndroidMedia, Photos, Recordings, Screenshots, Videos, Windows (mount placeholders) and phone_photos (`Surya` was removed at user request on 2026-12-10). These names were checked on 2026-12-10; inventories change after legitimate cleanup. The full source layout and capture routing belong to [media-library.md](../../system/storage/media-library.md). The obsolete home Shared symlink is not the interface.

The host bind target is `~/.local/share/waydroid/data/media/0/Shared`. Inside Android the raw view is `/data/media/0/Shared`, the vold backing view is `/mnt/pass_through/0/emulated/0/Shared`, and the public view is `/storage/emulated/0/Shared` (alias `/sdcard/Shared`). The same relative Windows paths exist at each layer. Bind mounts do not copy files: deletion through the Android view can permanently remove the original Linux or Windows file.

The protected design uses scoped private read/write group-ID-mapped NTFS3 binds. Source GID 1000 maps to Android media_rw GID 1023; the reverse mapping preserves other IDs and UID mapping is unchanged. Do not change partition-wide NTFS options, ownership, source aliases, or grant global storage access. Owning-group permissions are reconciled only within the approved media trees; protected mountpoint parents must remain protected. ACL-only sharing is historical, not the accepted cold-start design.

## Managed entrypoints and implementation

| Public command in ~/.local/bin | Canonical chezmoi implementation |
| --- | --- |
| waydroid-launcher | dot_local/bin/executable_waydroid-launcher |
| waydroid-media-bind | dot_local/bin/executable_waydroid-media-bind |
| waydroid-media-permissions | dot_local/bin/executable_waydroid-media-permissions |
| waydroid-media-scan | dot_local/bin/executable_waydroid-media-scan |
| waydroid-photos-cleanup-repair | dot_local/bin/executable_waydroid-photos-cleanup-repair |
| waydroid-windows-share | dot_local/bin/executable_waydroid-windows-share |
| waydroid-stop | dot_local/bin/executable_waydroid-stop |
| waydroid-menu | dot_config/scripts/virtualization/executable_waydroid-menu |
| waydroid-restart | dot_config/scripts/virtualization/executable_waydroid-restart |
| waydroid-apk-install | dot_config/scripts/virtualization/executable_waydroid-apk-install |

All eight source/live comparisons passed on 2026-12-03. The last three public commands are compatibility symlinks to ~/.config/scripts/virtualization/. Edit the actual canonical implementation, not its alias. See [script consolidation](../../system/desktop/script-consolidation.md).

Use the managed Foto Waydroid / Restart Waydroid / Stop Waydroid entries or their equivalent `waydroid-menu start|restart|stop` commands as the desktop user. Do not call upstream raw session/container startup to bypass storage preparation. Auto-generated Android application entries may bypass it on cold launch. APK installation uses launcher --ensure-only.

Startup contract:
1. Reconcile source permissions; verify mounted source volumes, exact allowed paths, group identity and empty unmounted targets.
2. Prepare the private host binds (including optional Windows roots) before cold LXC startup. Use non-activating systemd and lxc-info checks; waydroid status can activate D-Bus when stopped.
3. Once vold creates the non-recursive backing parent, attach the verified raw Shared tree and Windows children to the corresponding backing paths. Check identities, avoid hiding files, and retry within the existing bounded startup window.
4. After client bridge readiness, recheck both guest views, public visibility and writable Windows shares. Reconcile permissions again. Scan Shared once per verified mount generation (or after permission repairs), with the existing lock/stamp. Do not scan an incomplete or foreign mount tree.
5. Open the requested UI. An unsuccessful media check is not a successful media startup even if Android boots. Do not add a resident watcher or change GPU mode to repair media.
6. Stop with the managed lifecycle, confirm systemd inactive/MainPID 0 and LXC STOPPED. Explicitly verify whether host binds remain; stopping is not by itself proof of detachment.

## Read-only checks

Run agent-context system first and read repository AGENTS.md. The following commands are diagnostic only; run guest checks only after confirming LXC is already RUNNING.

~~~bash
systemctl show waydroid-container -p ActiveState -p MainPID
sudo -n lxc-info -P /var/lib/waydroid/lxc -n waydroid -sH
findmnt -R -M "$HOME/.local/share/waydroid/data/media/0/Shared" -o TARGET,SOURCE,FSTYPE,VFS-OPTIONS,PROPAGATION
stat -c '%d:%i:%g %n' /mnt/Games/Other/Media "$HOME/.local/share/waydroid/data/media/0/Shared"
tail -30 "$HOME/.local/state/waydroid/media-startup.log"
~~~

When running, expect four private rw host binds if all optional sources are available, exact approved source identities and mapped GID 1023. Compare device/inode to source and GID to the mapped view. When stopped and detached, expect no exact Shared mount; findmnt -T may show the enclosing home Btrfs mount instead.

~~~bash
sudo -n waydroid shell -- stat -c '%d:%i:%g' /data/media/0/Shared /mnt/pass_through/0/emulated/0/Shared
sudo -n waydroid shell -- ls -d /sdcard/Shared /sdcard/Shared/Windows/{Pictures,Videos,Movies}
sudo -n waydroid shell -- content query --uri content://media/external/images/media --projection _id
sudo -n waydroid shell -- content query --uri content://media/external/video/media --projection _id
sudo -n waydroid shell -- logcat -b crash -d
~~~

Compare all approved nested mount identities in both guest backing layers, not just the main directory. Check actual file bytes using a selected known file's host/guest SHA-256, not only thumbnails. Compare MediaStore path/ID pairs across controlled restarts; stable totals alone do not prove stable IDs. Test writes/deletion only with disposable fixtures and explicit approval. Do not dump private media paths, account identifiers or database contents to public logs.

Logs: ~/.local/state/waydroid/menu-{start,restart,stop}.log, media-startup.log in the same directory, /var/lib/waydroid/waydroid.log, Android logcat. Runtime index stamp: ${XDG_RUNTIME_DIR:-/run/user/1000}/waydroid-shared-media-index.stamp. Logs must remain user-writable; dispatcher replaces stale log inodes and pipes helper output through tee to avoid LXC changing ownership. See [technical history](waydroid.md).

## Google Photos: backup and cleanup are distinct

The user explicitly authorized Android removal of local originals already backed up to Google Photos using its Free up space function. Never infer cloud verification from a queue count, a successful scan or an empty cleanup list. Check important cloud copies independently. Do not manually delete real media or invoke a bulk cleanup on the user's behalf without specific authorization.

- Prior disposable MediaStore deletions on both NTFS volumes passed. Photos-only WRITE_MEDIA_IMAGES, WRITE_MEDIA_VIDEO and MANAGE_MEDIA appops were allowed in the running session on 2026-12-02. Recheck if needed; no broad permission bypass.
- The 2026-12-01 accepted cold start retained indexed media, but scanner rows were deleted and recreated. Earlier ACL loss and incomplete backing view were documented causes of index pruning. Full ID retention across restart is NOT verified.
- On 2026-12-02 at 19:57, Free up space crashed at MediaStore.createWriteRequest with Invalid Uri. Of 1,136 generated cleanup entries (17.11 GB), 466 referred to obsolete IDs; all 466 original files still existed and were indexed under new IDs. All four mounts were correct. A narrowly scoped recovery, after Photos was stopped and its database backed up, invalidated only the generated type-2 cleanup batch and mapping. Android-native SQLite quick_check passed and protected table counts were unchanged. Private rollback: /data/local/tmp/waydroid-photos-cleanup-repair-20261202.xWh2Si/. This is historical evidence, not a command to automate. Actual subsequent bulk deletion was not verified.
- Automatic backup also stalled independently. A later sample showed 1,473 pending-classification records with matching current MediaStore IDs. Full-file hashes matched across host/guest. Malformed WebP/PNG and other unsupported items were observed; some foreground transitions stimulated uploads. Empty backup_queue snapshots are insufficient to prove every backup worker stopped. Neither NTFS, malformed media, application version nor job scheduling alone is established as the cause. Preserve originals and do not clear app data or blindly edit database rows.
- On 2026-12-08 at 01:20, `Free up 35.11 MB` (`28` entries in `device_mgmt_batch`) did nothing because 2 Dec 5 entries (`1809`, `1810`) held superseded MediaStore IDs (`1000050112`, `1000062206`), triggering `MediaProvider.createRequest` `Invalid Uri`. Stopped Photos, backed up `gphotos0.db*` to `/data/local/tmp/waydroid-photos-cleanup-repair-20261208/`, updated only those 2 `device_mgmt_batch.content_uri` rows to match `local_media` (`1000062230`, `1000062231`, verified `dedup_key IN remote_media`), passed `PRAGMA quick_check`, verified all 28 URIs resolve live against `content://media` with zero `Invalid Uri` errors in `logcat`, and tightened `ensure_media_fuse_share` polling in `waydroid-launcher` (`0.25s` -> `0.05s`) to reduce the cold-boot `vold` bind race.
- **Permanent cold-boot ID retention & cleanup repair tooling (2026-12-08)**: Installed `/data/adb/service.d/shared-media-bind.sh` inside Waydroid to bind `/data/media/0/Shared` (and any host-mounted Windows child shares) onto `/mnt/pass_through/0/emulated/0/Shared` in a 50ms guest loop as soon as `vold` mounts emulated storage, eliminating the cold-boot `REASON_MOUNTED` race where MediaProvider previously pruned and reassigned `/Shared` `_id`s. Also added on-demand `waydroid-photos-cleanup-repair` (`--check` / `--repair`, canonical `dot_local/bin/executable_waydroid-photos-cleanup-repair`) to stop Photos, back up `gphotos0.db*`, and re-sync any stale `device_mgmt_batch.content_uri` entries against `local_media`/`remote_media` if ever needed. Verified full cold-restart MediaStore ID retention across `waydroid-menu restart`: existing items (`1000069525`, `1000074303`) and a disposable probe (`1000074442`) retained identical `_id`s post-restart (`PROBE_VANISHED=yes` on UID 2000 MediaStore deletion). User also cleared the repaired `35.11 MB` (`28`-item) batch (`device_mgmt_batch=0`).

### 2026-12-05 Photos reinstall recovery

Old MehediHJoy module removal left 14 Photos-specific mindetach triggers in Play Store library.db, install_queue.db, localappstate.db and auto_update.db. After stopping Play Store, all four databases were backed up and only those triggers removed; quick_check passed. Official Photos 8.2.1.1033886229 (52722177, x86_64) installed from Play Store. Rev4N1 v4 caused repeated process initialization timeouts; disabled reversibly and restarted through Sway. Official Photos then launched and remained resumed beyond the prior timeout. Backup behavior on this version remains untested. Rollback: ~/.local/state/waydroid/playstore-detach-repair-5_doess1/. Do not restore obsolete detach triggers merely to reinstall Photos.

### 2026-12-05 Waydroid Google Photos Pixel compatibility module

Live diagnostics established why prior candidates failed on Waydroid (LineageOS 20, Android 13 API 33, x86_64, Kitsune Mask `v27.2-Waydroid` with `zygisk=1`, `magiskhide=1`):

- **Magisk Delta `hidelist` / `FORCE_DENYLIST_UNMOUNT` timeout**: Apps on Magisk Delta's `hidelist` (observed live with `in.startv.hotstar` and `com.google.android.verifier` spamming `failed to attach` / `start timeout` and `[magiskd] <defunct>`) or Zygisk modules calling `api->setOption(zygisk::FORCE_DENYLIST_UNMOUNT)` (used in `Rev4N1-v4` `main.cpp`) fail process attachment inside Waydroid's LXC container.
- **Vector v2.2 and Pixelify Infinity 1.5.1**: `vectord` (API 102) runs cleanly and injects into `system_server`, but `VectorConfigCache` logged `Manager is not installed`, `Enabled Modules: 0`, and `io.github.samson910022.pixelifyphotos` remained `disabled` (`notLaunched=true`).
- **Missing native x86_64 binaries**: `LimitlessPhotos.zip` and `Rev4N1` v5 lack `zygisk/x86_64.so`, while official Photos `8.2.1.1033886229` (`minSdk=32`) runs as native `x86_64`.

Built and installed a reproducible, Waydroid-specific Magisk Zygisk module (`waydroid_gphotos_pixel`, v1.0.0):

- **Source & tests**: `scripts/waydroid/waydroid-gphotos-pixel/` (`build.sh`, `tests/verify_module.sh`, native `x86_64.so` and `x86.so` compiled without glibc dependencies or `FORCE_DENYLIST_UNMOUNT`).
- **Installable ZIP**: `~/.local/state/waydroid/waydroid-gphotos-pixel/waydroid-gphotos-pixel.zip` (SHA-256 `47749a534ee83f5405bb8a5c5c0351d4d726236edc6257786e6bd180111b1d49`).
- **Scope & preservation**: Spoofs Pixel XL (`marlin`) `android.os.Build` fields (clearing `Modifier.FINAL`) and `SystemProperties` (`hookJniNativeMethods` + Zygisk PLT hooks) strictly inside `com.google.android.apps.photos` and its subprocesses while keeping `Build.VERSION.SDK_INT=33`, `Build.VERSION.RELEASE=13`, and global `ro.product.model=WayDroid x86_64 Device`. Adds `pixel_2016_exclusive.xml` (`NEXUS_PRELOAD`, `nexus_preload`, `PIXEL_PRELOAD`, `PIXEL_2016_PRELOAD`) via Magisk Magic Mount. Preserves official Photos `base.apk`, Play Store DBs, app data, the four private GID 1023 shared-media mounts, and NVIDIA Venus (`virgl_test_server --venus`).
- **Verification**: Reproducible double-build hash check, ELF/ZIP checks, managed `waydroid-menu restart`, live Java readback (`Build.MODEL=Pixel XL Build.MANUFACTURER=Google sysprop=Pixel XL NEXUS_PRELOAD=1`), and 21/21 `tests/verify_module.sh` checks passed. Opening Photos `Backup settings` and toggling Backup on (`backup_prefs_account_id=0`, `backup_prefs_storage_policy=0`) displayed `"This Pixel XL can back up unlimited photos & videos at no charge. Learn more"`. Note: the account menu only shows `"Backup is off"` while Backup is disabled; `photos.backup.backup_local_folders` remains empty until device folders are selected, and Photos write/manage appops (subsequently set to `allow` and persisted via `waydroid-launcher` and `/data/adb/service.d/photos-pin.sh` below) had been reset by the Play Store reinstall.
- **Rollback**: `sudo waydroid shell touch /data/adb/modules/waydroid_gphotos_pixel/disable` (or `remove`) followed by `waydroid-restart`, or toggle/remove in Kitsune Mask.
- **Play Store detachment (`zygisk-detach` + GUI companion)**: Audited and installed upstream `j-hc/zygisk-detach` `v1.24.0` (verified `zygisk/x86_64.so` and `zygisk/x86.so` present, zero `FORCE_DENYLIST_UNMOUNT` calls). Detached `com.google.android.apps.photos` via `/data/adb/modules/zygisk-detach/detach detach com.google.android.apps.photos` (`/data/adb/zygisk-detach/detach.bin`), restarted cleanly via `waydroid-menu restart`, and verified `zygisk-detach` loaded into `com.android.vending` (`PID 1573`) and `com.android.vending:background` without modifying Play Store SQLite databases. Also installed `j-hc/zygisk-detach-app` `v1.4` (`com.jhc.detach`, `versionCode=4`, native `x86_64`, cached at `~/.local/state/waydroid/zygisk-detach/app-release.apk`) so a launcher UI is available in the app drawer (requires granting root in Kitsune Mask on first open).
- **Background keep-alive / LMK pinning**: Added `/data/adb/service.d/photos-pin.sh` inside Waydroid to keep `com.google.android.apps.photos` in `deviceidle` whitelist (`user,com.google.android.apps.photos,10155`), standby bucket `5` (`EXEMPTED`), explicit background/wakelock and media-deletion `appops` (`RUN_IN_BACKGROUND`, `RUN_ANY_IN_BACKGROUND`, `WAKE_LOCK`, `START_FOREGROUND`, `WRITE_MEDIA_IMAGES`, `WRITE_MEDIA_VIDEO`, `MANAGE_MEDIA`) `allow`, and `/proc/<pid>/oom_score_adj` pinned at `-900` (checked every `30s`). Remove `/data/adb/service.d/photos-pin.sh` to revert.
- **On-demand live MediaStore indexing & delete appops persistence**: Added `~/.local/bin/waydroid-media-scan` (canonical `dot_local/bin/executable_waydroid-media-scan`), wired `screenshot-fullscreen` and `screenshot-region` to scan saved screenshots when `waydroid-container.service` is active, updated `waydroid-launcher` to scan per-subdir (`Screenshots`, `Videos`, `Recordings`, `Photos`, `AndroidMedia`, `Surya`, `Windows`, `phone_photos`) asynchronously on UI launches (`flock -n`) so `waydroid show-full-ui` opens immediately instead of waiting on a 150s full-tree scan, run `waydroid-media-scan --changed` on warm launches, and ensure Photos' `WRITE_MEDIA_IMAGES`, `WRITE_MEDIA_VIDEO`, and `MANAGE_MEDIA` AppOps are `allow`. Also added Fish function `share-media` (`dot_config/fish/functions/share-media.fish`) to copy/move piped or argument media files into `/mnt/Games/Other/Media/{Videos,Photos,AndroidMedia}` and trigger `waydroid-media-scan`. Note that Android MediaStore assigns each subfolder its own `bucket_id` (for example `Screenshots/Gaming` vs `Screenshots`), so new subfolders must be toggled on once under Google Photos **Back up device folders** to auto-back up. Verified live disposable PNG indexing (`content://media/external/images/media/1000050098`, and piped `share-media --move` `1000060078`) followed by Android shell UID 2000 MediaStore deletion removing the host file under `/mnt/Games/Other/Media`.
- **Full shared-media parity check (2026-12-10)**: Audited all non-hidden host photo/video files under `/mnt/Games/Other/Media` against Android `MediaStore` (`media_type IN (1,3)`). All 5 remaining JPEG-encoded `.jfif` files under `Surya/Downloads/*.jfif` were copied as `.jpg` (`g+rw`) into `/mnt/Games/Other/Media/Photos/` and indexed via `waydroid-media-scan` (`1000074486`..`1000074490`); re-diff showed `MISSING_COUNT=0` (`9,977` non-hidden host media files matched inside `9,983` `MediaStore` entries incl. `6` Windows icons), `waydroid-media-permissions` (`12,110` objects, `0` repairs), `waydroid-photos-cleanup-repair --check` (`0` stale), `waydroid-driver-ensure --check` passing (`venus`), and `verify_module.sh` `21/21`.
- **User-authorized backed-up WhatsApp/Surya cleanup (2026-12-10)**: After verifying `device_mgmt_batch=0` skipped pre-existing synced `remote_media` items under `phone_photos/Android/media/com.whatsapp/...` and `Surya/Photos/Whatsapp  videos/`, and upon explicit user instruction (`you remove those files`), exported an audited manifest (`~/.local/state/waydroid/backedup-media-cleanup-20261210/deleted-manifest.txt`) restricted to `remote_media`-verified non-sticker media (`r.state=0`, `r.upload_status=100`, `r.partial_backup=0`, `r.remote_url IS NOT NULL`, `size_bytes > 0`) and removed `7,060` files (`7,305,297,718` bytes / `6.80 GiB`), shrinking `phone_photos` (`7.2G -> 396M`) and `Surya` (`918M -> 828M`) with `212G` free on `/mnt/Games`. Rescanned via `waydroid-media-scan` (`MEDIASTORE_IMAGES=2916`, `MEDIASTORE_VIDEOS=2`), `waydroid-photos-cleanup-repair --check` (`0` stale), and `verify_module.sh` (`21/21`).
- **User-authorized `Surya` removal (2026-12-10)**: Upon explicit user instruction (`rmeover surya dir fully`), restored owner write bits on read-only `Surya/Downloads`, removed `/mnt/Games/Other/Media/Surya` completely (`828M` total removed, leaving `213G` free on `/mnt/Games`), removed `/storage/emulated/0/Shared/Surya/%` rows from Android `MediaStore`, and verified `waydroid-media-permissions` (`4,460` objects, `0` repairs), `waydroid-photos-cleanup-repair --check` (`0` stale), and `verify_module.sh` (`21/21`).
- **Standalone repository & release**: Published `https://github.com/kmanisk/waydroid-gphotos-pixel` (`~/Projects/waydroid-gphotos-pixel`) with a concise end-user Waydroid README (no diagrams) and release `waydroid-gphotos-pixel` (tag `v1.0.0`, assets `waydroid-gphotos-pixel.zip` and `waydroid-gphotos-pixel.zip.sha256`).

## Experimental app/root testing

No alternative module migration was performed in the previous audit. A Btrfs reflink clone of data is a rollback aid, not a security sandbox. The normal launcher deliberately reconnects writable originals. Do not boot untrusted root code using a clone that inherits the main account data and media mounts. A separate test environment must exclude those mounts and credentials; no change to the accepted production lifecycle without explicit authorization. Keep experiments and unverified claims separate from this operating contract.

See [Waydroid technical reference](waydroid.md), [setup history](waydroid-guide.md), and [system context](../../system/SYSTEM_CONTEXT.md).
