# Waydroid + NVIDIA on CachyOS — Setup & Troubleshooting Log

**2026-12-13 four-player IPTV trial retired (verified):** At owner request, removed Telly (com.johncorser.telly) and Tiviman (faisalnh.tiviman) from Waydroid user 0; Tiviate (app.tiviate) and TiviBro (app.tivibro.phone) were already absent at preflight. Verified all four absent and no unrelated packages removed. Retired the two source-managed TV-only launcher entries and their live counterparts, with task-local backups. Original downloaded APKs retained in `/mnt/Games/Downloads/IPTV-Players/`. Active container PID and disabled-at-boot policy unchanged; no restart, no host package changes. Supersedes the earlier player installation and launcher-access records.

**2026-12-13 Android TV player launcher access (verified):** Telly, Tiviman, Tiviate and TiviBro are installed in Waydroid user 0. Telly and Tiviman declare only LEANBACK_LAUNCHER, so the stock Android phone launcher does not list them. Added two source-managed Linux desktop entries, `waydroid-tv-telly.desktop.tmpl` and `waydroid-tv-tiviman.desktop.tmpl`, using existing protected `waydroid-launcher --ensure-only` then the explicit TV activity. Rendered source/live parity, desktop-file-validate and actual GIO dispatch verified: both target activities reached foreground; Waydroid PID 372313 unchanged, media permission audit zero repairs, lifecycle findings zero. No APK changes, Android launcher changes, new packages or permanent services. Receipt `~/.local/state/waydroid-tv-shortcuts-IN5XH6/`; test job 4df9e844f65315f451dce4d371f45dc8 exit 0.

**2026-12-12 IPTV player comparison trial (installed):** Official upstream release APKs Telly v0.2.0-70, Tiviate v0.9.0, Patina v0.2.3 stable and Tiviman v0.1.0-beta.1 saved under `/mnt/Games/Downloads/IPTV-Players/`; all four SHA-256 digests matched GitHub release asset metadata. Android 13/API 33 guest package versions verified after asynchronous registration; existing Telly (version code 2) preserved, added app.tiviate, com.hantekllc.iptvrs and faisalnh.tiviman. No existing packages removed. Patina APK is ARM-only and relies on guest translation; playback and app launch not yet tested. Strix has no published release or Actions artifact APK. No IPTV credentials configured, host package changes or container restart; service remains disabled at boot. Trial receipt `~/.local/state/iptv-apk-trial-fkK2Yo/`, job af5f7e7cd011d13053bf182a7e078b1f exit 0; final Android package verification supersedes early install polling. Goal storage was full; local receipt retained.

**2026-12-10 APK open routing (deployed):** Existing default `application/vnd.android.package-archive=waydroid-apk-install.desktop` verified via xdg-mime and GIO; PCManFM/Thunar already use the protected installer. Added Yazi explicit APK opener `waydroid-apk-install %s`, with Android MIME and apk/APK suffix rules before generic text/archive rules, preserving folder handling, other opener rules and preview behavior. Managed Yazi source/live parity and TOML semantic comparison passed. Isolated real GIO desktop dispatch of a synthetic APK with spaces and uppercase extension reached mocked protected startup and install exactly once; invalid non-APK extension rejected before startup (5d388b1219f2db94a7b254906e84440e exit0). No real APK installed, no Android app data or active container changed; service PID/state/disabled-at-boot unchanged. Actual Yazi keypress not tested; reopen Yazi if already running to load updated opener. Backup and tests `~/.local/state/waydroid-apk-open-HKIMUi/`.

**Shared storage:** use the [current shared-media operating contract](shared-media.md) before any launch, mount, permissions, backup or cleanup work. The older ACL-only instructions in this setup log are historical and do not apply to the protected NTFS3 ID-mapped shares.

## Current verified live state — 2026-11-11 (NVIDIA 620.70.06; October 22 MAINLINE vendor)

### 2026-11-11 ~02:49 IST — Vendor OTA installed; Waydroid full-window painting recovered

- The user had Waydroid Updater open and downloading vendor 20.0 dated 2026-10-22 (prior Android UI reported 2026-09-28). Fresh desktop captures at ~02:40–02:47 showed the Waydroid frame **correctly tiled** by Sway at logical 1476×902 but its Android content painting only about 997×610 logical pixels (desktop wallpaper exposed to right and below), reproducible after switching tabs/workspaces. Host output scale was 1.30 and `adb shell wm size` reported physical 1918×1172. The 65% coverage ratio suggests a Wayland integer buffer-scale mismatch under fractional output scaling, but no protocol trace proved that exact client behavior. A temporary Sway-only float->resize->retile command returned the original layout without changing the painted size.
- The **updater/user**, not this agent, replaced `/var/lib/waydroid/images/vendor.img` at **2026-11-11 02:48:31 IST** and the Android container restarted. `ro.vendor.build.version.incremental` now reads `eng.aleast.20261022.130727`; system image `system.img` was not replaced. The original 1918×1172 display resolution survived; no persistent `persist.waydroid.width/height` override was set. The attempted diagnostic `adb shell wm size` **did not run** because ADB went offline during that independent updater restart.
- After the vendor update and restart, new Sway Waydroid window ID 441 painted its **entire** 1476×902 tiled frame. A controlled workspace 2->1->2 switch, with focus returned, preserved complete rendering in a fresh screenshot. The **combination** of the new image and restart fixed the observed state; their separate causal contributions are unverified, and long-term behavior after more app switches remains to be monitored.
- Post-update: Android `sys.boot_completed=1`, session/container RUNNING, guest IP 192.168.240.112, both `waydroid-driver-ensure --check` and `waydroid-subsurface-ensure --check` returned success. `persist.waydroid.use_subsurface=false` and runtime `persist.waydroid.no_background_subsurface=true` remain; host driver mode `venus` and SurfaceFlinger GLES `ANGLE (NVIDIA, Vulkan ... NVIDIA GeForce RTX 5050 Laptop GPU)` were independently verified. Google Photos, Aurora Store and Kitsune Mask appear in installed apps. Their account entitlements and root permissions were **not** reauthenticated. Both `waydroid-container.service` and `wd-venus.service` remain disabled at boot but active in the user-started Android session; `system-residency-audit` found zero lifecycle issues.
- No Sway scale/policy, Android persistent display resolution, userdata, VM, DSP stack or system service configuration was changed by this investigation. **Do not revert to older vendor images or re-enable direct subsurfaces** merely to investigate a future repaint issue. Verify the actual Android and Wayland buffer sizes before applying any scaling workaround or resetting Android.

## 2026-11-10 22:56 — Fixed repeated hwcomposer/SurfaceFlinger crashes on Sway

- Reproducible failure was not the Waydroid launcher or 620-driver ABI gate: the active Venus graphics configuration passed `waydroid-driver-ensure --check` and Android often showed RUNNING, but systemd-coredump recorded repeated paired SIGABRT crashes of `/vendor/bin/hw/android.hardware.graphics.composer@2.1-service` and `/system/bin/surfaceflinger` between 19:05 and 22:49. HWC stack frames consistently pointed into `/vendor/lib64/hw/hwcomposer.waydroid.so` at +0x52854/+0x557f3. The guest `persist.waydroid.use_subsurface` value was `true` in both `/var/lib/waydroid/waydroid.cfg` and generated `waydroid_base.prop`. This corresponds closely to the direct-subsurface crash mechanism documented at https://github.com/Shiro836/waydroid-nvidia/issues/21 (reported on Mutter; this workstation uses Sway). The exact internal abort condition on Sway is not independently symbolized, so treat the subsurface cause as strongly indicated, not absolutely proven.
- Applied the **minimal GPU-preserving workaround** `persist.waydroid.use_subsurface = false` in the persistent config, with backup `/var/lib/waydroid/waydroid.cfg.before-sway-subcomp-20261110-225354`. Regenerated only configuration with `pkexec /usr/bin/waydroid upgrade -o` (offline; no image update), cleanly relaunched the existing on-demand Waydroid. Verified the Android runtime returns `false`, and both persistent and generated properties match.
- Tested Settings, Play Store and Waydroid full UI, including switching between them. Both compositor PIDs `173746` and `173766` stayed alive for over two minutes; no new HWC/SurfaceFlinger coredumps occurred after applying the fix through 22:56 IST. Guest IP `192.168.240.112`, Waydroid/Sway window, and ANGLE-on-Venus NVIDIA rendering survived. A longer stability trial remains unverified.
- Upstream `waydroid-nvidia-setup` forces `persist.waydroid.use_subsurface=true` when rerun. Installed source-managed `~/.local/bin/waydroid-subsurface-ensure` (Python, `--check` read-only) and integrated it into `waydroid-driver-ensure`: normal launch verifies both persistent and generated properties; on-demand repair when Android is stopped uses polkit plus offline regeneration; every successful upstream NVIDIA mode setup re-applies the Sway-safe setting before Android starts. It refuses to modify a running Android guest, and it does not add a watcher or background service. Driver mode remains `venus` until native ABI support returns.
- Rollback (only with Waydroid stopped): restore the backed-up config and run `sudo waydroid upgrade -o`, then relaunch. Re-enabling direct subsurfaces is expected to reintroduce crashes on this Sway installation; do not rollback merely to fix unrelated media/app issues. Android data, root, GApps and unrelated services were untouched.


## Stale session recovery — 2026-11-10 22:03 IST

- A distinct failure followed the Venus repair: `waydroid status` reported RUNNING session/container but `IP address: UNKNOWN`, and no Sway Waydroid window existed. `waydroid app list` still worked and the NVIDIA Venus driver verification passed. `show-full-ui` exited 0 without creating a window. SurfaceFlinger had crashed previously in that session (hwcomposer.waydroid.so), but its causal relationship to the later missing UI is unproven.
- `waydroid-restart` performed a clean container/session restart. Verified: a new LXC process, a Waydroid window under Sway, DHCP guest IP `192.168.240.112`, and Play Store/Kitsune Mask app entries. Both Waydroid and Venus services remained disabled at boot, with Android data and unrelated workloads untouched.
- The managed `waydroid-launcher` now performs an on-demand stale-state check only when explicitly invoked: a previous session must be RUNNING, have UNKNOWN guest IP, and lack any Sway Waydroid surface. A second check two seconds later prevents false positives during transient network renewal. If all conditions persist, the launcher runs the existing `waydroid-stop` once before continuing startup; it will not restart a visible session, a headless session with a valid IP, or a session when Sway cannot be queried. No resident watcher/timer. Log: `~/.local/state/waydroid/session-recovery.log`.
- Verification: Bash syntax, ShellCheck, five isolated mocked scenarios, and a healthy real launcher invocation (existing LXC PID unchanged) passed. The actual automatic stale-branch path has not been deliberately triggered on a broken live Android session.


- Package: `waydroid-nvidia-bin 0.2.0-1` on RTX 5050 (dGPU-only Sway, 165 Hz). After host NVIDIA updated from `615.78.08` to `620.70.06`, the previously gated `nvidia-prolapse` v0.2.0 vendor image failed `ExecStartPre=driver-mode verify-active`. The setup's release gate failed `android/compute`: NVIDIA 620.70.06 has no exact public ABI profile in this release. Upstream has an open issue: https://github.com/Shiro836/waydroid-nvidia/issues/41. Do not bypass the ABI gate or edit its version list manually.
- Fixed with `pkexec /usr/bin/waydroid-nvidia-setup --mode venus --native-gl off --refresh 165`. The upstream tool restored the *official* vendor image, activated `nvidia_driver_mode = venus` (ANGLE on Vulkan) and saved previous native config/shader caches under `/var/lib/waydroid/before-source-native-20261110-190400/`. Android userdata, root/Magisk overlays, Play Store, and installed apps were preserved. Then `pkexec /usr/bin/systemctl disable waydroid-container.service` restored the on-demand boot policy without stopping the current container.
- Verified live: `waydroid status` reports session and container **RUNNING**, Android `sys.boot_completed=1`, an actual Waydroid window under Sway, and Google Play Store/Kitsune Mask app entries. SurfaceFlinger: `ANGLE (NVIDIA, Vulkan 1.3.354 (NVIDIA Virtio-GPU Venus (NVIDIA GeForce RTX 5050 Laptop GPU)))`. `wd-venus.service` and `waydroid-container.service` both remain **disabled at boot**, active only for the running user session. Google Photos' specific backup entitlement and Magisk superuser permissions were *not* rechecked during this driver repair.
- On-demand recovery is now implemented by managed `~/.local/bin/waydroid-driver-ensure`, called by `waydroid-launcher` **before** container startup. Normal launches run the upstream `driver-mode verify-active` check (verified healthy fast path: ~0.18 s). If the NVIDIA vendor/driver check fails, the helper serializes repair with `flock`, uses `pkexec` (graphical polkit authentication, never passwordless elevated access) to retry the configured mode, and switches to documented Venus fallback if unsupported. After invoking the upstream setup, it disables the system container's boot autostart again, even if an attempt failed. A denied authentication fails visibly; it never reinitializes Android or changes unrelated services. No timer or persistent watcher was added.
- Commands: `waydroid-driver-ensure --check` for read-only verification; `waydroid-launcher` (or `wd`) for normal launch; after `waydroid-stop`, `waydroid-driver-ensure --prefer-native` to explicitly retry faster native mode when an upstream release gains 620+ compatibility. Log: `~/.local/state/waydroid/driver-recovery.log` (created only when repair is needed). Never automatically switch a healthy Venus installation back to native. ShellCheck/Bash validation, source/live parity, current-mode read-only check and no-op ensure passed; the *future driver-mismatch fallback branch* has not been retested by deliberately breaking the working installation.

## Previously verified native state — 2026-11-02 (historical)


- Installed package: `waydroid-nvidia-bin 0.2.0-1`; host NVIDIA driver `615.78.08`, open kernel module, `nvidia_drm.modeset=Y`, dGPU-only Sway session on the RTX 5050.
- The 0.2 migration is complete. `/var/lib/waydroid/waydroid.cfg` now selects `nvidia_driver_mode = nvidia-prolapse`, `nvidia_native_gl = off`, and `nvidia_prolapse_install = vendor-image`; `vendor_ota` points at the v0.2.0 NVIDIA vendor-image release.
- The supported migration command was run successfully:

  ```bash
  sudo waydroid-nvidia-setup --mode nvidia-prolapse --native-gl off --refresh 165
  ```

  Its release gate passed all 22 Android/Android32 cases plus media checks against NVIDIA kernel module `615.78.08`. The installed vendor image is v0.2.0 and the previous configuration was preserved under `/var/lib/waydroid/before-vendor-image-20261101-135304/`.
- Live verification after migration reports `Session: RUNNING`, `Container: RUNNING`, Android `sys.boot_completed=1`, and SurfaceFlinger GLES as ANGLE on NVIDIA Vulkan/NVK for the RTX 5050. `wd-venus.service` is not required in `nvidia-prolapse` mode.
- `~/.local/bin/waydroid-launcher` is 0.2-mode-aware and waits for the Waydroid client bridge before opening the full UI or an app, avoiding the transient `Failed to get service waydroidplatform` race seen on cold starts. The user `Waydroid.desktop` entry used by the Alt+Space Fuzzel launcher resolves `waydroid-launcher` from the Sway session PATH instead of hardcoding the local username.
- Waydroid is now strictly on-demand. `waydroid-container.service` is disabled at boot; the launcher starts it when needed. `~/.local/bin/waydroid-stop` stops the Android session, stops legacy Venus if present, then runs `systemctl disable --now waydroid-container.service` so future `waydroid-nvidia-setup` runs cannot accidentally leave the container enabled. `~/.local/bin/waydroid-restart` composes the existing stop and launcher helpers, so recovery performs a full clean container/session restart and reopens the UI without duplicating lifecycle logic. Fuzzel exposes separate `Restart Waydroid` and `Stop Waydroid` entries, the main desktop entry has matching Restart/Stop actions, and Fish provides `wd`, `wds`, and `wdr` for launch/stop/restart. Automatic shutdown from Sway window-close events is intentionally not used because normal Android activity/surface replacement can destroy and recreate the `app_id=Waydroid` surface, making compositor close events ambiguous.
- Host audio was re-audited after the 0.2 migration: the guest has `audio.primary.waydroid.so`, `/run/user/1000/pulse/native` is correctly bind-mounted as `/run/xdg/pulse/native`, Android's persisted music volume is nonzero, and `audio doctor` reports 0 errors/0 warnings. Do not modify global PipeWire/DAX routing solely for a silent protected Hotstar title; first prove that an Android playback stream is actually created.
- The current Waydroid image contains Android MediaDrm framework libraries and the ClearKey DRM plugin only (`libdrmclearkeyplugin.so`); no Widevine CDM/plugin is installed. JioHotstar protected playback can therefore fail with black video and may never establish the normal media/audio pipeline. Do not spoof Widevine L1, device attestation, HDCP, or extracted DRM keys. Use a supported Widevine-capable browser or certified physical Android device for protected Hotstar playback. If unprotected Android apps are also silent, authorize the normal ADB debugging prompt and inspect `dumpsys audio`/logcat as a separate audio issue.
- `/dev/udmabuf` access is correct for the desktop user, so the known "cursor invisible / black screenshot" permission failure is not present on this machine.
- Waydroid now has reversible Kitsune/Magisk root installed through WaydroidSU in the existing system overlay; the base `system.img` and NVIDIA `vendor.img` were not modified. `Kitsune Mask` (`io.github.huskydg.magisk`) is installed and host-visible `magiskd` is running. A clean cold boot preserved Android boot completion, Play Store, Houdini (`x86_64,x86,arm64-v8a,armeabi-v7a,armeabi` / `libhoudini.so`), network, `audio.primary.waydroid.so`, and SurfaceFlinger ANGLE on NVIDIA Vulkan/NVK. ADB-shell `su` is denied until explicitly allowed in Kitsune superuser policy; this is the secure default, not a root failure. The pre-root rollback archive is `~/waydroid-backup-pre-magisk-20261102/`. Keep future root updates overlay-based; do not use direct system-image installation.

### Historical note

The sections below document the previously working 0.1.2 Venus deployment and its troubleshooting history. Treat Venus-specific daily commands as historical unless the current configuration explicitly selects `nvidia_driver_mode=venus`.

Machine: ASUS TUF F16 · i5-13450HX · RTX 5050 Mobile (Blackwell) · Sway 1.12 Wayland · 1920×1200@165Hz · CachyOS (`linux-cachyos`), UFW active.
Stack: `waydroid-nvidia-bin 0.1.2-1` (Venus over vtest socket) · LineageOS 20 GAPPS · `supergfxctl` mode `AsusMuxDgpu` (dGPU-only).

## 0. Architecture (how the whole thing fits together)

```
┌─ HOST (CachyOS, Sway/Wayland on NVIDIA, MUX dGPU) ─────────────────────────┐
│  wd-venus.service (user)          │  waydroid-container.service (system)    │
│  virgl_test_server +             │  LXC container (LineageOS 20, Android 13│
│  virgl_render_server ─real       │  GAPPS, kernel-shared, no VM)           │
│  Vulkan─▶ RTX 5050 proprietary   │    binderfs (/dev/binder, hwbinder, vndbinder)   │
│  driver                          │    veth eth0 ◄──► bridge waydroid0 (.1)  │
│  socket: /run/waydroid-venus/    │    dnsmasq (.2–.254, authoritative)      │
│  venus.sock ⇆ bind-mounted as    │    UFW: allow 67/udp + 53 + route in on  │
│  /dev/venus in guest             │    waydroid0; NAT via ip lxc masquerade  │
└────────────────────────────────────────────────────────────────────────────┘
```

- **Graphics path (64-bit app):** app Vulkan → guest Mesa Venus (`vulkan.virtio.so`) → unix socket → host renderer → NVIDIA driver → block-linear dmabuf → guest gralloc (`minigbm_gbm_mesa` vtest backend) → `hwcomposer.waydroid` → Wayland subsurface → Sway (NVIDIA-driven, so buffers display natively). GL goes via ANGLE-on-Venus (`skiavk` HWUI, `skiaglthreaded` RenderEngine). Refresh pinned `--refresh 165`.
- **ARM path (32-bit app):** ARM32 → Houdini (`libhoudini.so`) → x86 ANGLE → x86 Venus → same socket/host NVIDIA path (dual-ABI guest ships ELF32 `vendor/lib` + ELF64 `vendor/lib64`). ARM64 → `houdini64`. Kernel auto-invokes translators via binfmt_misc (`arm_exe/arm_dyn/arm64_exe/arm64_dyn`).
- **Images/data layout:** base `system.img`/`vendor.img` (read-only, OTA) + `/var/lib/waydroid/nv/guest` (NVIDIA stack) + `/var/lib/waydroid/overlay/system` (Houdini, upperdir) merged by overlayfs; userdata `~/.local/share/waydroid/data` (730M); cfg `waydroid.cfg` (NVIDIA props + Houdini props, disjoint keys).
- **Known limits:** no ETC2 emulation, no ASTC readback, render nodes renumber across boots (re-run setup), `hwcomposer` flaky across some boots (container restart recovers), no keymapper layer (host keyboard = physical keyboard; clicks = taps).

## 1. Preflight audit (read-only, no changes)
- Verified: open kernel modules (`nvidia-open-dkms`, `modinfo` Dual MIT/GPL, `/proc/driver/nvidia` says Open), `nvidia-drm.modeset=Y`, driver ≥ 595.71 (615.71.09, later 615.78.08).
- Verified: eDP panel on NVIDIA card, Sway/GLX/EGL-Wayland on NVIDIA (`LIBVA_DRIVER_NAME=nvidia`), kernel binderfs flags set, `/dev/udmabuf` present, 51G disk free.
- Ran upstream probe (`tests/run-probe.sh`): exit 0 — block-linear DMA-BUF imports pass; LINEAR+INPUT_ATTACHMENT `FORMAT_NOT_SUPPORTED` is a known, guest-worked-around quirk.

## 2. Installation
1. Snapper pre-snapshot (`snapper -c root create --description pre-waydroid-nvidia-bin-gapss-165hz`).
2. Re-checked AUR `PKGBUILD 0.1.2-1` (provides/conflicts `waydroid`) + `waydroid-nvidia-setup`, udev rule (`TAG+=uaccess`, scoped), `wd-venus.service` (user unit), tmpfiles.
3. `paru -S --noconfirm --needed waydroid-nvidia-bin` (pulls `lxc`, `python-gbinder`; snapper pre/post auto).
4. `sudo waydroid init -s GAPPS` (system 2.5G + vendor 537M).
5. `sudo waydroid-nvidia-setup --refresh 165` (validates dual-ABI ELF, NVIDIA node, modeset, minigbm vendor; writes `drm_device`, `suspend_action=none`, Venus props; `waydroid upgrade -o`).
6. Enabled `waydroid-container.service` (system) + `wd-venus.service` (user). udev ACL already grants `/dev/udmabuf`.
7. Verified: `boot_completed=1`, `GLES: ANGLE NVIDIA Vulkan Venus (RTX 5050)`, gralloc `minigbm_gbm_mesa`, Settings window on Sway.

## 3. Internet fix (root cause proven, 3 UFW rules)
- Symptom: Android DHCPDISCOVER loop, no IP.
- `nft monitor trace` proof: `inet lxc input` → accept, then UFW `ip filter INPUT` → `dport 67 → skip-to-policy → DROP` (terminating; bypasses UFW logging, hence invisible in dmesg). Same pattern blocked DNS (:53) and TCP forwarding (UFW passes only ICMP + established).
- Fix (persistent, defaults untouched):
  ```
  sudo ufw allow in on waydroid0 to any port 67 proto udp
  sudo ufw allow in on waydroid0 to any port 53
  sudo ufw route allow in on waydroid0
  ```
- Verified: IP `.112` leased → gateway/DNS/external-IP ping 0% loss → HTTPS `204 in 0.096s` → Finsky active.
- Rollback: `sudo ufw delete route allow in on waydroid0`, `sudo ufw delete allow in on waydroid0 to any port 53`, `sudo ufw delete allow in on waydroid0 to any port 67 proto udp`, `sudo ufw reload`.

## 4. Graphics crashes (fixed by setup re-runs + reboot)
- `hwcomposer.waydroid.so` SIGABRT → SurfaceFlinger `HIDL DEAD_OBJECT` → app `Adding window failed`; later a hang variant (SF/window dumpsys timeouts, launches hanging, 0 crashes).
- Fix: `sudo waydroid-nvidia-setup --refresh 165` (idempotent) + container restart. Crash buffer clean since.
- Driver mismatch found mid-way: userspace updated to 615.78.08 while live boot ran module 615.71.09 (NVML mismatch, NVIDIA missing from Vulkan, Venus fell back to Intel). Fixed by rebooting into `linux-cachyos 7.2.9-2`.

## 5. Operational quirks learned
- **Render nodes renumber across boots** (observed 129→128→129 for NVIDIA). After every reboot: check `grep DRIVER /sys/class/drm/renderD*/device/uevent` vs `grep drm_device /var/lib/waydroid/waydroid.cfg`; re-run setup if stale.
- **Android-side `netd` can wedge** (`stopping`, no DHCP attempts despite healthy host path). Fix: `sudo systemctl restart waydroid-container.service` + session stop/start (data-preserving).
- Session stop tears down bridge/dnsmasq/lxc tables (`waydroid-net.sh stop`); all recreated on start. UFW user rules persist.
- ARM translation absent (`abilist=x86_64,x86`); Play sign-in/certification are user-side follow-ups.

## 6. Daily commands (autostart stays OFF)
```bash
sudo systemctl start waydroid-container.service
systemctl --user start wd-venus.service
waydroid session start
waydroid status
waydroid app launch com.android.settings   # or com.android.vending
sudo waydroid shell dumpsys SurfaceFlinger | grep GLES
waydroid session stop
sudo systemctl stop waydroid-container.service
systemctl --user stop wd-venus.service
```

## 8. ARM translation — WORKING (2026-10-11)
- Installed ONLY `libhoudini` via audited `casualsnek/waydroid_script` @ `48dbfaf` (Android 13 archive `2f8f088`, MD5 `37fe0899…` re-hashed independently; Intel proprietary, expiry 2028-07-01).
- Backup: Snapper #866 + `~/waydroid-backup-pre-houdini-20261011/` (1.8G verified). No Magisk/Zygisk/libndk; base images untouched (overlay-only + 7 props).
- Live proof: `abilist=x86_64,x86,arm64-v8a,armeabi-v7a,armeabi`, `native.bridge=libhoudini.so`, binfmt `arm_exe/arm_dyn/arm64_exe/arm64_dyn` registered.
- Functional proof: Subway Surfers (`com.rioo.runnersubway`) running translated — Houdini 14.0.0 `GoogleGame_com1.3` init OK, process maps contain `libhoudini.so` + 64-bit `vulkan.virtio.so` (ARM → x86_64 → Venus NVIDIA). Translated system procs: media provider, Google search, GMS.
- Note: one `hwcomposer` SIGSEGV (Wayland-dispatch mutex) occurred post-install and felled a boot's windows; cleared by container restart, crash-free since. Causation vs Houdini not established (HWC flaky before).
- Houdini uninstall: `cd /tmp/opencode/waydroid_script && sudo venv/bin/python3 main.py --android-version 13 remove libhoudini`.

## 9. APK association and host media permissions (2026-11-02)

- **APK double-click binding**:
  - `~/.local/bin/waydroid-apk-install` provides a session-aware wrapper with desktop notifications. If Waydroid is stopped, it starts the container and user session, probes the client bridge, and installs the APK package via `waydroid app install`.
  - Desktop entry: `~/.local/share/applications/waydroid-apk-install.desktop` associates MIME type `application/vnd.android.package-archive` to `waydroid-apk-install.desktop` so double-clicking `.apk` files in Thunar or browser downloads installs directly into Waydroid instead of opening PeaZip.
  - Thunar custom action: right-click `Install in Waydroid` is registered in `~/.config/Thunar/uca.xml`.
- **Host storage / media access**:
  - Waydroid stores emulated media (`/sdcard/`) under `~/.local/share/waydroid/data/media/0/`.
  - Android creates this folder under UID/GID `1023:1023` with mode `0770`, causing permission denied errors in host file managers (e.g. Yazi, Thunar).
  - Preserving Android UID/GID while granting the host user full access is solved via POSIX ACLs:
    ```bash
    sudo setfacl -R -m u:onyx:rwx,d:u:onyx:rwx ~/.local/share/waydroid/data/media
    ```
  - This allows file managers and user scripts to read and copy files into `/sdcard/Download` or `/sdcard/Pictures` directly without modifying internal Android permissions or requiring root.
- **Pixel XL persistent boot spoofing (historical, superseded 2026-12-05 by `waydroid_gphotos_pixel` in `docs/virtualization/waydroid/shared-media.md`)**:
  - Fixed a boot race where the stock `gphotos-unlimited` module unmounted `Photos.apk` in `post-fs-data` and only re-mounted it after boot complete, allowing Google Photos to start unpatched and lose the unlimited backup offer.
  - Bound `Photos.apk` immediately in `post-fs-data.sh` before Zygote starts.
  - Added persistent Pixel XL identity properties in `system.prop` (`ro.product.model=Pixel XL`, `ro.product.brand=google`, `ro.product.manufacturer=Google`, `ro.product.device=marlin`).
  - Injected `pixel_2016_exclusive.xml` under `/system/etc/sysconfig/` to declare `com.google.android.apps.photos.NEXUS_PRELOAD`.
  - Added `am force-stop com.google.android.apps.photos` at the end of `service.sh` to ensure any transient boot process restarts with the spoofed tier intact.
  - Full dedicated context and maintenance guide: `docs/virtualization/waydroid/waydroid.md`.

## 7. Full rollback
```bash
systemctl --user disable --now wd-venus.service
sudo systemctl disable --now waydroid-container.service
paru -R waydroid-nvidia-bin
sudo rm -rf /var/lib/waydroid ~/.local/share/waydroid   # destroys Android data
sudo snapper -c root undochange <pre-install-id>..0
```
