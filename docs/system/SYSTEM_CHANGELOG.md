# System Change Log

**2026-12-07/08 declarative provisioning audit (local source, not broadly applied):** Added fresh init config and three profiles (generic-linux, generic-gaming, exact ASUS FX608JH/CachyOS), explicit before/after hooks, additive package reconciler and 253 declared requirements (250 satisfied live; missing git-lfs, starship, zoxide; no unavailable required repository packages), explicit package reference inventory, reviewed AUR fallback, pinned Base46 and Termgram/Stream Tube assets, profile-safe Sway/input settings, generated theme/scale bootstrap, read-only doctor and clean-home test harness. All three isolated profile tests and pinned app reinstall idempotence passed; isolated theme compiler 331 unique palettes and headless Sway config passed. Hardware/login/No-CoW/KVMFR steps opt-in, generic hardware defaults isolated, service enablement deferred to later startup. Full clean OS package install, service activation, physical boot and root config closure remain unverified; 119 explicitly installed packages outside manifests and other manual binaries/data/credentials remain outside automatic restore. Existing live configuration and unrelated dirty work preserved; no broad apply, restart, package install or publication. See SYSTEM-REPRODUCIBILITY.md; backup ~/.local/state/dots-repro-audit-D111w1/.

**2026-12-07 Stream Tube installation (deployed):** Installed upstream stable v1.0.5 Linux x86_64 user tarball from https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases/tag/v1.0.5; verified release SHA-256 06bec72aab659b63e98c4ae5e38c40358f231ddb50dd4c5d3f5da1db5a84d470. Reviewed upstream install.sh before executing unprivileged. Binary ~/.local/bin/streamtube (58825752 bytes), user icon and desktop entry; managed desktop template and streamtube scheme default synchronized, unrelated MIME entries preserved. Existing mpv 1:0.42.0-3.1/libmpv.so.2 and FFmpeg 2:9.1-2.1 reused; no system packages or services installed. Fish PATH, binary comparison, library resolution and desktop validation passed. Isolated transient startup produced native Wayland xdg_shell window app_id streamtube, Settings - Stream Tube, PID 258302; startup memory 366012 KiB RSS / 334680 KiB PSS. Test unit stopped, no remaining app process. Video playback and Google sign-in not tested; yt-dlp not installed (optional for downloads). Launch via app menu or streamtube; reinstall from verified upstream tarball. Archive and installer retained at ~/.local/state/streamtube-install-Hnl82Z/. No browser extension installed.

**2026-12-07 Telegram RS MIME retirement (deployed):** Removed the uninstalled Telegram RS desktop registration from canonical source and live applications directory; removed only its tg and telegram scheme entries from the managed mimeapps.list and unmanaged legacy applications/mimeapps.list. Rebuilt user desktop MIME cache. xdg-mime and GIO verify no Telegram RS handler for either scheme; source/live parity and Termgram tg --version passed. Other MIME defaults, opener script and session data preserved. No browser restart or direct profile modifications; browser prompt retest pending. Backup: ~/.local/state/telegram-rs-mime-retired-bvh47uai/.

**2026-12-07 Brave profile shortcut (deployed):** Removed the redundant Sway Control+Shift+m theme-picker binding from config.d/keybindings/10-launchers.conf to release Ctrl+Shift+M to Brave. Alt+Shift+M remains the theme-picker shortcut. Targeted source/live apply, successful live unbind, sway-check 0 failures/0 warnings and unchanged Sway PID 1178 verified. No Sway or Brave restart. Physical Brave shortcut test pending. Backup: ~/.local/state/sway-brave-profile-key-w300l9k5/.

**2026-12-06 Termgram installation (deployed):** Installed upstream stable Termgram v0.1.50 (commit 67316e5), a Rust/Ratatui Telegram TUI, as the user-local executable ~/.local/bin/tg. Used the official Linux x86_64 release archive at https://github.com/iebb/termgram/releases/download/v0.1.50/termgram-0.1.50-linux.tar.gz, verified SHA-256 efeae0e66a385e3853d8c0ee6765d49f8ce8fd9b61d002652e9fc2d98f62f78a against GitHub release asset metadata, and extracted only tg. Static PIE binary, 12698680 bytes; no system dependencies or services installed. Fish PATH, --version, --help and isolated PTY startup/rendering passed; test exited, no account authenticated, sign-in flow not verified. Run tg to open and tg update --stable to update. Reproduce by downloading the pinned verified archive, extracting tg and installing it with mode 755 under ~/.local/bin; do not manage Telegram session data in chezmoi. User-local install, not a pacman package. Residency audit zero findings. Staged archive retained at ~/.local/state/termgram-install-RoBz9F/.

**2026-12-06 bookmarks correction (deployed):** Replaced obsolete kmanisk/tufdots label and URL with kmanisk/dots in dot_config/rofi/favorites.list and its live target. Native Foto and fallback menus share this list. All other entries preserved; source/live parity and row format validated. No process restart or renderer change.

**2026-12-06 Katana reconnect hot-path optimization (deployed):** The existing native shared helper now checks xremap's actual systemd MainPID and input descriptors first, retaining the previous process-scan fallback; ignores BlueZ child-object additions for keyboard discovery; eliminates redundant Connected queries from scheduled retries; refuses to dial on a failed Connected query; and cancels pending connect timers when a connected signal arrives. Existing 2/5/10/30/60-second retry progression, 30-second attachment health check, xremap recovery fallback, and Soundcore connected-peer audio guard preserved. Strict C compilation and audio policy regression tests passed. Sixteen paired read-only --check runs: median 2.985 ms before, 2.166 ms after (27.4% lower), not a physical reconnect benchmark. Activated only bt-keyboard-reconnect.service at 22:41:43 IST; PID 147166 matches cached binary, audio D-Bus owner verified. Katana connected and attached, Soundcore connected; xremap PID 1243 and bluetoothd PID 765 unchanged. Idle RSS/PSS samples 3512/572 KiB before and 3568/774 KiB after, CPU reported 0.0% both; no claim of memory reduction. Service enabled, residency findings zero, no new Bluetooth or WirePlumber journal errors at immediate verification. Physical sleep/wake and profile-switch reconnect latency not retested. Backup: ~/.local/state/katana-reconnect-fast-3_20ekn1/.

**2026-12-06 Bluetooth connected-peer paging guard (deployed):** After unexpected Soundcore transport termination at 22:01:15 and eight missing-completion reports at 22:23:29-31, identified a remaining policy gap: idle connected audio peers still allowed 60-second background attempts to other selected devices. Native audio reconnect now refuses new automatic outgoing Connect calls whenever any paired audio peer is connected OR any media transport is busy, with event-driven rearming and no idle retry timer in either state. Incoming and explicit manual connects remain available; automatic retry resumes when all audio peers are disconnected and transport is idle. Existing in-flight calls are not canceled. Keyboard logic, pairing, refusal, routing and USB power policy unchanged. Four new policy truth-table assertions, existing tests, strict compiler and source/live parity passed. Rebuilt and restarted only bt-keyboard-reconnect at 22:32:37 IST (PID 133693, cached executable hash matches and D-Bus owner verified); Soundcore and Katana stayed connected, bluetoothd PID 765 and xremap PID 1243 unchanged. No new BlueZ or WirePlumber errors between activation and 22:34:42, residency findings zero. Earlier 22:29:55-56 brief routing transition preceded activation. RTL8852CE Wi-Fi on channel 11 at 2462 MHz, no same-SSID 5 GHz AP in cached scan; USB autosuspend off and suspended time zero. Missing HCI completion warnings suggest a separate controller/coexistence issue, not proof of firmware fault; permanent RF stability remains unverified. No firmware, Wi-Fi, codec or kernel changes. Rollback: ~/.local/state/bt-connected-peer-guard-c84tydyr/.

## 2026-12-06 — Persistent goals and specialized tool routing

Added durable Veyl goal lifecycle, relevant skill and MCP capability discovery, checkpoint/resume semantics and fallback continuity to the canonical agent contract. Updated ChatGPT templates and managed routing pointers; retired Desktop Commander aliases and provisioning reference. Verified goal creation, granted servers and direct skill read.

## 2026-12-06 — Goal-driven autonomy and connector fallback

Aligned canonical agent policy, bootstrap pointers, agent docs and keyboard reload guidance with owner-authorized end-to-end routine execution. Veyl primary, BridgeDev fallback; both access paths verified. Retained high-risk and remote-publication gates and preserved gateway service state.

## 2026-12-06 — Shared menu selection contrast

Moved the focus contrast guard into the common theme compiler, unified Rofi selection overrides and corrected GTK split-picker focused text. Verified every installed palette, six regression tests, Rofi parser coverage and actual Foto/Fuzzel/Rofi selection rendering. No desktop reload, theme switch or new daemon.

**2026-12-06 GSR pause/resume notifications (deployed):** Direct recording initializes paused=false in the per-recording runtime state. Alt+P sends explicit native IPC set-paused true/false, updates the state only after successful acknowledgement, and shows Recording paused or Recording resumed instead of the generic toggle message. State resets on each recording; no extra resident process. Temporary live AV1/AAC capture passed start, pause, resume, stop and ffprobe; Mako notifications 566-569 confirmed all four distinct titles. Temporary media removed, recorder idle with no processes. Native GUI capture retains its own pause control. Physical keypress not injected. Source/live parity and syntax passed. Backup: ~/.local/state/gsr-pause-state-nxknqtbk/.

**2026-12-06 GSR configuration-only GUI (deployed):** Alt+V and Caps+8 overlay shortcuts retired, with cheatsheet entries removed. Fish command gsr-config opens or closes the idle native UI. Alt+R/Caps+9 and Alt+P unchanged; Caps+8 is unassigned. Prior live GUI launch/close, watched xremap inode and zero idle recorder processes verified. Unsupported-profile messages now point to gsr-config. Supersedes earlier overlay hotkey entries. Backup: ~/.local/state/gsr-fish-config-lvrwqrwi/.

**2026-12-06 on-demand GPU Screen Recorder (deployed):** Existing xremap owns exact left Alt+V overlay, Alt+R record, Alt+P pause/resume and Caps+8/9 aliases. Idle native UI is closed; the one-shot `~/.local/bin/gsr-overlay-toggle` controller reads the existing record profile and starts the GPU engine only for an active capture in transient `gsr-gameplay.service` with private runtime IPC. Alt+V launches/closes idle UI through Sway; active native recording/replay/stream is preserved, and direct capture blocks opening a second UI until stopped. Current 15 Mbps AV1 10-bit, 60 FPS, default-output AAC, monitor and Games media destination preserved; game-folder naming uses focused workspace 4 window title (not native game tracker). Advanced capture profiles remain available through native UI. Disabled only the three corresponding app-owned hotkeys to avoid duplicate actions. Verified xremap configuration, matching source/live files and active config watch; start/pause/resume/stop tested with a 1.707 s private temporary recording, ffprobe confirmed 1920x1200 AV1 yuv420p10le and AAC, Mako history confirmed Recording started/ended, and the test file was removed. No recorder process or persistent service remains idle; previous aggregate idle RSS was 134652 KiB (~131.5 MiB). Physical keypress not tested. Backup: `~/.local/state/gsr-on-demand-JeK6SZ/`.

**2026-12-06 GPU Screen Recorder overlay hotkey (deployed):** User selected left Alt+V instead of Alt+Z for opening/closing the overlay. No exact Sway shortcut conflict found; existing Super+Alt+V screenshot picker unchanged. Only main.show_hide_hotkey changed from MGL key 26 to 22, modifiers 16 unchanged. Idle UI relaunched via Sway IPC; PID 109271 and complete JSON parity except overlay hotkey verified. Alt+R recording, Alt+P pause, recording profile and other shortcuts preserved. Physical keypress untested. Backup: ~/.local/state/gsr-overlay-alt-v-5s6af7vo/config_ui.before. This supersedes the earlier Alt+Z overlay setting.

## 2026-12-06 — Foto monochrome selection visibility

Enforced selected-row surface and text contrast in the native Foto theme picker without changing authored palettes or other application colors. All 330 cached palettes and four regression tests passed; isolated renderer and live Ash configuration verified. No restart or daemon required.

## 2026-12-06 — Native GTK and Brave tab colors

Replaced managed browser seed with native GTK palette publication through alternating theme wrappers; GTK3 user override retired, UI scale changes republish wrappers. Verified GTK3/4 parsing, isolated live theme transitions, restored Brave session and active-tab highlight, current wrapper parity and no-op behavior. No added services.

## 2026-12-06 — Bluetooth audio reconnect pacing

Corrected aggressive offline-device paging by extending capped retry delays to 60 s, prioritizing existing audio peers and suppressing outbound connection attempts during active/pending BlueZ media transports. Verified strict compilation, policy tests, live read-only transport/eligibility decision, source/live parity and keyboard attachment. Updated source and cached binary; subsequently activated by targeted user-authorized restart at 15:30 IST. Verified running binary parity, D-Bus ownership, connected keyboard and headset, and active transport suppression. No bluetoothd restart, controller power changes, pairing changes or new services. Real interruption and power-cycle verification pending.

**2026-12-06 GPU Screen Recorder recording hotkeys (deployed):** Replaced normal recording start/stop Alt+F9 with left Alt+R and pause/resume Alt+F7 with left Alt+P in app-owned config_ui; retained left Alt+Z overlay and all other shortcuts. Checked installed UI 2.0.1, upstream MGL key enumeration and Sway/xremap bindings. No recorder active; restarted only idle UI, first detached launch did not persist, relaunched through Sway IPC and verified PID 74599 and exact JSON parity except the two hotkey fields. AV1 10-bit 60 FPS 15000 Kbps and system-only audio unchanged. No physical keypress or recording test performed. Backup: ~/.local/state/gsr-letter-hotkeys-5yuc1uz5/config_ui.before.

## 2026-12-06 Bluetooth reconnect repair

Replaced the connection-state shortcut with permission-state toggling and native BlueZ inventory. Added selected/paired/trusted/unblocked offline audio retry logic to the existing C reconnect helper, preserving manual refusal and HID exclusion. Compiler, policy fixture, dry-run cases, source/live parity and lifecycle audit passed. No new package or service; existing native process unchanged pending activation. Physical power-cycle verification pending. See audio architecture for timings, backup and activation.
## 2026-12-06 source/live reconciliation

Reconciled managed files to zero normal-umask chezmoi status entries; fixed hardcoded paths, template portability, bootstrap URL, source attributes and local-only backup exclusions. Captured current app/audio/input settings, preserved untested xremap candidate and prior Git staging. Corrected GTK4 CSS derivation and scaling integration; restored missing managed Terminator palette without changing active theme. Verified presentation retirement already documented and deployed. Reproducibility, docs, Sway, xremap, GTK4 parser/scale fixtures and speaker/service checks passed. Audit and rollback evidence: `~/.local/state/chezmoi-reconcile.vE3dCR/`. No commit or push.

Fixed an intermittent documentation-guard SIGPIPE false negative without weakening its requirements; 12/12 full-list runs and a missing-changelog negative test passed.
**2026-12-06 presentation shortcut retirement (deployed):** Accidental presentation mode created HEADLESS-1 and moved workspace 2 and keyboard focus off the laptop panel; wl-mirror was itself on the virtual workspace. Restored workspace 2 to eDP-1, terminated only its matching wl-mirror process and verified HEADLESS-1 absent (unplug IPC reported false after removal; subsequent output query confirmed absence). Removed Super+Shift+M and Super+Shift+N from 95-presentation-reload.conf in canonical and live configuration and unbound both via successful live IPC. Super+Shift+R reload shortcut preserved. Source/live content matches, Sway validation exit 0, original Sway PID 1204 and Brave window ID 17 preserved. Existing manual presentation scripts and unrelated dirty edits retained, no Sway restart/reload. Backup: ~/.local/state/presentation-shortcuts-retired-XAmHqC/.

## Brave theme helper latency pass (2026-12-06)

Deployed lean Python seed writer with preserved scoped privilege and atomic publication. Isolated changed-write median 31.899 -> 12.758 ms, installed sudo no-op median 45.363 -> 19.176 ms; 18 parity and five adapter tests passed. Verified follow-system Brave preference, current seed and source/live parity; no GTK change, browser restart, sudoers change or new daemon. Packaged refresh launcher retained; see theme implementation documentation for evidence/rollback.

## 2026-12-06 — Brave Origin managed theme policy — locally deployed

Added scoped root-owned seed writer, sudoers rule and theme-set adapter; no daemon, extension or new package. Verified supported policy, manual live dark-to-dark seed refresh during playback, five isolated tests, helper validation/no-op and three palette preflights. Browser PID preserved, source/live parity and zero outstanding service lifecycle findings verified. BrowserColorScheme omitted because unsupported; native GTK A/B migration and interactive Foto acceptance pending. See docs/theme/theme-implementation.md. No commit/push.

**Veyl native boot-clock correction — locally deployed:** 2026-12-06: Operator approved local deployment of clock-readiness candidate (version remains 1.1.0). Installed user/Cargo binaries, aliases, root helper and running executable all match SHA-256 `e1a75bb648ab50fd94182ec5b25f4a919442fc767f3bb883806e3ed8b785ba91`. Removed temporary clock-ready.conf from active service; retained it with previous verified binaries in `~/.local/share/veyl-development/artifacts/clock-startup-20261206/local-rollback/`. Existing native-sudo drop-in and clients.json unchanged. BridgeDev deployment receipt `7065e714-5c02-44c5-b0a1-776cd84f61d4`; initial tunnel probes timed out during restart, then OAuth metadata returned HTTP 200, unauthenticated MCP 401, and existing live Veyl connector reported YOLO, 81 tools and sudo UID 0 (job `2011b85be32cf87a16e6cf7adfa15ad0`). Native clock readiness now runs in the gateway startup path. Physical reboot and candidate performance equivalence remain untested. Local source updated, not committed or published; GitHub remains unchanged. Windows worktree preserved.

**2026-12-06 Veyl boot recovery and development cleanup (locally deployed):** After reboot Veyl v1.1.0 was active and its dedicated Tailscale node online, but public OAuth/MCP returned HTTP 503. Runtime startup wall time was about 5.5 hours ahead of the corrected clock; OAuth durable checked_clock rejects deviations above 2000 ms. Restart after NTP synchronization restored metadata HTTP 200 and MCP authentication. Added app-owned user service drop-in `~/.config/systemd/user/veyl.service.d/clock-ready.conf` with bounded 300-second startup-only wait for `/run/systemd/timesync/synchronized` and TimeoutStartSec=330s. This host uses enabled systemd-timesyncd; no new daemon or change to RTC policy, OAuth state, grants, network routes, or native-sudo.conf. systemd-analyze verification and service restart passed; live existing MCP sudo returned UID 0. Physical reboot with the new guard has not yet been observed; offline boot waits for synchronization, and subsequent large clock steps still fail closed. The service is app-owned, not chezmoi-managed; future updater review must preserve the local drop-ins (existing updater rejects overridden units). Removed 18 historical registered worktrees after private compressed source archive verification and five stale home-root veyl-ws fixtures; only canonical main and windows-native-01 remain registered. Kept active upstream workspace veyl-test, migration state .veyl-login, accepted rollback binaries, locked acceptance lab/pins, and qualification receipts. Archived source and manifest: `~/.local/share/veyl-development/artifacts/retired-worktrees-9qlfh5bu/`. No commit or push.

**2026-12-05 Waydroid & updater lock against breaking updates:** Added `IgnorePkg = waydroid-nvidia-bin waydroid` to `/etc/pacman.conf` (backup `~/.local/state/waydroid/pacman-lock-backup/pacman.conf.before`; kept host `nvidia-*` packages unlocked because `nvidia_driver_mode = venus` + `waydroid-driver-ensure --ensure` prevents NVIDIA driver update stalls) and disabled `org.lineageos.waydroidupdater` inside Android (`enabled=3`). Verified `pacman-conf IgnorePkg`, `waydroid-driver-ensure --check`, and `verify_module.sh` (`21/21`).

**2026-12-05 Waydroid shared-media live scan & delete AppOps repair:** Diagnosed host-created screenshots missing from Android MediaStore while Waydroid runs (`inotify` does not propagate across the host bind mount) and Photos `WRITE_MEDIA_IMAGES`/`WRITE_MEDIA_VIDEO`/`MANAGE_MEDIA` AppOps reset to `deny`/`default` after Play Store reinstall. Added on-demand `dot_local/bin/executable_waydroid-media-scan`, Fish helper `dot_config/fish/functions/share-media.fish`, wired `screenshot-fullscreen`/`screenshot-region` and `waydroid-launcher` (non-blocking async per-subdir scan on UI launch + `--changed` warm-launch scans + Photos media AppOps restoration), updated `/data/adb/service.d/photos-pin.sh` (Doze whitelist, AppOps, `oom_score_adj=-900`), and verified disposable PNG indexing plus Android MediaStore deletion removes the host file on `/mnt/Games/Other/Media`.

**2026-12-05 Waydroid Google Photos Pixel compatibility module:** Diagnosed Magisk Delta `hidelist`/`FORCE_DENYLIST_UNMOUNT` LXC attach timeouts (`Rev4N1-v4`, `in.startv.hotstar`) and Vector/Pixelify disabled state (`Manager is not installed`, `Enabled Modules: 0`). Created reproducible native `x86_64`/`x86` Zygisk module `waydroid_gphotos_pixel` (`scripts/waydroid/waydroid-gphotos-pixel/`), packaged ZIP `~/.local/state/waydroid/waydroid-gphotos-pixel/waydroid-gphotos-pixel.zip`, and published standalone GitHub repo `kmanisk/waydroid-gphotos-pixel` with release `waydroid-gphotos-pixel` (`v1.0.0`, unversioned `waydroid-gphotos-pixel.zip`). Installed `waydroid_gphotos_pixel`, audited `j-hc/zygisk-detach` `v1.24.0` (`com.google.android.apps.photos` detached without Play Store SQLite triggers), and companion GUI app `j-hc/zygisk-detach-app` `v1.4` (`com.jhc.detach`), restarted via `waydroid-menu restart`, verified live Java readback (`Build.MODEL=Pixel XL`, `NEXUS_PRELOAD=1`), verified Photos Backup settings and active backup progression, and passed 21/21 static/reproducible-build and live runtime checks while preserving official Photos `8.2.1.1033886229`, app data, GID 1023 media mounts, and NVIDIA Venus.

**2026-12-05 Waydroid Photos reinstall recovery:** Removed 14 leftover Photos-specific Play Store mindetach triggers after backup and integrity checks; official Photos 8.2.1 installed. Experimental Rev4N1 v4 disabled after process initialization timeouts; official app resumed after a clean desktop restart. Mounts and NVIDIA unchanged; backup on new version unverified. Rollback: ~/.local/state/waydroid/playstore-detach-repair-5_doess1/.

**2026-12-05 default application scaling adjustment (deployed):** Reduced the global Qt scale and GTK DPI multiplier from 1.75 to 1.50 at the user's request. Preserved Sway output scale 1.35 and all explicit per-app overrides. Canonical and live environment files match; systemd/DBus activation environment updated and verified. Already-running processes and direct launches from the current compositor can retain their inherited environment until next session. No new utility, service, reload or restart. Backup: ~/.local/state/default-app-scale-150-zDGnhW/. This supersedes the earlier 1.75 default.

**2026-12-05 default application scaling:** Raised the shared Qt/GTK default from `1.35` to `1.75` in `20-scaling.conf`, while preserving Sway output scale `1.35` and all explicit per-app overrides. OBS remains `1.0`, GOverlay `1.35`, FDM `1.75`; ArtCraft `craft-scale` values were not changed. Canonical source and live file were kept content-identical without running `chezmoi apply`; current systemd/DBus user environment was set to the new defaults. Existing processes were not restarted and Sway was not reloaded, so full direct-launch inheritance takes effect on the next Sway session. Backup: `~/.local/state/default-app-scale-en5qcQ/`.

**2026-12-04 GPU Screen Recorder gameplay-audio isolation (deployed):** After the newest RoboCop recording showed clipping while the record profile mixed device:default_output and device:ghelper-audio into one AAC track, normal GSR recording was changed to capture only device:default_output. MicStudio/ghelper-audio remains globally available and replay/stream profiles were not changed. Existing AV1 10-bit, 60 FPS, custom 15000 Kbps video profile and AAC codec were preserved. GSR UI was gracefully closed only after confirming no recorder backend was active, config was backed up, edited, relaunched and re-read successfully. This removes microphone summing from gameplay recordings; a fresh gameplay clip is still required to verify that the audible buzzing is gone. Backup: ~/.local/state/gsr-game-audio-zvo7palk/config_ui.before.


**2026-12-04 GPU Screen Recorder 15 Mbps record profile (deployed):** The record profile now uses custom constant bitrate at 15000 Kbps instead of the previous very-high constant-quality preset. Existing AV1 10-bit codec, 60 FPS, AAC audio, capture target and output directory were preserved. GSR UI was gracefully closed only after confirming no recorder backend was active, config was backed up, edited, validated, relaunched, and re-read as custom/15000. No replay/stream profile was changed. Backup: ~/.local/state/gsr-15mbps-7n6qlj95/config_ui.before.


**2026-12-04 FDM per-application scaling (configured):** Free Download Manager 6.36.0.7128-1 uses bundled Qt 6 and native Wayland. Live eDP-1 scale was 1.0 and the user reported tiny UI text. Added managed user desktop overrides for freedownloadmanager.desktop and freedownloadmanager_fdm_up.desktop, setting QT_SCALE_FACTOR=1.75 for normal and protocol launches, preserving executable arguments and association. Removed the duplicate StartupWMClass and corrected the Qt category in the normal entry. Desktop validation, targeted apply and source/live parity passed. Existing FDM PID 10002 retained to protect active download. New scale requires a fresh FDM process; rendering not yet verified. Vendor-generated protocol entry may be rewritten by FDM on launch; direct native-messaging launches may bypass desktop overrides. No global display scaling change or service added. Backup: ~/.local/state/fdm-scale-_fwpcpup/.


**2026-12-04 native bottom bar cleanup (deployed):** Verified the sole registered tray item was Free Download Manager (PID 10002). Set native swaybar tray_output none to hide all system-tray icons on the bottom bar without stopping applications; widened workspace buttons from 24 to 28, increased status vertical padding from 2 to 3 and right-edge padding from 8 to 12. Preserved font, theme, status generator, bar position and dock/hide mode. Updated the managed theme template and generated runtime configuration; targeted apply and Sway config validation passed, live IPC verified all four settings and source/live parity. Sway and FDM PIDs unchanged; no compositor reload or added services. Visual rendering not independently checked. Rollback copies: ~/.local/state/bar-cleanup-6l66c4n7/.


## 2026-12-03 — Veyl Phase 5 closure

- Owner accepted the 0.9.6 Phase 5 lock after independent live original-connector JSON fidelity, single/batch edits and catalog refresh verification. Existing release evidence and installed ELF verified; audit valid, no unexpected restarts, no policy or service change. Sealed closure receipt is linked in the agent-control-plane and Veyl qualification docs. BridgeDev remains active; broader parity and alternate platforms are separate gates.

## 2026-12-03 — Screenshot buffer toggle OSD

- Restored ON/OFF notification for explicit buffer toggle, preserving silent captures and cleanup. Both transitions tested in isolation; scoped deployment verified.

## 2026-12-03 — Silent bounded screenshot buffer

- Caps+Space-only queue insertion; Caps+Enter retains permanent save/clipboard with no queue insertion. Clipboard watcher is history-only; region capture does not queue. Ten stored images maximum, 30-minute age pruning and on-demand cleanup timer; silent clear removes queue and archive. Ten isolated checks passed, source/live parity verified, timer manager creation/cancellation verified, no service restart. Three temporary archive images cleared. Backup: ~/.local/state/screenshot-buffer-policy-j5df_njy/.

## 2026-12-03 — Sway configuration organization

- Split large window-rule and keybinding files into 20 ordered nested fragments, retaining 501 canonical directives and 248 bindings/switches. Applied the pending blackout binding, relocated isolated graphics test, and archived unused ICC experiment without changing active display controls. Recovered a partial apply caused by missing destination directories before reloading. All 25 targets verified, full managed Sway status clean, validation passed, seven windows and compositor/VM PIDs retained. Backup: ~/.local/state/sway-organize-8vj0a5qe/.

## 2026-12-03 — Veyl 0.9.5 release and native upgrade

- Published the matching GitHub binary and Cargo package with product-focused README. Authenticated managed service upgraded transactionally in 4.37 s; installed and running hashes match, existing MCP connection and public OAuth discovery work, policy unchanged, audit and residency checks pass. Canonical main synchronized; local historical changes retained. Prior readiness timeout did not recur; cause unresolved. BridgeDev active/enabled, no new services or permission expansion. Recovery: `~/.veyl-update-backups/7ea566082b126da9b1b09cce24068ea6`; receipts: `~/.local/share/veyl-development/artifacts/782a3c2e95cb991cc1145e2229941cf791e10812/`.

## 2026-12-03 — Audio output and headset query optimization

- Deployed two scoped audio helpers after 18 isolated parity cases. Reduced output selection and Bluetooth discovery reads; existing switching, policy and verification retained. Live aliases and source hashes verified. No live audio mutation or restart; hardware acceptance outstanding. Backup: ~/.local/state/audio-controls-pass-w16ud6mr/.

## 2026-12-03 — Stream mute preparation optimization

- Deployed one scoped media-ctl change after twelve isolated parity tests; one stream snapshot and no unrelated MPRIS discovery for Brave mute. Read-only median 43.71 to 17.195 ms. Other hardware controls unchanged, no live audio writes or restarts. Rollback: ~/.local/state/controls-followup-dtp8ea_m/.

## 2026-12-03 — Brightness control preparation optimization deployed

- Applied the validated brightness helper only after matching original and candidate hashes. Read-only preparation median 32.9 to 8.89 ms; 13 isolated cases preserve previous hardware commands and notifications. Live alias, syntax and source parity verified. No control writes, reload or service restart; physical luminance and keypress acceptance remain untested. Backup: ~/.local/state/hardware-controls-audit-czex_bxy/.

## 2026-12-03 — Restore smooth Foto selection animations

- Published fork main `ebb639e3e691d219389fa5db95c2696762891f34` and deployed SHA-256 `5044bfb2ee03cb78090cf434dcb720e7c5fdcf0cb4739495ee978f2efc2190b5`. Compositor-paced selection animation adapts to output cadence, with continuous retargeting and partial damage. Physical 165 Hz smoke ~6 ms; zero idle work, additional active CPU documented. Canonical binary, patch, recipe and docs synchronized; rollback in animation-smoothness/. No unrelated staging or reload.

## 2026-12-03 — Foto menu latency audit deployed

- Applied eight scoped menu implementation targets, verified exact source/live hashes, registered only the optimized Alt+Space binding through IPC and preserved unrelated blackout configuration drift. Theme preview cache, shell command palette, lighter network and DSP preparation, and screenshot row optimization live. All 330 theme rows and 26 palette actions match; Sway validation passed; audio service PIDs unchanged. No renderer rebuild, new daemon, restart or reload. Process picker experiment rejected. Physical keypress latency not measured. Evidence and rollback: ~/.local/state/foto-menu-audit-alkx0l4w/; DSP backup: ~/.local/state/dsp-menu-fast-lcwq58hc/.

**2026-12-03 personalized emoji order (deployed):** Promoted the 21 recent Unicode emojis shown in the user keyboard screenshot, retaining face with tears of joy as the first entry, rolling on the floor laughing second, and skull, skull and crossbones and fire among the leading five. The resulting 23-entry priority prefix is followed by all remaining entries in their previous relative order. Verified all 3972 exact catalog rows and unique output sequences preserved, size unchanged at 616225 bytes, source/live parity and empty scoped status. Emoji Kitchen sticker combinations are not Unicode sequences. No launcher, shortcut, service, or search algorithm changes. Backup: .local/state/emoji-recent-nc9zflf9.

## 2026-12-03 — Compact emoji catalog and common reactions first

- Deployed a single optimized data file, 56 curated favorites first with laughing face default. All 3972 sequences and search tokens preserved; catalog 25% smaller, isolated empty startup median 14.52 to 11.04 ms. Native selection tested; inherited fuzzy skin-tone ranking unchanged. No new daemon or reload. Backup: ~/.local/state/emoji-perf-tvt9hg_d/.

## 2026-12-03 — Offline emoji picker and faster speaker menu

- Deployed ten scoped targets, registered Super+Alt+E through live Sway IPC without reload; 3972 searchable Unicode entries with CLDR keywords, exact isolated clipboard round-trip verified. Reduced median speaker menu pre-query time 304.2 to 75.1 ms while preserving speaker-only routing and preset. No audio restart, new dependency or daemon. All scoped hashes match, Sway validation and residency audit pass; physical shortcut acceptance remains. Recovery: ~/.local/state/emoji-dsp-SLfwXf/.

## 2026-12-03 — Waydroid shared-media operating handoff

- Documented the four scoped writable ID-mapped mounts, actual source paths after script consolidation, lifecycle and validation, stale MediaStore cleanup repair and unresolved backup scheduling. Verified all eight source/live helper pairs, stopped/disabled services and detached shares; no runtime, mount, module, app database or media changes. Linked the operating contract from the subsystem map, system context, media library and Waydroid guides.


## 2026-12-03 — Speaker-only Dolby policy deployed

- Applied 13 exact targets and restarted only WirePlumber with authorization. Live off/on, persistent disk setting, and silent stereo speaker graph passed. Music retained, headphone filter disabled, default microphone preserved; no new services. External transitions verified in mocks only. See audio architecture and recovery directory speaker-only-dsp-3oa8nwhk.

## 2026-12-03 — Speaker DSP preference reconciliation

- Reconciled the live saved preference with verified Music DSP playback on the built-in speaker route. Both Brave channels were linked through Dolby_Speaker, Dolby_Headphones bypassed; all three audio service PIDs preserved. Prepared, but did not deploy, the speaker-only persistent routing/status candidate (24 isolated cases and scoped dry-run passed). External Bluetooth bypass remains pending intentional activation; see docs/audio/AUDIO_ARCHITECTURE.md and ~/.local/state/speaker-only-dsp-3oa8nwhk/.

## 2026-12-02 — Fish and executable directory final follow-up

- Deployed 32 scoped Fish files and unified hudtest; all 83 managed Fish files match live. Removed a stale universal test PATH entry and made startup PATH updates local to the shell. Fixed idempotent rel sourcing after a smoke-test failure. Replaced four byte-identical unmanaged ELF copies with package-owned /usr/bin links and retained backups. 264 distinct shell/Python targets passed syntax; zero dangling links, archive drift or residency findings. No real graphical preview, package transaction, hardware change or service restart. Recovery: ~/.local/state/fish-bin-final-a7_1ino8/.

## 2026-12-02 — Local executable directory audit

- Inspected ~/.local/bin (330 entries before cleanup). Retired its sole dangling tmog link into a recovery backup and hardened the local nv shorthand. Eleven isolated cases and live read-only status passed, no GPU setting changed. Preserved custom binaries, protected commands and pending Fish source changes. See docs/system/desktop/script-consolidation.md.

## 2026-12-02 — Local script archive

- Organized the 69 retained/unmanaged inventory entries in ~/.config/scripts/archive (0700): nine historical backup files moved out of PATH, 59 live-command references, and one uninstalled source reference. Verified checksums, destinations and preserved backup modes; no active command or private credential contents moved. Archive excluded from chezmoi; recovery manifest stored locally.

## 2026-12-02 — Daily helper consolidation deployed

- Installed 206 shell/Python commands in 18 subsystem directories under ~/.config/scripts, retaining all ~/.local/bin command paths as relative aliases. Verified all 412 paths, source/live checksums, executable permissions, syntax and scoped chezmoi status. 39 changed implementations; 119 prior isolated cases, 23 post-deployment smoke cases and eight MCP handshakes passed. Eleven existing helper processes preserved, zero lifecycle findings; no package, GPU, VM or service restart operation. Physical/graphical acceptance and activation of new swayidle callbacks remain pending. 37 managed and 32 unmanaged executable entries retained. Backups/manifests/logs: docs/system/desktop/script-consolidation.md.

## 2026-12-02 — Waydroid launcher log ownership repair

- Fixed root-owned private logs blocking desktop launch, isolated privileged child output, verified actual cold boot and protected media mounts. Eight dispatcher cases passed, including real LXC output. Google Photos backup queue remains unverified after safe refresh; Android and shared media preserved. Backup: ~/.local/state/waydroid/waydroid-menu-logfix-teh20uzq/.


Concise cross-agent record of durable, verified workstation/configuration changes.

This is not a replacement for Git history or subsystem documentation. Use it to answer: "What changed recently that another agent should know before touching the system?"

Rules:

- Newest entries first.
- Record only verified/applied changes, not plans.
- Keep entries short and point to the owning subsystem/file when useful.
- Do not paste large diffs, logs, or transient diagnostics here.
- If a change alters current machine assumptions, also update `SYSTEM_CONTEXT.md`.

## 2026-12-02 — Bluetooth reconnect shortcut

- Use actual connection state rather than block state to decide connect versus refuse. Preserve retry after unsuccessful dialing, verify results, retain shared lock and keyboard exclusion. Eight isolated cases passed, source/live parity checked before subsequent source reorganization, and user accepted fix. No new daemon or codec change. See docs/audio/2026-10-20_BLUETOOTH_AUDIO_STUTTER.md.

## 2026-12-02 — Wired headphone Dolby bypass and route-aware speaker menu

- Live wired Brave FL/FR direct ALSA links verified after disabling both Dolby filters; balanced speaker profile retained. Persistent WirePlumber strict speaker/BT route policy, spk non-speaker guards, Foto menu and managed device cycle updated. 9 menu, 5 route, 12 refusal and 7 Lua mock cases passed; four source/live pairs match. WirePlumber reload and real speaker/jack/menu tests pending; no audio service restart. See docs/audio/AUDIO_ARCHITECTURE.md.

## 2026-12-02 — Retired application and documentation reference cleanup

- Archived retired application and virtualization guides and obsolete native ChatGPT/launcher experiments, replaced 15 project symlink exports and one audio index symlink with verified source pointers, removed Alacritty/AeroFTP manifest entries, added default-browser fallback to chatgpt-focus. No package transaction or service/compositor restart. Historical failed job evidence retained. See docs/system/documentation-audit.md.

## 2026-12-02 — Current documentation drift audit

- Checked Markdown inventory/link integrity and sampled live subsystem facts; corrected Foto/Foot routing, removed-app historical boundaries, NTFS3 provisioning guidance, VRR, Aria2 state and agent service inventory. Preserved historical evidence and noted unresolved manifests, native ChatGPT launcher and missing local links. See docs/system/documentation-audit.md. No runtime or package changes.

## 2026-12-02 — Group related documentation by subsystem

- Relocated 45 Markdown guides into 15 topic folders, preserved existing Waydroid/game-specific and historical folders, updated references and documentation-contract routing. Core bootstrap paths and existing staged work retained; no runtime changes, commit or push.

## 2026-12-02 — Shared Rust engineering and domain skills

- Added canonical Rust router, mandatory project/global routing, verified shared copy and four client links. Cloned twelve user-owned specialist repositories and verified 56 explicit domain manifests and all pinned revisions; preserved six existing baseline repositories. Source/live routing parity checked; no setup scripts, packages, toolchains, service changes, chezmoi apply, commit or push. See agent-control-plane.md. Client-level auto-activation remains untested.

## 2026-12-02 — Waydroid desktop action hardening and documentation organization

- Managed Foto lifecycle entries route through logged/notification-aware `waydroid-menu`; inactive Stop avoids D-Bus activation, APK MIME installer validates input and uses protected launcher ensure-only startup. Hide APK-only entry from app catalog. Fourteen mocked cases and four desktop-file validations passed, source/live parity verified; active backup preserved. Moved three active Waydroid documents to `docs/virtualization/waydroid/`, updated references and retained archived material. Owner: `docs/virtualization/waydroid/waydroid.md` and `docs/system/desktop/launchers.md`. No Foto binary change, service restart, commit or push.

## 2026-12-02 — Lock verified Waydroid media baseline

- User accepted live cold-start ID-mapped sharing. Documented protected mount/permission/index invariants, migration causes, regression checks and remaining cloud-backup verification in Waydroid owner docs, media-library and SYSTEM_CONTEXT. Earlier ACL-only and pending migration notes superseded. Documentation only; no runtime changes, commit or push.

## 2026-12-01 — Waydroid ID-map live cold-start verification

- Actual user restart verified four private writable ID-mapped shares, GID 1023 in both guest views, zero aliases/access-denied errors and all 11,707 phone-media entries retained. Startup scan removed 15 rows and automatic reconciliation restored 15. No unexpected missing imported files. Cloud backup remains in progress; no further configuration changes. Owner: `docs/virtualization/waydroid/waydroid.md`.

## 2026-12-01 — Waydroid ID-map migration guards

- Fixed pre-start D-Bus autoactivation hazard and scoped legacy Windows mount aliases; cold launches require private GID 1023 mappings and reject ambiguous state. Real private-namespace migration tests with mocked service states passed twice, including all four mapped shares, alias removal, repeated preparation and guest-bind simulation. Installed three scripts with parity/syntax verified; current backup session preserved, both volumes writable, ACL and residency audits clean. Actual Android cold restart pending user action. Owner: `docs/virtualization/waydroid/waydroid.md`. Rollback/test: `~/.local/state/waydroid/waydroid-idmap-guard-b76hke1p/`.

## 2026-12-01 — Waydroid shared-media restart hardening

- Restored the 11,707 phone media index entries after directory ACL loss; verified all remaining 13,013 imported files present. Implemented and deployed scoped group-ID-mapped binds plus on-demand owning-group permission reconciliation and earlier backing-mount preparation. Isolated ACL-independent create/read/delete and real-tree access tests passed; 13,878-object permission audit clean, four scripts syntax/source-live parity verified. Existing backup session retained, migration and Android cold-start retention pending next clean restart. No new service, media deletion, or commit/push. Owner: `docs/virtualization/waydroid/waydroid.md` and `docs/system/storage/media-library.md`. Rollback: `~/.local/state/waydroid/waydroid-idmap-sjirtzzz/` and `media-acl-before-nqrkl4ot`.

## 2026-12-01 — Document Foto fork and synchronize main

Fork README now credits upstream, describes fork-specific improvements and matched benchmark evidence, and recommends building from kmanisk/Foto rather than upstream release installers. Local main fast-forwarded; fork main published at `84e399cefe2c366bcf717230eb15536f9f8df92e` (docs only). Rebuild, live and canonical binary SHA-256 unchanged. Cumulative patch, build recipe and launcher documentation synchronized; no config or runtime changes.

## 2026-12-01 — Deploy Foto Stage 1.1

Fast-forwarded only kmanisk/Foto fork main and release branch to `e5ecc0b93f965b64f0b98c5c8f12df3c676b8433`; rebuilt byte-identical SHA-256 `e0768ff1615d24c51ae6e9deaa4b486b972ab6a0548d58f64e9f9484fd693265`. Atomic live/canonical installation, all live workspace-2 smoke checks and configuration parity passed. Operator-accepted standalone idle-memory deviation recorded; 28% lower normal selector active peak, no dependency changes or new services. Canonical cumulative patch and recipe synchronized; rollback and detailed evidence in launchers.md. No unrelated dotfile commit.

## 2026-12-01 — Restore original Cava layout at 120 FPS

Restored original two-column bar width and one-column spacing. Verified all non-color settings match the original Git configuration except target framerate 120; current theme preserved. No process reload; visual acceptance pending.

## 2026-12-01 — Restore Cava thin bars at 120 FPS

Restored one-column bars at user request, preserving 120 FPS target, one-column spacing, automatic bar count, theme colors and audio settings. Source/live non-color parity verified; actual rendering rate remains unmeasured.

## 2026-12-01 — Cava 120 FPS blocky bars

Raised configured framerate to 120 and restored two-column bars with one-column gaps at user request. Source/live non-color parity verified; theme and audio settings preserved. Actual rendering rate and visual acceptance pending. No new services.

## 2026-12-01 — Cava thin-line spectrum

Reduced bar width from 2 to 1 terminal column with one-column spacing and automatic bar count. Targeted source and live edits preserve theme colors, audio input, stereo and smoothing. Parsed both configs and verified non-color parity; isolated PTY launch receipt unavailable, visual acceptance pending. No reload, package or service change.

## 2026-12-01 — Protect accepted Waydroid media/Photos baseline

User accepted repaired Photos cleanup UI and requested preservation. Recurring invalid-URI crash traced to startup REASON_MOUNTED scan pruning 2,511 image and 48 video rows; stale Photos cleanup batch held 2,519 entries (7,968,293,105 bytes). Verified private SQLite backup, invalidated only the generated batch/type mapping, rescanned 2,513 images/48 videos, integrity check passed. Launcher now attempts early backing bind and scans once per verified mount generation; warm launch/stamp and source/live parity passed. User screenshot showed Nothing to free up; actual bulk deletion not independently verified. Current check at 14:37: Waydroid session stopped, all four host binds rw, both helper syntax/parity passed, residency audit zero findings. No restart, no new daemon, no commit or push. Cold-start retention retest remains pending. Preserve accepted scope and backup-only cleanup safety; see docs/virtualization/waydroid/waydroid.md and media-library.md.

## 2026-12-01 — Repair stale MediaStore index for Photos cleanup

Logcat confirmed repeated invalid media URI crash in createWriteRequest; failing ID absent from both image collections. Cleared Photos cache only and rescanned mounted Shared tree, restoring 2,513 images and 48 videos in MediaStore. Relaunched Photos with media appops unchanged. No actual media deleted or account data reset; bulk cleanup user retest pending. See docs/virtualization/waydroid/waydroid.md and media-library.md.

## 2026-12-01 — Verify Android MediaStore deletion and grant Photos media management

MediaStore scan and deletion via shell UID 2000 removed disposable PNGs on the Games and Windows partitions. Google Photos package had denied image/video write appops; scoped MANAGE_MEDIA, WRITE_MEDIA_IMAGES and WRITE_MEDIA_VIDEO changed to allow, verified. No all-files grant. Repaired 36 directory and 1,338 file ACLs following audit of 72 directories/3,123 files; backup `~/.local/state/waydroid-media-acl-repair-olnjpx77/acl.before`. Waydroid was stopped during earlier test and started through the existing launcher; session running with both shares restored. Actual Google Photos bulk cleanup not triggered. No real media deleted by agent, no additional service.

## 2026-12-01 — Allow Android write/delete of shared media

User explicitly authorized deletion of original shared Linux and Windows media. Applied scoped group 1023 writable ACLs to 72 directories and 3,123 files, preserved four media_rw-owned directories, restored owner write on Windows Pictures/Captures, and changed Windows helper to rw mounts with identity guards. Live host/guest mount flags, source/live parity, repeat invocation and disposable media_rw raw-path create/delete tests passed; synthetic UID direct FUSE writes denied by Android scoped storage, actual Google Photos cleanup not tested. No real media deleted or session restarted. ACL rollback: `~/.local/state/waydroid-media-write-35_y7t46/acl.before`; launcher backup: `~/.local/state/waydroid-write-launcher-backup.R7N8ucP7/`. Residency audit zero findings.

## 2026-12-01 — Optional read-only Windows media share

Added on-demand launcher helper exposing Windows Administrator Pictures/Videos and Windows-root Movies under Android Shared/Windows. Read-only staging and guest mount identity/flags validated, repeated helper run and image SHA-256 passed. Windows host mount unchanged; existing Games media accessible and residency audit passed. No service, data duplication or session restart; cold-start retest pending. See docs/virtualization/waydroid/waydroid.md and media-library.md.

## 2026-12-01 — Restore explicit screenshot saving policy

Restored Caps+Space clipboard-only in source/live xremap; removed gaming override of clipboard-only and added unique temporary capture cleanup. Reverted automatic permanent saving of screenshot-buffer snips. Caps+Enter and Win+S remain save-and-copy. Shell syntax and source/live screenshot helper parity passed; physical hotkeys pending. Preserved unrelated source/live xremap drift and recorder settings. Drive import job ccc225f6013d46da completed exit 0: 1,611 downloaded, 279 duplicates skipped, 5,578,211,910 bytes copied, COD MW4 excluded.

## 2026-12-01 — Complete shared capture routing

Routed OBS custom FFmpeg file output, GSR editor exports and explicit screenshot-buffer snips to the central Games media library. Added default Android media-group ACLs on GSR Desktop and Edits destinations. Preserved private transient buffer, OCR, encoding settings and running Waydroid/Drive import. JSON, shell syntax, source/live script parity, Android directory visibility and existing OBS file SHA-256 passed. Physical snip and actual new encoder tests pending. See media-library.md.

## 2026-12-01 — Fullscreen screenshot save default

Removed the explicit clipboard-only argument from Caps+Space in source/live xremap configuration. YAML validation passed; existing config-watch service remains active, no restart. Verified screenshot symlink inode identity and fresh PNG SHA-256 through Android Shared. Physical Caps+Space acceptance pending. See docs/system/storage/media-library.md and xremap.md.

## 2026-12-01 — Region screenshot save default

Win+S now saves region PNGs to the Games media library and copies them to the clipboard, matching Win+Ctrl+S. Retained explicit clipboard-only option and missing-mount fallback. Updated source/live script, shortcut descriptions and media documentation; syntax and source/live parity verified. Physical hotkey test pending. Verified Android Shared capture directories and existing OBS/GSR output paths. No Sway reload.

## 2026-12-01 — Repair Android shared-media visibility

Verified that vold's non-recursive emulated-storage backing bind omitted the Games media submount. Added a second scoped guest bind and verified Android directory visibility; fixed restrictive migrated-file permissions using Android media group read/traverse ACLs and verified a screenshot checksum through the Android FUSE path. Launcher now restores the second bind on demand; syntax and source/live parity passed. Four AndroidMedia directories already owned by the media group were unchanged. Cold-start retest pending; no new daemon or forced session restart. See docs/virtualization/waydroid/waydroid.md and media-library.md.

## 2026-12-01 — Waydroid Games media share

Replaced home-directory share with `/mnt/Games/Other/Media` bind-mounted at Android `/sdcard/Shared`; removed the old home symlink. Launcher restores the bind on demand. Consolidated remaining identified personal media; screenshots now save directly to Games with clipboard-only behavior if unavailable. Existing OBS and GSR media paths retained. Host bind, syntax and source/live parity verified; guest access and hotkey runtime tests pending. No additional service or reload. See docs/system/storage/media-library.md and waydroid.md.

## 2026-12-01 — Waydroid shared folder

Created `~/Shared` symlink to Android `/sdcard/Shared` with directory-scoped host access/default ACL. Bidirectional creation, reading and deletion tested, no extra storage copy, mount, service or restart. Residency audit passed. See `docs/virtualization/waydroid/waydroid.md`.

## 2026-12-01 — Meetingly retirement and scoped artifact cleanup

Removed Meetingly app/model and launch integration; generic presentation mode retained. Cleaned historical i915 test build (1.3 GiB to 20 MiB), trashed Chat-On-Steroids duplicate and EA update ZIP. Preserved installed drivers, Waydroid WebView, Windows Installer repair caches and Codex runtimes. Sway syntax/parity, DKMS paths, headroom guard and residency checks passed. No reload. See disk-cleanup-runbook.md.

## 2026-12-01 — Emacs configuration-only retention

Verified prior Emacs package/dependency removal (Snapper 760/761); deleted generated ELPA and native compilation caches, leaving 1.1 MiB configuration repository and local edits intact. No Steam data changed. See disk-cleanup-runbook.md.

## 2026-12-01 — Foto experiment storage cleanup

Removed 11 unused Foto Cargo target directories and 1,109 checksum-identical benchmark font copies; 21.65 GiB nominal, about 1.17 GiB immediate net free-space gain. Experiment directory now 367 MiB; source/evidence/rollback binaries and active Foto checksum preserved. No other application data or snapshots deleted. See disk-cleanup-runbook.md.

## 2026-12-01 — Btrfs allocation headroom guard

Added bounded root Btrfs data balance guard to existing hourly Snapper cleanup via root-owned script/drop-in, with threshold, load and free-space checks and a three-chunk cap. Actual systemd hook succeeded, unallocated device space 2→4 GiB; healthy recheck, zoxide write and residency audit passed. No new daemon/timer. Source and installation/rollback instructions in docs/system/storage/disk-cleanup-runbook.md; identified ~23 GiB Foto backup trees but did not delete them.

## 2026-12-01 — Recover Btrfs metadata allocation

Resolved ENOSPC despite 31.92 GiB statfs free via bounded data balance (`-dusage=30,limit=5`): five chunks relocated, unallocated space 1 MiB to 2 GiB, metadata capacity 3.01 to 3.51 GiB. Pacman cache pruned (112.1 MiB); configured Snapper cleanup removed no snapshots; manual rollback points retained. Zoxide write as desktop user passed. See disk-cleanup-runbook.md.

## 2026-12-01 — Revert retro cursor experiment

Restored original Phinger Gruvbox dark/light assets and three original cursor helpers. Gruvbox Dark at 24px applied live; Sway, GTK/GSettings, Xresources, environment and fallback paths verified. Archived new retro themes, muted builder and experimental switcher; no session restart. See sway.md.

## 2026-12-01 — Dynamic Foto web search

Restored initial engine list with automatic Google autocomplete on typing and list restoration on clear. Explicit providers, Ctrl+E and bangs retained. 91 tests, strict Clippy, nine routing cases and same-process transition test passed. Live/canonical binary and patch synchronized. No keyboard or service changes. See launchers.md.

## 2026-12-01 — Simplify retro cursor selection

Retired both Hackneyed variants and Retrosmart White into the existing rollback directory. Applied Retrosmart Black at native 32px (11x17px visible pointer); kept ModernXP and changed Alt+Shift+C to switch between the two. Live Sway IPC, GTK/GSettings, environment and fallback paths verified. No raster scaling or services added. See sway.md.

## 2026-12-01 — Foto smart application search

Title-first fuzzy search and one-edit typo recovery deployed; look excludes GTK metadata match, ArtCraft typos resolve. 91 tests, strict Clippy, six screenshot cases and five-run warm benchmark passed previous absolute limits. Live/canonical binary and patch synchronized. No keyboard changes or fork push. See launchers.md.

## 2026-12-01 — Retro cursor replacement

Backed up and retired the Phinger Gruvbox cursor pair; installed Hackneyed 0.9.3 dark/light, original Retrosmart black/white and ModernXP. Hackneyed-Dark 24px applied via live Sway IPC; GTK/GSettings, Xresources, environment and fallback links verified. Unified native size and family switching; 11 isolated tests passed. No services, theme palette changes or session reload. See sway.md.

## 2026-12-01 — Restore Foto Google-first web search

Removed the unintended initial engine picker from native web search. Google autocomplete active immediately; Ctrl+E and bangs retained. 89 tests, strict Clippy and seven isolated interaction cases (including real Google) passed. Live/canonical binary and build patch synchronized; keyboard settings unchanged. See launchers.md.

## 2026-12-01 — Revert Foto navigation and keyboard repeat changes

At user request restored previous Foto icon-context binary/patch and 400 ms/20 Hz system-wide repeat. Live IPC and canonical checksums verified; no restart or commit.

## 2026-12-01 — Foto immediate navigation and keyboard repeat

Disabled embedded desktop selection animations and set Sway repeat delay/rate to 150 ms/40 Hz. 89 tests, strict Clippy, isolated alternating-arrow test, live smoke and input IPC verification passed. Canonical files synchronized without reload or commit. See docs/system/desktop/launchers.md and sway.md.

## 2026-11-30 — Foto icon-context and missing-preview fix

Lazy non-app icon-context fallback and monogram preview deployed; ASUS Speaker DSP artwork verified, ls/lsf unchanged. 89 tests, strict Clippy, five-run warm performance gates and live smoke passed. Canonical binary, cumulative patch and docs synchronized; no fork push. See docs/system/desktop/launchers.md.

## 2026-11-30 — Foto preview row visibility

Corrected extra list-row gap and incomplete-row hit testing; ls now shows both matches, lsf unchanged. 88 tests and strict Clippy passed; isolated screenshots verified. Live/canonical binary and cumulative patch synchronized. No fork push. See docs/system/desktop/launchers.md.

## 2026-11-30 — Foto selective font bundle deployment

Fork main `eb19798` pushed and byte-identical release atomically deployed. Canonical binary, cumulative patch, build recipe and explicit font manifest synchronized. Cold font-cache median 989.1 to 20.2 ms; font opens 2528 to 7; warm 23.4 ms; PSS 8.30/10.09/10.13 MiB. All acceptance gates, 86 tests, strict Clippy, eight exact screenshots and live render/toggle passed. See `docs/system/desktop/launchers.md`.

## 2026-11-30 — Foto Pass 4 deployment

Fork main `06f83d2` pushed and verified release atomically installed. Canonical binary and cumulative patch synchronized. 84 tests, strict Clippy and headless installed-binary smoke passed; gaming workspace guard preserved. Startup and PSS goals passed, CPU goals missed and user approved promotion. See `docs/system/desktop/launchers.md`.

## 2026-11-30 — Elden Ring uninstallation with save, randomizer, and mod preservation

- Uninstalled Elden Ring base game bulk files and bonus digital media (`Game/Data0-3.bdt/.bhd`, `DLC.bdt/.bhd`, `movie/`, `movie_dlc/`, `sd/`, `EasyAntiCheat/`, `crashdumps/`, `eldenring.exe*`, base DLLs, `AdvGuide/`, `ArtbookOST/`, `ERD_ArtbookOST/`), reclaiming ~69.6 GB on `/mnt/Games` (367G -> 297G used, 386G free). Verified no game processes were running before removal.
- Archived latest 2026-11-24 campaign save (`ER0000.sl2`, SHA-256 `a2bbc587b8401f6e6217f669e1f8ec60148b430d6b5c63f3d9df9d53c7cf9453`) and `GraphicsConfig.xml` (SHA-256 `6958a59955ad9b8ad12ba81c0fc65c95f1d51d32620937f24ea714421fe237e3`) into `saved_games/EldenRing/` and `~/.local/share/EldenRing_Save_Backup/save_backup_20261124_final/`.
- Preserved `/mnt/Games/NonSteamGames/ELDEN RING/` (~379 MB remaining: `randomizer/` v0.12.2 seed `1079521189`, `fog/`, `ModEngine2/`, `Game/mods/`, `Game/dinput8.dll`, `Game/MangoHud.conf`, `Game/mod_loader_config.ini`, `mod-backups/`), Proton prefix `2703476723` (`1245620` symlink), `lsfg-vk` profile, and `~/.local/bin/eldenring-*` launchers.
- Synced `dot_config/eldenring/config_randomizer_stack.toml` with live (`ertransmogrify.dll`), updated `rofi-games` (`Alt+g`) to check for `Game/eldenring.exe` so uninstalled Elden Ring hides from the menu, and added a missing-executable guard to `eldenring-lsfg` (synced to `~/.local/bin/`, syntax-checked).
- Documented the uninstall state, preserved paths, and 2026-11-24 verified randomizer/QoL stack status across `docs/gaming/elden-ring/README.md`, `docs/gaming/README.md`, and `SYSTEM_CONTEXT.md`. Owner: `docs/gaming/elden-ring/README.md`.

## 2026-11-29 — Shared pkg picker search behavior

- Centralized cursor reset, tracking disable and chunk/length ranking in COMMON_FZF_ARGS for all package pickers and main menu. All five mocked dispatch checks and real installed-name ranking tests passed; no package transactions. Owner: `docs/system/terminal/terminal-shell.md`.

## 2026-11-29 — pkg search focus and ranking

- Install/AUR/all fzf picker resets cursor on query edits and ranks exact package names above matching variants using chunk/length tiebreak. Real index and PTY regression passed; source/live parity and Bash syntax verified. Owner: `docs/system/terminal/terminal-shell.md`.

## 2026-11-29 — Battlefield 4 EA autostart

- Removed only EADM silent startup registry value from inactive BF4 Proton prefix. EA/Steam/BF4 already stopped; verified exact registry edit and backup. No service or anti-cheat changes; next launch/exit untested. Owner: `docs/gaming/battlefield-4.md`.

## 2026-11-29 — Battlefield 4 FPS cap

- Created game-local `user.cfg` with `GameTime.MaxVariableFps 120` on user request. File verified; in-game cap not yet measured. No other game settings changed. Owner: `docs/gaming/battlefield-4.md`.

## 2026-11-29 — Steam native game scale

- Extended existing event-driven game workspace helper to apply temporary scale 1 to Steam game windows on WS4 with shared game-display ownership and restore after close. Added optional pre-launch `steam-native-scale %command%` wrapper for early mode enumeration. Mock state/lock tests and live wrapper 1 -> 1.35 passed; mode/refresh/VRR unchanged. Replaced only existing routing daemon, no Sway reload/new service. BF4 game-level validation pending. Owner: `docs/system/desktop/sway.md`.

## 2026-11-29 — Emergency game teardown

- Replaced broad killgame name/argv sweep with same-user game-prefix/executable ownership, surviving-task discovery, PID identity/pidfd SIGKILL and verified teardown. No automatic Sway reload; launcher cleanup traps preserved. Regression tests and installed action passed; cleared 14 orphaned RoboCop process groups. Earlier direct TGID kill released 5.83 GiB VRAM. No driver/reboot change; original crash cause unknown. Owner: `docs/gaming/nonsteam/nonsteam-run.md`.

## 2026-11-29 — Nano11 RAM only

- User-requested native Nano11 QEMU `-m 6G` -> `-m 5G`; CPU topology and all other settings unchanged. Targeted apply, bash syntax and source/live parity verified. VM was stopped and remains stopped; guest boot untested. Owner: `docs/virtualization/windows/nano11-native-qemu.md`.

## 2026-11-29 — Fish Yazi shortcut cleanup

- Removed Ctrl+backslash Yazi fallback in all Fish modes, kept Ctrl+P and fm. Targeted apply, syntax and fresh interactive checks passed. Existing shells retain their old binding until erased/restarted. Owner: `docs/system/terminal/terminal-shell.md`.

## 2026-11-29 — Bluetooth toggle concurrency hardening

- Added shared nonblocking lock to `bt-refuse-toggle`/`bt-select`, held through connection attempts, verified toggle state before notification, and added Super+Shift+Return `--no-repeat` to saved Sway config. Targeted apply, mocked ON/OFF/lock/keyboard exclusion/dry-run and sway-check passed. No Sway reload; key repeat prevention takes effect on next reload. Q20i transport loss recurred despite power/control=on, direct connect page-timed-out; headset remains trusted/unblocked, native auto-reconnect and AAC unchanged. Root cause unresolved. Backup `~/.local/state/bt-toggle-fix.ury86uup/`. Owner: `docs/audio/2026-10-20_BLUETOOTH_AUDIO_STUTTER.md`.

## Workstation controls and alarm retirement (2026-11-27)

- Deployed system-palette, dev-run, power-mode and system-recovery with no new persistent service/timer. Live Sway shortcut, actual transient scope/exit-code preservation, storage rejection, encrypted fixture restore, read-only checks and mocked power rollback passed. Removed four alarm commands and obsolete test; no alarm unit/timer remains. Backup: ~/.local/state/system-tools-backup.rqC1fo. Owners: docs/system/desktop/sway.md, docs/system/terminal/terminal-shell.md, rogtui-hardware-control.md, SYSTEM-REPRODUCIBILITY.md, alarm-morning.md.

## 2026-11-28

### Targeted Bluetooth runtime power correction

- Existing Realtek 0489:e122 udev power rule was ineffective at live inspection (`auto`). Added a narrowly scoped btusb bind rule to reassert parent power control, validated syntax, installed source/live-identical rule and reloaded rules without retriggering. Set device runtime power to `on`; verified Q20i connected/trusted/unblocked/default and Katana connected with unchanged BlueZ/WirePlumber PIDs. AAC, native reconnect and wakeup policy unchanged. No service added. Rebind/reboot persistence and dropout improvement remain untested. Backup: `~/.local/state/bt-power-fix.pLrYTYln/`. Owner: `docs/audio/2026-10-20_BLUETOOTH_AUDIO_STUTTER.md`.

### BridgeDev session lifecycle bounds and upgrade

- Deployed BridgeDev release `91ae5d18e641930b767e292fbc86032e0d4e2951` (merging PR #15 `fix/mcp-session-lifecycle-bounds`) to persistent user service `bridge-dev.service` (PID 288570).
- Fixed MCP session lifecycle bounds: enforced hard session limits, idle session eviction prioritizing closed/orphaned sessions, in-flight RPC tracking excluding persistent SSE streams, serialized recovery per stale session ID, shutdown guards against late admission, and bounded memory growth under sustained churn.
- Preserved Full System Access (`YOLO`) security mode, signed operator lease (`/var/lib/local-coder-policygate/yolo-lease.json`), Tailscale Funnel HTTPS public ingress (`https://onyx.tail646579.ts.net`), token authentication, and 55 MCP tools with verified root command execution.
- Retained rollback target `b21616ac7ce05f51411fa89208cf26e7e960ee40` in `config.json` (0600 mode). Canonical checkout `~/Projects/bridge-dev` synchronized on `main` at `91ae5d1` with dirty packaging work safely isolated on branch `feat/npm-beta-packaging`. Owner: `system/chatgpt-local-coder.md`, `system/bridge-dev-host-controller.md`.

### Neovim Caps+U backward deletion

- Added explicit Ctrl+Backspace mappings for insert, command-line and terminal modes, retaining xremap and Ctrl+H navigation. Isolated insert/command-line, TUI decoding and actual integrated Fish word-deletion checks passed; no new process or service. Owner: system/neovim.md.


### Native NvChad consolidation

- Replaced Alpha rendering with native Nvdash, preserving dashboard actions, session/close guards and system palette ownership. Restored inherited native Telescope terms extension. Retained ToggleTerm, native argv task runner, exact statusline/completion and explicit provisioning due behavior differences. RPC and session fixtures passed, 7 -> 5 initial plugins, three-sample median 173.804 -> 154.488 ms. No plugin upgrades/deletion or new services. Owner: system/neovim.md.


### Neovim command-line split and terminal leader conflict

- Live RPC identified reported No Name as native q: command history. Disabled accidental q:, retained : then Ctrl+F, removed terminal-normal Space nowait conflict and added buffer-local leader close. Isolated RPC key input regression passed for history, task output, source and dashboard. Existing sessions untouched. Owner: system/neovim.md.


### Neovim dashboard/session close regression

- Guard Alpha from repeated close-buffer shortcut, protect edited unnamed buffers, disable automatic session deletion, skip empty focus saves and reject empty autosave. Isolated exact reproduction and regression tests passed. Existing sessions not restarted or recovered. Owner: system/neovim.md.


### Faster Fish fuzzy pickers

- Shared fd traversal (four threads, one filesystem, home Cloud/hidden pruning and generated-tree exclusions) replaces find for Ctrl+[ and restricts Ctrl+] home scan. Bounded unsorted directory and capped file previews, NUL-safe selection. Fixture tests and live source parity passed; no persistent index/service. Owner: system/terminal-shell.md.


### Neovim resource-aware LSP policy

- Scoped heavy language analysis to real projects; loose Java/Rust no automatic JVM/analyzer, explicit Java opt-in, local-only Java packages and 64/512 MiB heap/two active processors. Rust two threads/jobs, no automatic build/check/proc-macro/priming, guarded project refusal. Lua 250-file/80 KiB preload and no unrelated runtime library; scoped Python/TS/Go/C roots and server budgets. Last detached buffer shuts down unused server. Fixture initialization/lifecycle checks passed, Java initialization RSS 186696 KiB, explicit loose Java after five seconds 679964 KiB. No hard total RSS limit or new resident service; large project testing pending. Owner system/neovim.md.


### Neovim installed-toolchain development runner

- Replaced fixed code_runner triggers with on-demand native terminal task resolver; installed tools, project manifests/scripts, private standalone compile directory, build/test/inspect/stop/rerun actions, guarded Cargo refusal, Python virtualenv and installed-server selection. Kept old plugin lazy for rollback. Ten real language fixtures, npm script, terminal lifecycle and Pyright checks passed; no new dependencies/services or editor restart. Full project builds and non-Python LSP/DAP remain untested. Owner: system/neovim.md.


### Fish fuzzy picker shortcuts

- Preserved Ctrl+[ for fcd; repurposed redundant Ctrl+] alias for file-only ffile (fd/fzf/bat, Neovim). Default/insert bindings and deterministic selection/cancellation validated. No new dependencies or resident processes. Physical keypress not tested. Owner: system/terminal-shell.md.


### Neovim startup and reliability audit

- Deployed seven targeted Lua config edits: deferred Mason provisioning/session Telescope load, explicit Treesitter install, current session commands and policy-respecting focus save, terminal mapping idempotence, safer autosave and unnamed-buffer cleanup. Initial loaded plugins 13 -> 7; five-sample headless median 43.237 -> 28.057 ms with high variance. Lua LSP/TS, autosave, terminal and dashboard tests passed; no installs, new services or upgrades. Actual interactive workflow testing pending. Owner: system/neovim.md.


### Automatic incremental wallpaper index maintenance

- Integrated conditional local index refresh into existing theme-sync/import/delete and wallpaper/library fetch, refresh and hydration operations. Input fingerprint skips unchanged work; changed assets alone decode, cached palette rematching stays low priority. No added service, timer or watcher. Actual theme-sync refreshed 564 profiles in 0.87s, subsequent ensure skipped; isolated palette/image/removal/failure tests passed, active wallpaper unchanged. Network imports not exercised. Owner: theme/wallpaper-library.md.


### Unified color-matched wallpaper stack

- Replaced collection donor matching with an offline pixel-profile index for the existing local stack. Profiled 564 files; 3,168 shared assignments across 320 eligible palettes, 12 solid exclusions. Own images preserved first, Venice exclusive including exact duplicate hashes, strict hue/chroma/undertone gates, max ten additional choices, path-aware selection and stale-index rejection. Bounded maintenance job exit 0; all pair and selection checks and source/live parity passed. Active map retained; no image copy, new service or palette change. Three input profiling failures skipped; subjective cycling pending. Owner: theme/wallpaper-library.md.


### Venice wallpaper ownership

- Venice From Above is an exclusive wallpaper owner (2026-11-28): its six original engravings are reserved for the exact canonical theme venice-from-above. It is excluded from shared light-artistic pools and alias/identity/semantic donor resolution, including alternate theme IDs for the same repository. Other light themes retain normal eligible donors and color-matched local artwork. All 332 compiled palettes were checked; the 11 former borrowers resolve to other donors, and all other donor assignments are unchanged. No artwork files deleted, palettes edited, or active wallpaper deliberately switched. Backup: ~/.local/state/theme/venice-exclusive.pdST8v. Actual desktop cycling not tested.

## 2026-11-27

### Heavy-game ASUS profile audit

- Deployed shared on-demand game-power.sh transaction for generic heavy titles and Elden Ring; automatic Performance for installed RoboCop Unfinished Business/System Shock, Far Cry 3 unchanged, exact prior-profile restoration and manual override protection. Removed duplicate Elden Ring inner profile switching; preserved live MangoHud default. Mock transition/lock/failure tests, actual registration dry-runs and source/live parity passed. CS2 immutable launcher, actual current profile, game files and hardware defaults unchanged. No new service. Real game exit test pending. Owner: gaming/nonsteam-run.md.


### Input audit and documentation organization

- Validated direct xremap launch targets and retained every unique normalized chord, action and application exclusion. Separated exact launch/scroll/window actions from navigation; removed duplicate aliases and archived the disabled Thunar experiment. Corrected the cheatsheet and input guide. No restart or physical chord test.
- Moved ten superseded guides/audits into categorized archive folders and four reference documents to their owning categories. Preserved old input and Windows context evidence, the unique controller roadmap and historical home Waydroid handoff. Rebuilt navigation, repaired moved references and refreshed the current runtime snapshot. Consolidated ~/docs as an alias of the canonical repository; both previous trees are preserved under ~/.local/state/input-docs-audit.nRERuk. No packages, VM data, commits or pushes.


### Color-matched local artwork

- Replaced polarity-only supplement with pixel-profile OKLab color matching, mandatory polarity, per-image cutoff, max three choices; 195/320 eligible themes matched, all 17 assets used. Offline maintenance CLI and source/expansion resources documented. Asset hash, score, cap, polarity, source/live parity and live list checks passed; no active wallpaper change or image storage increase. Actual display cycling not tested. Owner: theme/wallpaper-library.md.


### Local artistic wallpaper supplement

- Added 17 visually selected dark/light paintings, photographs, illustration and antique map assets (17.34 MiB), pinned sources and managed metadata; no whole-repository clone or persistent worker. Appended polarity-matched local art to existing wallpaper lists, retained original repository defaults and solid-only opt-out. Verified integrity, source/live parity and list behavior; actual display selection pending. Owner: docs/theme/wallpaper-library.md.


### Google Drive automount isolation

- With explicit authorization, relocated only rclone fstab mountpoint from /mnt/gdrive to /home/onyx/Cloud/GoogleDrive after verifying idle state. No forced unmount or cloud data changes. Cold local parent listing 3.58ms without waking cloud; read-only new mount and helper up/status/path passed. Retained 120s idle timeout and cache/credentials. Managed helper added, backup retained, automatic idle expiry verified live (mount inactive, automount waiting, no rclone process). Owner: system/rclone.md.


### NumLock startup

- Set xkb_numlock enabled for keyboard inputs in Sway 20-input.conf. Verified installed/source parity and Sway syntax; activation on next session pending. No reload or service restart. Owner: system/sway.md.


### Caps+W and clipboard image helper hardening

- Deployed exact Caps+W rule and safer process picker: verified ancestry, per-PID background entries, protected workload checks, stable identity and pidfd signaling, duplicate lock. Caps+V uses unique private temporary image with cleanup. Mocked regression tests, live read-only list, source parity and xremap validation passed; same active xremap PID, no service restart or lifecycle findings. No actual process termination or physical chord test. Owner: system/xremap.md.


### Primary output frame scheduling trial

- Deployed max_render_time 3 on eDP-1 only at user request. Verified live IPC, exact display state preservation except budget, source parity, Sway syntax and zero lifecycle findings. Direct scanout stays automatic; no measured performance gain. Backup retained. Owner: system/sway.md.


### Primary-session hardware cursor trial

- Post-reboot: kernel 7.3.6-3 loaded and forced cursor flag gone; cursor plane remained inactive in eight pointer-motion samples. Actual hardware cursor operation and scanout remain unverified; no further changes. VRR/tearing and health checks passed.

- Deployed hardware cursor preference in actual sway-run startup; removed global software cursor flag and autostart imports; explicit env/recovery marker fallback retained. Current compositor and old generated user-manager environment still contain the previous flag until new session; no restart forced. Three cursor-policy fixture cases, source/live parity and Sway checks passed. Direct scanout remains permitted, not proven. Live 3 ms render-budget IPC accepted, restored off; no latency benchmark benefit established. Preserve VRR on/tearing off and Vulkan. Pending post-reboot KMS plane and game verification on new kernel. Backup: ~/.local/state/hardware-cursor-esdb19pb. Owner: system/sway.md.


### Isolated graphics A/B testing

- Deployed standalone physical-VT sway-graphics-test harness for cursor/renderer/render-budget experiments, with config validation, source/live parity and remote-launch refusal verified. Live fullscreen Vulkan cube KMS samples showed compositor-owned buffers, including idle-hidden cursor case; direct scanout not demonstrated. Restored desktop state, no new services or session restart. Kernel 7.3.6-3 installed, 7.3.6-1 still running; NVIDIA 620.73.04 matches userspace. Further physical-VT tests pending reboot and manual launch. Corrected philosophy wording to avoid assuming fullscreen guarantees direct scanout. Owner: system/sway.md.


### Graphics presentation reliability

- Shared on-demand game-display transaction for generic Proton and Elden Ring: exact-output native scale, exclusive cooperating launch ownership, guarded restoration and no persisted UI-scale edits. CS2 immutable baseline preserved after deployment refusal, canonical source restored to original. Six simulated cases, real lock lifecycle, live generic dry run, source parity, unchanged display state, Sway validation and zero lifecycle findings passed. No driver/rendering/power changes or new services; gameplay/direct scanout unmeasured. Owners: gaming/nonsteam-run.md, system/sway.md.


### NVIDIA per-application CLI features

- Deployed nvidia-game and process-scoped NVAPI/DLSS SR/RR/mode/DLAA/optional Reflex/OpenGL profiles with generic launcher and supported-title menu integration. System palette exposes live NVIDIA status. Ten isolated profiles, fake Proton MFG/LSFG isolation, live RoboCop dry run, source/live parity and zero lifecycle findings passed; actual in-game feature effectiveness untested. Preserved working VRR/tearing, power management, existing recordings, game files and prefixes. Owner: gaming/nonsteam-run.md.


### VRR edge-artifact workaround

- Persisted `adaptive_sync on` / `allow_tearing no` for eDP-1/eDP-2 after user observed edge artifacts with tearing permitted and reported no artifacts after disabling tearing and re-enabling VRR. Verified live eDP-1 VRR enabled, tearing-off IPC success, source/live parity and Sway validation. No reload, driver, renderer or scale changes. Existing CS2 exception cannot override output prohibition; gaming performance and exact causal defect remain unverified. Updated owning display/gaming docs and superseded historical recommendations without changing audit evidence. Owner: system/sway.md.


### Original-resolution wallpaper rendering

- Disabled display-sized derivatives and conversion workers; wset always uses originals. Applied and verified current Venice image 04 directly in swaybg, unchanged theme and fill placement. Offline comparison measured 4.154/255 mean RGB difference and 99.7 vs 14.7 ms median decode+fit (not repaint). Retained old cache for rollback, source/live parity verified. Owner: theme/wallpaper-library.md.


### Exact authored theme colors

- Replaced automatic contrast and surface correction with exact authored palette preservation; contrast is diagnostic only. Preserve independent Base16/Base30/semantic roles and native terminal/btop/Mako profiles, and save original Base16 for future imports. Recover available legacy authored roles and rebuild local Base46. Verified pinned Venice primary and 22 native Foot colors; deliberately low-contrast fixture and 332/332 preflight, picker parity, retirement exclusion passed. Five distinct variants re-exposed. Existing legacy sources not exhaustively re-fetched; no forced live theme change. Wallpaper derivative inspected but not changed. Owner: theme/theme-implementation.md.


### Context-aware repository theme import

- Direct GitHub theme-pack URLs now detect an authoritative root palette and import supported colors/wallpapers without a file chooser. theme-import native repository paths retain installed app profiles; native Foot colors take precedence. Verified 326 existing compiler outputs unchanged, real Venice From Above import with six bundled wallpapers, source/picker parity and 327/327 validation. Explicit restoration removed its retirement entry only; duplicate alias retained in retirement policy. Active theme unchanged. Owner: theme/theme-implementation.md.


### System palette shortcut

- Assigned previously unused Super+Enter to system-palette, retained Super+Ctrl+Space and Alt+Enter terminal binding. Updated cheatsheet and registered live binding through Sway IPC without reload. Sway validation and source/live parity passed. Owner: system/sway.md.


### Shared menu styling

- Unified general Rofi menus through menu-common.rasi and routed Windows, system, game/FPS, audio, mic and bookmarks through the shared layout. Dynamic list height, consistent typography, thin borders and live palette; specialized layouts and main theme picker preserved. Nine Rasi files validated, native dummy selection and mocked dispatch passed, 16 deployed files match canonical sources; screenshot review pending. No VM operation or new service. Owners: theme/theme-implementation.md, system/sway.md.


### One-step Omarchy theme import

- `theme-import` Omarchy selection now uses the native full supported-asset importer directly instead of the generic file chooser; registry pins and dry-run/apply flags retained. Dry-run/info no longer copies previews. Verified isolated fixture import through real compiler/chezmoi/wallpapers and live dispatch; remote clone not tested. No new dependencies or services. Owner: `docs/theme/theme-implementation.md`.

### Theme picker deletion fix

- Ctrl+D now supports active-theme deletion through validated fallback, serialized exact-ID source removal, retirement policy, backup and recompile verification. Last usable theme and failed fallback protected. Six isolated mock tests, live callback dispatch, Rasi validation and source parity passed. No real palette removed during testing. Owner: `docs/theme/theme-implementation.md`.

### Phosphor Green Ash-inspired refinement

- Refined the custom palette to a single green chromaticity with brightness variation, using Ash's surface hierarchy. Verified ANSI fidelity, green hue consistency, live/source and picker parity, 322/322 preflight. Active Ash unchanged. Owner: `docs/theme/theme-implementation.md`.

### Phosphor Green custom palette

- Added original retro green-only color palette `phosphor-green`. Validated ANSI fidelity, green hue consistency, preview parity and all 322 themes. Active Ash unchanged. Owner: `docs/theme/theme-implementation.md`.

### Curated palette acceptance

- User accepted Apathy only. Removed the other seven new imports from live and source, pruned generated artifacts, and verified the exact remaining set of 321 themes and 321/321 preflight. Active Terminus unchanged. Owner: `docs/theme/theme-implementation.md`.

### Curated dark palette additions

- Imported eight distinctive authored dark palettes from cached Gogh/Tinted catalogs after effective-palette distance and contrast screening. 328 themes now indexed, all passed preflight; eight source/live matches. Active Tokyo Night unchanged. No new services or dependencies. Owner: `docs/theme/theme-implementation.md`.

### Actual palette retirement and Matrix fidelity

- Replaced reversible picker hiding with removal of 19 imported palette files (including one newly exposed alias), plus one retired Base46 compilation entry. Recompiled to 320 themes, verified no retired generated artifacts and 320/320 preflight. Managed retirement policy prevents automatic Omarchy reinstallation; upstream Base46 checkout and wallpapers preserved. Backup: `~/.local/state/theme/retirement-backup.dX35iF`. Restored original Matrix and The Matrix ANSI palettes from pinned sources; future Omarchy imports retain normal/bright roles. Current The Matrix reapplied, Foot regular/bright yellow verified. Owners: `docs/theme/theme-implementation.md`.

### Reversible theme library curation (superseded)

- Hid 19 redundant or low-diversity palettes via managed reasoned exclusion list; 320 of 339 themes visible. Main picker and installed Omarchy browser share filtering, active theme immunity and `THEME_SHOW_HIDDEN=1` override. Established variants and existing picker layout preserved. All original files/index retained. Verified actual 320/339 rows, restore view, Rasi validation and source parity. Owner: `docs/theme/theme-implementation.md`.

### Imported palette authenticity

- Preserve source name and palette-system provenance; restrict color-only deduplication to exact authored Base16/ANSI matches, excluding new imports from near-family merging. Existing readability correction retained. Tested 37 Gruvbox variants, readable ANSI fidelity, Hard/Medium/Soft separation, exact duplicates and unchanged decisions for 339 existing themes. Three modules deployed with parity. No existing palette replaced. Owner: `docs/theme/theme-implementation.md`.

### Universal color-only theme importer

- Deployed `theme-import` and Fish completions, with Gogh/TUI first, Tinted, Omarchy color-only, local/GitHub palette files and local image color extraction. Validated live catalogs (1,251 Gogh + 624 Tinted palettes), eleven fixture adapters/generators, FZF identity/filtering, mocked pinned repository dispatch and isolated real chezmoi/compiler/preview/dedup workflow. Four live files match source; existing theme picker and app reload behavior unchanged. No real user palette added or applied; no new dependency/service. Owners: `docs/theme/theme-implementation.md`, `docs/system/terminal/terminal-shell.md`.

### Interactive Omarchy importer

- Added cache-first terminal FZF browsing to `omarchy-import` (no arguments or `--browse`), corrected palette swatches from the shared effective index, explicit Ctrl-R catalog refresh, single-repository pinned imports and Fish completions. Verified 227 installed rows, actual FZF filtering, mocked apply/import/cancel and deployed parity; no online import performed. Existing Rofi layout and full catalog CLI unchanged. Owners: `docs/theme/theme-implementation.md`, `docs/system/terminal/terminal-shell.md`.

### Runtime palette contrast and effective picker previews

- Deployed final post-profile contrast enforcement for managed terminal/UI text and graph roles, corrected surface/selection templates, and effective Foot swatches in the version-2 picker index. All 339 themes passed preflight and 44,748 measured contrast checks; all 339 previews match effective runtime colors. Reapplied Amberbyte and verified generated Foot palette (bright0 contrast 1.10 -> 4.53). Picker Rasi and authored source palettes unchanged; no new service/dependency. Existing app hardcoded colors/dim behavior and Neovim-specific palette not guaranteed. Owner: `docs/theme/theme-implementation.md`.

### Theme picker outer border

- Restored the 1px theme-aware outer focus border while retaining the spacious layout; Rasi validation and deployed parity passed. No reload. Owner: `docs/theme/theme-implementation.md`.

### Spacious theme picker follow-up

- Replaced the rejected compact layout with a 640px, 15pt, seven-row picker, independent outlined search/list boxes, taller rows, subtle separators and accent underline selection. Replaced the wide ACTIVE column with a narrow marker; retained circular swatches, polarity, shortcuts and dark-before-light grouping. All 339 rendered-row markup measurements fit the candidate width, Everforest ordering and source/live parity passed, Rasi validation passed. Visual acceptance pending. Owner: `docs/theme/theme-implementation.md`.

### Compact paired theme picker

- Reduced picker width from 740px to 580px; retained 14 rows, fixed columns, circular swatches and existing controls. Grouped base/dark before matching light variants by visible name across provider prefixes; disabled fuzzy score reordering. All 339 rows and 13 recognized pairs validated, including Everforest with either variant active. Rasi validation and live source parity passed; visual fit awaits user confirmation. Owner: `docs/theme/theme-implementation.md`.

## 2026-11-26

### Persistent adaptive sync and presentation hints

- User requested persistent VRR; enabled in both internal output blocks and verified live eDP-1 enabled at 1920x1200/165.004 Hz, scale unchanged. Removed six generic forced-tearing window directives, retaining explicit CS2/Steam app 730 exceptions. Both configs deployed with source parity, candidate/live Sway validation and residency audit passed. No compositor reload; revised window rules take effect at next reload/session. Prior panel flicker remains a potential regression; no gameplay benchmark. Owner: `docs/system/desktop/sway.md`, `docs/gaming/nonsteam/nonsteam-run.md`.

### Blackwell native frame generation and gaming VRR

- Deployed generic Alt+G 162 FPS native and 40x4 LSFG presets, and RoboCop native DLSS 2x/3x/4x choices (correct NVAPI DRS counts, exclusive FG path). Explicit presets request gaming-only VRR, preserving desktop off baseline; panel EDID 48–165 Hz and NVIDIA DRM capability verified, live enable/restore confirmed. Fixed modern Proton NVAPI disable flag handling. Bash/mock Proton and VRR tests, live dry run and parity passed; no real gameplay benchmark or guaranteed native MFG multiplier. No new dependency/service. Owner: `docs/gaming/nonsteam/nonsteam-run.md`.

### Generic game frame-pacing presets

- Deployed `rofi-games` and `nonsteam-run` FPS preset selection (native 165/60 and LSFG 164/165/120/60 targets). Real-frame caps via DXVK or VKD3D, generic FG present-mode override, and no conflicting MangoHud cap for explicit presets. Mocked Proton and menu selection, real dry runs, source/live parity and residency audit passed. Fixed display offers 165.004/60.003 Hz only; no game launch or actual frame pacing benchmark, no game file changes, no automatic refresh-mode switch. Owner: `docs/gaming/nonsteam/nonsteam-run.md`.

### Targeted configuration reliability audit

- Deployed interactive-only Fish prompt/binding initialization, ordered Sway `ui-sync`/Mako startup, and repaired 12 obsolete Brave MIME defaults. Four live targets match chezmoi. Fish smoke tests, mocked Mako ordering, XDG default resolution, Sway/Foot/Rofi validation and residency audit passed. No session reload; Mako ordering takes effect next login. Owners: `docs/system/terminal/terminal-shell.md`, `docs/system/desktop/sway.md`, `docs/system/storage/file-management.md`.
- Recorded standing user authorization for validated routine targeted deployment in `AGENTS.md`; no broad applies, high-risk changes or Git publishing implied.
- Completed previously blocked wallpaper documentation synchronization after rechecking all four deployed files against source. Prior 339-theme preflight and isolated first-image/render-cache validation documented; live repaint latency not measured. Owner: `docs/theme/wallpaper-library.md`.

### Remove unused Hermes Agent

- User requested removal; deleted the inactive 2.6 GiB `~/.hermes` installation/data and its three unmanaged launcher wrappers. No Hermes units or Pacman package present; command absence and residency audit verified. Unrelated Hermes Blue theme preserved. See `docs/system/storage/disk-cleanup-runbook.md`.

### Brave launch and focus synchronization on Workspace 2

- Resolved issue where launching Brave or pressing `Win + b` from another workspace silently routed to Workspace 2 in the background without focusing the browser. Updated `30-window-rules.conf` with explicit `, focus` on browser window mapping, and updated `brave-origin` launcher to trigger Sway IPC focus on existing instances. Verified live with `sway-check` and workspace switching tests. Owner: `docs/system/desktop/sway.md`.

### Theme picker circular swatches

- Restored compact circular color previews following user feedback; retained the 14-row layout, fixed columns and desktop-first engine. All 339 live rows contain eight circular swatches; source/live parity and residency audit passed. Active palette unchanged. Owner: `docs/theme/theme-implementation.md`.

### Theme picker layout and desktop-first dispatch

- Deployed the 740px/14-row cache-first theme picker and ordered theme-engine update; all three live files match chezmoi. Added square swatches, polarity/count, stable row geometry, under-lock stale-request rejection and desktop/GTK/wallpaper dispatch before Neovim RPC. Removed outer worker timeout while retaining bounded IPC. 339 rows, Rasi and dark/light preflight, isolated stale-token and ordering checks passed; simulated 400 ms editor stall moved Sway invocation from 401.838 ms to 1.346 ms. Picker generation median 23.4 to 25.2 ms, no startup speedup claim. Active theme unchanged; graphical acceptance and live switch timing pending. Owner: `docs/theme/theme-implementation.md`.

### On-demand automatic AUR index refresh

- Deployed the requested 24-hour stale-while-refresh policy for `pkg`; source/live parity verified. Validated atomic cache, Paru fallback, private authenticated fzf notification, shared refresh lock and failure cooldown. Real automatic download produced 127,252 AUR names; mocked-network PTY tests confirmed in-place selection of newly added packages in AUR and All modes. Concurrent, offline and corrupt-response tests passed. Combined live index: 143,292 names in 0.378 s. Initial live fetch failed and a later fetch succeeded; no package transactions or resident services. Owner: `docs/system/terminal/terminal-shell.md`.

### Interactive package manager performance and safety

- User accepted and deployed the improved `pkg` via targeted chezmoi apply; source/live match. Shared install picker with source-qualified targets, local AUR index reuse, explicit refresh, bounded/debounced session-cached previews and safer cascade-removal confirmation. Combined index 0.478 s versus old listing exceeding 5 s; deployed index plus search 0.534 s, cached preview 0.007 s. Syntax, real read-only queries, mocked transactions and residency audit passed. No package changes, new services or dependencies. Owner: `docs/system/terminal/terminal-shell.md`.

### Codex CLI shell function binding

- Added autoloaded Fish function `codex` in `~/.config/fish/functions/codex.fish` (and chezmoi source) wrapping `command codex --dangerously-bypass-approvals-and-sandbox`. Includes guard check to prevent duplicate argument error when flag is explicitly provided. Documented in `docs/system/terminal/terminal-shell.md`.

### Far Cry 3 non-Steam installation and registration

- Downloaded Far Cry 3 via aria2c, unpacked to `/mnt/Games/NonSteamGames/Far Cry 3` via throttled 7z extraction. Verified DirectX 11 binary (`farcry3_d3d11.exe`) and registered via `proton-add-game` with AppID 220240, `--mangohud --lsfg 2x`, native 1920x1200 profile notes, and integration in `Alt + G` Rofi launcher and FreeDesktop desktop launcher. Removed staging archive. Owner: docs/gaming/nonsteam/nonsteam-game-download-install.md.

## 2026-11-25

### Custom btop Enter handling

- Rebuilt the user-local btop 1.4.8+e28a270 from its exact upstream revision with all ten existing symbol/rendering patches and added raw CR to the Enter key map. Old binary failed raw CR with ICRNL disabled; new binary passed raw CR, LF and translated CR open/close PTY tests at 170x48 and 122x29. Stock package unchanged; previous binary backed up under `~/.local/state/btop-repair-5gYRU5/original-btop`. Physical-key acceptance pending. Owner: btop.md.

### Windows two-shortcut consolidation

- Caps+Tab now starts/reconnects/toggles Nano11; Alt+Shift+W remains management. Removed other Windows bindings, updated cheatsheet and helper. Config validation and six isolated branches passed; live WS5 → WS2 → WS5 passed with unchanged VM PID. Targeted Sway unbinds, no reload/restart. Cold launch/physical chord pending user acceptance. Owners: docs/system/desktop/xremap.md, docs/system/desktop/sway.md, nano11-native-qemu.md.


### Windows management menu shortcut conflict

- Isolated xremap Alt-w in an exact-match keymap so additional modifiers reach Sway. Source/live YAML validation and structural comparison passed; synthetic Alt+Shift+W opened the menu with Nano11 stopped. Physical chord acceptance pending. No reload or restart. Owner: docs/system/desktop/xremap.md and sway.md.

### Intel SR-IOV build compatibility with kernel 7.3.6

- Post-reboot runtime acceptance checks passed: new kernel booted, Intel VF created and bound via existing launcher, native QEMU and Looking Glass 1920x1200 LGMP frames on WS5 verified. Host GPU bindings and guest allocation unchanged. Sustained workload and physical input pending.


- Fixed moved DRM timeout header via version-scoped DKMS override (2026.10.28), source patch retained in repository. Four modules built/signed/installed, depmod and initramfs verified; old running kernel module hashes unchanged. Snapshot 701 retained. No reboot or GPU rebind; actual VF/Looking Glass runtime pending. Owner: nano11-native-qemu.md.


### Nano11 Search and appearance tuning

- Post-restart verification: native startup, Looking Glass and visible Run dialog passed; SearchHost remains absent. Rounded corners persist, CrossDeviceResume returned. Appearance workaround not accepted.


- Fully disabled Search UI via supported policy; verified absent SearchHost and taskbar Search in console. Disabled cross-device experiences and stopped CrossDeviceResume. Short RDP sample +215 MiB available guest memory; no sustained savings claim. Reversible experimental DWM registry corner setting written, visual acceptance pending fresh login. No core package removal, new services, VM allocation changes or forced reboot. Owner: nano11-native-qemu.md.


### Nano11 selective guest tuning and display recovery

- Resumed guest, removed temporary CPU quota, retained 6 GiB/12 vCPUs. Optional WSearch/SysMain/CDPSvc stopped and disabled; search suggestions, Game DVR and OneDrive startup tuned with rollback evidence. Search taskbar value zero confirmed, UI refresh pending. RDP-to-console recovery restored sole active IDD display and visible Run dialog; native LGMP frames verified. No driver removal, persistent service, or core AppX changes. Pending cold boot and measured savings. Owner: nano11-native-qemu.md.


### Nano11 pre-tuning recovery checkpoint

- Clean shutdown, offline QCOW2 check, internal pre-debloat-20261125 snapshot and matching SHA256-verified ROM/vars/TPM/metadata checkpoint; original November 5 independent backup retained. Native restart at unchanged 6 GiB/12 vCPU produced 1920x1200 frames. Guard paused on host memory pressure; guest tuning not applied. Owner: nano11-native-qemu.md.

### Retire Nano10 LTSC lab

- User-authorized removal of the stopped independent Nano10 experiment reclaimed ~34.3 GiB. Verified no open lab files, independent QCOW2 and exact mount/path; retained text evidence and original installer ISO. Removed only test Caps+Shift+Tab chord/helper from source/live, YAML validated. Nano11 native QEMU/KVM verified (no container runtime), 6 GiB/12 vCPUs unchanged, independent backup intact. Owner: virtualization rebuild guide and xremap documentation.

### Separate Windows 10 lab workspace and test chord

- Moved the running experimental Nano10 Looking Glass client to fullscreen workspace 6. Added isolated `nano10-focus-toggle` and exact `Caps+Shift+Tab` xremap launch for fixed 2 -> 6 -> 2 navigation, preserving existing Nano11 bindings. Source/live YAML parity, syntax validation and live helper round-trip passed; physical key and capture acceptance pending. No compositor reload, xremap restart, default-backend change or new resident service. Owner: `docs/system/desktop/xremap.md`.

### Retired remaining Windows 10 QEMU experiments

- User-authorized deletion of the stopped independent stock LTSC and LG topology A/B VM directories on `/mnt/Games`, verified writer-free and without backing-file dependencies. Reclaimed approximately 37 GiB before Nano11 recovery copy; Atlas and X-Lite directories were already absent. Preserved textual logs/evidence outside VM storage, standalone installer ISOs, and the Nano11 recovery backup. Nano11 remains the sole backend (11); no autostart or unrelated service changes. Owner: `docs/virtualization/windows-stock-ltsc-looking-glass.md`.

### Recovered Nano11 from the preserved November 5 backup

- Original live Nano11 directory was already missing. Restored all nine matching storage files to the original path; job `790d9f8ca4ad4353` exited 0, byte comparisons and both offline QCOW2 checks passed. Independent backup preserved. Restored November 5 guest state only; missing later guest data, media and shared files were not reconstructed.
- Native launch verified Windows 11 Pro build 26200, Looking Glass 1920x1200 BGRA video, LGMP input/clipboard and SPICE audio negotiation, backend 11 active/effective, fullscreen workspace 5 and live 5 -> 2 -> 5 focus-helper round trip. HMP confirmed relative PS/2 mouse only; existing capture options, physical GPU bindings and xremap/Sway source unchanged. xremap and headless Sway validation passed. Physical chord/mouse acceptance pending. Left VM running on-demand, no boot service. Owner: `docs/virtualization/windows/nano11-native-qemu.md`.

## 2026-11-24

### Rebuilt isolated stock Windows 10 Looking Glass experiment; fixed PCI overlap, deferred IDD under host gaming load

- Verified the older stock LTSC QEMU image offline (five intact snapshots) and created a **standalone 18 GiB disk/OVMF A/B clone** at `/mnt/Games/VirtualMachines/win10-lg-topology-ab-20261123/`. Clone job `e3a069c909164bb1` exited 0; pre-IDD snapshot `lgab-preidd-20261123`, matching SHA256 OVMF and clone-only launcher/watchdog validated. Prior Atlas and its A/B directories were absent from the current mount; no attempt to recreate or overwrite them.
- Recreated **only** Intel SR-IOV VF `0000:00:02.1` on `vfio-pci` (exclusive IOMMU group 24), preserving Intel PF/i915 and host NVIDIA/nvidia. VFIO-only stock Win10 reached its desktop, averaging around 0.2–0.3 host cores at idle, but attempted ACPI shutdown triggered 5.86 host cores across six vCPUs and the watchdog paused it. Disposable clone was safely powered off and restored to pre-IDD with clean offline disk check.
- Booted cloned VFIO+KVMFR guest using separate PCIe root port/bridge for IVSHMEM. Windows desktop was visible, and QEMU verified IVSHMEM BAR0 `0x81000000–0x810000ff` vs AHCI BAR5 `0x81011000–0x81011fff` (previous MMIO overlap removed). Started matched Looking Glass B7-829 Windows IDD setup with IVSHMEM driver enabled, but installation stopped at the signed Windows Security driver prompt; **IDD capture/idle performance remains unverified**.
- The subsequent safety pause at package **91°C** coincided with an active user **Elden Ring** session and heavy memory/swap pressure. Preserved the game and host load by powering off **only** the disposable clone; offline QCOW2 integrity passed, pre-IDD snapshot/OVMF were restored, and ~4 GiB VM memory was released. Source stock VM remained untouched. No permanent services, guest NIC, user-game changes, GPU PF/dGPU rebind, commit or push. Owning evidence and next recovery gate: `docs/virtualization/windows-stock-ltsc-looking-glass.md`.

## 2026-11-23

### Resolved GNOME Keyring autologin lock and decoupled Git credential helper

- Diagnosed why GNOME Keyring was locked at boot: TTY1 passwordless autologin (`agetty --autologin onyx`) does not prompt for a user password, leaving PAM `pam_gnome_keyring.so` without authentication credentials (`gkr-pam: couldn't unlock the login keyring.`). As a result, `gnome-keyring-daemon` started with `login.keyring` locked, which caused non-interactive commands querying Secret Service (such as `gh auth git-credential` during `git push`) to hang indefinitely on D-Bus.
- Converted `login.keyring` to a blank master password using helper `~/.local/bin/keyring-set-blank-password` (tracked in `dot_local/bin/executable_keyring-set-blank-password`). In compliance with Arch Linux autologin design, `login.keyring` now auto-unlocks at session startup (`Locked: 0`) without passwords, dialogs, or hanging D-Bus calls. Existing tokens in `login.keyring` were preserved.
- Decoupled GitHub CLI and Git authentication from D-Bus/GNOME Keyring by populating `~/.config/gh/hosts.yml` with mode `0600` containing `oauth_token`. Git credential resolution now reads directly from disk and completes in <10ms.
- Verified live: collection lock/unlock roundtrip succeeds with blank password, `gh auth status` resolves instantly via `hosts.yml`, `git push origin master` in `~/.local/share/chezmoi` published commit `24f9532` without prompts. Documented the security tradeoff, threat vector analysis (autologin, process DAC, KeePassXC isolation), and application matrix in `docs/system/authentication/gnome-keyring-autologin.md`. Owner: `docs/system/authentication/gnome-keyring-autologin.md`.

### Restored canonical low-latency brightness with below-zero software dimming

- Reverted `change-brightness` to the canonical chezmoi previous implementation (`d7e2efeb49a8739e7cc97aa77267fce72e739ace`), eliminating the laggy sysfs loop and redundant execution overhead introduced by the experimental clamp.
- Restored Below-Zero / Sub-Zero software dimming below 0% hardware backlight (allowing down to 15% software floor / `-85%` via `wl-gammarelay-rs` with `weather-clear-night` OSD icon).
- Verified live: down steps below 0% decrease `wl-gammarelay-rs` Brightness (`1.0 -> 0.95 -> 0.90`), and up steps recover smoothly through 1.0 before raising hardware backlight. Execution time dropped back to ~50ms.
- Retained screenshot directory restoration under `/mnt/Games/Other/Media/Screenshots` and the `~/Pictures/Screenshots` symlink. Owner: `docs/display/brightness-backlight.md`.

## 2026-11-21

### Removed recurring Concord keyring unlock prompt in autologin sessions

- Corrected the earlier Concord preflight regression: `~/.local/bin/concord` requested an encrypted GNOME login-keyring unlock on every autologin session and could not satisfy the user's prompt-free requirement. Removed that wrapper from live/chezmoi and configured the installed Concord 2.7.1 app via canonical and live `dot_config/concord/config.toml` with documented `credentials.store="plain"`; current Fish resolves the packaged binary. **Explicit security tradeoff:** Concord may store its Discord token unencrypted inside the existing `0700` state directory with credential file mode `0600`. Original encrypted GNOME keyring remains intact and no credentials were extracted, deleted, or migrated. Existing keyring-only Discord session may need a one-time QR login; actual post-login persistence is unverified. Passwordless TTY autologin, PAM, Sway session restore, GNOME Keyring services, and other apps were not changed. Owner: `docs/system/authentication/concord-keyring.md`.

### Concord keyring preflight for canceled logins under TTY autologin

- Diagnosed Concord 2.7.1's default `credentials.store="auto"`: encrypted GNOME `login.keyring` is locked after passwordless TTY1 autologin, even though `org.freedesktop.secrets` is available; opening Concord invokes an unlock prompt inside its login flow, and canceling reports a canceled login. Installed a minimal chezmoi-managed and live `~/.local/bin/concord` wrapper that uses libsecret to check/unlock the default collection **before** running `/usr/bin/concord`; cancellation fails closed, no plaintext token fallback or keyring reset, and user must enter the existing keyring password once per autologin session. The normal CLI/Fish/Sway PATH resolves to the wrapper. Read-only live lock check returned locked/exit 3; three mocked backend acceptance/cancel states passed. An interactive unlock and actual Discord authentication remain user-dependent and unverified. Owner: `docs/system/authentication/concord-keyring.md`.

### Repaired GPU switcher's failed dGPU transition and ASUS deferred shutdown path

- Confirmed user-requested dGPU selection previously **failed after reboot**: `/etc/supergfxd.conf` retained `AsusMuxDgpu`, but firmware MUX `gpu_mux_mode=1`, `dgpu_disable=0` and Intel-driven eDP proved Hybrid. The original script incorrectly trusted the saved supergfxd mode; installed supergfxd 5.2.7 still references an obsolete ASUS MUX sysfs path. ASUS GPU firmware writes through asusd 6.5 are **queued until shutdown**. The existing local `asus-shutdown.service` override had `TimeoutStopSec=5`, and the previous shutdown recorded timeout failures. Restored the effective stop timeout to the **packaged 45s** using the reviewed source `scripts/systemd/asus-shutdown-override.conf`; backed up the old drop-in, reloaded unit files without restarting services, and verified effective 45s/active handler/clean unit validation.
- Reworked the chezmoi and live `gpu-switch` to use asusd's D-Bus queue only (no legacy `supergfxctl -m`), skip redundant no-op firmware writes (upstream issue #318), check queued attribute readback, reject missing/short-timeout shutdown handlers, block QEMU/VFIO, and persist a boot-ID/target receipt that reports **FAILED GPU SWITCH** if a later boot's hardware remains different. Eight isolated mocked cases passed including menu/reboot, no-op, inactive handler, short timeout, queue disagreement and post-boot mismatch. Read-only live status verifies the old failed request; no fresh real GPU switch or reboot was performed. Owner: `docs/display/gpu/gpu-switcher.md`.

### Intel/Hybrid brightness software workaround after physical PWM remained unresponsive

- A follow-up confirmed the prior `brightnessctl` fix only proved sysfs permission/readback, not visible panel luminance: on the live Hybrid/Intel eDP, the user reports 0–100% physical brightness makes no visible difference. Tested the live `wl-gammarelay-rs` value against the **active Intel DRM GAMMA_LUT**, confirming actual output gamma changes and exact LUT restoration. Updated the managed/live `change-brightness` script so Intel/Hybrid spans -85%..0..+100% via an on-demand gamma mapping (0.15..0.50..1.00) while leaving hardware/sysfs untouched; NVIDIA-direct retains hardware-first control. Mocked full-range and fallback tests passed; live +50% changed gamma 0.50->0.75 and the active DRM LUT checksum, and round-trip restored gamma 0.50 and unchanged hardware 5%. This is a *software workaround*, not restored physical backlight/PWM. Boot still has `acpi_backlight=native` from earlier dGPU-only repair; mode-specific kernel investigation is deferred, with no GRUB edits/restarts. No Elden Ring, Proton, gaming-launcher, or game-data files modified. Owner: `docs/display/brightness-backlight.md`.

### Fixed nonresponsive hardware brightness and negative software dimming after GPU-mode switch

- Diagnosed live connected Intel eDP `card2-eDP-2`: bare `brightnessctl` selected inactive `nvidia_0` (0%), while actual `intel_backlight` was 5% and its sysfs attribute was root:root 0644. Confirmed ordinary user writes failed and identical root writes succeeded. Reworked chezmoi-managed/live `change-brightness` to choose the connected DRM display vendor and explicitly target the matching Intel/NVIDIA backlight, enforce a 5% physical floor, keep the existing gamma below 1.0 until deliberately raised, serialize keypresses, and fail on disconnected/unknown panels. Installed root-owned `/etc/udev/rules.d/95-panel-backlight-video.rules` (source `scripts/udev/`), gave the existing `video` group `0664` access to recognized backlight sysfs attributes, and reloaded udev rules without retriggering the display. Mocked Intel and NVIDIA scenarios passed, and the live unprivileged Intel test passed gamma 0.60->0.55->0.60 and hardware 5%->10%->5%; original brightness restored. Real NVIDIA eDP acceptance remains untested. Owner: `docs/display/brightness-backlight.md`.

### Automatic nvibrant rebuild and keyboard GPU selector

- Cached pinned nvibrant upstream C++ source with verified SHA256; updated `nvibrant-build-local` to build the **installed** driver version from `/usr/src/nvidia-VERSION` even when the GPU is off and avoid network during the package transaction. Built `~/.local/libexec/nvibrant/nvibrant-620.73.04` successfully against installed NVIDIA headers and verified repeated offline runs skip unchanged versions. Installed root-owned `/etc/pacman.d/hooks/95-nvibrant-rebuild.hook` (source `scripts/pacman-hooks/`) to trigger on NVIDIA package upgrades; it uses `runuser` and `nvibrant-post-update` to compile as `onyx`, with failure reported but nonblocking. The new driver’s NVKMS ioctl is untested until NVIDIA becomes active after reboot.
- `gpu-switch` now opens a keyboard-driven fzf menu with J/K/Tab movement and Enter-to-stage-and-reboot; Esc cancels. Direct `dgpu|hybrid|igpu` commands continue to stage without reboot. Mock pseudo-terminal integration verified ASUS/manager/reboot sequencing and cancellation without changing firmware or rebooting. QEMU/VFIO guard and no-op unchanged mode remain. Source/live scripts match. Owners: `docs/display/vibrance/nvidia-vibrance.md`, `docs/display/gpu/gpu-switcher.md`.

### Minimal ASUS MUX switcher for dGPU, Hybrid, and Eco modes

- Added executable `gpu-switch` to the chezmoi source and live `~/.local/bin` without replacing the existing `gpu` symlink to `gpu-mode`. Live hardware inspection after Windows Eco boot confirmed Intel driving eDP, `gpu_mux_mode=1`, `dgpu_disable=1`, but `supergfxctl -g=Hybrid`; Intel VF count 0 and no QEMU running. The new status reads actual DRM/firmware state, accepts `dgpu|hybrid|igpu`, requires confirmation, refuses QEMU/VFIO/active SR-IOV VFs, pairs ASUS settings and stages supergfxctl mode without automatic reboot. Bash syntax, source/live parity, read-only plans, and mock staging/refusal paths passed; **real firmware transitions/post-reboot acceptance remain untested**. Owners: `docs/display/gpu/gpu-switcher.md`, `docs/system/desktop/sway.md`.

### Sway session restoration redesign and GNOME Keyring prompt resolution

- Redesigned `sway-session-save` and `sway-session-restore` to establish an invariant that all terminal windows restore strictly as clean, interactive Fish shells (`footclient -D <cwd>`) without auto-reopening saved CLI agents, conversations, or nested subshell processes (AGY, Codex, OpenCode, Claude, Gemini, etc.). Removed fragile `TITLE_TUI_MAP` pattern matching for terminals.
- Upgraded Foot client/server working-directory discovery to a multi-tier pipeline: Fish/Pure prompt title parsing (supporting spaces and tildes), followed by process-tree descendant inspection under the Foot server PID (`find_foot_child_cwd`) for applications that override window titles (`btop`, `top`, `nvim`), with safe `$HOME` fallback.
- Added self-healing snapshot loading in `sway-session-restore`: if `session.json` is missing or corrupted, it automatically falls back to `session.json.prev`, then historical backups in `backups/`.
- Isolated cold-boot defaults to run only when no session snapshot exists anywhere; when a valid snapshot is restored, intentionally closed applications are never resurrected.
- Preserved workspace focus by recording `focused_workspace` in session snapshots.
- Resolved repeated startup GNOME Keyring prompt ("The login keyring did not get unlocked"): root cause was `sway-session-restore` previously auto-launching `footclient agy` during TTY1 autologin when `login.keyring` was locked. With CLI auto-launch removed and Brave using `--password-store=basic`, zero applications query Secret Service on startup. For manual CLI launches, `/home/onyx/.local/bin/agy` sets `antigravity-keyring-unavailable` when the keyring is locked, enabling AGY's composite token storage to load its valid file-based OAuth token directly without prompting or weakening keyring encryption.
- Validated via 13-test automated regression suite covering cold boot, valid reboot, multi-instance terminals, GUI apps, corrupt/missing snapshots, save failure atomicity, duplicate prevention, paths with spaces, title overrides, manual save/restore, legacy snapshot sanitization, idempotency, and closed application non-resurrection. Live on-demand save captured WS1 Foot and WS2 Brave; live dry run confirmed 0 duplicate launches planned. `sway-check` passed with 0 failures and 0 warnings. Owner: `docs/system/desktop/sway.md`, `dot_config/sway/SESSION.md`.

## 2026-11-20

### Fixed TTY1 crash loop, Sway iGPU launcher failure, and ASUS GPU mode synchronization

- **Sway iGPU DRM Device Resolution:** Isolated root cause of compositor crash on Intel iGPU: `sway-run` set `WLR_DRM_DEVICES=/dev/dri/by-path/pci-0000:00:02.0-card`. Because wlroots tokenizes `WLR_DRM_DEVICES` on `:`, the colons in the PCI bus identifier caused wlroots to split the path into invalid substrings (`/dev/dri/by-path/pci-0000`, `00`, `02.0-card`), failing DRM device initialization immediately. Resolved `readlink -f` to canonical DRM card nodes (e.g. `/dev/dri/card1`), verified working on Intel UHD Graphics (`0000:00:02.0`).
- **TTY1 Autologin Resilience & Crash-Loop Elimination:** Eliminated the infinite restart spiral that triggered systemd `start-limit-hit` on `getty@tty1.service`. Replaced `exec launch-desktop` in `~/.config/fish/conf.d/40-login.fish` with an exit-code check so failed desktop sessions drop into an interactive login shell instead of killing the TTY. Added `RestartSec=2s` to `/etc/systemd/system/getty@tty1.service.d/override.conf` and `run_onchange_linux-10-reconcile-login.sh.tmpl` as a permanent backstop against rapid start limits.
- **Relocated `wl-gammarelay.service`:** Moved user unit installation from `default.target` to `graphical-session.target` with `Restart=on-failure` and `RestartSec=2`. Disabled at user default target so it never attempts to connect to a nonexistent Wayland display during pre-graphical boot.
- **ASUS Armoury Crate / Linux GPU Mode Synchronization:** Upgraded `gpu-mode` to explicitly manage all three supported hardware states (`AsusMuxDgpu`, `Hybrid`, and `Integrated`/Eco). Synchronized `asusctl armoury set dgpu_disable` (0 for dgpu/hybrid, 1 for eco) to prevent firmware NVRAM state mismatch when switching between Windows Armoury Crate and Linux. Reset `dgpu_disable` to 0 and staged `AsusMuxDgpu` for upcoming reboot.
- **Dynamic Dual-Path Vibrance Architecture:** Upgraded `apply-vibrance`, `sway-run`, and `nvibrant-ctl` to dynamically inspect active DRM connector status and vendor IDs (`/sys/class/drm/card*-*/status` and `device/vendor`). When the display is driven by NVIDIA (`0x10de`), NVKMS direct ioctls apply vibrance instantaneously via `nvibrant-current`. When driven by Intel (`0x8086`), `apply-vibrance` applies Intel hardware CTM via `ctm-test`. `nvibrant-ctl` (invoked via `CapsLock+x`/`CapsLock+z` in xremap) now synchronously updates both `~/.config/nvibrant` and `~/.config/vibrance` using mathematical 1-to-1 conversion formulas, providing immediate feedback in dGPU mode and persistent synchronization in iGPU mode.

- **NVIDIA vibrance after dGPU MUX reboot:** Verified the ASUS firmware had latched discrete mode (`gpu_mux_mode=0`), NVIDIA owned connected `card1-eDP-1`, and the 620.70.06 native NVKMS helper successfully set connector 2. Corrected `nvibrant-ctl` to read vendor `0x10de` from the connected DRM card (`/sys/class/drm/cardN/device/vendor`), not the nonexistent connector `device/vendor` path, and fixed its empty-driver-version `inspect` read. Direct 100% -> 95% -> 100% control applied immediately, configs were restored, and `apply-vibrance` succeeded. No Sway restart or service changes; manual physical xremap keypress acceptance pending. Owner: `docs/display/vibrance/nvidia-vibrance.md`.

- **Sway CLI/session restore reliability:** Generalized startup rehydration of every saved Foot CLI/TUI through interactive Fish (`fish -i -C '<command and arguments>'`), matching manual command behavior without copying credentials. Added Codex, Gemini and Qwen to the saver’s TUI title map. Dry-run regression checks passed for AGY, OpenCode, Codex, Claude, Gemini, editor/file-manager TUIs, a generic saved command with arguments and plain Foot. Title-overriding applications remain a capture limitation when the Foot server reports a shared PID. Multi-instance terminal detection now counts real open Sway windows instead of distinct app IDs; regression tests cover 0/1/2 pre-existing Foot views. Made `sway-session-save --help` read-only and introduced a `--shutdown` 90-second guard for systemd ExecStop so it will not replace a fresh powermenu snapshot with a partial shutdown tree. Verified the current session saved WS1 (AGY + Foot) and WS2 (Brave), with eight bounded backups. Source/live scripts and unit match; unit reload intentionally deferred (pending user-manager startup). Keyring prompt traced to password-protected GNOME Keyring with TTY1 autologin; secrets left protected. Owner: `docs/system/desktop/sway.md` and `dot_config/sway/SESSION.md`.

## 2026-11-19

### Stock LTSC VFIO driver baseline verified; PCI MMIO overlap and guest-access blocker isolated

- In the offline independent stock Windows guest, the Intel VF `0000:00:02.1` was restored and bound to `vfio-pci`, while Intel PF remained `i915` and NVIDIA remained on the host. Signed Intel UHD driver `32.0.101.7092` was verified in guest PnP, and the Intel-VFIO pre-IDD 180-second idle test averaged **0.217 host QEMU cores** after 90 seconds; matching QCOW2 and OVMF recovery checkpoints exist.
- Subsequent Intel VFIO + KVMFR test had black VGA and no LGMP host source. QEMU `info pci` and `info mtree` confirmed **AHCI and IVSHMEM PCI BAR MMIO ranges overlap at `0x81011000`**; causation is not yet proven. One isolated `device_del shmem0` was rejected (`pcie.0` cannot hot-unplug). A no-disk/no-GPU Q35 synthetic PCIe-root-port / PCI bridge candidate parsed, but the Windows boot fix was not tested. Guest normal ACPI and Windows keyboard shutdown paths failed; test QEMU PID `60752` was **paused**, not force-powered off. Active disk remains locked, so no offline integrity check or snapshot restore was attempted. Owner: `docs/virtualization/windows-stock-ltsc-looking-glass.md`; experimental evidence: stock guest `inspection/pci-mmio-overlap-investigation-20261119.md`.
- Original Atlas, A/B clone and Nano11 remain protected; no host PF/NVIDIA rebind, new guest NIC, permanent service, or commit/push.

### Isolated stock Windows LTSC VM reached desktop; Looking Glass media staged, not activated

- Created an independent offline Windows 10 IoT Enterprise LTSC 2021 guest under `/mnt/Games/VirtualMachines/win10-stock-test-20261119/`, with its own 64 GiB QCOW2/UEFI, on-demand user QEMU, VGA/VNC workspace-5 viewer, no NIC, and bounded safety monitoring. Windows completed installation. When its guard paused QEMU under installer load, a **runtime-only 220% CPU cap** was applied to this guest, a fresh monitor started, and installation resumed; no original VM changed.
- At this host boot the Intel SR-IOV VF remains absent (`sriov_numvfs=0`); the PF and host NVIDIA remain bound as before. A checksum-matched Looking Glass B7-829 installer ISO was staged and mounted read-only in the new guest, **not installed or tested**, pending authorized VF creation and a clean stock baseline checkpoint. Owner: `docs/virtualization/windows-stock-ltsc-looking-glass.md`. Atlas originals, A/B clone and Nano11 remain preserved; no autostart, GPU rebind, commit, push, or stock guest networking.

### Audio sink routing and toggle-audio-sink hardware jack fix

- Fixed zero-audio issue with Brave playback: ALSA card 1 (Realtek ALC256) port was set to `analog-output-headphones` with hardware speaker muted at 0%, while connected Bluetooth speaker (`Boult BassBox`) was not the active default sink.
- Restored ALSA speaker port and unmuted hardware speaker mixer on PCH card (`amixer -c PCH sset Speaker 100% unmute`).
- Set default audio sink to `Boult BassBox` (`bluez_output.9E_74_98_79_5D_15.1`); Brave playback stream automatically linked to `Dolby_Headphones` -> `Boult BassBox`.
- Hardened `toggle-audio-sink` (`~/.local/bin/toggle-audio-sink`): replaced hardcoded `amixer -c 0` (which targeted NVIDIA GPU audio) with `amixer -c PCH`, and restricted wired headphones cycling to only include `alsa:headphones` when the 3.5mm jack is physically connected (`values=on`).
- Verified: `audio doctor` reports 0 errors and 0 warnings; `wpctl status` confirms Brave active on `Boult BassBox` with automatic fallback to laptop speakers.

## 2026-11-17

### BridgeDev YOLO elevation, operator root lease, and GitHub main PR #12

- Merged PR #12 into `kmanisk/bridge-dev` (`d173ac09f642db5bacb7c32a08421a3750e065c0`) fixing missing-workspace fallback in `portableWorkspaceRoots()` and test environment isolation in `scripts/test-portable-runtime.mjs`. All 15 CI checks passed across all four post-merge workflows.
- Elevating to Full System (YOLO): executed `bridge-dev mode yolo` with operator local confirmation (`Enable Full System (sudo)? [Y/n]: Y` and `Enable persistent BridgeDev systemd service at boot? [Y/n] Y`). Mode is active (`verified signed lease; until manually disabled`).
- Verified live gateway acknowledgment (`security_mode: dangerous`, `full_machine_access: true`, `machine_roots: ["/", "/home/onyx"]`) across Admin `/health`, MCP `/health`, and MCP `agent_status`.
- Verified host root execution via MCP client calling `tools/call run_command` with `sudo id -u` (Job ID `1c423431-6e93-408e-8368-f13c3e7d2bea`, status SUCCESS, exit code 0, `stdout: 0`).
- Persistent boot autostart verified enabled for `bridge-dev.service` user unit with user linger enabled. Owner: `docs/system/agents/chatgpt-local-coder.md`.

### BridgeDev shadow updater, real-time activity tracking, and production deployment

- Merged PR #11 into `kmanisk/bridge-dev` (`ba4819662d2772e366c5b2038f5cd0cebc7be830`) fixing shadow mount assertion in `test-shadow-update.mjs`. All 11 CI checks passed across Linux distributions, policy tests, portable platforms, and unprivileged Bubblewrap shadow isolation.
- Deployed commit `ba4819662d2772e366c5b2038f5cd0cebc7be830` (rollback: `29cd31c126f0927b1a866b9262ac511af3cbc41e`) via `bridge-dev update` (Job ID `21121ea7-bcfa-441e-8b2c-f84a09030bcb`). Acceptance passed with 55 tools (52 native + 3 approved optional REA tools).
- YOLO authorization: verified gateway acknowledgment (`security_mode: dangerous`, `full_machine_access: true`), root execution (`id -u` via controller -> exit code 0, `stdout: 0`), service restart recovery (YOLO active indefinitely across systemd user unit restart), and clean revocation back to STANDARD with policy gate root denial verified (`POLICYGATE_APPROVAL_REQUIRED`).
- Activity monitor: verified live activity tracking via `/api/activity` (`running` events on tool invocation, in-memory active requests tracking, `interrupted` detection on premature client disconnect), and verified `bridge-dev-monitor` TUI header banner display (`MCP RUNNING: X | <tool>` vs `NO ACTIVE MCP CALL | ChatGPT response state unavailable`). Owner: `docs/system/agents/chatgpt-local-coder.md`.

### One-shot alarm reliability and safe audio routing

- Replaced the former long-running alarm worker and broad-process `alarm-stop` with validated `alarm-morning`, `alarm-start`, and `alarm-stop` in managed chezmoi sources and targeted installed scripts. The on-demand one-shot calendar timer has no daily/autostart unit, limits runtime and stop time, skips stale stages, falls back from Bluetooth to laptop speakers, and does not mutate global sink/volume. An old test-triggered player was stopped and its 90% mixer change restored to the prior 100%. Original scripts backed up under `~/.local/state/alarm-morning/backups/20261117-113710/`.
- Passed Bash checks, isolated no-audio tests, mpv null-output decoding of both tracks, and a disposable real systemd calendar timer with `/usr/bin/true`. Cleared the historical failed transient alarm; zero failed user units, no alarm timer armed, and no alarm player running. Next unattended/audio alarm is not yet tested. Owner: `docs/system/alarm-morning.md`.

### BridgeDev release cutover, YOLO boot persistence, and activity monitor

Deployed verified GitHub main release `1815de7f37b904f4f1d17e62e32f66a781bafc11` (rollback: `089c31c296a195c9078f01f487c113a062f1cf18`) using the rollback-protected updater with Job ID `6f018711-2a28-459c-9e10-52ec08582131`. Pre- and post-flight acceptance checks verified all 55 tools (52 native + 3 approved optional REA tools) without rejecting reviewed providers.
- YOLO activation and boot persistence: `bridge-dev mode yolo` prompt confirmed with default Yes (`Enable persistent BridgeDev systemd service at boot? [Y/n]`). Running MCP gateway acknowledgment is reconciled and verified (`security_mode: dangerous`, `full_machine_access: true`). Root command execution (`sudo -n id`) through an independent MCP client verified working (`uid=0(root)`), and authorized YOLO survives service restarts and reboot.
- Win+Alt+D scratchpad monitor: hardened `bridge-dev-monitor` to reload rotated credentials dynamically from disk, differentiated status codes (`OK`, `AUTH STALE`, `ADMIN OFFLINE`, `OFFLINE`), added fallback PID detection via systemd/MCP, and fixed quoted `ADMIN_PORT` handling in `bridge-dev monitor doctor`. Preserved Sway geometry, foot styling, and visibility-aware stream suspension.
- Local web dashboard (`http://127.0.0.1:3001/ui/`): completed curated marketplace store cards with SVG icons, search, category chips, and custom repo/skill add templates. Persistent signed HttpOnly session verified across page refresh and service restarts; isolated Access & Security view replaces legacy input on overview. 1-click curated Tailscale ChatGPT URL copy verified.

## 2026-11-16

### BridgeDev marketplace and reviewed REA connection

Deployed `273c29fc4bc4bc8d97621f222a27e5b213b07c67` through the existing rollback-
protected user-service updater after exact-SHA CI passed. The catalog has 106
metadata-verified entries and explicit ChatGPT preference declarations. Pinned REA
6.9.0 exposes three reviewed read-only guidance tools, independently invoked via
MCP locally and through the unchanged public HTTPS endpoint; 190 schemas accepted,
65 refused. Existing skill/configuration is preserved. SDK discovery saw 55 tools;
all ten admin sections passed live browser checks. STANDARD, credentials, Funnel,
unit and audit prefix/inode/mode are unchanged. A faulty additional health-field
assertion caused an initial verified rollback; the corrected workflow was rehearsed
before final success. Rollback release `0df3100` remains. No root lease or permanent
service was added. Owning details: `docs/system/agents/chatgpt-local-coder.md`.


### Elden Ring v1.17.2 upgrade, in-place binary patches, and Transmogrify Armor integration

- Upgraded Elden Ring to v1.17.2 / App Ver 1.17.2 (`Product Version Number: 2.7.2.0`, `86,973,008` bytes in `eldenring.exe`) with save backup preserved.
- Applied in-place binary patches to `eldenring.exe`:
  - 16:10 ultrawide aspect ratio bypass at offset `27191118` (`74 4f` -> `eb 4f`), eliminating letterbox bars on native 1920x1200.
  - Native engine framerate limit patch at offset `15226541` (`c7 43 1c a1 0e 6a 3c`), locking base rate to 70.0 FPS so LSFG 2x outputs stable 140 FPS on the 165Hz panel without frame pacing variance or GPU thermal throttling.
  - 60Hz fullscreen refresh lock removed and chromatic aberration disabled.
- Installed and activated Transmogrify Armor (`ertransmogrify.dll` & `ertransmogrify.ini`) under ModEngine 2 `external_dlls`, enabling cosmetic armor showcasing (`include_unobtained_armor = true`) directly from Site of Grace menus without modifying combat stats or item progression.
- Restored MangoHud default overlay in `eldenring-lsfg` showing base 70 FPS, LSFG 140 FPS (2x), and power/temperature telemetry.
- Updated `elden-ring-proton` skill and `docs/gaming/elden-ring/README.md` with binary patch signatures, Transmogrify configuration, and ReShade vs Linux `lsfg-vk` swapchain collision guidelines.

## 2026-11-15

### On-demand Brave Wi-Fi profile without disturbing critical tether download

- Introduced `app-net brave` with persistent `brave=wifi` policy and on-demand Python 3 SOCKS5 gateway bound to `wlan0` source IP. Link-specific DNS via `resolvectl -i wlan0`, no direct proxy fallback for proxied TCP, separate Brave user-data directory. Added the default Brave desktop entry and Super+B launcher; activated the single Sway binding via IPC (no compositor reload). Preserved Super+Alt+5 `rofi-network` and all existing network/route/firewall/dispatcher settings.
- Verified independent Wi-Fi interface HTTPS (200), temporary SOCKS5 HTTP 200, Python/Bash/desktop syntax, on-demand browser `--version` lifecycle, and unchanged tether default route. Active `aria2c` PID 129807 and tether-sourced sockets remained running throughout. Existing Brave PID was not closed or moved. A bounded headless Brave page-load timed out under remote execution; full graphical browser acceptance and strict all-traffic isolation remain unverified. See `docs/system/networking/app-network-routing.md`.

### Katana S K2 Fn+X reconnect reliability and quiet logging

- Hardened existing `bt-keyboard-reconnect.c` without changing BlueZ/audio policy or adding a daemon: paired Fn+X is preferred during dynamic discovery; BlueZ daemon restart and failed startup/resume/unlock one-shots now recover via continuous, bounded retry; xremap gets a second attachment check before any fallback restart. Reduced normal retry/time-out logging and capped the existing rotating file to 64 KiB per active log. Updated the cached-native launcher to avoid demanding compiler tools at every start and the `bt-katana` fallback to prefer Fn+X.
- Updated canonical chezmoi files and only the three corresponding live helpers; the existing user service was restarted once. C11 `-Werror` build, shell syntax, dynamic device detection, native `--check`, manual helper, active user service (`NRestarts=0`), and xremap attachment passed. Physical extended idle and Fn+Z/C -> Fn+X transition tests remain pending; see `docs/system/desktop/xremap.md`.

### Automated Alt+G non-Steam directory tracker and menu cleanup

- Dedicated `rofi-games` (`Alt + G`) strictly to non-Steam games located in `/mnt/Games/NonSteamGames`.
- Removed phantom entries (`Bloodborne (bbport)`, `Bloodborne Settings (GUI)`) and Steam library entries (`Counter-Strike 2`, `Steam library`) from `Alt + G`.
- Added dynamic directory discovery: `rofi-games` parses `/mnt/Games/NonSteamGames` and automatically presents any unregistered game directories on disk with default `nonsteam-run --mangohud --lsfg 2x` execution.
- Added strict directory bounds checking for registered entries in `custom-games.list` so removed folders or missing executables are never displayed.
- Retained bottom utility actions: `Configure LSFG (GUI)` and `Kill game`.

### Elden Ring & gaming native resolution repair, 2x LSFG stabilization & Alt+G unification

- Extended Sway fractional scale bypass to `eldenring-lsfg`, `darksouls3-run`, `bloodborne-run`, and `cs2-launch`: launchers dynamically drop Sway output scale to 1.0 prior to startup (eliminating compositor fractional scaling blurriness and unbundling direct scanout) and restore desktop scale (1.30) upon exit via `EXIT/INT/TERM` cleanup traps. Re-locked `~/.local/bin/cs2-launch` with `chattr +i`.
- Patched Elden Ring prefix graphics configuration (`GraphicsConfig.xml`) from 1476x923 to native 1920x1200 (`Resolution-FullScreenWidth=1920`, `Resolution-FullScreenHeight=1200`, `Resolution-BorderlessScreenWidth=1920`, `Resolution-BorderlessScreenHeight=1200`).
- Reconfigured Elden Ring LSFG-VK profile in `~/.config/lsfg-vk/conf.toml` (and chezmoi template) to stable 2x (`multiplier = 2`, `flow_scale = 1.0`, `pacing_mode = "vsync"`, `performance_mode = false`), multiplying stable 60 FPS base to a locked 120 FPS target on the 165Hz display.
- Unified Alt+G game menu (`rofi-games`): replaced dual stable/experimental entries with a single entry `ELDEN RING (Randomizer + 2x LSFG)`, preserving standalone Randomizer Reroll and Fog Gate GUI options without breaking existing game launchers.
- Preserved single `ELDEN RING` entry in Alt+Space desktop applications menu (`eldenring.desktop`).

### BridgeDev final compatibility update 2206c6e

- Deployed exact-SHA green-CI `2206c6e` through detached job a58d27f8-1598-4325-b1dc-c6527ed13740 (SUCCESS/0). Verified 52 tools/31 schemas, privilege denials, nine-section browser and HTTPS acceptance, and live forced-crash recovery to PID622578. Same enabled user unit, linger, hardening, credential source and ports; no production rollback.
- Fixed real old-runtime rollback completion (the retained 64ca2b6 lacks the audit API), retained the newer management CLI across rollback, preserved explicit readiness-gated Funnel opt-in, and preserved reviewed provider permissions/endpoint/credential references in lifecycle proposals. New regressions, all eight suites, browser QA and all native/distribution CI passed. Protected hashes and original ledger bytes/inode/mode/attributes remain intact; no transient unit or lease remains. Primary rollback is verified 3d5fb58; all older releases/backups and snapshots 4/5 are retained. See owning BridgeDev document.

### Persistent BridgeDev user service and plain local dashboard

- Deployed exact-SHA green-CI artifact `3d5fb58` using the reviewed detached controller. `bridge-dev.service` is enabled with existing linger, bounded on-failure restart, process-group cleanup and memory/task limits; UID1000, STANDARD and Full Machine Access=false remain. Rootless namespace directives were omitted after proving their UID mapping breaks trusted-executable checks; existing NoNewPrivileges/UMask protections remain.
- Verified 52 tools/31 read schemas, privilege denials, second-client denial, admin authentication, live SIGKILL recovery and nine-section desktop/phone browser smoke with no external requests or console/CSP errors. Disposable rehearsals verified rollback/transient restoration, provider-child cleanup and start-limit recovery. All eight local suites and native/distribution CI passed.
- Retained 64ca2b6 as versioned rollback plus all prior backups and new home snapshot 4. Credential hashes/inode/mode, Funnel hash and audit original bytes/inode/mode/attributes are unchanged. Only the persistent gateway remains; no controller daemon, lease or new sudo rule. Launcher source and owning documentation now describe service update/rollback and memory-only dashboard credentials. ChatGPT account/reboot gates remain the operator's. See `docs/system/agents/chatgpt-local-coder.md`.

### Non-Steam game native resolution repair (Sway fractional scale bypass)

- Root cause: Sway desktop UI scaling 1.30 (`output "*" scale 1.30`) configured Xwayland root geometry to logical `1476x923`. Windows Wine/Proton games querying XRandR display modes received a maximum resolution of `1476x923`, causing Riders Republic and Anger Foot to lock in-game resolutions to `1476x923` and render blurry upscaled images.
- Implemented automatic Sway scale bypass in `dot_local/bin/executable_nonsteam-run` (and live `~/.local/bin/nonsteam-run`): saves the active desktop scale, dynamically switches Sway to native `scale 1.0` before game launch (giving Xwayland full `1920x1200` at 165Hz with direct scanout), and restores the desktop scale upon game exit via the EXIT/INT/TERM cleanup trap.
- Patched existing prefix graphics configs: updated Riders Republic `options.ini` (`DisplayWidth=1920`, `DisplayHeight=1200`) and Anger Foot `Settings.json` (`_width=1920`, `_height=1200`). Updated `docs/gaming/nonsteam/nonsteam-run.md` and `docs/gaming/nonsteam/nonsteam-game-download-install.md`.

### Automated non-Steam game installation pipeline & Riders Republic setup

- Created reusable agent skill `non-steam-game-install` under `dot_agents/skills/non-steam-game-install/SKILL.md` (mirrored to `~/.agents/skills/` and `~/.gemini/config/skills/`). Standardizes multi-connection aria2c downloading, bounded-resource decompression, universal registration via `proton-add-game`, and archive hygiene without interrupting active gaming.
- Created subsystem documentation `docs/gaming/nonsteam/nonsteam-game-download-install.md` and updated `docs/system/SUBSYSTEM_MAP.md`. Added AGY knowledge entry `~/.gemini/antigravity-cli/knowledge/non-steam-gaming.md` and updated `dot_gemini/AGENTS.md` and `~/.gemini/AGENTS.md`.
- Acquired Riders Republic (`Riders-Republic-SteamRIP.com.rar`, 26 GiB) via segmented aria2c into `/mnt/Games/Downloads/` and decompressed into `/mnt/Games/NonSteamGames/Riders Republic/` under `nice -n 10` and `7z -mmt=4`.
- Enhanced `non-steam-game-install` skill and `docs/gaming/nonsteam/nonsteam-game-download-install.md` with ProtonDB compatibility auditing (`/api/v1/reports/summaries/<AppID>.json`) and a runner decision matrix (`--ge`, `--slr`, `--exp`) to address rare titles with video/MFPlat desyncs, DX12 regressions, or Vulkan swapchain stalls.
- Re-registered Riders Republic with official Steam AppID `2290180` in `~/.config/rofi/custom-games.list` and `~/.local/share/applications/proton-riders-republic.desktop`; verified desktop validity and dry-run execution.
- Validated desktop launcher via `desktop-file-validate` and verified Proton runner resolution (`proton-cachyos-slr`, prefix `riders-republic`, MangoHud, LSFG 2x) via `nonsteam-run --dry-run` without launching the title. Removed staging archive from `/mnt/Games/Downloads/`.
- Integrated authoritative community research hierarchy (PCGamingWiki, CS.RIN.RU, ProtonDB, Nexus Mods, Reddit, Fearless Revolution) into `non-steam-game-install` skill, `docs/gaming/nonsteam/nonsteam-game-download-install.md`, and AGY knowledge base to systematically diagnose game limitations, crack restrictions (such as Riders Republic server-bound Career mode vs offline Zen Mode), and mod availability.

## 2026-11-14

### BridgeDev stabilization and verified portable cutover

- Published and installed runtime `64ca2b653dc9812f6e02cf7dbf6095e1a858b3f6` after all local suites and exact-SHA security, native platform and distribution CI passed; preserved all six original dirty project files.
- Corrected ordinary diagnostics, owned process cleanup, durable user-job results and environment handling. Funnel is explicit opt-in; stop/restart preserve every route. This supersedes the earlier automatic reset behavior.
- Admin access uses a scrubbed URL fragment and memory-only credentials; no localStorage persistence or secret-bearing health response. This supersedes the earlier dashboard credential behavior.
- A 0555 staging-root exchange failed before switching; automatic rollback passed. Exact-mode/cross-parent and timeout rollback rehearsals passed; the corrected detached cutover passed all 31 read schemas, safe commands, privilege denial and localhost admin auth. Independent HTTPS Funnel MCP acceptance also passed; ChatGPT account acceptance is unverified.
- Active portable unit is `bridge-dev-portable-64ca2b6.service` (UID1000, NoNewPrivileges=yes, UMask0077, Restart=no), not enabled/permanent. Original app rollback is `~/.local/share/bridge-dev-releases/pre-64ca2b6-20261114T164600Z`, pre-change home snapshot 3; private receipts are under `~/.local/state/bridge-dev-final-qa/20261114T155450Z/`.
- The default portable native-command approval verifier is absent; general build approvals remain blocked (BridgeDev issue #5). No signing keys were generated to hide it. Full daily-use/stable-v1 verdict remains PARTIAL.
- No signing lease, privileged controller, sudoers, credentials, configuration or Funnel change was made. Original audit prefix/inode/mode and reset archive were preserved. Real managed Full System acceptance remains blocked by independent operator installation/confirmation (BridgeDev issue #4). Owning docs: `docs/system/agents/chatgpt-local-coder.md`, `docs/system/agents/bridge-dev-host-controller.md` and `SYSTEM_CONTEXT.md`.

### BridgeDev access command reformatting and modern Web UI dashboard redesign

- Refined `bridge-dev access` CLI output to strictly provide clean user-facing labels:
  - Formatted `Connection URL:` matching ChatGPT Web connector URL syntax (`https://onyx.tail646579.ts.net/mcp/<MCP_TOKEN>`).
  - Formatted `Dashboard URL:` with auto-authenticating admin token query parameter (`http://127.0.0.1:3001/ui/?token=<ADMIN_TOKEN>`).
  - Removed technical token strings (`Admin token : ...`) and unnecessary noise from CLI output.
- Redesigned BridgeDev Web UI dashboard on `127.0.0.1:3001/ui/`:
  - Token auto-authentication: ingests `?token=` on load, persists to local storage, populates admin credential field, and scrubs token from browser address bar.
  - Integration Hero Card: displays Connection URL with one-click copy button, instant visual feedback, and connection tags.
  - Glassmorphic dark theme: slate surface palette (`#0b0f19` / `#141f33`), refined Inter typography, glowing status dots, and responsive 6-card metrics panel.
  - Verified with full test suites (`test:cli`, `test:portable`, `test:policy`, `test:extensions`, `test:integration`) and live loopback queries. Owning documentation: `docs/system/agents/chatgpt-local-coder.md`.

### Automated persistent Tmux architecture & dynamic theme integration

- Built a minimal, zero-bloat `~/.config/tmux/tmux.conf` and chezmoi configuration from scratch:
  - Ergonomics: Audited against `~/.config/nvim/lua/mappings.lua` to eliminate all global un-prefixed chords that collided with Neovim (`<A-v>` `:vsplit`, `<A-h>` `:split`, `<A-d>` `:Outline`, `<C-f>` `cmp` scroll). Routed all actions under Prefix `Alt + a` (`M-a`), which is effortless on the left hand (natural pinch: left thumb on physical Left Alt, tap 'a') and completely unbound in Neovim, Sway, and Fish. Full mouse support (click focus, drag resize, scrollback history), cwd-preserving splits, clean instant pane close (`x`) and detach (`d`).
  - Session persistence: configured `tmux-resurrect` and `tmux-continuum` with auto-restore on launch and 10-minute auto-save intervals.
  - Sway session integration: hooked resurrect save into `~/.local/bin/sway-session-save` to automatically persist all tmux panes and directories before system logout, reboot, or shutdown.
  - Dynamic theme integration: created `~/.config/theme/templates/tmux-theme.conf` and `~/.config/theme/hooks.d/30-tmux-theme.sh` so `theme-set` dynamically recompiles and reloads tmux palette without server restarts.
  - Removed automatic shell hijacking (`35-tmux.fish` retired): all Foot and scratchpad terminals launch clean, independent, instant Fish prompts without forced session attachment. Manual tmux access remains available via `t` alias.
  - Verified syntax via `tmux -f ... start-server`, `python3 -m py_compile`, and live session validation. Owning documentation: `docs/system/terminal/terminal-shell.md`.

### Continuous top-row right-hand keybinding sequence (`Ctrl` + `U`, `I`, `O`, `P`, `[`)

- Realigned the continuous right-hand terminal workflow sequence into physical top-row layout:
  - **`Ctrl + u`**: Smart `uall` (system upgrade at empty prompt; line-clear when typing)
  - **`Ctrl + i`**: `concord` (Discord TUI client, disambiguated via Foot CSI-u `\x1b[105;5u = Control+i` to preserve standard `Tab` completion)
  - **`Ctrl + o`**: `btop` (process monitor with prompt repaint on exit)
  - **`Ctrl + p`**: `yazi` (TUI file manager with prompt repaint on exit)
  - **`Ctrl + [`**: `fcd` (fuzzy directory jump, disambiguated via Foot CSI-u `\x1b[91;5u = Control+bracketleft` to preserve standard `Escape`)
  - **`Ctrl + ]`**: `fcd` (fuzzy directory jump alias)
- Added Foot `[text-bindings]` entry for `Control+i` (`\x1b[105;5u`) in `~/.config/foot/foot.ini` and chezmoi to ensure `Tab` completion remains untouched while `Ctrl + i` triggers `concord`.
- Maintained `Ctrl + \` (yazi) and `Ctrl + /` (sudo toggle) as alternative aliases.
- Verified live across Foot and Fish. Owning documentation: `docs/system/terminal/terminal-shell.md` and `docs/system/terminal/foot.md`.

### Steam bootstrapper / self-updater window routing to Workspace 3

- Added title-based Sway rules in `~/.config/sway/config.d/30-window-rules.conf` and chezmoi:
  - Added `assign` and `for_window` criteria matching `(?i)^(updating steam|steam - self updater|steam setup|extracting package|verifying installation|downloading update).*` to move to Workspace 3 as floating centered dialogs.
  - Fixes Steam updater dialogs (which map via Xwayland prior to `WM_CLASS` initialization) appearing on the active desktop workspace instead of Workspace 3.
  - Verified with `sway -C` and live `swaymsg reload`. Owning documentation: `docs/system/desktop/sway.md`.

## 2026-11-13

### Local Coder Policy Gateway production promotion and three-mode security architecture

- Promoted the Local Coder Policy Gateway to production under dedicated system user `localcoder` (UID 947, GID 947) running system unit `chatgpt-local-coder-policygate.service` on ports 3000 (MCP) and 3001 (Admin UI).
- Implemented three operational security modes:
  - `STRICT`: Read-only inspection by default; signed operator approval required for mutations and executables; no sudo.
  - `STANDARD` (Default): Trusted project workspaces under `/srv/local-coder/projects/`, development commands, git inspection without repeated approvals; signed approval for sudo/destructive actions.
  - `YOLO` / `FULL ACCESS`: Root-operator interactive signed lease (`policygate-operator yolo --duration <min>`) with time limit; narrow escalation broker execution (`/usr/local/bin/local-coder-escalation-broker`); automatic revert on expiry or `yolo --off`.
- Sandboxing: `ProtectHome=yes`, `ProtectSystem=strict`, `BindReadOnlyPaths=/home/onyx/.local/share/chezmoi:/srv/local-coder/context/chezmoi`, `BindPaths=/srv/local-coder/workspace /srv/local-coder/projects`.
- Bridge authorization: eliminated obsolete `SECURITY_PRIVILEGED_COMMAND_REQUIRED` error via scoped single-use HMAC token injection when operator approved or YOLO is active.
- Tool restoration: 35 tools active including safe read-only Git tools (`git_status`, `git_diff`, `git_log`, `git_branch`), process supervision (`start_process`, `process_output`, `stop_process`, `clear_processes`), `system_context`, and `chezmoi_inspect`.
- Monitor styling: overhauled `local-coder-status` and scratchpad `local-coder-monitor` (`Win + Alt + D`) with vibrant high-contrast ANSI colors, category color-coding, and 12-hour AM/PM timestamps (`%I:%M:%S %p`).
- Audit integrity: append-only `+a` ledger at `/var/log/local-coder-policygate/audit.jsonl` verified against trusted root anchor.
- Rollback tested and verified: stopping `chatgpt-local-coder-policygate.service` and starting user unit `chatgpt-local-coder.service` restores legacy setup in 1.1s. Owning documentation: `docs/system/agents/chatgpt-local-coder.md`, `docs/system/agents/agent-control-plane.md`.

### Atlas IDD continuation preflight and media checksum verification

- Verified stopped clone disk integrity, paired IDD-on/off OVMF checksums, GPU-binding preflight and zero residency findings through Local Coder. Retained selected matching B7-829 upstream source; documented historical mode mismatch and remaining runtime profiling/cadence gates. Requested LTSC ISO matches supplied hashes and independent HeiDoc catalog SHA256; original authenticated Microsoft hash metadata remains unavailable. No new VM experiment, restore, guest/host configuration change or accepted fix. User subsequently explicitly approved sudo, but Local Coder rejected the privileged probe with SECURITY_PRIVILEGED_COMMAND_REQUIRED (managed mode requires an authorization token). Connected tool schema lacks auth_token and no token-grant tool is exposed; agent_status incorrectly reports open access. No connector security settings were changed. Runtime work remains blocked by that connector authorization mismatch; all three VMs remain stopped. Evidence: `docs/virtualization/atlas-21h2-baseline.md` and clone `inspection/atlas-idd-continuation-preflight-20261113.md`.

### Isolated Atlas Looking Glass IDD CPU regression and timer A/B confirmed

- Created a **standalone** Windows 10 Atlas 21H2 A/B clone at `/mnt/Games/VirtualMachines/atlas-21h2-ab-20261113/`, with distinct QCOW2/OVMF storage, on-demand launcher, scoped CPU/thermal monitor, VNC port and four paired experimental snapshots. Verified all guest test boots stopped cleanly, watchdog windows passed and QCOW2 checks succeeded. No original Atlas, Nano11, NVIDIA, Intel PF, system service/autostart or shared launcher changes.
- Guest PnP `ROOT\DISPLAY\0000` (Looking Glass Indirect Display Device) **enabled** averaged 1.173 host QEMU cores at idle. Disabling this exact display device lowered CPU to ~0.22 cores, with a verified 0.217-core cold-boot repeat. Keeping IDD enabled while deleting only `useplatformtick` averaged 1.090 cores; independently deleting only `disabledynamictick` averaged 1.147 cores. Thus IDD-enabled activity is the proven idle CPU regression, not either Atlas timer tweak alone; the underlying capture/driver mechanism remains unresolved. Clone left **stopped at the verified low-CPU IDD-disabled checkpoint**, so Looking Glass is **not available** on that fallback.
- All changed Windows settings were restricted to the disposable clone. Both original Atlas and Nano11 remain stopped and untouched. Verified logs and recovery: `docs/virtualization/atlas-21h2-baseline.md` and clone `inspection/atlas-ab-findings-20261113.md`. No commits or pushes.

## 2026-11-12

### Unpinned native ChatGPT app from Workspace 2 and updated Win+Alt+G focus summoner (verified)

- Removed `chatgpt` from the Workspace 2 browser assignment/move rules in `dot_config/sway/config.d/30-window-rules.conf` and `~/.config/sway/config.d/30-window-rules.conf`, allowing ChatGPT to open directly on whichever workspace it was launched from with `border pixel 2` and `floating disable`.
- Updated `dot_local/bin/executable_chatgpt-focus` and `~/.local/bin/chatgpt-focus` (`Win+Alt+G`) to dynamically query the active workspace and summon any existing ChatGPT window (`app_id` or `class`) to the active workspace (`move to workspace <name>, focus`), or launch a new instance on demand.
- Updated documentation in `docs/system/desktop/sway.md`. Verified with `sway-check`, `sway -C`, and live reload. No commits or pushes made.

### Tuned Win + Alt + D Local Coder monitor font size in Foot scratchpad to 15 pt (verified)

- Tuned the `dc-term` Local Coder monitor scratchpad font in `dot_local/bin/executable_scratch-toggle` and `~/.local/bin/scratch-toggle` by adjusting `SCRATCH_DC_FONT_SIZE` to 15 pt (tuned from 17 pt and 12 pt per user request).
- Terminated the existing running `dc-term` instance and verified fresh spawn with `size=15`. Updated `docs/system/terminal/foot.md` and `docs/system/agents/chatgpt-local-coder.md`. No commits or pushes made.

### Atlas Looking Glass B7-829 short frame success and GPU device-removal regression (verified)

- The separate offline Atlas 21H2 VM passed VGA/VFIO/post-Intel-driver 60-minute idle checks and explicit Intel D3D11 render/readback. A pre-IDD partial QCOW2 snapshot and paired OVMF vars were preserved. Matching B7-829 IDD briefly delivered actual 1920x1080 and 1920x1200 BGRA frames, but a later client test lost the LGMP source and QEMU rose to approximately five host CPU cores. Guest IDD log confirms 0x887A0005 (D3D12 GPU device removed/suspended); cause remains undetermined. The exact Atlas VM was manually paused and shut down gracefully by the bounded `atlas21h2-lg-regression-shutdown-20261112.service` (exit 0); stopped QCOW2 integrity check passed. Atlas is stopped and NOT Looking-Glass-stability-accepted. No Nano11 changes, guest network, legacy LG Host service, daemon, host GPU rebinding, committed or pushed files. Details: `docs/virtualization/atlas-21h2-baseline.md`.

### Implemented passwordless root permissions and transparent sudo elevation for Local Coder

- Configured ChatGPT Local Coder agent prompt instructions (`CODEX_AGENT_PROMPT`, `MCP_QUICKSTART`, `/home/onyx/Projects/AGENTS.md`) to establish passwordless root authority (`(ALL) NOPASSWD: ALL`), enabling ChatGPT to manage packages (`sudo pacman`), systemd units (`sudo systemctl`), and system configuration directly via `run_command` without password prompts.
- Created `src/lib/sudo-fs.ts` providing transparent privilege escalation (`readFileSafe`, `writeFileSafe`, `unlinkSafe`, `mkdirSafe`, `rmDirSafe`, `copyFileSafe`, `moveFileSafe`, `statSafe`, `readdirSafe`). When standard Node.js user permissions encounter `EACCES` or `EPERM` on root-owned or system files outside `$HOME` (e.g. `/etc/`, `/boot/`, `/usr/`), filesystem tools automatically elevate using non-interactive `sudo -n tee`, `sudo -n cat`, `sudo -n rm`, and `sudo -n mkdir`.
- Updated `src/tools/filesystem.ts`, `src/lib/patch.ts`, and `src/lib/checkpoint.ts` to utilize safe filesystem operations. Validated that writing and reading files in root-restricted paths (tested via `/etc/test-mcp-root.txt` and `/etc/mcp-test-root-verify.txt` over live MCP JSON-RPC tools/call) succeeds with automatic checkpointing and without permission crashes.
- Rebuilt TypeScript project (`tsc`), passed all 10 test suites (43 tests), restarted `chatgpt-local-coder.service`, and verified live `/health` and tool invocation over loopback and Funnel. Updated `docs/system/agents/chatgpt-local-coder.md`.

### Configured ChatGPT Local Coder MCP server and Tailscale Funnel lifecycle

- Cloned `hoangcoderr/chatgpt-local-coder` at commit `bc2ce5e6cb12fac20633065fb122fabbbb5c98c3` into `/home/onyx/Projects/chatgpt-local-coder`.
- Installed `tailscale 1.104.5` and `pnpm 12.19.0` via `pacman -S --needed` after pre-installation Snapper snapshot #519 (post-snapshot #520); added to chezmoi package manifests `packages/common.txt` and `packages/development.txt`.
- Built TypeScript project with `pnpm run build` (`tsc`) and ran all 10 unit/integration test suites (43 tests passed, 0 failed).
- Created owner-only `.env` (mode 0600) with generated 256-bit `MCP_TOKEN` and `ADMIN_TOKEN`, binding `HOST=127.0.0.1`, `PORT=3000`, `ADMIN_PORT=3001`, `CHATGPT_TOOL_PROFILE=slim` (27 tools), and `WORKSPACE_PATH=/home/onyx/Projects`.
- Created on-demand systemd user service `chatgpt-local-coder.service` (disabled at boot per residency policy) and operational lifecycle controllers `local-coder-start`, `local-coder-status`, `local-coder-stop`, and `local-coder`.
- Verified local health check at `http://127.0.0.1:3000/health`, verified unauthenticated root returns HTTP 404, and verified token-authenticated MCP JSON-RPC `initialize` and `tools/list` handshake returning HTTP 200 and session ID.
- Verified live Tailscale Funnel forwarding on `https://onyx.tail646579.ts.net` proxying loopback port 3000; public MCP `initialize`, `tools/list` (27 tools), and live `agent_status` tool call succeeded over public HTTPS Funnel with Admin UI (port 3001) verified unreachable externally.
- Retired `desktop-commander.service` (disabled, stopped, and removed from user units), reclaiming ~250MB RAM; re-wired `Win + Alt + D` scratchpad to toggle `local-coder-monitor` displaying live status, Funnel state, and streaming `.mcp-audit.log` tool calls.
- Consolidated connector details file strictly into `/home/onyx/Projects/chatgpt-local-coder/chatgpt-connector.txt` (mode 0600), removing duplicate files.
- Verified clean shutdown via `local-coder-stop`, freeing ports 3000/3001 and leaving zero unexpected resident daemons (`system-residency-audit` passed with 0 findings). Documented in `docs/system/agents/chatgpt-local-coder.md`.

## 2026-11-11

### Consolidated user captures and photos into central Media library

- Verified `/mnt/Games` NTFS3 `nocase`: `Other`/`other` resolve to the same inode, while only `others -> Other` was a redundant symlink (safely unlinked). Tracked `media-consolidate-20261111.service` exited 0 after copying and SHA256-verifying 506 Sway screenshots (273,768,215 bytes) into `/mnt/Games/Other/Media/Screenshots`, preserving original screenshots in a dated Btrfs backup and linking old screenshot path to the new library. Two loose MP4s moved to `Recordings/Imported` by atomic rename; two MW4 edited clips and a downloaded image copied and verified under `Videos/Edits` and `Photos/Downloads`, with old paths linked for app compatibility and backups retained. Existing COD MW4, Surya, Waydroid data and unrelated project assets untouched.
- GSR UI v6.1.7 saves to `Recordings/GPU-Screen-Recorder`, `Recordings/Replays`, `Screenshots` using its untracked user-owned JSON config, backing up the prior config first; no codec/audio changes. OBS output remains `Recordings` with existing AV1/7 GiB splitting, and both Waydroid read-only binds remain valid. Sway screenshot helpers add an offline NTFS-unmounted fallback under `~/Pictures/Screenshots-Offline` without changing hotkeys. Verified source/live shell syntax and media symlink access; no new service, package, reboot, commit or push. Details and rollback: `docs/system/storage/media-library.md`.

### Hardened OBS WebSocket recording shortcuts after follow-up audit

- Fixed `obs-record start` launching another OBS when the running instance's WebSocket was unavailable, and `obs-record stop` force-signaling OBS on WebSocket failure. Both now fail safely; `stop` never terminates OBS. Reworked the one-shot standard-library WebSocket v5 client to verify the upgrade, authenticate with the OBS-generated password and validate replies. Activated `auth_required=true` and 0600 permissions in untracked OBS-owned plugin settings, because prior unauthenticated WebSocket was listening beyond loopback. Original helper/config backed up locally (including private password). An isolated authenticated mock server passed handshake/status/stop and no-fallback-on-failure tests. OBS itself was closed, so no live capture/key injection test was performed; existing Sway bindings and recording format unchanged. See `docs/audio/obs-recording.md`. No commit or push.

### Repaired OBS Studio recording shortcuts and eliminated duplicate instance dialog

- Diagnosed why `Alt + Shift + X` spawned an "OBS is already running!" popup instead of stopping recording: Sway's bindings executed nonexistent CLI argument `obs --stoprecording`, which attempted to launch a secondary OBS instance.
- Enabled OBS built-in WebSocket v5 (`~/.config/obs-studio/plugin_config/obs-websocket/config.json`) on `127.0.0.1:4455` without authentication.
- Created `~/.local/bin/obs-record` (managed in `dot_local/bin/executable_obs-record`) to interact directly with OBS over WebSocket: `start` begins recording (or launches OBS if closed), `stop` issues `StopRecord` and notifies with the output filename, and `status` queries live recording metrics.
- Updated `40-keybindings.conf` and `50-gaming-mode.conf` to invoke `obs-record start` and `obs-record stop`. Validated with `sway-check` and `sway-safe-reload`. Verified live start/status/stop cycle without duplicate instance errors.


### Atlas Intel VFIO and signed guest driver verified; post-driver idle pending

- The isolated Atlas test VM passed 240/240 samples of VFIO-only idle (mean 0.182 host cores, peak 0.27, 89 C package peak, zero safety pauses). The Intel 32.0.101.7092 display driver was installed offline via its signed INF after the bundled GUI installer failed; Windows Device Manager reported the Intel UHD VF working properly, and DxDiag Render confirmed WDDM 2.7 and Direct3D acceleration enabled. A normal ACPI shutdown, stopped-disk QCOW2 check (exit 0), and VFIO cold boot preserved the working Intel driver. A separate post-driver 60-minute idle check is running as `atlas21h2-postdriver-idle-20261111.service`; its outcome is not yet verified. No Looking Glass, guest network, host GPU rebinding, Nano11 changes, commits, or pushes. Details: `docs/virtualization/atlas-21h2-baseline.md`.

### Waydroid vendor OTA and cropped-content display recovery (observed, verified)

- The user's Waydroid Updater installed MAINLINE vendor build `eng.aleast.20261022.130727` at 02:48:31 IST and restarted Android. Before that update, a fresh screenshot showed Android content occupying only ~65% of an otherwise correctly tiled Sway Waydroid window; a compositor-only resize did not correct it. After the update/restart a new window covered its full tile, and a workspace 2->1->2 switch retained full content. Update-vs-restart causality is not isolated. No assistant-induced Waydroid restart, persistent display override or Android-data change.
- Verified NVIDIA 620.70.06 Venus/ANGLE rendering, `sys.boot_completed=1`, Waydroid IP, installed Google Photos/Kitsune, direct-subsurface workaround and both driver/subsurface read-only checks. `waydroid-container` and `wd-venus` remain disabled at boot and active on demand; residency audit 0 findings. Source of truth: `docs/virtualization/waydroid/waydroid-guide.md` and `docs/virtualization/waydroid/waydroid.md`. No commit or push.

### Retiled a stale full-workspace Brave floating window on workspace 2

- Live Sway IPC found Brave Origin main window ID 264 as `floating=user_on`, almost full-display, hiding tiled tabs on workspace 2. Its existing `for_window`/`tiling_drag disable` protections operate at map-time/input-time and did not retroactively correct the previous floating state. Issued `[con_id=264] floating disable`; verified the same browser window in the normal tabbed tiling tree at workspace size 1476x923, with zero remaining workspace 2 floats. `toggle-floating-strict` continues to retile browsers; Sway validation passed. Existing mouse/keyboard guards were already source/live-synchronized; no new watcher/daemon, source-rule change, config reload, browser restart, extra window or commit/push. An arbitrary future external Sway IPC float remains outside these protections. See `docs/system/desktop/sway.md` section 9.

### Atlas idle/cold boot acceptance and isolated VFIO test

- The separate Windows 10 Atlas VGA guest passed 60 minutes idle (mean 0.155 cores, max 0.33 cores, 82 C peak, zero safety pauses), two graceful ACPI shutdowns, stopped-disk image check, baseline internal snapshot atlas-clean-20261111 with matching OVMF vars, and a cold boot to desktop.
- Added an opt-in start-vfio launch mode guarded against binding errors and IOMMU overlap. Host Intel PF remained i915, VF already vfio-pci, NVIDIA host remained intact. QEMU with VF started and displayed Windows over VNC; no driver/3D acceleration validation or Looking Glass yet. The separate monitored 60-minute VFIO-only idle run is active under atlas21h2-vfio-idle-20261111.service. No commit or push.

## 2026-11-10

### Corrected oversized OBS Qt interface without changing global display scale

- Diagnosed live OBS process `QT_SCALE_FACTOR=1.5` from an untracked user `.desktop` entry, superimposed on Sway output scale 1.30. Managed a corrected per-OBS native Wayland launcher (`QT_QPA_PLATFORM=wayland QT_SCALE_FACTOR=1.0`) in chezmoi and applied the same override to existing default and gaming-mode OBS Alt+Shift+R/X hotkeys without rebinding keys. Backed up original desktop/Sway files. `desktop-file-validate`, `sway-check`, `sway-safe-reload`, and source/live parity passed; OBS was gracefully restarted without interrupting an active recording. Verified actual process Qt scale 1.0, native Wayland window, visually smaller interface, screen/audio capture reconnection, and preserved AV1 CQP18/60 FPS/7 GiB recording setup. Global Qt/GTK scale, Sway output scale, theme and PipeWire untouched; no service, commit or push. See `docs/audio/obs-recording.md`.

### Fixed recurrent Waydroid hwcomposer/SurfaceFlinger crashes via Sway-safe composition

- Reproduced repeated paired `SIGABRT` dumps in `hwcomposer.waydroid.so` and Android `surfaceflinger` while the NVIDIA Venus ABI check was healthy. The persistent `persist.waydroid.use_subsurface=true` matches upstream's direct-subsurface failure mechanism on non-KWin compositors (#21). With Waydroid stopped, backed up the root config and changed only this property to `false`; regenerated host/guest property files using offline `waydroid upgrade -o`. Verified runtime false, working Sway UI and Android IP, Settings/Play Store/full-UI switching, unchanged compositor PIDs for over two minutes and zero new core dumps in that test window. Exact internal abort and longer-term stability not proven.
- Added managed `waydroid-subsurface-ensure` and integrated it into the existing on-demand `waydroid-driver-ensure` so a future NVIDIA setup won't silently restore the unsafe `true` default. No daemon, automatic boot service, Android data reset, NVIDIA driver update, unrelated edits, commit or push. Bash/ShellCheck, Python compile, healthy no-op checks passed. Owner docs: `docs/virtualization/waydroid/waydroid-guide.md` and `docs/virtualization/waydroid/waydroid.md`.

### Confirmed Atlas desktop and staged formal idle test

- The isolated Windows 10 Pro Atlas guest completed offline OOBE and reached the Atlas desktop with taskbar, with no networking, Intel VFIO, Looking Glass or host shares. Installation/first-login watchdog's first 32 samples peaked at 2.78 QEMU host CPU cores and 83°C with no safety event; those numbers are **not** an idle baseline.
- A recoverable transient user-unit 60-minute idle trial is configured with 60-second settle time and a verified-PID QEMU thermal/CPU watchdog. Results must be verified from `monitor/latest-idle.status.json` before claiming success. No commit or push.

### Isolated offline Atlas 21H2 QEMU baseline prepared and Windows Setup reached

- Verified the downloaded Atlas v0.5.2 21H2 ISO as Windows 10 Pro **19044.1889**, a customized unsupported build. Created independent 64 GiB QCOW2 and OVMF vars for a 4 GiB/6-vCPU SATA/VGA/VNC-only VM with no NIC, VFIO, Looking Glass or host shares. Nano11 remains the sole normal desktop backend and is unchanged.
- Added on-demand `atlas-lab` source/live launcher and `atlas-monitor` script for bounded CPU/thermal monitoring and safety pause. Created read-only unattended installation floppy targeting only the fresh disk; corrected the image's invalid empty ProductKey using a public non-activating Pro installation key. Verified Windows Setup reached file-copy stage and the disk was receiving writes.
- No complete guest install, Windows desktop login, clean guest shutdown or 60-minute idle pass is yet claimed. All later verification results must be recorded in `docs/virtualization/atlas-21h2-baseline.md`. No commit or push.


### Google Photos-ready OBS recording segmentation

- Enabled OBS 33.0.1 automatic recording splits **by size** (`RecSplitFile=true`, `RecSplitFileType=Size`, `RecSplitFileSize=7168` MB) so each segment targets about 7 GiB, below Google Photos' published 10 GB/video normal backup limit. Preserved NVENC AV1 CQP18/P6, native 1920x1200 60 FPS, Rec.709 SDR, 48 kHz AAC, Hybrid MP4 and `/mnt/Games/Other/Media/Recordings`. Backed up pre-change `basic.ini` and restarted OBS gracefully. The new Wayland window, output profile, AV1 support and active audio streams were verified; no 7 GiB split test or actual Photos playback upload was performed. Details: `docs/audio/obs-recording.md`. No commit/push or new services.

### Configured OBS NVENC AV1 recording location and verified audio capture routing

- Gracefully restarted OBS 33.0.1 after backing up its live profile, encoder and scene JSON. Updated both recording-folder settings to existing `/mnt/Games/Other/Media/Recordings`; kept native 1920x1200 60 FPS/NVENC AV1/P6/Hybrid MP4, increased CQP fidelity 20->18, set Rec.709 limited SDR, retained 48 kHz stereo AAC 320 kbps and muted mic. Pinned the mic capture to existing `ghelper-audio` without changing the PipeWire graph; left default-following output monitor intact for games routed through different DSP paths. New OBS Wayland window and screen/audio capture streams returned after restart.
- Audio static is not conclusively resolved: the OBS warning about capture and audio-monitoring device overlap persists even though source monitoring is off, and the sampled old recording did not clip. A fresh short listening test remains necessary. No extra services, DSP changes, application removal, commit or push; app-owned OBS config is intentionally not checked into chezmoi. Evidence, settings and rollback: `docs/audio/obs-recording.md`.

### Recovered stale Waydroid session and added conservative launcher self-healing

- A Venus-mode Android session reported RUNNING with UNKNOWN guest IP and no Sway window. GUI relaunch returned zero without a surface; guest app service and GPU driver checks passed. Previous SurfaceFlinger crashes were observed, but their connection to this later stall is unproven. The existing `waydroid-restart` recovered the guest IP, new Waydroid window, and app access with no data reset.
- Updated live and chezmoi `waydroid-launcher` to detect only the triple condition (RUNNING + UNKNOWN IP + no Sway surface) twice on explicit invocation, then invoke the existing clean `waydroid-stop` once and proceed. Five isolated condition tests, Bash/ShellCheck, and healthy real no-restart launch passed; future naturally stale branch remains to be verified. No resident watcher, auto-boot service, unrelated change, commit or push. See `docs/virtualization/waydroid/waydroid-guide.md` and `docs/virtualization/waydroid/waydroid.md`.

### Recovered Waydroid on NVIDIA 620 and added on-demand driver self-repair

- Diagnosed `waydroid-container.service` failure: NVIDIA `620.70.06` lacks the exact public ABI profile required by the prior `nvidia-prolapse` vendor image gated on `615.78.08`. The upstream `android/compute` gate refused the update (issue #41); no unsafe ABI bypass. Recovered via upstream `waydroid-nvidia-setup --mode venus --native-gl off --refresh 165`, restoring the official vendor image without touching userdata/Magisk. Verified Android boot complete, Sway window, Play Store/Kitsune Mask entries, NVIDIA RTX 5050 Venus/ANGLE Vulkan SurfaceFlinger and disabled-at-boot system/user services.
- Added `waydroid-driver-ensure` and integrated it into the managed `waydroid-launcher`: on-demand compatibility check, polkit-authorized same-mode repair, Venus fallback, lock to prevent concurrent setup, correct renderer selected after switching, and restoration of disabled-at-boot policy; no resident watcher. ShellCheck, healthy no-op check, source/live parity and subsystem lifecycle audit passed; future real driver-mismatch repair path is not yet tested. Detailed recovery and rollback: `docs/virtualization/waydroid/waydroid-guide.md` and `docs/virtualization/waydroid/waydroid.md`. No commits or pushes.

### Repaired stale Fuzzel entries and enabled Anger Foot LSFG 2x

- Removed the unowned `~/.local/share/applications/vesktop.desktop` pointing at removed `/usr/bin/vesktop` and only its matching `~/.cache/fuzzel` recency entry. Updated `discord://` handling to installed `discord.desktop`, synchronizing the live and chezmoi MIME map while preserving existing Codex/RAR preferences. Fixed the other visibly broken user-level launcher, `btop.desktop`, by switching from absent Alacritty to installed `footclient` (same `app_id=btop` Sway floating behavior). Confirmed no other missing top-level command in visible user/system application entries; preserved other apps and Waydroid exports. Source of truth: `dot_config/mimeapps.list`, `dot_local/share/applications/btop.desktop`.
- At the user's request, Anger Foot's Alt+G and desktop entries now explicitly include `nonsteam-run --lsfg 2x`, with MangoHud still disabled. Its game executable, existing Proton prefix, patched DLL and saved settings were untouched. LSFG profile validator and launcher dry-run passed; actual in-game frame generation has **not** been tested. Managed desktop source: `dot_local/share/applications/proton-anger-foot.desktop`; detailed docs: `docs/system/desktop/sway.md` and `docs/gaming/anger-foot.md`. No commit/push, packages, daemons or restart.

### Set MangoHud and LSFG 2x defaults for newly registered non-Steam games

- `proton-add-game` now passes `--mangohud --lsfg 2x` into new menu/desktop entries by default, with `--no-mangohud`, `--no-lsfg` and `--lsfg 3x|4x` overrides. This is a registration-time default only: direct `nonsteam-run` calls, Steam titles, existing custom registrations, Anger Foot's known presentation workaround and Elden Ring/Bloodborne special launchers are unchanged. ASUS Performance remains exclusively opt-in. Verified default, opt-out and 4x dry-run commands without starting a game or writing game files. Owner doc: `docs/gaming/nonsteam/nonsteam-run.md`.

### Audited and hardened unified non-Steam Proton runner and registration

- Fixed `nonsteam-run` self-matching `pgrep -f` guard (could prevent Proton launch) with prefix-scoped `flock`; removed dangerous prelaunch wineserver kills and automatic edits to game install `dxvk.conf`. Added managed read-only fallback, strict flag/runner/prefix validation, side-effect-free `--dry-run`, robust menu registration and stable title-prefix behavior. Kept `--perf`, MangoHud and LSFG opt-in; `--perf` now restores the previous actual ASUS profile; LSFG 2x/3x/4x now enables `LSFGVK_ENV=1` with its installed DLL. Existing special Bloodborne and Elden Ring launchers remain unmodified.
- Fake-Proton scenario tests verified argument preservation, opt-in environment, mode restoration and repeated safe desktop/menu registration with paths containing spaces. The Anger Foot executable, its different patched/backup DLL hashes, `compatdata/anger-foot`, `steam_appid.txt` 1978590 and fullscreen/DXVK files were inspected but not modified. A real Anger Foot rendered-title-screen test is still outstanding. Updated `docs/gaming/nonsteam/nonsteam-run.md` and affected game docs; no commit/push.

### Implemented universal nonsteam-run wrapper and refactored proton-add-game

- Replaced per-game standalone script generation in `~/.local/bin/` with a single universal launcher: `~/.local/bin/nonsteam-run`.
- Added granular CLI flags to `nonsteam-run`:
  - `-p, --perf`: ASUS Performance mode during gameplay, restoring Balanced on termination.
  - `-m, --mangohud`: attaches MangoHud telemetry overlay (`MANGOHUD=1`).
  - `-l, --lsfg <2x|3x|4x>`: Lossless Scaling frame generation multiplier (LSFG-VK).
  - Isolated prefix resolution, NVIDIA RTX 5050 Mobile dGPU offload, and safe DXVK defaults.
- Refactored `proton-add-game` to register titles directly into `~/.config/rofi/custom-games.list` via `nonsteam-run`, avoiding per-game executable script creation in `bin`.
- Removed legacy `anger-foot-run` and updated Anger Foot registration to use `nonsteam-run`.
- Added fish function `~/.config/fish/functions/nonsteam-run.fish`. Verified menu integration, argument handling, and documentation in `docs/gaming/nonsteam/nonsteam-run.md`.

### Restricted ASUS Performance power profile switching to Elden Ring

- Removed automatic `asusctl profile set Performance` invocation and trap restoration from `anger-foot-run`, `bloodborne-run`, and the `proton-add-game` template engine.
- Preserved hardware performance profile switching exclusively for `eldenring-lsfg` / `eldenring-launch-inner` per system gaming policy.
- Verified live: system remains on Balanced profile; updated owning documentation in `docs/gaming/anger-foot.md` and `docs/gaming/bloodborne-bbport.md`.

### Resolved Anger Foot black screen regression on launch

- Root-caused persistent startup black screen to three compounding factors:
  1. Unity `LogoScreen.IntroRoutine` WebM video preparation stall (`WaitUntil(() => _videoPlayer.isPrepared)` hung indefinitely due to missing container GStreamer codecs).
  2. Xwayland mode-switch stall triggered by `ExclusiveFullScreen` mode at 1.3x fractional scaling.
  3. Vulkan swapchain presentation stall caused by MangoHud layer hooking before FIFO swapchain establishment.
- Patched `LogoScreen.Start` in `Assembly-CSharp.dll` to directly invoke `LoadTitleScreen(3)` (`LoadingTransition.FadeFromBlackOnly`), cleanly bypassing the video hang. Pre-patch backup kept at `Assembly-CSharp.dll.bak`.
- Added `dxvk.conf` with `dxgi.allowFse = False` / `d3d11.enableExclusiveFullscreen = False` and set `"FullScreenMode": "FullScreenWindow,1"` in prefix `Settings.json`.
- Disabled MangoHud in `~/.local/bin/anger-foot-run` (`MANGOHUD=0`) and enforced `PROTON_ENABLE_NVAPI=0`.
- Verified live: game boots directly into 3D Title Screen on Sway Workspace 4 with full audio, 3D character/environment rendering, and responsive UI controls. Detailed in `docs/gaming/anger-foot.md`.

### Re-enabled REA MCP tools in Codex

- Restored the `mcp_servers.rea` stdio registration in the app-owned `~/.codex/config.toml` with command `/home/onyx/.local/bin/rea`, args `mcp`, 30 s startup and 450 s tool timeout. The registration had been absent since the 2026-10-26 disable; existing Codex settings were preserved and a timestamped pre-change config backup was kept.
- Verified with `codex mcp get rea` (enabled, stdio), `rea doctor --client codex --json` (`registration:codex` healthy), and a direct MCP `initialize` handshake returning `rea` 6.8.0. No native analysis engine (Ghidra, Hopper, IDA, JADX, Kuna) is installed, so engine-dependent operations remain unavailable. Restart Codex to load the server. Details in `docs/system/agents/agent-control-plane.md`.

### Removed incompatible absolute USB tablet from running Nano11

- Confirmed QEMU had both PS/2 relative mouse and selected USB HID Tablet, a documented Looking Glass source of cursor misalignment/click offsets. Resolved tablet precisely to `/machine/peripheral-anon/device[0]` and hot-unplugged **only that device** using HMP `device_del`. Verified `info mice` shows exclusively active PS/2 Mouse, `info usb` shows no tablet, and guest remains running at 6 GiB with LGMP input.
- Removed `-device usb-tablet` from source/live `nano11` for future clean boots; retained USB XHCI controller and all existing guest/RDP/capture settings. No reboot or disk changes. Human pointer acceptance still required; details and rollback in `docs/virtualization/windows/nano11-native-qemu.md`.

### Recovered Nano11 restart and verified running 6 GiB guest

- The requested `win restart` waited on Windows ACPI guest shutdown past the existing 120-second limit. The guest stopped, but no automatic relaunch occurred. Verified disk/process/unit state and started Nano11 once without force poweroff. Live QEMU PID 39649 reports 6 GiB and 12 vCPUs; the Looking Glass client received 1920x1200 frames and connected input/clipboard.
- Made normal `nano11 stop` / `restart` more tolerant of slow Windows exit: wait 180 rather than 120 seconds, emit periodic progress, and check the shutdown boundary again. No VM restart was used to test this revised code, so runtime acceptance remains pending.

### Unified Alt+W and Caps+Tab focus toggle

- Moved xremap global `Alt-w` from `rofi-windows open` to the existing one-shot `win-focus-toggle` action used by `CapsLock-Tab`. Both keys now navigate between the existing Windows workspace 5 and the previous Linux workspace without launching a stopped guest. Kept Caps+Esc for starting Windows, Alt+Shift+W for the menu, and other shortcuts. Updated the helper notification to point to Caps+Esc instead of Alt+W. Source/live xremap and helper parity, validator and service restart tested; physical chord acceptance remains user-side. No VM stop or restart.

### Restored original instant interactive controls; reduced Caps+Z/X vibrance latency

- Reverted native volume `volume-notify`, backlight/subzero `change-brightness`, and `wl-gammarelay` night-light `toggle-nightlight` / `adjust-nightlight` **byte-for-byte** to pre-smoothing backups and tracked Git HEAD. Existing Fn/Caps/gesture chords, native mute, OSD/game notification policy, backlight and gamma limits, and current user settings remain intact. The smoothing experiment below is historical, not currently active.
- Replaced the transient vibrance ramp with a direct native NVIDIA ioctl per Caps+X/Z press, using optimized integer-only Bash on the hotkey path, a short serialization lock, and nonblocking OSD; eliminated xremap's intermediate `/bin/sh -c` launch for those two keys. Exact NVIDIA 620.70.06 driver-match guard retained. Live six-step up/down test completed with 12.6–17.5 ms command latencies (median 13.2 ms) and restored the starting 85% raw 716 level. `smooth-control` is no longer used by any active control. Owner docs: `docs/system/interactive-control-smoothing.md`, `docs/display/vibrance/nvidia-vibrance.md`, `docs/system/desktop/xremap.md`.

### Prepared Nano11 6 GiB allocation for next launch

- Changed only the Nano11 QEMU memory option `-m 4G` -> `-m 6G` in the chezmoi and live launcher. Existing guest PID was still running at 4 GiB and was not restarted, stopped or hotplugged. Kept all existing CPU, VFIO, IDD, startup and stop settings. Verified Bash syntax and source/live parity; next-launch memory confirmation pending.


### Smoothed interactive vibrance, night-light, brightness and volume controls

- Added `smooth-control`, a stdlib, short-lived per-domain ramp worker with atomic target updates and separate `flock` guards. Updated existing `nvibrant-ctl`, `change-brightness`, `volume-notify`, `toggle-nightlight` and `adjust-nightlight` launchers without rebinding any keys. Nominal smoothstep durations: vibrance 230 ms, brightness 190 ms, volume 160 ms, night light 280 ms. Direct mute and original OSD/workspace suppression remain instantaneous; no new service or compositor animation.
- Verified with NVIDIA 620.70.06 and active PipeWire/gamma relay: vibrance 614->716->614 plus rapid up/up/down/down coalescing; volume 100->95->100; hardware brightness 0->5->0 and below-zero gamma 1.00->0.95->1.00; night-light 4500->4600->4500 K. Original state restored. Fixed a notification AWK error caught in the first live vibrance test; isolated script backups retained at `~/.local/state/smooth-controls-backup-20261110/`. See `docs/system/interactive-control-smoothing.md`.

### Set up oguri animated wallpaper daemon and control tooling

- Installed `oguri-git r116.8b47791-1` from AUR (Snapper snapshot 474/475 created) providing `/usr/bin/oguri`, `/usr/bin/ogurictl`, and `/usr/bin/oguri-swaybg`. Added `oguri-git` to `packages/aur-explicit.txt`.
- Configured chezmoi template `dot_config/oguri/config` with strict key=value syntax (no surrounding spaces around `=`). Provisioned sample animation asset `~/.local/share/oguri/oguri-cap.gif`.
- Added on-demand systemd user service `oguri.service` (disabled by default to honor zero-idle CPU principles for competitive gaming) and management helper `dot_local/bin/executable_oguri-wallpaper` with fish completions.
- Verified daemon startup, IPC socket creation (`/run/user/1000/oguri`), dynamic `ogurictl output` updates, toggle lifecycle, and clean return to Sway's underlying static wallpaper upon daemon stop. Created reference guide `docs/display/oguri.md`.


### Added local Dusk Linux painted/minimal wallpapers without replacing theme defaults

- Reviewed the 1,507-image `dusklinux/images` gallery and manually selected 25 artistic/minimal images (14 dark, 11 light), using pinned source revision and per-image SHA-256 metadata. Downloaded/normalized them locally to ~11.8 MiB WebP under `~/.local/share/theme/wallpapers/dusklinux/`; image binaries are **not** tracked because the upstream repo has no license/artist attribution.
- Added the managed metadata, explicit `theme-curated-art-fetch --fetch` restore helper, local color/style matcher, and small `theme-set` / `theme-wallpaper` adapters. Existing Omarchy images remain first and default, while up to three curated options are added per eligible theme. In the 339-theme test, 327 had three supplementary options and all 12 deliberately solid palettes stayed solid. Tested 25/25 local assets, all theme preflights, selection priority and read-only no-network cycling; verified current `windows-dark-mode` wallpaper was not changed. No daemon, startup downloader, commit or push. See `docs/theme/dusklinux-curated-artwork.md`.

### Retired unstable Windows 10 X-Lite; preserved clean-ISO rebuild knowledge

- At user's explicit request, the isolated X-Lite/Micro10 VM was permanently removed after confirming both QEMU guests stopped, no X-Lite disk writer or mount, valid single-image backing chain and five QCOW2 internal snapshots. Unique tracked job `retire-xlite-vm-20261110-retry1.service` finished successfully (exit 0), deleting only `/mnt/Games/VirtualMachines/xlite-micro10/` (~23 GiB). Nano11 and its separate backup were verified present and left untouched; no force-stop, host GPU rebind or host reboot.
- Condensed successful setup procedures and repeated Looking Glass/idle 7–11-core runaway CPU findings into one reusable guide `docs/virtualization/windows/windows-vm-rebuild-guide.md`. Removed old specialized X-Lite launcher, desktop entry, guest-only scripts, outdated dedicated docs and state; retained general Nano11 controls.
- Switched shared `windows-backend`, `rofi-windows`, `win-focus-toggle`, native Fish `win`/completions and Sway window assignment to Nano11-only. `win 10` now rejects explicitly; existing on-demand `win`, Alt+W, Caps+Esc, Caps+Tab, Windows menu, RDP/restart and emergency controls preserved. Source/live syntax, menu and source parity validated without starting Nano11. No commit/push.


### Windows tools optical fallback and unified Caps+Esc / Alt+W actions

- Verified live QEMU had attached the read-only `WIN10TOOLS` USB storage image; Windows Explorer nevertheless showed only C:. The underlying USBSTOR/automount problem is unresolved. A readonly SATA hard disk was rejected and SATA optical hotplug was unsupported; the unattached HMP block backend was cleaned up. Created a verified ISO9660 optical image containing `OPTIMIZE.PS1` and changed opt-in `WIN10LAB_TOOLS=1` future boots to use a read-only AHCI SATA CD-ROM at port 2. QEMU startup smoke test and Bash/ShellCheck passed. No guest reboot or data modification; next-boot Windows enumeration is not yet verified. The debloat script remains unexecuted.
- Added global xremap `CapsLock-Esc` and `Alt-w` actions pointing to the same existing `rofi-windows open` helper; removed duplicate Sway plain Alt+W binding. Bare CapsLock→Escape, Caps+Tab Linux/Windows toggle, Alt+Shift+W menu and all other Windows/Super mappings remain intact. xremap and Sway validation passed; physical chord tests are still required. Backups are in `~/.local/state/win-caps-esc-20261110/`. Owning docs: `docs/virtualization/win10-xlite-experiment.md`, `docs/system/desktop/xremap.md`, `docs/system/desktop/sway.md`. No commit/push.

### Contained Windows 10 IDD/CPU stall and staged reversible guest optimization

- Windows 10 X-Lite's Looking Glass producer failed after 21m55s, LGMP input/clipboard sessions were lost, and the guest's QEMU PID 149949 used 4.97 host CPU cores with package temperature about 86–88°C. Sent HMP `stop` to preserve memory/disk and eliminate QEMU CPU consumption, then used the existing guarded paused-VM `win10lab stop` via tracked `win10-graceful-recovery-20261110-012441.service`. The guest exited cleanly (0) without force-poweroff. Offline `qemu-img check -q` passed (tracked `win10-offline-qcow-check-20261110-012619.service`); transient monitor/TPM/SPICE sockets were gone. Other host loads were preserved. This is a safe recovery, **not** a permanent fix for the repeated X-Lite IDD/0x101 issue.
- Prepared but **did not run** Windows `Optimize-Guest.ps1` (read-only audit by default; backed-up service/task/registry changes on explicit apply; restore supported). The separate read-only `WIN10TOOLS` FAT16 media holds the script and only appears on an opt-in `WIN10LAB_TOOLS=1` boot. Normal VM boots remain free of extra USB devices, and no Microsoft Store/AppX, graphics, security, networking or Power BI prerequisites were changed. QEMU media options, Bash/ShellCheck and source/live parity were checked; PowerShell guest execution has not been tested.
- The physical Caps+Tab still failed with the earlier F23 workaround. Verified `xremap.service` lacked `SWAYSOCK`; updated the on-demand focus helper to resolve the active Sway socket, restored direct xremap launch and added inhibited `Alt+Ctrl+Tab` fallback. Helper testing with missing socket environment, xremap and Sway validation, and service restart passed. Physical chord acceptance still pending. Owning docs: `docs/virtualization/win10-xlite-experiment.md`, `docs/system/desktop/xremap.md`, `docs/system/desktop/sway.md`; no commit/push.

### Earlier F23 Caps+Tab trial (superseded 2026-11-10)

- Replaced xremap's direct `CapsLock-Tab` launch with reserved `F23`, bound in Sway as `--inhibited --no-repeat F23` to the existing on-demand `win-focus-toggle` helper. This moves focus switching into the compositor's shortcut-inhibition-aware binding path for both selectable Windows VM backends; no xremap daemon, VM setting, Right Ctrl behavior or guest input configuration was changed.
- Verified xremap config, `sway-check` (0 warnings), source/live parity and Sway reload. With X-Lite running and its Looking Glass window focused, Wayland-injected F23 toggled Windows workspace 5 → Linux workspace 2; the reverse 2 → 5 → 2 also passed. Physical Caps+Tab and Nano11 input acceptance remain to be confirmed by the user. Backups: `~/.local/state/win-caps-tab-20261110/`; documented in `docs/system/desktop/xremap.md` and `docs/system/desktop/sway.md`. No commit/push.

### Native Discord voice works over Jio USB

- Installed official `discord 1:1.0.168-1` after a root Snapper snapshot and added it to the gaming package manifest. The native client showed Voice Connected in LEGENDS/Gaming with Wi-Fi disconnected; Discord-owned UDP port 57674 to 104.29.139.89:19301 was [ASSURED]. No VPN or persistent Discord service.
- Brave/Vesktop still failed WebRTC ICE/DTLS; this is a verified working native-client workaround, not a fully diagnosed browser root cause. Live MTU 1500 is temporary, the saved MTU 1372 unchanged. See `docs/system/networking/discord-jio-voice.md`.
- Corrected stale WARP installed-state docs after verifying complete package/service removal. Preserved unrelated uncommitted edits; no commit/push.

## 2026-11-09

### Fixed mpv visibility and ChatGPT scratchpad & border handling

- Configured Sway window rules in `30-window-rules.conf` for media players (`mpv`, `vlc`, `celluloid`, `totem`, `amberol`): players open tiled in tabbed view (`floating disable, layout tabbed, focus`). Added fish function `~/.config/fish/functions/mpv.fish` that automatically dismisses `scratch-term` upon launching `mpv` so the dropdown scratchpad never obscures the tabbed video window beneath it. Verified `mpv` active in Workspace 2 tabbed container alongside Brave and ChatGPT.
- Added explicit Sway rules assigning `chatgpt` to workspace 2 (`floating disable, border pixel 2, layout tabbed`), resolving missing borders caused by client-side decorations (CSD).
- Added `chatgpt`, `mpv`, `vlc`, `celluloid` to `PROTECTED` in `~/.local/bin/scratch-utility-toggle` so `Win+Shift+-` cannot accidentally banish them to the utility scratchpad queue. Updated `chatgpt-focus` to discover both tiled and floating instances. Applied via chezmoi and reloaded Sway with `sway-safe-reload`. No commit or push.

### Installed signed AeroFTP 4.2.7 on CachyOS

- Installed `aeroftp-bin 4.2.7-1` from the upstream-maintained AUR package after reviewing its PKGBUILD. Upstream release SHA-256 and Sigstore verified, and desktop/MIME/icon registration completed. Installed WebKitGTK 4.1 and the package's other missing dependencies without upgrades or removals; Snapper package hooks created root snapshot pairs 458/459 and 460/461.
- Added `aeroftp-bin` to the chezmoi AUR manifest and `docs/archive/system/aeroftp.md`. `/usr/bin/aeroftp` and `aeroftp-cli --version` were verified; on-demand service audit had zero outstanding findings. The graphical window and Google Drive OAuth sign-in were not yet tested. No new daemon, commit, or push.

## 2026-11-08

### Restored NVIDIA digital vibrance after 620.70.06 driver upgrade

- `nvibrant-bin 1.3.0` lacked matching NVIDIA 620.70.06 NVKMS structure layout and its 615 fallback failed `AllocDevice ioctl`, breaking Caps+X/Z despite valid xremap mappings. Built a pinned upstream `nvibrant` executable against the installed 620.70.06 NVIDIA DKMS headers and installed a user-scoped versioned binary, with managed `nvibrant-current` exact-driver enforcement and `nvibrant-build-local` rebuild helper. The repaired `apply-vibrance` reports failures, and managed `nvibrant-ctl` applies before saving and no longer claims success for a failed ioctl or writes when inspecting.
- Verified NVIDIA 620.70.06 on RTX 5050 AsusMuxDgpu: connected DP connector 2 returned `Set vibrance (614) Success`; startup applicator passed; the Caps+X/+Z command path completed 70%/65% round trip while preserving original 614; xremap was active and its watched portable `$HOME`-based bindings validated. No driver downgrade, system package replacement, compositor restart, daemon, commit or push. Physical keypress acceptance remains separate. See `docs/display/vibrance/nvidia-vibrance.md` and `docs/system/desktop/xremap.md`.

### Added persistent `win switch 10|11` wrapper for the entire Windows desktop

- Introduced `~/.local/bin/windows-backend` (`dot_local/bin/executable_windows-backend`) as a single persistent, no-daemon selector. `win switch 10|11` gracefully stops the other running VM, verifies exit, stores the new preference atomically, then opens that VM on workspace 5. `win select 10|11` changes preference only if safe; `win current` reads selected/active/effective backend. Active VM takes precedence, both-active conflicts fail closed, default is 11 until changed; `~/.local/state/windows/selected` is private.
- The same selection now drives Fuzzel/Rofi `rofi-windows`, `Alt+W`, `Super+Alt+W`, `Super+Ctrl+5`, unprefixed Fish `win` actions and global `CapsLock+Tab`; no xremap mapping changed. Explicit per-guest commands remain available for recovery.
- With both guests stopped, verified selecting 10 affected Fish status and Fuzzel menu routing, then restored 11 and confirmed private state persisted. A mocked Fish round-trip passed stop11 → launch10 → stop10 → launch11; injected failed stop preserved state and did not launch. Added bounded cleanup of stale Nano11 LG/RDP windows and KVMFR ownership after verified shutdown. Bash/ShellCheck, Fish syntax, Sway validation/reload and source/live checks passed. No real guest was started, stopped or reset as part of the selector test; an actual transition remains untested. Preserved existing source changes and VM disks; no commit or push.

### Switched shared Windows controls to native Nano11, preserving X-Lite

- Switched the default behind `Alt+W`, `Super+Ctrl+5`, `Alt+Shift+W` Fuzzel menu and native Fish `win` from X-Lite to the existing Nano11 guest. Nano11's Looking Glass and RDP now use **workspace 5**; xremap `CapsLock+Tab` is unchanged but its helper recognizes either running VM. Nano11 client explicitly uses Right Ctrl, capture-on-focus, keyboard grab, Windows-key forwarding, visible alerts and Sway shortcut inhibition. `win 10 ...` and both separate disks/UEFI/TPM states are preserved.
- Added `nano11 force-stop [--now]` so the existing menu's emergency stop continues to work with Nano11, using a lifecycle lock, exact disk-verified PID, HMP `quit` and same-PID SIGTERM fallback; normal ACPI stop remains separate. Interactive CLI still requires `FORCE POWER OFF`, while the menu uses explicit `--now`. Bash/ShellCheck and invalid-argument refusal passed. **No real Nano11 emergency powercut was executed.**
- Verified live/source parity, Fish syntax, `sway-check` (0 warnings), Sway reload, five generic icon menu entries, native Nano11 QEMU PID `323585` (12 vCPU/4 GiB), Intel PF on `i915`/VF on `vfio-pci`, and X-Lite stopped. Looking Glass produced Windows 11 build 26200 1920x1200 BGRA frames with LGMP input/clipboard and SPICE audio; Caps+Tab helper completed **5 → 2 → 5** with Nano11 focused.
- Separate host issue discovered: loaded NVIDIA module **615.78.08** versus installed NVIDIA userspace **620.70.06**, with NVML mismatch and Looking Glass EGL falling back to llvmpipe (~1.6 host CPU cores). No reboot/driver change attempted. Physical keyboard acceptance and real emergency-stop validation remain outstanding. Backups: `~/.local/state/windows-backend-switch-20261108/`. Details: `docs/virtualization/windows/nano11-native-qemu.md`, `docs/system/desktop/sway.md`, `docs/system/desktop/xremap.md`, `docs/system/terminal/terminal-shell.md`.

## 2026-11-07

### Made Windows emergency stop one click; staged isolated idle-timer test

- At the user's explicit direction, changed the **Force Stop Windows** menu entry to call `win10lab force-stop --now` directly, without a second terminal/prompt. Preserved the backend's lifecycle lock, QCOW2-verified process ownership, HMP quit and verified-PID SIGTERM fallback; the direct CLI without `--now` remains confirmation-gated and normal `win stop` stays graceful. **Live-verified:** hard-stopped paused X-Lite PID 149709; QEMU exited, Nano11 stayed stopped, and the offline QCOW2 integrity check passed. Guest unsaved data was not guaranteed preserved.
- Examined earlier guest 0x101 CLOCK_WATCHDOG_TIMEOUT (minidump) and separate UMDF/Looking Glass System 10110/10111 failures. An `hv-relaxed` idle run still lost source at 25m46s; later run lost LGMP after 15m15s with QEMU using 10.89 host cores. As a **next-boot A/B hypothesis, not a verified repair**, changed only X-Lite QEMU `-machine` to `hpet=off`, matching one timer attribute of the known-working Nano11 VM. Backed up the launcher and created stopped-QCOW2 snapshot `before-hpet-off-20261107`; diskless KVM probe, Bash/ShellCheck and live/source parity passed. No Windows boot was performed under this setting because host package temperature was ~90 C with unrelated Playwright CPU load. Work remains blocked on safe 30-minute idle/driver acceptance, not on the menu implementation. Details: `docs/virtualization/win10-xlite-experiment.md`.

### Previous confirmation-gated Windows VM force-stop menu entry (superseded later on 2026-11-07)

- Added a fifth icon-backed **Force Stop Windows** action to the existing generic Fuzzel/Rofi Windows menu, without changing its normal Stop/Restart/Open/FPS wiring, Sway bindings, Nano11 or the guest. When X-Lite is running, the new action launches a one-shot Foot terminal outside fullscreen guest workspace 5 (when applicable) to invoke the pre-existing `win10lab force-stop` confirmation. The user must type `FORCE POWER OFF` before its locked, verified-QEMU-PID monitor-quit/SIGTERM path runs; it never auto-escalates `win stop` or sends SIGKILL.
- Verified Bash/ShellCheck, exact five icon/text rows rendered without a VM startup, and chezmoi/live launcher parity. Both guests were stopped; no actual hard kill occurred. The host nevertheless reached 96 C and ~5700 RPM fan; a two-second measurement attributed ~1.0 CPU core to an active Playwright Chromium test and ~0.8 core to a Brave renderer. Thus, this current thermal event was independent of QEMU, while prior guest clock/IDD CPU-runaway episodes remain unresolved. Backups: `~/.local/state/win10lab/menu-force-stop-20261107/`; runbook: `docs/virtualization/win10-xlite-experiment.md`.

### Reviewed full chezmoi worktree for publication; privileged upgrade deferred

- Audited 93 modified tracked files, four legacy file deletions, and 89 new files (approximately 475 KB), including workstation, theme, audio, virtualization, keyboard, tooling, package-manifest, and documentation changes. Gitleaks working-tree scan found **zero** secrets; JSON/TOML/Python/Fish/Bash/XML/YAML parsing found **zero** errors; Sway validation reported zero failures/warnings and `theme-set --check-all` passed 339 themes. Initial `origin/master` matched local base revision `6473e84`.
- Snapper `root` and `home` configurations exist, but Desktop Commander rejected the requested privileged `sudo snapper create` commands. No baseline snapshot was created and no `pacman -Syu`/AUR upgrade was started without that protection. The Btrfs filesystem had approximately 21 GiB free (86% used), with 8.6 GiB in the pacman cache. Existing snapshots, caches, VM disks, and resident services were left intact. The update remains pending a permitted privileged execution path.

### Added Caps+Tab Windows/Linux workspace focus toggle

- Following user's confirmation that Right Ctrl capture release and guest Windows/Super keys work, added a **global** xremap `CapsLock-Tab` chord that executes the one-shot `win-focus-toggle` helper. It switches to existing Looking Glass workspace 5 or Sway's previous Linux workspace; no new daemon, state file, guest launch, restart or change to working Sway shortcuts.
- `xremap --validate-config`, Bash/ShellCheck and source/live parity passed. Direct helper round-trip **2 → 5 (Looking Glass focused) → 2** passed on the running X-Lite guest without changing the QEMU PID. Physical chord acceptance remains to be tested. Backup and details: `docs/system/desktop/xremap.md`, `docs/system/desktop/sway.md`, `docs/virtualization/win10-xlite-experiment.md`.

### Calmed Sway tab/title colors for all themes; fixed Rebecca and Moonlight

- Found 6 of 339 themes with below-4.5:1 selected-tab text contrast. Rebecca used strong purple as a full-width tab surface and Moonlight inherited neon-pink text from a syntax-oriented alias; Gold Rush and other themes could also make noisy tab backgrounds. Derive restrained Sway-only selected/inactive surfaces from each `BASE00`, choose selected title `BASE05` and muted, dimmed `BASE05` for inactive title labels (instead of color-noisy imported grey aliases), and enforce 4.5:1 selected/inactive/urgent title contrast. Preserve authored accent on narrow focus border and all application palettes.
- Updated theme source generator, live engine, Sway and swaybar templates, generated reload-safe rules; a same-theme apply generated the new files but lacked the remote Sway socket, so a bounded 11-command IPC batch under the theme lock finalized the live Sway colors without changing current selection. `theme-set --check-all` and independent contrast sweep passed **339/339**, Sway bar runtime values match, and `sway-check` passed 0 errors/warnings. See `docs/theme/theme-implementation.md`.

### Made one-wallpaper and solid wallpaper shortcuts silent no-ops

- `theme-wallpaper next`/`prev`/`random` now exit without network discovery, downloads, notification or redundant `wset` when the theme is solid-only, one valid cached image, or has no cache and zero/one declared candidate. Existing multi-wallpaper cycling and manual fetch/refresh remain unchanged; shortcut chords untouched.
- Mock-tested hotkey paths for all three commands and live-tested one-image `dhv-magellan` and solid-only `snazzy` without state changes. Chezmoi/live helper parity and syntax verified. See `docs/theme/wallpaper-library.md`.

### Added 12 curated solid-background themes to the picker

- Compared 327 existing picker themes with published Tinted Theming Base16 palettes; added 12 uniquely named managed custom sources: Catppuccin Frappé/Macchiato, Ayu Mirage, GitHub Dark Dimmed/Light High Contrast, PaperColor Light, Edge Light, Moonlight, Rebecca, Snazzy, Zenbones, and Woodland. Source URLs and a pinned upstream commit plus YAML hashes are embedded in each source JSON. No existing theme was removed.
- Added explicit `assets.background_mode="solid"` handling before wallpaper donor matching; new themes never request donor image downloads and use their own base background color. Existing themes' wallpaper resolution remains unchanged. Verified all 12 palette preflights, foreground contrast, live/chezmoi source parity, and generated preview assets; picker now exposes 339 themes (previously 327) and `theme-sync` second run is a no-op. Preserved the active theme, with no service/install/restart, commit or push. See `docs/theme/curated-solid-palettes.md` and `docs/theme/wallpaper-library.md`.

### Restored Looking Glass Right Ctrl capture-state alerts

- Diagnosed missing green Capture Enabled/Disabled text: X-Lite launcher passed `win:alerts=no`, suppressing Looking Glass on-screen alerts. Changed only this option to `win:alerts=yes`; preserved Right Ctrl, capture-on-focus, Sway inhibition, working Windows/Super shortcuts and xremap.
- Bash/ShellCheck, source/live parity and client-only reconnect passed. QEMU PID 38249 was unchanged; Looking Glass client PID 43915 received 1920x1200 LGMP video/input on workspace 5. Physical Right Ctrl tap-to-toggle remains pending user acceptance. No VM/host reset, commit or push. Runbook: `docs/virtualization/win10-xlite-experiment.md`.

### Fixed recurrent rounded Yazi indicators after theme switching

- Diagnosed the rounded selection/status bars as a **live-template drift**, not the Yazi border plugin: `~/.config/theme/templates/yazi.toml` still held the older rounded glyphs, even though chezmoi's generator already defined square indicators. Added explicit square tab separators in the source, synchronized the live generator with a `/tmp` backup, then re-rendered the already-selected `all-hallows-eve` theme through `theme-set`.
- Verified source/live generator parity, valid TOML, `[indicator].padding` square `▐`/`▌`, empty `[tabs]` and `[status]` separators, and absence of rounded Powerline glyphs in the regenerated live theme. Yazi wasn't running; the next launch picks up these settings. The separate Foot server hot-reload fix remains installed, verified in its own entry below. No services, restarts, commits or pushes.

### Fixed Foot server theme hot reload and reduced mixed dark/light repaint

- `theme-set` previously tried to reach live Foot terminals through `footclient` child processes; those IPC clients have none. Now discovers the actual slave PTYs of immediate `foot --server` children and delivers the full OSC foreground/background/cursor/selection/16-color payload to existing windows **before** Neovim's color redraw, without restarting Foot or resetting TUI content.
- Verified live Foot `/dev/pts/0` and `/dev/pts/1` discovery and 2/2 OSC payload delivery for the current theme. Mocked all 21 palette commands and absence of screen-clearing controls; Python parse, source/live parity and targeted diff validation passed. Preserved the user's active theme; a global light/dark test was skipped because the theme changed during setup. Explicit app-painted truecolor cells remain outside terminal-level reload control. See `docs/system/terminal/foot.md` and `docs/theme/theme-implementation.md`.

### Repaired X-Lite workspace-5 input capture and guest Windows-key forwarding

- Changed only X-Lite's Sway window rule to honor its shortcuts inhibitor, and Looking Glass to forward Windows/Super keys to the guest. Its existing capture-on-start/focus and Right Ctrl release settings are preserved, without `autoCapture` re-grabbing after a manual release.
- Changed host Super+number (`1..0`) and Super+`u/i/o/p` workspace shortcuts to respect *active* keyboard inhibitors; this also affects captured games/remote sessions. Protected `Alt+Shift+W`, `Alt+W` and `Super+Ctrl+5` host recovery shortcuts remain intact. Global xremap, VM disks, GPU topology and Nano11 are unchanged.
- Installed exact source/live updates, passed Bash/ShellCheck and headless Sway configuration validation, reloaded Sway 1.12 safely and passed `sway-check` with zero errors/warnings. A subsequent tracked, non-destructive Windows 10 startup confirmed a focused workspace-5 Looking Glass client receiving 1920x1200 frames and LGMP input, with `KEY_RIGHTCTRL` in its launch metadata. Early-boot QEMU measured 3.54 logical cores; longer-term idle behavior remains unverified. Physical Right Ctrl short-tap, auto capture on focus return and guest Windows-key delivery still require user acceptance. See `docs/virtualization/win10-xlite-experiment.md` and `docs/system/desktop/sway.md`.

### Offline Windows shutdown helper and confirmation-only force stop

- With X-Lite stopped, verified Windows NTFS clean/unhibernated and QCOW2 unowned; created internal rollback snapshot `pre-wstop-20261107`. Installed hash-verified `wstop.cmd` at `C:\Windows\wstop.cmd` via short-lived offline NTFS mount. Disconnected NBD and passed `qemu-img check`.
- Updated `win stop` ACPI fallback to invoke only `wstop` via QEMU Win+R, replacing full-command keystroke injection. Added separate `win force-stop`, gated by interactive `FORCE POWER OFF` confirmation, for QEMU quit / verified PID SIGTERM as a last resort; it is not automatic and risks guest data loss.
- Bash/ShellCheck, Fish syntax/completions, source/live parity and stopped-state tests passed. No guest boot or hard poweroff test was performed; Windows-side invocation remains unverified until next supervised running-VM stop. No Nano11 or service changes. See `docs/virtualization/win10-xlite-experiment.md` and `docs/system/terminal/terminal-shell.md`.

### Removed provider prefix from visible theme picker names

- The Rofi theme picker shows `everforest [ACTIVE]` instead of `omarchy-everforest [ACTIVE]` and strips the leading `omarchy-` for other prefixed labels. The internal row value and `ROFI_INFO` retain canonical theme IDs, protecting selection, metadata, delete and active-theme behavior. Verified the current 327-theme catalog contains no resulting label collisions; only the picker rendering changed, not theme data or caches. See `docs/theme/theme-implementation.md`.

### Simplified theme-picker labels without renaming theme IDs

- `rofi-theme` now hides the `omarchy-` prefix in visible list labels only, so `omarchy-everforest` appears as `everforest`. Canonical IDs, Rofi `info`, active markers, swatches, apply/delete paths, and preview identity remain unchanged. Verified all 327 picker rows and all 22 prefixed labels against the cache index; no name collisions. See `docs/theme/theme-implementation.md`.

### Restored clean Windows-only VM menu and paused-guest stop

- Replaced the version-heavy shared Fuzzel menu with four generic Windows entries and restored icon rendering via Gruvbox-Dark; no version names/high-CPU pause rows appear. The active guest remains selected automatically, with Nano11's separate launcher and keyboard chord preserved.
- Corrected `win stop` for an explicitly paused X-Lite VM: temporarily resume only to request graceful Windows ACPI/keyboard shutdown, then re-pause on timeout/error instead of forcing a reset. Removed the high-CPU jargon from the paused launcher prompt.
- **Live verified** `fish -c 'win stop'` against a paused QEMU guest: it exited, released monitor/TPM/Looking Glass, VF-related shared memory and QCOW2 owners, and passed offline `qemu-img check`. Bash/ShellCheck and source/live parity passed. No guest forced reset, VM replacement, GPU rebind, extra service, commit or push. Technical evidence and rollback: `docs/virtualization/win10-xlite-experiment.md`.

### Consolidated Windows VM commands in native Fish

- Added a lazy-loaded `win` Fish function with `win [10|11] start|stop|status|logs`, the shared `win menu`, Windows 10 client reconnect and Nano11 RDP/restart access, plus contextual Fish tab completions. `win` without arguments reports both guests. The underlying launchers retain their VF ownership, pause/restart and shutdown safeguards.
- Removed only the obsolete forwarding-only `nano11.fish` wrapper from live and chezmoi Fish directories. Kept the actual `nano11` and `win10lab` executables and preserved unrelated Fish configuration.
- Verified Fish syntax, live/source parity, completions, both read-only status paths and refused Windows 10 bare restart; no guest start/stop/reset, additional service, GPU change, staging or commit. Details: `docs/system/terminal/terminal-shell.md`.

### Added on-demand Super+Alt+G ChatGPT launcher

- Added a narrow Sway binding to `chatgpt-focus`: focus the existing native Wayland `app_id=chatgpt` window or launch the packaged `chatgpt` client using existing Wayland flags. No new resident service or global focus changes.
- Validated targeted Sway source/live parity and documented the keybinding in `docs/system/desktop/sway.md`; no changes to existing VM, gaming, or terminal chords.

### Made native Wayland the default for the ChatGPT desktop app

- Created chezmoi-managed `dot_config/chatgpt-flags.conf` and verified its live `~/.config/chatgpt-flags.conf` counterpart contains `--ozone-platform=wayland`; confirmed the running ChatGPT window is native `xdg_shell`.
- Removed the sole ChatGPT web favorite from `dot_config/rofi/favorites.list` and synced Fuzzel favorites. Verified the generated web entry is gone and the packaged `chatgpt.desktop` is the only matching application entry; all other favorites retained. No Sway reload, running-app restart, new daemon, or package changes. Details in `docs/system/desktop/sway.md`.

### Diagnosed X-Lite HPET overhead and clock-watchdog crashes

- KVM statistics/trace identified HPET emulation: 141,945 MMIO exits/0.503 s before reference-clock/synthetic-timer enlightenments, 5/0.501 s afterward. Four managed Windows shutdowns, resource release and offline QCOW2 checks passed; Intel hardware D3D11 and NAT DNS/IPv4/HTTPS remained functional. No guest hard reset/forced off, host GPU rebind/reboot or Nano11 installation change.
- A 30-minute host observation averaged 0.918 cores without LGMP loss, but subsequent clean acceptance failed in 99 s with a guest-internal restart. Backed-up small-dump/event logging exposed **0x101 CLOCK_WATCHDOG_TIMEOUT on vCPU 6**. Added only `hv-relaxed` for a new tracked USB-free idle/progress test; permanent stability is not claimed. Preserved paging/automatic restart and IDD compatibility/watchdog settings.
- Verified guest AC/DC monitor Never and corrected a diagnostic 1919 override to real 1920x1200@165. Normal LG mode omits USB tablet; basic VGA recovery retains it. Bidirectional clipboard passed while focused, silent PCM reached a running Looking Glass PipeWire output, and a motion sample showed 97.81 FPS/95.81 UPS (not sustained 165 unique frames). Physical capture/host keys/audible quality remain pending.
- Improved shared menu source/paused states, move-here, client-only reconnect, Nano11 FPS instructions, cached state, runtime media reporting and Win10 FPS metadata. Added bounded timestamped log rotation, paced shutdown and guest evidence/resolution/idle helpers. Six mocked menu states and shell checks passed. Detailed evidence, ongoing acceptance and rollback: `docs/virtualization/win10-xlite-experiment.md`; launcher UI: `docs/theme/theme-implementation.md`.

## 2026-11-07

### Yazi square styling and balanced three-pane layout

- Replaced Yazi's rounded `full-border` plugin corners with `ui.Border.PLAIN`; added Yazi 26.9.1 `[indicator].padding = { open = "▐", close = "▌" }` in the theme generator for square file hover/selection indicators, and removed rounded status caps using `[status].sep_left` / `sep_right` empty glyphs.
- Tuned the `yazi.toml` manager ratio from `[1,3,4]` to `[2,4,3]`, then to `[3,7,8]` (parent 16.7%, files 38.9%, preview 44.4%) after user feedback that the preview had become too narrow. The live and chezmoi files match and parse as TOML; Yazi must be reopened for the layout change.
- Synced live `~/.config/yazi/init.lua` and palette-managed `~/.local/state/theme/yazi.toml`, checking TOML syntax and source/live values. The open Yazi instance had exited before the update, so the next Yazi launch is needed for the Lua plugin change. No new plugin or service. See `docs/system/storage/file-management.md` and `docs/theme/theme-implementation.md`.

## 2026-11-06

### Preserved paused X-Lite state and prevented queued shutdown input

- Verified QEMU 142061 paused, no LG client, zero CPU over three seconds; PF i915/VF vfio-pci/NVIDIA bindings unchanged. Compared Nano11 timer/CPU/input configuration without starting it. USB tablet and missing Hyper-V synthetic timers remain candidates, not diagnosed causes.
- Added/live-tested refusal of `win10lab stop` for non-running QEMU states, preventing shutdown keystrokes queued while paused. Syntax/ShellCheck, source/live parity and Sway validation passed; no guest resume/reset, disk edits or GPU rebinding.
- Hardened the prepared guest power helper to inspection by default, checked backup/restore and explicit monitor-only apply; added one-shot Windows event/process/interrupt collector. Installed host copies only; Windows runtime validation and 30-minute acceptance are blocked on explicit resume approval. Detailed evidence/rollback in `docs/virtualization/win10-xlite-experiment.md`.

### Hardened Sway window placement and remote validation

- Removed hardcoded `eDP-1` moves from Meetingly and `wl-mirror` rules; Meetingly remains floating with a 1px border and `wl-mirror` tiled/borderless on their launch output. No compositor display mode, scale, GPU mode, service policy, or unrelated window rule changed.
- Made `sway-check` and `sway-safe-reload` validate via headless/pixman rather than contending for the active DRM seat, with uniquely matched same-UID Sway IPC fallback for remote shells. Applied source/live counterparts; Bash syntax, source/live parity, headless validation and `sway-check` passed (0 failures/0 warnings). `sway-safe-reload --quiet` succeeded, preserving workspaces 1/2/5 and the active X-Lite QEMU service. Multi-output placement not tested; no commit/push.

### Windows 10 idle capture key repair and guest-side failure (partial)

- Restored `win10lab` default escape key from F12 to requested Right Ctrl; retained capture-on-focus and explicit held-key release on focus loss, without forced auto-capture, preserving F12 as an override. Added a client-only `reconnect-input` command and Windows menu action, with scripts installed and linted.
- Client-only reconnect failed because the Windows IDD guest source was unavailable despite a working SPICE connection. QEMU consumed ~6.98 logical CPU equivalents; one non-destructive HMP pause contained the load, without resetting the guest or touching host GPU bindings.
- Added a Windows PowerShell one-shot with a power-scheme backup, monitor/standby idle-timeout settings and readback verification. It is **staged, not executed**; physical Right Ctrl and idle-duration acceptance remain outstanding. Nano11 was preserved.

### Windows 10 IDD screenshot and persistent high guest CPU (diagnostic observation)

- User unchecked "Force full direct frame copies" in Looking Glass IDD B7-829 configuration, while "Force indirect copy" and LG-only-monitor remained checked with 1920x1200/165.0040 Hz. This is a screenshot-supported guest change, not agent modification; effective stability is not yet proven.
- Live read-only HMP showed Windows 10 had resumed from the previously documented pause. Client logged LGMP 1920x1200 frames and input/clipboard. QEMU still measured **3.19 logical CPU equivalents** over three seconds, so the runaway/idle CPU regression remains unresolved. No VM, Sway, VFIO, GPU, service or guest settings changed by this check.

### Windows 10 paused-state launcher and notification repair

- Corrected `win10lab status` to report the QEMU HMP paused state separately from a live PID. `Alt+W` / `win10lab workspace` now opens the existing recovery menu when paused, rather than focusing an unusable Looking Glass splash.
- Removed repeated source-lost notifications on each focus; paused-state entry now closes only the stale Linux Looking Glass splash before showing the recovery menu. Added two separately confirmed menu actions for paused guests: resume (may again saturate CPUs), or intentional guest hard reset (when paused, `system_reset` followed by `cont`). Neither executes automatically or on ordinary Alt+W.
- Validated shell syntax, ShellCheck, installed source/live parity and actual HMP `paused` and corresponding Fuzzel menu output; Windows QEMU remained paused without new guest resets, host GPU changes, resident daemons, disk alterations or Nano11 launch. Display/IDD failure remains unresolved; see virtualization runbook.

### Windows 10 guest vCPU spin paused to protect host (runtime incident)

- At ~21:53 IST the Windows 10 X-Lite guest remained frozen at Looking Glass splash. Seven QEMU guest vCPU threads measured roughly 97-100% each. LGMP session had been lost after ~17 minutes. Windows/IDD root cause unverified.
- Issued reversible HMP `stop` (pause), not an ACPI poweroff or hard reset; HMP reported `paused`, measured QEMU CPU dropped to zero over two seconds, and host CPU package fell from 77 C to 68 C. Its RAM/QCOW2/Intel VF remain owned, so the paused VM is not a replacement for a clean on-demand stop.
- No boot, GPU binding, VM hardware, packages, resident services or Nano11 changes. See the incident runbook before resuming or restarting, and keep prior unsaved guest work risk explicit.

### Verified Sway rules and synchronized X-Lite workspace references

- Read-only Sway audit: headless `sway -C` and `sway-check` passed with zero failures/warnings; 238 bindings had no identical mode/flag/chord collisions, and all 53 locally referenced helpers existed. Current Sway/chezmoi fragments match; the fullscreen X-Lite Looking Glass client is present on workspace 5 and the browser remains tiled on workspace 2. No compositor, helper, service or VM process was changed by this audit.
- Verified that `docs/system/desktop/sway.md` and `docs/system/SYSTEM_CONTEXT.md` now reflect the concurrent X-Lite workspace-5 update; historical workspace-9 evidence remains historical. The audit itself made no Sway configuration changes, and no commit or push was performed.

### Stabilized existing Windows 10 VM lifecycle and verified Intel D3D/NAT

- Independently verified Windows 10 Intel VF hardware D3D11 creation (8086:A78B, feature level 11.0), guest DNS/IPv4/HTTPS and live 1920x1200 LGMP capture, including after a clean QEMU relaunch; PF remains i915 and NVIDIA/Sway operational. Update endpoint responds, but guest-disabled BITS/wuauserv block Windows Update.
- Added serialized start/stop, isolation/ownership checks before VF rebind, safe TPM PID cleanup, mode validation, transient BASE propagation, runtime-file cleanup and complete HMP response handling. Replaced the failed IDD-only VNC shutdown fallback with tested paced HMP guest shutdown. Concurrent starts reused one PID, invalid mode failed safely, clean stop released resources and offline QCOW2 checks passed.
- A user-requested guest reset cleared repeated input; exact cause and physical keyboard/mouse/clipboard/audio acceptance remain unresolved. Measured IDD CPU about 25% of one vCPU with client / 12.5% without; no UMDF or driver removal. Another host cold boot was not tested. Added read-only JSON verification script; updated owning guide and marked older lab notes historical. Targeted chezmoi application hit a pre-existing duplicate nvim.desktop source; intended files installed directly with source/live parity. No commit/push. See `docs/virtualization/win10-xlite-experiment.md`.

### Fixed recurrent Elden Ring black screen by defaulting frame generation off

- Verified a running, visible, focused Elden Ring fullscreen window remained entirely black (>99.9% black captures) for minutes with the correct RandomizerCrashFix/DelayedModLoader/MapForGoblins profile, CameraFix/Pause loaded, and both FasterRevival and MangoHud absent. ModEngine log and game executable were present; the game ignored standard window close and was terminated individually, without save modifications.
- Controlled relaunch using `ENABLE_LSFG=0` / `DISABLE_LSFGVK=1` rendered changing compositor frames on workspace 4 (about 23% black; average per-channel frame difference 3.187) with identical game mods. LSFG-enabled presentation caused this session's hang, though its lower-level driver/present interaction remains unresolved; earlier 4x successes are historical.
- Normal `eldenring-lsfg` and Alt+G now default to stable no-LSFG; Alt+G retains an explicitly labeled experimental LSFG 4x choice (`ENABLE_LSFG=1`), with the shared LSFG-VK configuration and all mods, saves, Proton prefix, GPU configuration left intact. See `docs/gaming/elden-ring/README.md` and `wayland-troubleshooting-and-fixes.md`.

### Retired Cloudflare WARP startup and added on-demand service audits

- Found `cloudflare-warp-bin 2026.8.2115-1` running `warp-svc.service` continuously despite missing registration. Stopped and disabled system `warp-svc.service`; masked globally enabled user `warp-taskbar.service`. Confirmed both inactive afterward and USB-tethered route intact. The package is still installed: pre-removal Snapper via polkit required authentication, and that attempt was canceled; no package removal claim is made.
- Audited Waydroid (boot disabled, may run when invoked), Nano11/win10lab (transient QEMU), Syncthing (disabled between vault sync windows), and absent Podman/Docker/libvirt daemons. Left current guest sessions and needed Bluetooth, PipeWire, GPU and agent services untouched.
- Added read-only one-shot `system-residency-audit`, `docs/system/service-residency-policy.md` and an `AGENTS.md` check for future optional app/service installations. No watcher, new background daemon or DNS modification.

## 2026-11-06

### Isolated Windows X-Lite Micro10 experimental VM

- Extracted and verified the user-provided Windows X-Lite Micro10 SE archive, retained `/mnt/Games/VirtualMachines/xlite-micro10/media/xlite-micro10-19045.3757.iso` (SHA256 `b413bc20f04f543dbdf0127cf8ea519a65c8ed5e93692cf86334e4f6bd5d9837`), and deleted the source `.7z` as requested. WIM confirms Windows 10 Pro 22H2 build 19045.3757 and verified file data.
- Created a distinct offline QEMU test guest: `dot_local/bin/executable_win10lab` with separate 40 GiB sparse QCOW2, a SeaBIOS/standard VGA recovery display at loopback VNC 5912, `-nic none`, and transient systemd QEMU unit. Windows installed and booted; Task Manager measured **39 processes / 0.6 GiB of 3 GiB guest RAM** before graphics drivers. Saved `clean-xlite-pre-intel-vf` internal QCOW2 snapshot after a clean shutdown and passed `qemu-img check`.
- Probed Intel VF `0000:00:02.1` without changing host PF/NVIDIA or Nano11: attaching at cold boot produced black guest screen; hotplug into a dedicated QEMU PCIe root port **after guest desktop boot** succeeded without losing standard VGA. Prepared separate FAT driver media with known Intel 32.0.101.7092 and matched Looking Glass IDD installers. **Micro10 Intel WDDM/Direct3D and Looking Glass IDD remain unverified**; leave the VF optional and default to virtual VGA. Guest remains network-isolated because third-party ISO creates an empty-password admin.
- Added `docs/virtualization/win10-xlite-experiment.md` and updated system context/subsystem navigation. Left existing Nano11 Windows 11 disk, firmware, TPM, backup and launcher untouched. No commit/push.

### Verified Micro10 Intel driver and Looking Glass IDD capture

- Installed signed Intel `32.0.101.7092` driver-only INF in offline Windows 10, with PCI `8086:A78B` changing from **Code 28 to Code 0** in the guest; no test-signing bypass or host GPU binding changes.
- Installed matching Looking Glass IDD B7-829 with IVSHMEM, applied `ForceIndirectCopy=1` and nominal 1920x1200@165.004 modes, restarted IDD PnP successfully. Linux B7-829 client received actual **1920x1200 BGRA LGMP frames**, LGMP input/clipboard and SPICE audio channels.
- Verified a fresh VFIO-equipped VM cold boot followed by new Looking Glass frames; one client ran 35 seconds to deliberate timeout. Added and validated `win10lab glass` on-demand command and GPU-mode status. **One-command launch from a fully stopped VM** booted Windows 10, survived an initial IDD restart, received 1920x1200 LGMP frames and ran until a deliberate 40-second client timeout with QEMU still running. Three internal Micro10 snapshots are preserved (`clean-xlite-pre-intel-vf`, `intel-7092-code0`, `intel7092-idd-b7-1920x1200`). Default plain `win10lab start` remains no-VF recovery mode; no permanent service or guest networking was added.
- Verified a robust graceful stop path for the stripped guest: ACPI power button was ignored, so `win10lab stop` invoked the new source-managed local VNC keyboard helper to issue Windows `shutdown /s /t 0`, without killing QEMU. The transient unit then exited normally; VNC listener disappeared and `qemu-img check -q` passed. No resident helper or guest network was introduced.
- Fixed invisible Windows 10 application windows in Looking Glass. The guest had two active virtual displays: 1024x768 VGA was Windows primary, while 1920x1200 IDD was secondary. The Windows projection API did not fix the default. Tested a clean restart with `-vga none` only in the VFIO/IDD mode: Windows Settings and Task Manager became visible inside Looking Glass. `win10lab glass` now defaults to IDD-only; normal `win10lab start` keeps the VGA recovery path. No Nano11 changes, host GPU rebinding, networking or idle daemon introduced.
- Still experimental: independent D3D11 creation, actual 165 UPS, audio/input latency, post-driver RAM/process baseline, and sustained unattended stability not tested; some shorter sessions ended with unexplained clean QEMU exits. See `docs/virtualization/win10-xlite-experiment.md`. Nano11 stays unchanged, separate and protected. No commit or push.

### Increased Micro10 to 4 GiB, restored Intel VF after reboot and added outbound NAT

- Updated source-managed `win10lab` and verified the live native QEMU process uses **4096 MiB** and an IPv4 user-mode NAT `e1000e` NIC without port forwards. Windows `ipconfig` showed guest address `10.0.2.15/24` and gateway `10.0.2.2`; independent DNS/HTTPS remained unverified. `WIN10LAB_NETWORK=0` still provides a deliberate offline boot, and a running VM rejects a conflicting requested network mode.
- Found Intel PF `00:02.0` still bound to i915 but `sriov_numvfs=0` after host reboot. Added an isolated and guarded VF recreation/binding helper; verified the Intel VF reappeared as `00:02.1` on `vfio-pci` in singleton IOMMU group 24. Nano11 and host NVIDIA were not touched.
- Guest audit identified Windows `WUDFHost` driver-host CPU as `lgidd.dll` (0.92–2.17 CPU seconds per six seconds) and a nonstandard 130-DPI scale. Preserved UMDF/IDD and 64 MiB KVMFR; did not arbitrarily disable necessary guest services or enlarge the shared buffer. Staged clock-seconds/DPI cleanup PS1 with registry backups, **not confirmed applied**, because guest UI automation was racing another active session. Updated `docs/virtualization/win10-xlite-experiment.md` with detailed all-in-one installer failure/rollback gates. No commit/push.

## 2026-11-05

### Migrated Nano11 from Dockur/Podman to native QEMU/KVM

- Replaced the rootless Dockur wrapper with an **on-demand QEMU 11.1.3/KVM** process in a transient `nano11-qemu.service` (`systemd-run --collect`, running as the regular user). Preserved the existing Intel SR-IOV VF on vfio-pci, 12 vCPUs, 4 GiB guest RAM, the secure OVMF/TPM identity, VirtIO-SCSI disk, **64 MiB KVMFR**, matched Looking Glass IDD/client, SPICE audio, and localhost RDP. The host NVIDIA/Sway display remains untouched.
- Investigated and fixed two migration blockers: Desktop Commander's 1.5 GiB memory cgroup OOM-killed an inherited QEMU; the transient systemd system unit avoids that limit. Missing Arch `qemu-hw-display-virtio-gpu` module made `virtio-vga` segfault; installed the core plugin. Selected non-GL VirtIO VGA fallback to avoid Dockur's known Intel `vulkaninfo` GPU hangs.
- Backed up the **stopped** VM disk plus firmware/TPM state to `/mnt/Games/VirtualMachines/nano11-backup-20261105/` and matched the QCOW2 SHA256. This is a separate copy on the same Games partition, not an off-machine backup.
- Verified shell/ShellCheck, package and source/live parity, clean Windows ACPI shutdown, restart/reuse and an actual **cold start after removing Podman**. The guest responded to RDP on `127.0.0.1:3389` and Looking Glass received genuine **1920x1200 LGMP frames** with LGMP input/clipboard and SPICE audio channel negotiation. No claims about sustained 165 UPS, audible audio or newly measured end-to-end latency.
- After successful migration removed the stopped Dockur container, both unused rootless images (~713 MiB), Podman and its 10 unneeded dependency packages, unused QEMU EGL/GL modules (~106 MiB packages removed overall), stale pause process and remaining container metadata. No container daemon or service is needed for Nano11.
- Reclaimed ~1.6 GiB on the Games partition by deleting only the unattached `shared/intel-driver.img` and SHA256-identical duplicate `shared/gfx.exe`, keeping `shared/gfx_win_101.7092.exe`, audit evidence, installed QCOW2 and backup. The `dockur-nano11/` directory name remains for stable paths; it no longer refers to a runtime dependency.
- Updated chezmoi `executable_nano11`, Windows menu, fish wrapper, desktop entry, `packages/development.txt`, `SYSTEM_CONTEXT.md`, virtualization subsystem map and current [Nano11 native QEMU runbook](../virtualization/windows/nano11-native-qemu.md). Old Dockur documents are marked archival. **No commit or push was made.**

### Restored Ventoy graphical launch under Xwayland

- Ventoy's pkexec-elevated GTK3 process forces X11 while the live Xwayland access list permits only the desktop user. Added on-demand `ventoygui` wrapper to grant `SI:localuser:root` temporarily, run the existing polkit-authenticated `/usr/bin/ventoygui`, and revoke that grant on exit; added a managed user desktop override for reliable Fuzzel launch. No wide-open X permissions or bypass of authentication.
- Confirmed the GUI initialized and enumerated disks, then exited cleanly. The ACL returned to user-only; no USB was attached and no disk was modified. See `docs/system/storage/file-management.md`.

### Completed isolated multi-window utility scratchpad queue

- Replaced the single-window utility scratchpad logic with a marked, ordered queue: `Win+-` toggle/last-viewed, `Win+Shift+-` explicit park, `Win+Ctrl+-` cycle, `Win+Ctrl+Shift+-` Fuzzel selection. `Win+Alt+-` continues to adjust UI scale; existing browser Workspace 2 rules and dedicated terminal/notes/Neovim scratchpads are untouched.
- Verified two live Zenity dialogs park independently, cycle one-at-a-time, restore the last viewed and hide again; the native `scratch-term` kept its original unmarked scratchpad state. No permanent daemon. `sway-check` and validated live reload passed. See `docs/system/desktop/sway.md`.

### Added Bloodborne (bbport Windows port) Proton stack and Alt+G launcher

- Set up Proton runner (`GE-Proton11-7-x86_64`) and dedicated prefix at `~/.local/share/Steam/steamapps/compatdata/bloodborne` for Supermedo's Bloodborne Windows port (`bbport`).
- Configured launcher metadata in `%APPDATA%\bbport-launcher\settings.json` and `bbport.ini` (`upscaler=dlss`, `output_res=1920x1080`, unlocked frame rate, fullscreen, and direct `game_dir` mapping).
- Resolved incomplete archive extraction by merging 481 audio/cutscene/parts files left in PeaZip temporary folder into `Bloodborne/game` and creating `/mnt/Games/NonSteamGames/Bloodborne` symlink.
- Created wrapper script `~/.local/bin/bloodborne-run` (source of truth: `dot_local/bin/executable_bloodborne-run`) managing GPU mode offloading, Sway Workspace 4 auto-focus, and Asus Performance power profile.
- Integrated `Bloodborne (bbport)` and `Bloodborne Settings (GUI)` into `~/.local/bin/rofi-games` (`Alt+G` menu) and documented the subsystem in `docs/gaming/bloodborne-bbport.md`.

### Enforced strict immunity for terminals and Neovim against utility scratchpad

- Hardened `scratch-utility-toggle` with a multi-layered immunity filter: dedicated scratchpads (`Ctrl+space` terminal `scratch-term`, `Win+n` Neovim notes `scratch-notes`, Spotify, Desktop Commander), all Foot terminals, and all Neovim editor instances (checked across `app_id`, `class`, `instance`, and window title patterns) are strictly immune.
- `scratch-utility-toggle` will never hide, summon, or hijack immune windows when toggled via `Win + -`.
- Updated `Win + Shift + -` / `Win + _` to route through `scratch-utility-toggle send`, preventing raw Sway scratchpad movement of immune windows and displaying a notification if an immune window is targeted.
- Verified live: terminal and `scratch-term` remained completely unmoved and hidden in their dedicated slots without interference. `sway-check` passed with 0 errors/warnings.

### Playback-aware Sway idle dimming and screen power

- `keep-awake` now sends dim/DPMS/idle-lock callbacks through on-demand `media-idle-action`, detecting real playback through MPRIS `Playing` and running PipeWire application streams. Audio/video playback defers the 2m dim and 5m power-off (or lock in non-keep-awake mode); once playback ends, deferred actions apply unless input resumed. Virtual DSP sinks do not count as playback.
- Manual `screen-black` keeps its immediate screen-off behavior and cancels pending watchers. No permanent service is introduced. Verified live Brave playback blocks dim and DPMS, watcher cancel/end logic, Sway idle service arguments and script syntax.

### Restored Thunar fullscreen tiling and preserved floating extraction dialogs

- Diagnosed window management behavior where Thunar main windows opened as fixed 1180x720 floating windows centered over background applications instead of taking the full screen workspace.
- Removed forced floating rules for `app_id="(?i)^thunar$"` in `dot_config/sway/config.d/30-window-rules.conf` and `~/.config/sway/config.d/30-window-rules.conf`, restoring default tabbed/tiled fullscreen presentation for main Thunar file manager windows.
- Preserved floating centered presentation for archive extraction and file management dialogs (`peazip`, file progress, rename, preferences, properties, and confirmation prompts).
- Restored `$mod+e` keybinding in `dot_config/sway/config.d/40-keybindings.conf` to launch regular tiled Thunar (`exec thunar ~`).
- Verified via `sway-check` (0 errors, 0 warnings) and reloaded live compositor configuration via `sway-safe-reload`.

### Fixed Thunar breadcrumb button text invisibility under active themes

- Diagnosed invisible text on checked breadcrumb buttons in Thunar's location bar (`ThunarLocationButtons`): `dot_config/theme/templates/gtk.css` assigned `color: {{accent}}` against `background-color: {{one_bg2}}`. In themes where `one_bg2` is mapped to the accent color (such as `windows-dark-mode` where both are `#0078d4`), the foreground matched the background identically, resulting in a solid blue block with illegible text.
- Updated `dot_config/theme/templates/gtk.css` and live `~/.config/theme/templates/gtk.css` to explicitly enforce `color: {{white}}` for `.thunar .location-bar button:checked`, `:active`, and their nested `label` nodes, aligning them with the rest of the file view selection styles.
- Recompiled and applied the theme via `theme-set windows-dark-mode`.
- Verified live across Thunar mount points and subfolders: path buttons render crisp white text over the accent background when active/checked. `sway-check` passed with 0 errors/warnings.

### Restored Elden Ring rendering by synchronizing its parked-mod profile

- Found that `~/.config/eldenring/config_randomizer_stack.toml` and the ModEngine copy still injected the known-incompatible FasterRevival DLL, even though the chezmoi source omitted it. Reapplied only the corrected source profile and matching `mod_loader_config.ini`; ModEngine now injects RandomizerCrashFix, DelayedModLoader and MapForGoblins, while FasterRevival stays installed but parked.
- Verified the regular non-Steam launcher spawned `eldenring.exe` and LSFG 4x/Performance Mode, then rendered distinct changing fullscreen frames while focused on Sway workspace 4. Synced the stale 2x menu/notification labels from their already-correct source. No commits/pushes, unrelated mods or MCP changes.
- Unrelated duplicate `nvim.desktop` source/template blocked `chezmoi apply`; changes were applied directly to the diff-verified Elden Ring targets with temporary backups. This unrelated source collision remains to be addressed separately.

### Fixed Foot terminal link navigation and headless Neovim launches

- Diagnosed link navigation failure when activating Foot URL jump mode (`Alt+o`): `xdg-open` generic handler ignored `Terminal=true` on `nvim.desktop`, causing clicked file links (`file://...`) to spawn headless, windowless Neovim background processes without an allocated TTY.
- Created `~/.local/share/applications/nvim.desktop` (`dot_local/share/applications/nvim.desktop`) with `Exec=footclient nvim %F` and `Terminal=false`, ensuring `xdg-open` immediately routes file opening through a visible Foot client.
- Implemented `foot-url-launch` (`~/.local/bin/foot-url-launch` / `dot_local/bin/executable_foot-url-launch`) to handle URL schemes, query strings, `#L` line numbers, media formats, and code/text editing in `footclient`.
- Updated `dot_config/foot/foot.ini` and `~/.config/foot/foot.ini` to use `launch=foot-url-launch ${url}`.
- Documented in `docs/system/terminal/foot.md`. Verified live: clicking link hints immediately maps a Foot window running Neovim on the target file.

### Resolved GridCraft UI scaling and enabled native Wayland for ArtCraft Suite

- Diagnosed GridCraft bloated UI and blurry rendering: root cause was compounding scale factors from Xwayland fallback (`Xft.dpi: 120` = 1.25x), Sway fractional scaling (1.30x bilinear upscaling), and `~/.config/gridcraft/ui.json` `interfaceScale: 150` (1.50x), multiplying into an effective ~2.44x scale factor where ribbon chrome consumed 530px (leaving only 13 visible rows).
- Set GridCraft `interfaceScale` to `110` (1.1x scaling for comfortable readability while keeping ribbon compact).
- Configured native Wayland backend flags across the ArtCraft Suite (`GRIDCRAFT_WAYLAND=1`, `WORDCRAFT_WAYLAND=1`, `FILMCRAFT_WAYLAND=1`, `PHOTOCRAFT_NATIVE_WAYLAND=1`) in `~/.config/environment.d/40-craft-apps.conf` and `~/.local/bin/sway-run`.
- Added executable wrapper `~/.local/bin/gridcraft` to enforce `GRIDCRAFT_WAYLAND=1` under Wayland sessions.
- Enhanced `craft-scale` (`~/.local/bin/craft-scale`) to support `auto` keyword alongside integer percentages.
- Added comprehensive subsystem architecture and troubleshooting documentation in `docs/system/artcraft-suite.md`.
- Live verified: GridCraft maps as native Wayland `xdg_shell` (`window: null`), ribbon height reduced from 557px to 310px, visible rows expanded from 13 to 39, and rendering is crisp and pixel-perfect at 1920x1200@165Hz. `sway-check` passed with 0 errors/warnings.

## 2026-11-03

### Documented Nano11 known-good recovery procedure

- Added `docs/virtualization/nano11-recovery-runbook.md`, cross-linked from the Nano11 subsystem documentation and system index. It preserves the verified Intel VF/Looking Glass baseline, exact host/guest verification commands, 64 MiB KVMFR and indirect-copy requirements, failure lookup, safe restore sequence, guest session handling, evidence locations, rollback hazards, and outstanding acceptance limits. Documentation only; VM, drivers, Sway, and launchers were not modified.

### Repaired Nano11 Intel VF graphics and native Looking Glass

- Installed and verified signed Windows Intel 32.0.101.7092 on the SR-IOV VF; explicit D3D11 hardware creation identified Intel 8086:A78B. PF/i915 and NVIDIA/Sway bindings were retained.
- Resized KVMFR/QEMU from 32 to 64 MiB after IDD rejected the only native mode; live LGMP video/input/clipboard now work. Intel direct-copy corruption required indirect copy. Recorded real motion around 104-120 UPS, guest key/click acceptance, and Right Ctrl release; sustained 165 UPS and audible audio acceptance remain unverified.
- Added first-frame startup validation/RDP fallback, memlock-safe ACPI shutdown, exact PF DRM selection, workspace-10 launch/menu integration and reproducible guest setup with event-triggered RDP-to-console restoration. Removed only the obsolete driver-image attachment and optional installer extras; retained disks/recovery.
- Validated shell/Sway/desktop configuration, source/live parity, cold VM recreation, simulated failed-client RDP fallback and console return. No Linux reboot or commit/push. Intel Vulkan startup-probe hangs and unrelated broken chezmoi documentation discovery remain documented limitations.

### Nano11 Looking Glass capture and input correction (partial guest-side recovery)

- Verified running Intel SR-IOV VF 0000:00:02.1 attached through vfio-pci; Intel PF/VirtIO rendering and NVIDIA/Sway separation remain intact. Looking Glass B7-829 can connect to SPICE INPUTS/DISPLAY/CURSOR but not to its LGMP host video source; a high client FPS with missing guest UPS must not be treated as 165 Hz guest output.
- Corrected the managed client from invalid input:captureOnStart=yes to spice:captureOnStart=yes plus input:captureOnFocus=yes; restored automatic local redraw targeting instead of forced 165 FPS and disabled debug FPS overlay. Source/live parity and shell syntax passed; retest still found no LGMP producer. nano11 rdp reopened and focused a usable Windows RDP session for recovery. Guest Intel graphics driver and Looking Glass IDD capture remain pending verification. See docs/virtualization/dockur-windows.md.

### Corrected night-light session state and added Yazi shortcut

- `sway-session-save` / `sway-session-restore` now detect applied night-light state from `wl-gammarelay` D-Bus `Temperature` rather than the obsolete `wlsunset` process; 6500 K is off, lower values are on, with the persisted preference as a fallback if D-Bus is unavailable. Live 6500 K (off), simulated on/off/fallback, and source/live parity were verified.
- Added `Super+Shift+E` for on-demand tiled Yazi in a themed Foot client, while preserving `Super+E` as the Thunar scratchpad. Applied only the three affected chezmoi targets; `sway-check` reported zero failures/warnings and `sway-safe-reload` completed. MCP unchanged.

### Minimal Fuzzel process killer menu (`Caps + w`)

- Rebuilt `rofi-pkill` (invoked via `Caps + w` through xremap) from the legacy oversized boxed Rofi UI to a native Wayland layer-shell Fuzzel dmenu interface matching the minimalist aesthetic of the primary app launcher.
- Integrated dynamic Papirus icon resolution via desktop entry indexing and well-known fallback chains (`brave`, `thunar`, `foot`, `freerdp`, `craft-anything`, `windows`/qemu, `codex`, `btop`, `steam`, `vesktop`).
- Replaced noisy metrics (CPU%, RAM%, process count, `[APP]`/`[BG]`, section headers) with clean single-line labels prioritizing active windowed applications (`Application Name — Window Title`), followed by background workloads. Window titles are automatically stripped of redundant browser and brand suffixes.
- Added child process aggregation folding helper/renderer subprocesses into parent application groups. Configured `--override=key-bindings.custom-1=Shift+Delete` (exit code 10) for force `SIGKILL` while retaining standard `Enter` (exit code 0) for polite `SIGTERM`.
- Shielded critical infrastructure: compositor (`sway`), input (`xremap`, `xscroll`), audio DSP (`dusky`, `pipewire`, `wireplumber`), Bluetooth reconnect daemons (`bt-keyboard-reconnect`), clipboard (`cliphist`), package managers (`pacman`, `makepkg`, `paru`), and AI coding agents. Live verified with grim capture, SIGTERM/SIGKILL tests, and `sway-check`.

### Hardened Nano11 Windows menu, RDP resizing, and lifecycle

- Added the `Alt+W` context-aware `rofi-windows` control menu and changed the desktop/Fuzzel entry to `Windows (Nano11)` with the installed Windows distributor icon. The primary menu action tracks runtime state: Start, Open, or Show; Stop, Restart, Web Console, and Status remain available as appropriate.
- Replaced FreeRDP dynamic-resolution updates with a fixed 1920x1200 remote surface plus client-side smart sizing and AVC444. Live small-to-large Sway resize testing repainted the full Windows desktop/taskbar instead of leaving the prior black expansion region; SDL FreeRDP continues to use its OpenGL renderer. Looking Glass was deliberately not added because Nano11 uses VirtIO-GPU/Venus rather than a passed-through guest framebuffer.
- Hardened `nano11 launch` so an existing RDP surface is focused, a closed RDP window is reopened without rebooting Windows, and concurrent RDP starts are serialized. Added a non-inheritable VM lifecycle lock so overlapping Stop/Start operations serialize instead of racing Podman `stopping` state; verified the overlap ends in a healthy running VM with no leaked lock.

### Thunar scratchpad toggle integration and dynamic theme-accent folder icons

- Extended `scratch-toggle` with `files` mode using `thunar --name scratch-files $HOME` and canonical 1400x900 geometry. Bound `$mod+e` to `scratch-toggle files` so pressing the hotkey summons and focuses Thunar when hidden/unfocused and moves it to scratchpad when focused (cleanly yielding focus back to the underlying window). Polite window close (`$mod+q` or `Ctrl+q`) completely terminates the underlying process with zero lingering background daemons.
- Updated `20-thunar-folder-color.py` to recursively scan all icon sizes in `~/.local/share/icons/Gruvbox-Plus-Dark/places/` (`16`, `22`, `24`, `32`, `48`, `scalable`), rewriting hardcoded Gruvbox cream/yellow paths (`class="ColorScheme-Text"`) on folder SVGs to `class="ColorScheme-Highlight"` and synchronizing with `target_accent`. Verified 16px folder icons in compact details view immediately inherited the active theme accent (`#00ccff` in Azure Glow).


### Replaced Dockur Tiny10 with Nano11 native-RDP lab

- Replaced the old Tiny10 runtime with a custom Nano11 25H2 Windows lab under `/mnt/Games/VirtualMachines/dockur-nano11/`, using rootless Podman, KVM, 2 GiB RAM, 4 vCPUs, a 64 GiB QCOW2 disk, and retained custom install media for deterministic cold container recreation.
- Installed and verified the signed Red Hat/QEMU VirtIO GPU driver in Windows (`QEMU VIRTIO GPU`, `oem12.inf`, driver `100.103.104.30200`) while QEMU uses Intel `renderD128` through `egl-headless` + `virtio-vga-gl` with `venus=true`; the RTX 5050 remains host-bound to NVIDIA.
- Enabled loopback-only RDP and promoted `sdl-freerdp3` as the native Sway presentation path with dynamic resolution, clipboard, PulseAudio/PipeWire audio, and redirected `shared/` storage. Raw host VNC publication was removed from the final launcher, and the cold-boot RDP readiness window was expanded for the 2 GiB guest.
- Added the managed `nano11` launcher, desktop/Fuzzel entry, and Fish function; retired the `tiny10` launcher/desktop/runtime after confirming its shared directory was empty. The Nano11 VM remains on-demand with no persistent service.

### Reverted Elden Ring to the verified LSFG 2x baseline

- Reproduced the user-visible failure with the managed 4x profile: a real Sway launch could remain on a persistent fullscreen black surface despite `flow_scale=0.8`, Performance Mode, normal swapchain count, and successful LSFG layer initialization. The earlier 4x success is therefore historical evidence only, not a durable stable baseline.
- Re-tested the same Proton/ModEngine/randomizer stack with MangoHud disabled and the prior 2x profile (`flow_scale=1.0`, `performance_mode=false`, `preserve_swapchain_image_count=false`, vsync pacing). LSFG initialized at 2x; two captures were ~99.98% black during normal startup and the next capture rendered the game. Restored 2x in the managed LSFG template and updated launcher/menu labels accordingly.
- Rejected an NVIDIA-only `VK_DRIVER_FILES` workaround because hiding the Intel ICD prevented ModEngine from reaching `eldenring.exe`. The installed stable `lsfg-vk 2.0.0-1` binary also has no `LSFGVK_GPU` support and rejects the newer `gpu` profile key.

### Stabilized Elden Ring LSFG 4x on the 165Hz panel

- Reproduced the fullscreen black startup surface with the plain 4x Elden Ring LSFG profile, then verified a stable 4x profile using `flow_scale=0.8`, `performance_mode=true`, and `preserve_swapchain_image_count=false` while retaining vsync pacing. Five compositor captures progressed from black/white startup into distinct changing rendered game frames and lsfg-vk reported multiplier 4 with successful half-precision instance initialization.
- Kept MangoHud disabled and the non-Steam randomizer/QoL stack unchanged. The installed lsfg-vk 2.0.0 parser does not support the newer `gpu` profile key, so no unsupported GPU key is persisted.

### Switched Elden Ring LSFG to 4x for the 165 Hz panel

- Changed the managed Elden Ring LSFG-VK profile from multiplier 2 to 4 while keeping `pacing_mode = "vsync"`, `override_present_mode = true`, and the rest of the randomizer/ModEngine stack unchanged. The 60 FPS base can now provide up to 240 generated frame candidates while presentation remains bounded by the 165.004 Hz display. Updated Alt+g/launcher wording to reflect the 4x / 165 Hz target.

### Added randomizer-aware Elden Ring QoL DLL stack

- Added managed `config_randomizer_stack.toml` around the Randomizer v0.12.2 output. Map for Goblins v2.1.6 and Faster Revival v1.0.0 load once as ModEngine external DLLs; DelayedModLoader waits 7 seconds before loading CameraFix and PauseTheGame. The managed EldenModLoader config now has an empty `[loadorder]`, eliminating duplicate DLL injection.
- Map for Goblins uses its native in-game menu and spoiler-free `anonymous_loot=true` while retaining randomizer-aware live loot flags/labels/icons; live verification mapped 7,376 markers. Faster Revival was built from the author's public MSVC-target source and live verification registered its death hooks and observed about a 3.8-second respawn. A real shared-launcher boot retained LSFG 2x and a neutral MangoHud config with the native Steam process absent.
- Transmogrify and Adaptive Bar Scaling were not substituted from mirrors: the former's Windows-oriented dependency failed a conservative Linux clang-cl/MSVC cross-build, and the latter has no verified public source while Nexus binary delivery is authenticated. Glorious Merchant remains intentionally uninstalled.

### Kept Elden Ring launcher fully non-Steam

- Removed the temporary native-Steam auto-start/readiness gate from `eldenring-lsfg`. The non-Steam installation continues to use its dedicated Proton prefix and ModEngine 2 directly; `SteamAppId`/`SteamGameId` and `STEAM_COMPAT_*` are compatibility metadata only and do not cause the Steam desktop client to launch.

### Fixed Elden Ring randomizer startup freeze

- Bisected the non-Steam Elden Ring launcher through vanilla Proton, empty ModEngine 2, randomizer-only, CameraFix/EldenModLoader, MangoHud, and LSFG. MangoHud injection alone reproducibly froze the game on its startup presentation surface; the failing path logged unsupported `VK_PRESENT_MODE_FIFO_RELAXED_KHR`, while randomizer + CameraFix + LSFG 2x rendered normally without MangoHud.
- `eldenring-launch-inner` now writes a neutral Proton `user_settings.py` by default; MangoHud is diagnostic-only via `ELDENRING_MANGOHUD=1`. During diagnosis a temporary native-Steam readiness gate was tested, but it was subsequently removed because this is a non-Steam installation; the current launcher never starts or waits for the native Steam client. Alt+g and the Alt+Space desktop entry continue to converge on the same shared launcher. Final live verification showed changing rendered frames and active RTX 5050/LSFG workload.

### Thunar floating window rules, compact details view, and sidebar theme styling

- Added Sway window rules in `dot_config/sway/config.d/30-window-rules.conf` ensuring Thunar (`app_id="(?i)^thunar$"`) always opens as a centered floating window (`floating enable, resize set 1400 900, move position center, focus`), preventing instances from being swallowed into tabbed layout containers (such as Workspace 2 with Brave).
- Corrected `dot_config/theme/templates/gtk.css` sidebar styling so unselected shortcut items use standard foreground color (`{{white}}`) instead of forcing `color: {{accent}}` across the entire treeview. Configured distinct rounded pill highlights (`{{one_bg2}}`) for selected sidebar and file list rows, and added styling for breadcrumb path buttons.
- Declared managed Thunar configuration in `dot_config/xfce4/xfconf/xfce-perchannel-xml/thunar.xml` and applied xfconf properties: set details view zoom level to `THUNAR_ZOOM_LEVEL_25_PERCENT` (16px compact icons matching GTK file choosers), visible columns to `Name, Size, Type, Date Modified`, location bar to `ThunarLocationButtons`, removed tab and split-view creation buttons from the toolbar, and disabled session tab restoration (`last-restore-tabs = false`).


### Added native Wayland RDP presentation for Dockur Tiny10

- Extended the managed `tiny10` launcher so `launch` prefers `wlfreerdp3` and opens Tiny10 as a normal Sway/Wayland window with dynamic resolution, clipboard, PipeWire-compatible audio, and the host `shared/` directory redirected into Windows; `tiny10 rdp` explicitly requests native RDP and `tiny10 open` remains the browser-console fallback.
- RDP credentials stay outside chezmoi in GNOME Keyring and are supplied to FreeRDP through `/args-from:stdin`, keeping the password out of argv/process listings. `freerdp` is now declared in `packages/development.txt`; the current remote command guard blocked the privileged package install in this session, so the live launcher safely retains the web fallback until normal package reconciliation installs it.

### Scoped wallpaper cycling for shared Omarchy monorepos

- Fixed `Win + Shift + W` / `Alt + Shift + W` cycling for official built-ins such as `omarchy-everforest`. Discovery version 2 treated the shared `omacom/omarchy` repository as one wallpaper source and had cached 98 backgrounds from many sibling themes under Everforest. Discovery version 3 derives canonical wallpaper roots from each theme's recorded candidates and applies that scope to both remote discovery and local cached cycling.
- Repaired the live Everforest cache to exactly its two declared backgrounds (`themes/everforest/backgrounds/1-tree-tops.webp` and `omarchy.webp`). Verified three consecutive `theme-wallpaper next` operations stayed inside that two-file set at roughly 99-107 ms per cycle; cached cycling is local and does not wait for repository repair.

### KeePassXC + Syncthing password-manager baseline

- Installed `keepassxc 2.8.0-3.1` and `syncthing 2.1.7-1.1` from the CachyOS x86-64-v3 repositories; package transaction snapshots were created by snap-pac and a separate pre-change root Snapper snapshot was taken first.
- Created `~/Sync/KeePass/` as Syncthing folder `keepass-vault` in send/receive mode with filesystem watching and simple versioning retaining 10 historical copies. Syncthing was then moved to the workstation's preferred on-demand model: `syncthing.service` is disabled from persistent startup and `keepassxc-sync` opens bounded pre/post sync windows around KeePassXC use.
- Enabled KeePassXC browser integration and installed the local Brave native-messaging host pointing to `/usr/bin/keepassxc-proxy`. The browser extension itself remains subject to Brave's normal installation confirmation, and no vault/master password or other secret was handled by automation.
- Added `keepassxc`/`syncthing` to the declarative package manifest, service reconciliation that keeps Syncthing disabled at boot, a managed `keepassxc-sync` wrapper plus user desktop entry, and `run_onchange_linux-30-setup-keepass-sync.sh.tmpl` to recreate the directory, browser integration/native host, and Syncthing folder/versioning on a fresh apply; documented the Linux/Android KeePassXC + KeePassDX + on-demand Syncthing architecture in `docs/system/authentication/password-manager.md`.

### Reduced theme-picker and theme-switch latency

- Made `rofi-theme` cache-first: `theme-sync` now writes `~/.cache/theme/picker-index.json`, normal picker startup reads that compact 327-row index, and existing cache is shown without source-tree freshness scans or synchronous `theme-sync`; Ctrl+R remains the explicit refresh. Measured script-mode startup dropped to about 25-42 ms typical with a 30 ms median in the verification sample.
- Removed the redundant `50-ui-chrome` theme hook because `theme-set` already preserves ui-sync-owned Mako/Swaybar/GTK geometry during rendering. Private `.next/` staging no longer fsyncs temporary files, direct named applies avoid enumerating the whole theme catalog, no-op applies skip `/proc` and GTK/Thunar work, and a missing live Neovim no longer triggers a headless Base46 compile because Neovim startup already repairs a stale marker. Same-theme applies measured about 58-70 ms.
- Mako/Dunst/Yazi reload-current-config commands now run as safe detached one-shots after atomic promotion, while explicit Sway/GTK/wallpaper values stay ordered. The expensive Gruvbox folder-icon recolor, previously measured at ~332 ms while scanning thousands of SVGs, now runs in a separately locked/stale-guarded one-shot worker and rewrites only changed SVGs. A rapid Blackgold -> Cobalt2 -> Blackgold verification completed the core theme transaction in about 84 ms each direction and the folder accent converged to the final active theme.

### Consolidated Waydroid technical documentation and integration

- Consolidated Waydroid documentation into `docs/virtualization/waydroid/waydroid.md`, replacing `docs/virtualization/waydroid-google-photos-unlimited.md` with neutral, technical specifications and removing all promotional phrasing.
- Documented the five-layer Google Photos Pixel XL backup tier spoofing architecture (`Photos.apk` early boot bind-mount, `system.prop` Pixel XL identity injection, `pixel_2016_exclusive.xml` feature injection, and `gphotos-detach` package protection).
- Documented container storage permission fix (`setfacl` recursive POSIX ACLs on `/sdcard/` media mapping) and desktop integration (`waydroid-apk-install` double-click installer, MIME association, and Thunar custom action).
- Updated cross-references in `docs/system/SUBSYSTEM_MAP.md` and `docs/virtualization/waydroid/waydroid-guide.md`.

### Ported authored Omarchy terminal palettes to Foot

- Made Foot the primary authored-terminal adapter for Omarchy themes that ship `alacritty.toml` and/or `kitty.conf`. `theme-set` now maps repository background/foreground, cursor, selection, URL color where available, and ANSI 0-15 into `foot-colors.ini` with precedence Alacritty -> Kitty missing-role fallback -> normalized generated palette; Foot fonts, sizing, padding, keybindings, and client/server behavior remain unchanged.
- Updated live Foot hot reload to send the same translated palette through targeted OSC 10/11/12/17/19 and OSC 4 updates, so already-open Foot windows and newly launched `footclient` windows agree. Verified Cobalt2 against its authored terminal palette and a synthetic Kitty-only profile, then restored the pre-test Blackgold theme and wallpaper.

### Added rootless Dockur Tiny10 with Intel VirtIO-GPU acceleration

- Installed rootless `podman` (Snapper package transaction snapshots 293/294) and added it to `packages/development.txt`; no Docker daemon or persistent container service was introduced.
- Added managed `tiny10` launcher plus desktop/Fuzzel entry. Persistent guest storage lives under `/mnt/Games/VirtualMachines/dockur-tiny10/`, ports 8006/3389 are localhost-only, and the container is started/stopped on demand.
- Configured Dockur `VERSION=tiny10` with KVM, 4 GiB RAM, 6 vCPUs, 64 GiB QCOW2, and `GPU=Y` on the dynamically discovered Intel DRM device. Verified live QEMU uses `egl-headless` + `virtio-vga-gl` with `blob=true,venus=true` and holds Intel render-node FDs while the RTX 5050 remains host-bound to NVIDIA.
- Hardened `tiny10 stop` for rootless Podman by signalling Dockur's `/run/entry.sh` Bash directly so its ACPI trap owns guest shutdown instead of relying on PID-1 forwarding through Tini. Fixed the managed PID lookup to consume the full `podman top` stream; the previous early `awk exit` combined with `pipefail` produced SIGPIPE and aborted the launcher before shutdown.
- Final cold-cycle validation passed: managed stop completed in 8 seconds with no forced fallback; the next start reached guest RDP in 9 seconds, preserved the same QCOW2 inode and `windows.boot`, did not recreate installation media, booted only from `data.qcow2`, restored the web console, and restored Intel Venus acceleration with 10 render-node FDs.

## 2026-11-02

### Dynamic Thunar sidebar theme reload and floating window rule

- Fixed Thunar sidebar staying stuck on old theme colors: updated `dot_local/bin/executable_theme-set` to perform an instantaneous (28 ms) GSettings `gtk-theme` toggle and background Thunar daemon refresh on every theme switch. This forces GTK3/GTK4 to reload style contexts and re-parse `~/.config/gtk-3.0/gtk.css` dynamically across all dark and light themes.
- Enforced floating window behavior for Thunar in `dot_config/sway/config.d/30-window-rules.conf` (`for_window [app_id="(?i)^thunar$"] floating enable, resize set 1400 900, move position center`). Prevents Thunar from being swallowed as a tab alongside Brave on Workspace 2, eliminating top tab bars and keeping single-window workspaces edge-to-edge.

### Preserved original Omarchy per-app theme intent

- Added author-app-profile precedence to the theme engine. Omarchy imports now preserve safe structured colors from app-specific repository files and use them ahead of synthesized fallback for Alacritty, Kitty, btop, Cava, and Mako; fonts, geometry, keybindings, commands, compositor configuration, arbitrary CSS behavior, and upstream Lua execution remain locally controlled/ignored. btop keeps the workstation `main_bg=""` invariant even when the author specifies a solid background.
- Added the daemonless `theme-upstream-apps` compatibility hydrator for older imports. Version-3 profiles use a blobless Git tree and only selected small text blobs, cache under `~/.local/share/theme/upstream-apps/`, and reapply through serialized `theme-set` only if the theme is still active. Live tests verified Cobalt2's original btop gradients/terminal colors, Aetheria's original 8-color Cava gradient and Mako colors, and a legacy All Hallows Eve switch at about 463 ms while profile hydration completed afterward.

### Enabled large Fuzzel selected-app icon preview

- Kept the compact `Alt + Space` launcher geometry and scale-derived row icons, but changed `image-size-ratio` from `0` to `0.58` so Fuzzel shows its native large selected-application preview when the result set narrows to a few entries.
- Verified the generated `GitHub Profile: kmanisk` desktop entry already resolves to the managed `github.svg`, allowing the GitHub logo to appear in both the row and large preview without adding another launcher path.

### Scaled Thunar and GTK dialog font size in ui-metrics

- Increased `GTK_FONT` from `13` to `20` in `dot_config/ui-metrics.conf` and `~/.config/ui-metrics.conf`.
- At the active Sway output scale of 1.30, `ui-sync` derives `font-size: 15.4pt` (up from `10.0pt`) for `.thunar, window.thunar, filechooser, window.dialog` in `~/.local/state/theme/gtk.css`.
- Reset Thunar details view zoom from `THUNAR_ZOOM_LEVEL_250_PERCENT` (which had bloated folder icons to compensate for tiny text) to `THUNAR_ZOOM_LEVEL_50_PERCENT` for clean, proportional file lists and sidebar navigation.

### Restored complete Omarchy repository wallpaper sets

- Added lazy repository re-discovery for legacy wallpaper caches created under the retired five-image cap. `theme-wallpaper hydrate` now uses a blobless Git tree scan to recover the complete conventional wallpaper set, stamps the cache manifest with discovery version 2, reuses already-cached matching files, and downloads only newly discovered images. `theme-set` queues this repair in the existing detached hydration worker even when an old cached wallpaper is already usable, so theme switching remains nonblocking.
- Fixed wallpaper discovery so miscellaneous fallback images are used only when a repository has no conventional wallpaper path. This prevents support assets such as Bellerophon's `unlock.png` from being mixed into its official wallpaper rotation; Bellerophon now exposes exactly its 16 `backgrounds/` images. Live repair also expanded legacy `blackgold` from 5 cached candidates to 14 repository wallpapers while leaving the active theme untouched by the repair itself.

### Replaced Katana reconnect Python daemon with native sd-bus helper

- Reimplemented `bt-keyboard-reconnect.service` as native C using `sd-bus`/`sd-event`, with managed source at `~/.local/bin/bt-keyboard-reconnect.c`. The lightweight `~/.local/bin/bt-keyboard-reconnect` launcher hashes the source, recompiles only when needed into `~/.cache/bt-keyboard-reconnect/`, and then `exec`s the native binary; the service no longer loads Python, PyGObject, or GLib. The service reconciliation hook now explicitly restores `bt-keyboard-reconnect.service` on rebuilds instead of carrying the retired `bt-autoconnect.service` entry.
- Preserved the BlueZ event contract and 2/5/10/30/60 s async reconnect backoff, adapter/resume handling, bounded logging, and xremap attachment verification. The native helper also subscribes to login1's real session `Unlock` signal and restarts a missing xremap attachment through user systemd D-Bus instead of spawning `systemctl`.
- Measured the old Python daemon at 29.2 MiB RSS / 16.2 MiB PSS and the settled native daemon at about 3.5 MiB RSS / 0.4 MiB PSS, dormant in `do_epoll_wait` at 0.0% CPU. A forced Katana disconnect was automatically reconnected through the daemon's 2 s timer, and a separate stopped-xremap test was recovered and reattached successfully.

### Trimmed gvfs-gphoto2 camera monitor

- Removed `gvfs-gphoto2` and its orphan dependency `libgphoto2` (9.55 MiB total disk savings) after service audit verified zero PTP/digital camera usage.
- Removed `gvfs-gphoto2` from declarative package manifest `packages/linux-core.txt`.
- Retained `gvfs-mtp` and `gvfs-udisks2-volume-monitor` to preserve full Android phone file transfer and external USB drive management in Thunar.

### Simplified wallpaper success notification

- Kept wallpaper application behavior unchanged, but simplified the normal `wset` success toast to `Wallpaper changed`; filenames, extensions such as `.webp`, and render mode such as `fill` are no longer shown during theme/wallpaper changes. Automatic first-use hydration no longer emits a fetch-progress toast; manual fetches and actionable failures remain diagnostic.


### Instant theme-picker dismissal and asynchronous wallpaper hydration

- Removed Rofi from the theme-application critical path: Enter now validates the selected compiled ID, closes the picker immediately, and runs the existing serialized/validated `theme-set` transaction in a detached one-shot worker. Apply failures are reported through desktop notification and `~/.local/state/theme/last-picker-apply.log`; a latest-request token drops stale not-yet-started workers so rapid menu selections are last-choice-wins, while the mutation lock, staged validation, transactional promotion, and ordered application reloads remain unchanged.
- Removed first-use network I/O from `theme-set`. Missing resolved Omarchy wallpaper bytes now use the theme solid background immediately while a deduplicated `theme-wallpaper hydrate <theme>` worker downloads only that donor repository outside the global theme lock; final wallpaper application takes the lock and re-checks active theme identity so stale downloads cannot overwrite newer selections. Live verification measured picker dispatch at about 43 ms, uncached theme transactions at roughly 0.5-0.6 s, successful background wallpaper application after the transaction, and a rapid-switch stale-fetch guard pass.


### Restored Katana S K2 Bluetooth keyboard auto-reconnect daemon

- Diagnosed Katana S K2 (`CC:04:2E:90:66:02`) blinking in pairing mode after sleep. BlueZ's native `ReconnectAttempts=7` expires after 127 seconds of device idle sleep, causing BlueZ to drop the peripheral from kernel LE connection attempts and leaving wake advertisements unhandled.
- Restored and hardened `bt-keyboard-reconnect.service` and `~/.local/bin/bt-keyboard-reconnect` (`dot_config/systemd/user/bt-keyboard-reconnect.service`, `dot_local/bin/executable_bt-keyboard-reconnect`). The event-driven Python D-Bus daemon monitors device properties and resumes/unlocks, re-arms connection backoff without busy-polling, and gracefully ignores in-progress connects. Verified live: Katana automatically reconnected upon wake and xremap layer bindings were verified intact.
- Removed the problematic `timeout 6` wrapper from `~/.local/bin/bt-katana` (`dot_local/bin/executable_bt-katana`) to prevent premature client termination leaving pending HCI connection requests in the kernel (`br-connection-busy`).

### Artistic semantic Omarchy donors for non-Omarchy palettes

- Added `~/.config/theme/wallpaper-preferences.json` plus semantic donor scoring in `theme_engine.wallpaper_policy`: exact/alias/identity resolution remains first, then unmatched palettes are classified into artistic oil/illustration, light artistic, natural art, terminal technical, blueprint technical, or synth technical and matched only to repository-backed Omarchy wallpaper sets. Ranking preserves theme polarity and scores accent/background/Base16 color compatibility; the selected palette itself is never replaced.
- The 327-theme fleet now resolves as 248 own Omarchy repositories, 11 exact/alias identity donors, and 68 semantic donors with zero solid fallbacks or invalid wallpaper sources. Representative mappings include `aquarium -> evergarden`, `obsidian-ember -> van-gogh`, `starlight -> the-odyssey`, `omarchy-osaka-jade -> forest-green`, and `github_dark -> circuit-horizon`.
- Live Sway verification applied `aquarium` from `upstream/evergarden/` and `github_dark` from `upstream/circuit-horizon/`, then restored the pre-test `windows-dark-mode` theme and its selected blueprint wallpaper. Generic Wallhaven mappings remain runtime-disabled.

### Prevented nested container titlebars and accidental split hazard on Workspace 2

- Removed the legacy `bindsym $mod+Shift+b split h` binding adjacent to `$mod+b` (browser launcher) in `dot_config/sway/config.d/40-keybindings.conf`. Fat-fingering Shift while launching or focusing Brave Origin previously created horizontal split containers inside tabbed workspaces, leaving persistent `H[T[brave-origin]]` titlebars that bypassed `hide_edge_borders --i3 smart`.
- Hardened `~/.local/bin/smart-layout-toggle` (`dot_local/bin/executable_smart-layout-toggle`) to directly toggle the shared parent container's layout between `splith` and `tabbed` without wrapping windows in inner split containers, using marks, or invoking `focus parent`. Added single-child container flattening so orphaned split wrappers are cleaned automatically, ensuring single-window workspaces stay edge-to-edge with 0 titlebars.
- Flattened the live Workspace 2 container tree back to a clean single tabbed container and verified `sway-check` passed with 0 failures and 0 warnings.

### Waydroid APK double-click association and host media ACLs

- Added `waydroid-apk-install` and `waydroid-apk-install.desktop`, binding `application/vnd.android.package-archive` to Waydroid across the desktop environment and registering an "Install in Waydroid" action in Thunar. Double-clicking any `.apk` file now installs it directly into Waydroid with desktop notifications instead of opening PeaZip.
- Granted host user POSIX ACLs (`setfacl -R -m u:onyx:rwx,d:u:onyx:rwx`) on `~/.local/share/waydroid/data/media`, resolving permission denied errors (`os error 13`) in Yazi and Thunar while preserving internal Android `1023:1023` `media_rw` ownership.
- Hardened Pixel XL spoofing in the `gphotos-unlimited` Magisk module: moved `Photos.apk` bind-mounting into early `post-fs-data`, injected `Pixel XL` / `marlin` identity into `system.prop`, declared `NEXUS_PRELOAD` in `pixel_2016_exclusive.xml`, and added an automatic service-completion force-stop. Verified persistent unlimited tier badge across cold restarts.

### Removed generic wallpapers from non-Omarchy runtime themes

- Replaced non-Omarchy Wallhaven/runtime matching with strict Omarchy wallpaper donors: exact normalized name/display matches resolve automatically, while `~/.config/theme/wallpaper-aliases.json` records known family-name differences. The active palette is never replaced; only the wallpaper source is borrowed. Base46 `gruvchad` and `gruvbox_light` now use the five official `omarchy-gruvbox` backgrounds.
- Unmatched palettes such as `aquarium` now fall back to their own Sway `solid_color` background instead of a generic image. The historical 63-asset/327-mapping shared library remains for explicit maintenance/audit only and is ignored by `theme-set`/`theme-wallpaper`. Also removed the stale eight-file fallback slice in `theme-set`, preserving uncapped repository wallpaper sets end to end.

### Repaired user-level rclone credential ownership

- Fixed `~/.config/rclone/rclone.conf` from `root:onyx` to `onyx:onyx` while preserving mode `0600`, restoring normal user-level rclone access without changing credential contents.
- Verified `rclone listremotes` sees `gdrive:` and a live `rclone lsd gdrive:` succeeds against the existing five-category Drive layout.

### Waydroid restart controls in launcher menu and Fish

- Added `waydroid-restart`, which reuses the existing `waydroid-stop` and `waydroid-launcher` lifecycle helpers so recovery performs a full clean container/session restart without duplicating NVIDIA-mode or on-demand service logic. Added a standalone `Restart Waydroid` desktop entry plus a Restart action on the main Waydroid entry, and Fish aliases `wd`, `wds`, and `wdr` for launch/stop/restart.
- Validated Bash/Fish syntax and desktop entries, applied the source through chezmoi, and live-tested `wdr`: Waydroid returned RUNNING and recreated a visible, focused Sway `app_id=Waydroid` surface with a new PID.

### Removed duplicate repository upgrade from `uall`

- Corrected `uall` so phase 1 remains the single official-repository `pacman -Syu` pass and phase 2 uses `paru -Sua` for AUR-only upgrades. This removes the previous duplicate repository synchronization/upgrade pass and repeated warning output.
- Synchronized `binutils` and `xz` to the higher-priority `cachyos-v3` repository with `pacman -Suu`: `binutils 2.47-4 -> 2.47-2` and `xz 5.8.4-1 -> 5.8.3-1`. Snapper created pre/post snapshots 254/255; a follow-up `pacman -Su` dry check and `paru -Sua --print` were clean.

### Waydroid overlay root with Kitsune/Magisk

- Installed Kitsune/Magisk root through WaydroidSU into Waydroid's existing system overlay only; the base `system.img`, NVIDIA `vendor.img`, `nvidia-prolapse` configuration, GAPPS image, and Houdini overlay were preserved. A pre-root rollback archive with overlay/config/image hashes is retained at `~/waydroid-backup-pre-magisk-20261102/`.
- Verified a clean cold boot after setup: five consecutive Waydroid app-bridge probes passed, `Kitsune Mask` (`io.github.huskydg.magisk`) is installed, host-visible `magiskd` is running, Android reports boot complete, Play Store remains installed, Houdini still exposes ARM64/ARM32 translation, network and `audio.primary.waydroid.so` are healthy, and SurfaceFlinger remains ANGLE on NVIDIA Vulkan/NVK. ADB-shell `su` is intentionally denied until explicitly granted by Kitsune superuser policy.

## 2026-11-01

### Repository-authoritative Omarchy wallpapers

- Changed theme wallpaper precedence so GitHub-backed Omarchy community themes and official built-ins use only images shipped by their own repository; legacy/global Wallhaven mappings can no longer override those themes. Non-Omarchy themes may still use explicit matched-library assets, and a theme with no valid image falls back to its own solid palette background instead of inheriting a stale wallpaper.
- Expanded repository discovery to prefer `backgrounds/` / `wallpapers/` / `bg/` and then non-UI images elsewhere, removed the numeric wallpaper-count cap for Omarchy repositories, and made import/update preserve every relevant discovered repository image under `~/.local/share/theme/wallpapers/upstream/<theme>/` before deleting the clone. Older imports hydrate only their exact recorded repository candidates on first use; refreshing an import expands that metadata with the uncapped discovery rule.
- Refreshed `windows-dark-mode` from `OldJobobo/omarchy-windows-dark-mode-theme`: all 6/6 backgrounds are local and live cycling stays inside `upstream/windows-dark-mode/`; an uncached Alberta import independently fetched exactly its four repository backgrounds. Added `Ctrl + Shift + M` as an alias for the existing `Alt + Shift + M` theme picker.

### Fixed NvChad light themes rendering over a dark transparent surface

- Diagnosed `venice-from-above` with the correct light Base46 palette (`#f5f2e9`) and active theme state, while live Neovim `Normal` had no background because Base46 transparency was unconditional; fresh Neovim startup also forced `vim.o.background = "dark"` after loading the light cache.
- Made NvChad presentation theme-polarity-aware: light themes are opaque, dark themes retain transparency, `theme-set` carries that setting through live RPC/headless cache refresh, and `lua/options.lua` no longer overrides Base46's theme-owned `background`. Live and fresh-start verification both resolve Venice to `Normal bg=#f5f2e9`.

### Restored Steam CEF hardware acceleration on NVIDIA/Wayland

- Diagnosed the Steam `Loading user data...` stall as software-rendered CEF rather than disk, memory, download, or network pressure: `GPUAccelWebViewsV3=0` plus the legacy launcher flags `-cef-disable-gpu -cef-disable-gpu-compositing` left two `steamwebhelper` processes near one full CPU core each.
- Set Steam's application-owned `GPUAccelWebViewsV3` preference to `1` and changed the managed wrapper so hardware CEF is the default; `STEAM_CEF_SOFTWARE=1` remains an explicit emergency fallback. A controlled restart reported NVIDIA ANGLE with GPU compositing, rasterization, video decode, and WebGL enabled; the busiest startup webhelper fell to roughly 16% CPU and settled to low single-digit CPU instead of the prior sustained full-core load. See `docs/gaming/steam/steam-client.md`.

### Prevented Brave from drifting into floating mode on workspace 2

- Added explicit `tiling_drag disable` while keeping `floating_modifier $mod normal` for already-floating utility windows. Sway 1.12 enables tiled-container dragging by default; the live affected `brave-origin` window was confirmed as `floating: user_on`, which occurs after the one-shot browser `for_window ... floating disable` rule and therefore survives it.
- Retiled the current Brave window, reloaded through `sway-safe-reload`, and verified the browser is back in the ws2 tabbed tiled layer (`floating: auto_off`) with no ws2 floating nodes. `sway-check` passed with 0 failures and 0 warnings.

### Theme palette, wallpaper matching, and hot-reload hardening

- Hardened `theme-set` with read-only `--check` / `--check-all` preflight, post-Base30 contrast enforcement, unresolved-template rejection, fsynced/change-aware writes, transactional rollback on promotion failure, and preservation of the Mako/Swaybar/GTK geometry owned by `ui-sync`. Generated consumers now hot-reload only when their target changes; a verified same-theme reapply changed no theme-state, Neovim-marker, or wallpaper mtimes.
- Reworked centralized wallpaper assignment to profile the actual local image pixels instead of trusting Wallhaven bucket metadata as the match authority. The best-scoring visual match remains first and alternatives are reuse-balanced; all 327 themes pass audit, all 63 curated assets are used, 48 are first choices somewhere, and maximum all-slot reuse is 35. No network fetch or asset replacement was needed for the remap.
- Verified live dark -> light -> original switching (`gruvchad` -> `github_light` -> `apollo-after-dark`) with two Neovim instances plus Foot, Fuzzel, Mako, Sway IPC, wallpaper persistence, and output scale 1.30 intact. Apollo now selects `wallhaven-r25x6m.webp` and its remembered wallpaper state matches the applied file.
- Hardened `rofi-theme`: stale cache synchronization is completed before the 327 rows are exposed, Enter preflights and synchronously applies the exact selected ID, failures stay visible with captured diagnostics, and Ctrl+R reports the real sync result instead of always claiming success. Binary-safe script-mode tests verified exactly 327 unique rows, successful same-theme no-op apply, invalid-theme error retention, and sync result handling.

### Fullscreen screenshots no longer enter the screenshot buffer

- `Caps+Space` still launches `screenshot-fullscreen`, saves the capture to the normal screenshot directory (or `Screenshots/Gaming`), and copies it to the clipboard. It does not enqueue by default; enqueueing occurs only while explicit screenshot buffer mode is enabled with `Caps+Shift+Space`.
- With buffer mode OFF the success notification is `Screenshot Done`; with buffer mode ON it becomes `Screenshot Buffered` and reports the queue count. Existing queued files are not deleted.

### Compacted Ctrl+Space scratch terminal and notification/OSD chrome

- Reduced the dedicated `scratch-term` Foot override from 16.5 pt to 16 pt; notes/DC scratchpads and the global Foot font are unchanged.
- Reduced Mako base chrome in `ui-metrics.conf` from font/padding/margin/width/radius `17/10/10/500/8` to `15/8/8/440/6`; `ui-sync` continues deriving scale-correct live values, so brightness, volume, night-light, and ordinary notifications all become slightly smaller without changing the compositor scale.

### Caps+Shift+Space controls explicit screenshot buffer mode

- `CapsLock-Shift-Space` now toggles `screenshot-buffer toggle` instead of opening the picker. `CapsLock-Space` remains the normal fullscreen screenshot action and CapsLock tap remains `Esc`.
- With buffer mode OFF, `Caps+Space` saves and copies normally with `Screenshot Done`; with buffer mode ON, the same fullscreen capture is additionally queued and reports `Screenshot Buffered`. No other xremap mappings were changed.

### Removed redundant Bluetooth keyboard reconnect daemon

- Removed the resident `bt-keyboard-reconnect.service` and Python helper after live verification showed BlueZ already owns Katana S K2 BLE HID reconnect (`ReconnectUUIDs`, retry backoff, trusted/bonded/wake-enabled device) and the custom daemon could collide with pending BlueZ connects. The keyboard remained connected after retirement; `xremap --watch=config,device` and the existing udev keyboard rule own attachment.
- Kept `bt-katana` as a one-shot manual/login/resume fallback but removed its redundant xremap restarts. This removes roughly 13 MiB PSS of resident Python memory and periodic retry wakeups without removing Bluetooth functionality.

### Waydroid protected-media diagnosis and on-demand shutdown

- Verified the post-migration Waydroid audio bridge itself is intact: `audio.primary.waydroid.so` uses the correctly mounted host Pulse socket, Android media volume is nonzero, and the host PipeWire/DAX audit remains clean. The current Android image ships ClearKey DRM only and no Widevine CDM/plugin, explaining JioHotstar protected-video black/silent playback without implicating the host DSP stack.
- Added `waydroid-stop`, a separate Fuzzel `Stop Waydroid` entry, and the desktop Stop action. The helper stops the Android session and legacy Venus service, then `disable --now`s `waydroid-container.service`; the NVIDIA setup-created boot enablement was removed so Waydroid is on-demand only. A compositor close-event guard was tested and rejected because Android activity transitions can destroy/recreate the Waydroid surface and cause false shutdowns.

### Waydroid 0.2 migration completed and launcher readiness

- Completed the `waydroid-nvidia-bin 0.2.0-1` migration with `nvidia-prolapse`, `nvidia_native_gl=off`, and the v0.2.0 vendor image. The package release gate passed all 22 Android/Android32 cases plus media checks on NVIDIA module `615.78.08`; live Android is boot-complete and SurfaceFlinger reports ANGLE on NVIDIA Vulkan/NVK.
- Hardened `waydroid-launcher` against the cold-start race where Waydroid reports `Session: RUNNING` before the client bridge is available: it now waits for `waydroid app list` to succeed before opening the UI/app. The user `Waydroid.desktop` entry used by Alt+Space Fuzzel now calls `waydroid-launcher` through the verified Sway PATH instead of a hardcoded home path. Bash syntax, desktop-file validation, source/live parity, client-bridge readiness, and the running Waydroid session were verified.

### Fish clipboard file arguments

- Extended the lazy-loaded Fish `clip` function so `clip file`, `clip file1 file2`, and glob-expanded groups such as `clip *.rs` copy regular-file contents to the Wayland clipboard; literal arguments and `<command> | clip` retain their previous behavior.
- Verified Fish syntax and all three input modes with an isolated fake `wl-copy`, leaving the real clipboard untouched; chezmoi source and live function are identical after targeted apply.

### Removed stale Dark Souls III launcher entries

- The Dark Souls III game directory is absent. Removed the four local XDG/chezmoi menu entries for the game, randomizer, CYCLES installer, and ME3 manager so Fuzzel no longer lists an uninstalled title; historical game documentation and helper scripts remain for reference.

### Centralized curated wallpaper library for every theme

- Added `theme-wallpaper-library` and moved theme wallpaper storage to `~/.local/share/theme/wallpapers/`: shared curated assets in `assets/`, preserved Omarchy/repository fallbacks in `upstream/`, and a chezmoi-managed provenance/mapping manifest. The former `~/.cache/theme/wallpapers/` cache was hash-verified, consolidated into the central root, and removed without losing unique files.
- Mapped all 327 exposed themes to three palette-matched choices while storing only 63 unique curated assets. Automated selection uses Wallhaven General/SFW 16:9 or 16:10 sources of at least 1920x1200, an explicit AI metadata/source denylist, and a conservative pre-2022 upload cutoff; local files are WebP quality 92 with no upscaling and a 2560x1600 ceiling. Metadata/date filtering is treated as conservative provenance evidence rather than proof of authorship. Added `imagemagick` to `packages/sway.txt` so a rebuild has the required `magick` normalization tool.
- `theme-set` remains network-free and now prefers the centralized curated mapping; `theme-wallpaper` cycles local mapped assets and retains `upstream/` as compatibility fallback. Verified library audit: 327/327 themes, 63/63 local curated assets, three choices per theme, selected uploads from 2014-2021 only, local dimensions from 1920x1200 through 2560x1600.
- Verified live Sway cycling on `waffle-cat`: `next` applied curated slot 2/3 and `set 1` returned to slot 1/3 with successful compositor IPC. `~/.config/current_wallpaper` points into the centralized `assets/` tree and the obsolete cache path is not recreated.

### Alt+Space launcher proportions and cursor sizing

- Kept the native Fuzzel `Alt + Space` launcher at its original compact `width=36`, `lines=10` proportions while setting `image-size-ratio=0` so the separate oversized selected-app preview is gone. Added `FUZZEL_LINE_HEIGHT=26` to the central UI metrics so `ui-sync` generates a 20px logical row at scale 1.30, giving slightly larger application icons without making the launcher feel bulky or rigid.
- Reduced the Phinger cursor from 32px to the next native 24px raster and synchronized Sway, GTK3/4, GSettings, Xresources, environment.d, and the live Sway seat.
- Verified the real Fuzzel UI after restoring the compact proportions: no large lower preview is rendered and the list keeps the minimal narrow shape with modestly enlarged row icons. `fuzzel --check-config`, `ui-sync`, source/live parity, and Sway validation are clean.

### Sway session restore cwd and backup hardening

- Fixed Foot session cwd capture: Sway reports the shared Foot server PID for every terminal surface, so the old saver stored the server cwd (`/`) and startup restore opened the ws1 shell at root, producing the Pure prompt lock indicator. Terminal cwd is now recovered per window from the Fish/Pure title, with `$HOME` fallback when it cannot be proven.
- Restore now launches Foot clients with explicit `footclient -D <cwd>` and migrates legacy plain ws1 `footclient` snapshots whose erroneous cwd is `/` to `$HOME`. Foot/Footclient are treated as multi-instance entries in both save and restore paths.
- Hardened session backups: the current valid snapshot is atomically copied rather than moved to `session.json.prev`, and the last 8 validated snapshots are retained under `~/.config/sway/session/backups/`; invalid sessions are never promoted into backup slots.
- Verified live: two consecutive saves produced ws1 cwd `/home/onyx` in both `session.json` and `session.json.prev`, preserved the pre-fix snapshot in history, `sway-session-save.service` remains enabled/active, source/live helpers match, and a direct legacy-root restore test resolves to `footclient -D /home/onyx` without launching a window.

### Neovim dashboard tabufline navigation guard

- Fixed `E5108: Invalid 'buf': Expected Lua number` from NvChad buffer navigation on the Alpha dashboard. `vim.t.bufs` is legitimately empty there, while the installed `nvchad.tabufline.next()` / `prev()` implementation dereferences its first element.
- Added a local compatibility guard in managed `lua/configs/ide.lua` that removes stale/invalid tab-buffer entries and makes next/previous navigation a no-op when no listed buffer exists. The existing command-line-window close guard remains in the same wrapper; no files under the lazy plugin directory are patched.
- Verified headlessly on Neovim 0.12.5: Alpha stays on the same dashboard buffer with empty tab state and no error, and two real listed files still cycle previous/next correctly. Source and live chezmoi targets match after apply.

### Bluetooth connection retry safety

- Removed external `timeout` wrappers from `bt-select` and `bt-refuse-toggle` connection attempts. BlueZ `Connect()` is now allowed to finish its controller page naturally, avoiding pending HCI connection attempts that could make immediate retries fail with `br-connection-busy`.
- `bt-select` now starts disconnected checked devices in parallel, reducing multi-device wait time to one controller page interval. It sets/moves audio to a Bluetooth sink only when exactly one selected device is connected; with multiple live selected sinks it preserves the current default.
- Updated the active Bluetooth/audio documentation to match the Foot-based `bluetui` launcher and the current connection semantics.

### Compact launcher and utility-TUI geometry

- Compacted the Rofi network menu and theme picker around Iosevka Nerd Font Mono, with the theme picker now 600px wide and the network menu 420px wide; the bottom command launcher remains full-width with reduced typography/padding.
- Fuzzel now takes scale-derived font/padding/border values from `ui-sync`, uses a 36-column/10-row launcher layout, and keeps the active theme's generated color include authoritative.
- Sway utility floats were reduced to 900x600 for `wifui`/`bluetui` and 900x680 for `rogtui`; each uses a 15pt per-client Foot override so the global terminal font remains independent.

### Read-only battery meter and optional cursor-raster tooling

- Fastfetch's battery row now calls the one-shot `battery-meter` helper, which reads BAT0 capacity/status and renders the slider-style display without changing ASUS charging policy.
- Added `build-cursor-sizes` as an explicit opt-in Xcursor resampling tool. `--check` is read-only; no intermediate sizes have been applied to the live Phinger themes, which currently remain at their native 24/32/48/64/96/128 sizes.
- Made the new `environment.d/30-cursor.conf` portable by using `${HOME}` in `XCURSOR_PATH` rather than a machine-specific home path.

### Cursor size reduced to 32px and both cursor tools reworked

- Found the cursor stuck at 64px with four disagreeing consumers: Sway seat and live `10-display.conf` at 64, GSettings at 64, GTK 3/4 at 64, while `environment.d/30-cursor.conf` still exported `XCURSOR_SIZE=32`. Set every consumer to 32 and applied it live through Sway IPC.
- Root cause of "changing the size does nothing": `adjust-cursor-size` clamped at 64 (the Phinger theme ships up to 128), never snapped to a size the theme actually provides (24/32/48/64/96/128), and only repaired the live Sway config, leaving the session environment, GSettings, GTK, and the chezmoi source to drift.
- Rewrote `adjust-cursor-size` to step along the theme ladder, snap absolute values, update the live seat plus all config consumers and their chezmoi sources, print a status report when run without arguments, and exit 2 at the bounds instead of silently clamping.
- Rewrote `toggle-cursor-theme` to the same contract: it preserves the current size, validates that the target theme is installed, writes both chezmoi sources, refreshes the session environment and the `~/.icons/default` Xwayland fallback, and exposes `status` and explicit `dark` / `light` arguments.
- Brought `environment.d/30-cursor.conf` under chezmoi as `dot_config/environment.d/30-cursor.conf` so `XCURSOR_THEME` and `XCURSOR_SIZE` each have one source of truth.
- Changed the cursor size keybindings from `+4` / `-4` to `+2` / `-2`; the magnitude stays a direction marker because the theme only ships six discrete sizes.
- Verified: `adjust-cursor-size` reports 32 across Sway, GTK, GSettings, Xresources, and session env; `+`/`-` step 32 to 48 and back; a dark then light round trip left the theme identical in all ten consumer rows and kept the 32px size; `sway -C` loads with no errors.

### Smaller Ctrl+Space scratchpad font

- Split the Ctrl+Space `scratch-term` font from the other scratchpads in `~/.local/bin/scratch-toggle`: it uses `SCRATCH_TERM_FONT_SIZE`, tuned through 15 pt and 16 pt before settling at 16.5 pt, while `scratch-notes` and `dc-term` keep `SCRATCH_FONT_SIZE` (17 pt). The current global `foot.ini` font is 16.6 pt.
- Verified by respawning the live client: the new `footclient --app-id=scratch-term` command line carries `-o font=Iosevka Nerd Font Mono:size=16.5:style=Regular`, and the scratchpad toggles visible at 1328x830 after the 90% output cap. `sh -n` and `chezmoi apply` were clean.

### Palette-faithful theme catalog, deduplication, and Omarchy font set

- Retired the dedicated `ds3-wallpaper` helper and removed all active callers. `Win + Shift + W` and `Alt + Shift + W` now advance the active theme's Omarchy wallpaper set through `theme-wallpaper`; the compatibility `random-wallpaper` and unbound `wallpaper-menu` also delegate only to `theme-wallpaper`. Existing DS3 image files were left untouched as ordinary user data.
- Reworked Schema 1 normalization so authored syntax hues are preserved instead of being replaced with generic spectrum targets; current Omarchy semantic values are retained separately from generated compatibility aliases, preventing repeated `theme-sync` runs from drifting palettes. Lightness-only contrast correction now guarantees body text `>=4.5:1`, syntax/focused borders `>=3.0:1`, and inactive borders `>=1.7:1`; background luminance corrects clearly wrong upstream dark/light labels.
- Updated `theme-set` and the Sway theme template to derive visibility-safe focused/inactive borders from each theme's own accent/background. A fresh 327-theme runtime audit passed with minima 4.513/3.002/3.001/1.700. The runtime normalization also reapplies the 3.0:1 syntax/non-text contrast floor after selecting authored `base_30` aliases, preventing those aliases from undoing Schema 1 correction; Synthwave '84 retains its purple identity (`#ff00ff` accent and purple `BASE0B=#8f00ff`).
- Reworked Omarchy catalog reconciliation to prefer the official validated registry catalog and registry-pinned commits, with `omarchy.org/themes` as the first fallback and legacy endpoints last. During 2026-11-01 live verification the registry hostname did not resolve from this machine, so the gallery fallback was used: 232 of 233 listed repositories were reachable and mirrored into chezmoi; the sole missing entry, `ankur311sudo/gruvu`, returned repository-not-found and was not replaced from an unofficial mirror. Old unlisted imports and duplicate repo filenames were removed. Imported preview metadata is persisted as portable `~/.cache/theme/previews/...` paths rather than embedding the local username/home directory.
- Added conservative generated-catalog deduplication with an auditable `~/.cache/theme/dedup.json`: 351 source files are present; provider/name reconciliation compiles 350 canonical inputs into 347 pre-dedupe cache names, then suppresses 20 exact or same-family near copies to expose 327 themes. Source definitions remain intact for reproducible recompilation.
- Added the full Omarchy-compatible Nerd Font package set to `packages/sway.txt` and installed the six previously missing alternatives alongside JetBrainsMono: Cascadia/CaskaydiaCove, MesloLG, FiraCode, VictorMono, BitstromWera Mono, and Iosevka. All seven packages are verified at `3.5.1-2`; the configured default font was not changed.
- Added bounded Omarchy wallpaper sets: all 232 reachable community imports now keep at most five primary repository backgrounds, with old/alternate/vertical candidates deprioritized; 21/22 locally maintained official Omarchy built-ins also map to their exact current `omacom/omarchy` background directories, while legacy `omarchy-osaka-jade` remains intentionally unmapped because current upstream has no exact matching directory. Added daemonless `theme-wallpaper` to fetch only the active/requested theme's pinned GitHub images on demand, cache them under `~/.cache/theme/wallpapers/`, cycle with `Win + Ctrl + W` / reverse with `Win + Ctrl + Shift + W`, and let `theme-set` restore cached per-theme selections without network access. First-use downloads were later optimized to libcurl parallel transfers under a per-theme `flock`, with Python validation fallback; import/theme application remain network-free. Measured serial Aetheria at 35.1s before the optimization and the real helper fetching five Ayaka images (~32 MiB) in 2.33s afterward, subject to network/CDN variance.

### Foot terminal font sizing and `foot-font` Sway fix

- After additional tuning, the current global Foot font is `Iosevka Nerd Font Mono:size=16.6` Regular via `foot-font`, with `font-size-adjustment=0.5`; notes/dc scratchpads stay at 17 pt through `SCRATCH_FONT_SIZE`, and the Ctrl+Space scratch terminal uses 16.5 pt.
- Documented that the long-lived `foot-server.service` parses `foot.ini` only at startup and `footclient` forwards just `-o` overrides, so file-based font changes need `restart-terminals`; verified by a 24 pt `foot.ini` leaving a new window at the same 147x35 grid while `-o font=...:size=17.5` changed it to 137x32.
- Fixed a `foot-font` regression that corrupted `~/.config/sway/config.d/00-variables.conf`: the `$term` insertion regex used `\s+`, matched the line's own newline, and wrote `-o font="..."` onto the next comment line, which made `sway -C` report an invalid `-o` command. The tool now only rewrites an override that already exists, never injects one, and restores the variables file if the Sway check fails.
- Verified: `foot --check-config` clean, `sway -C` exit 0 with no load errors, `swaymsg reload` clean, live `foot.ini` identical to the chezmoi source, and repeated `+0.5`/`-0.5` runs left the Sway variables file untouched.

### Theme hot-reload reliability and cache discipline

- Reproduced the intermittent `theme-set` failure as a real concurrency race: simultaneous switches shared `~/.local/state/theme/.next/`, producing missing staged files, validation failures, and occasional `FileNotFoundError` promotion errors.
- Added an `fcntl.flock()` single-writer lock across theme selection, compilation, promotion, and live dispatch; converted short reload IPC/hooks to bounded ordered execution; and made Neovim RPC/Base46 refresh complete before the lock is released instead of relying on daemon threads/background processes that could finish out of order.
- Fixed the remaining NvChad stale-theme path: `theme-set` no longer hides Base46 errors inside `pcall` or marks `~/.local/share/nvim/base46/current_theme` before compilation succeeds. Live sockets now invalidate the selected theme module and return an explicit success/error result; a successful live reload supplies the disk cache, while the no-editor fallback uses normal headless NvChad startup. Verified Pathos by forcing a temporary NvChad instance to Gruvchad/dark and switching through `theme-set`: it returned to `pathos|light`; the no-live-socket path also rebuilt and marked Pathos successfully.
- Preserved the existing Foot OSC/per-client include fix, and also repaired `theme-set --info` so Cava-capable themes no longer reference an undefined accent variable.
- Made `theme-sync` deterministic and write-if-changed, pruned stale generated JSON/preview/NvChad outputs, and fixed byte-identical preview handling. A no-change forced sync of 290 themes now measures about 0.165s after canonicalization; a five-round concurrent switch stress test completed with zero failures.
- Corrected `theme-check` so `gradient_count=0` is valid when Cava gradients are disabled; validation noise dropped from 290 warnings to the two real low-contrast themes. `theme-doctor` now reports executable hook count rather than counting `.keep`.

### Conservative stale-system cleanup

- Removed `simde` and `uthash` after verifying both were true `pacman -Qdt` dependency orphans, required by no installed package, and absent from the declarative package manifests. Snapper protection was present and package hooks also created the normal pre/post snapshots.
- Pruned Pacman package cache while retaining two installed-package versions and removed cached packages for no-longer-installed packages, reclaiming about 1.96 GiB total. No failed system/user units or zombie processes were present.
- Did not clear NVIDIA shader, Go build, browser, or other performance-sensitive caches. `uv cache prune` was intentionally not forced because active MCP `uvx` processes held the cache lock.

### Global media play/pause shortcut

- Restored the old Hyprland-style global MPRIS play/pause action in Sway on `Win + Alt + P` using a one-shot `media-play-pause` helper backed by `playerctl`.
- Added a short Mako OSD showing the resulting `Playing` / `Paused` state after each toggle; no resident media helper or polling loop was added.
- Moved ROG Aura preset cycling off that chord to `Win + Alt + [` (previous) and `Win + Alt + ]` (next), preserving the hardware controls without a binding collision.

### Desktop Commander startup persistence

- Enabled the existing chezmoi-managed `desktop-commander.service` under the user `default.target`, so the remote bridge starts automatically with the user systemd session instead of depending on a manual `dc` invocation.
- Added `desktop-commander.service` to `run_onchange_linux-20-reconcile-services.sh.tmpl` so future `chezmoi apply` / rebuilds restore the enabled state without adding a duplicate Sway autostart process.
- Verified the unit is both `enabled` and `active`, and that `default.target` now lists `desktop-commander.service` as a dependency.

## 2026-10-31

### Foot theme hot-reload correctness

- Fixed `theme-set` so Foot no longer receives SIGUSR1/SIGUSR2 after palette regeneration; Foot 1.28 uses those signals only to select the long-lived server's already-cached dark/light sections, which could restore stale Gruvbox colors.
- Existing Foot windows now receive only targeted OSC palette updates through their own PTYs, with no broad `/dev/pts/*` broadcast.
- Added a zero-resident `~/.local/bin/footclient` exec wrapper that injects the current generated `foot-colors.ini` into every new server client, so future windows match the active theme without restarting `foot --server`.
- Verified the stale-server condition directly: an unmodified Foot server client reported background `#282828`, while a client using the generated include reported the active Solarized Osaka background `#011219`.

### Unified Codex / AGY / OpenCode automation

- Added `docs/system/SUBSYSTEM_MAP.md` so fresh agents route implementation paths to the correct active docs and optional procedural skill without loading the whole documentation tree.
- Added deterministic `scripts/check-system-docs.sh` and GitHub Actions `system-docs-check`, so local and remote/cloud system commits must carry `SYSTEM_CHANGELOG.md` plus matching semantic subsystem documentation.
- Replaced stale global Codex/AGY/OpenCode machine-state instruction copies with thin chezmoi-managed pointers back to repository `AGENTS.md`.
- Added `sync-agent-skills` and an after-apply hook to expose the single `dot_agents/skills/` library to Codex, Antigravity, and OpenCode while preserving built-in/non-managed skills.
- Brought the previously live-only `reverse-engineer-anything` skill and its references under chezmoi so all three primary agents receive the same 12 custom skills.
- Reconciled the newer live `bluetooth-autoconnect` skill changes into source before applying shared governance, preserving its 2026-10-29 foreground-only/connect-timeout fixes.
- Added a mandatory authority/freshness notice to shared skills so dated machine details cannot override live state, current repo source, `SYSTEM_CONTEXT.md`, or owning subsystem docs.

### System-wide AI documentation contract

- Generalized the repository pre-commit documentation hook from Sway/UI-only detection to all durable workstation/configuration source changes in chezmoi, package/service manifests, provisioning hooks, and system helper scripts.
- AI-authored system commits now require both `docs/system/SYSTEM_CHANGELOG.md` and at least one relevant semantic Markdown document under `docs/`; the generated `SYSTEM_CONTEXT.md` snapshot does not satisfy the semantic-document requirement by itself.
- Expanded `scripts/sync-system-context.sh` to record a verified cross-subsystem runtime snapshot: OS/kernel, GPU mode and NVIDIA driver, Sway/output/scale, PipeWire/WirePlumber/default endpoints, root/Games/Windows mounts, and failed systemd-unit counts.
- Kept subsystem-specific validation layered on top: Sway/UI changes still run `sway-check`, while other subsystems remain responsible for their own strongest safe validation before completion.
- Added `SYSTEM_DOCS_EXEMPT=1` only as an explicit manual/emergency bypass; AI agents are forbidden by `AGENTS.md` from using it unless the user explicitly authorizes bypassing documentation enforcement.

### Sway reliability and reload hardening

- Made `ui-scale` persist `99-ui-scale.conf` atomically and skip unchanged writes.
- Added read-only `sway-check` and validator-gated `sway-safe-reload`; `Win + Shift + R` now uses the safe reload path.
- Made `ui-sync` avoid unnecessary generated-file writes/reloads for Mako, Swaybar, GTK CSS, and Swaylock while preserving existing behavior.
- Removed redundant display/input defaults, simplified the Foot launcher to `footclient`, and changed one-shot Sway session initialization from `exec_always` to `exec` so ordinary reloads do not restart `swayidle`, the game workspace daemon, xscroll, or other one-shot helpers.
- Verified Sway syntax, a live safe reload, unchanged long-running helper PIDs, and live `eDP-1` at 1920x1200 ~165.004 Hz with runtime scale 1.20.

### Initial cross-agent context synchronization

- Added the first `scripts/sync-system-context.sh` and pre-commit integration as a Sway/UI-only implementation; this was generalized later the same day by the system-wide AI documentation contract above.
- Added `dots-publish` as a safe explicit commit-and-push wrapper: it commits only already-staged files and never performs a broad `git add -A`.
- Established the core rule that generated runtime context never replaces agent-authored semantic subsystem documentation.

### Desktop Commander command interface

- Updated `dc-start` so plain `dc` ensures the service is running and shows status, while `dc status` is strictly read-only.
- Preserved explicit `dc start`, `dc stop`, `dc restart`, and `dc logs`; unknown subcommands now fail with usage text instead of implicitly starting the service.

## 2026-10-29

### Centralized cross-agent system knowledge

- Added `docs/system/SYSTEM_CONTEXT.md` as the canonical AI-facing current-system entry point.
- Reworked root `AGENTS.md` into a small shared bootstrap/behavior contract instead of duplicating mutable machine state.
- Added `CLAUDE.md` as a Claude-specific pointer to the same shared rules and context.
- Updated `docs/system/agents/agent-control-plane.md` so live runtime state overlays, rather than replaces, repository documentation.
- Established explicit source precedence and a mandatory documentation-update contract for future agents.

### Current repository baseline incorporated

- Accounted for the central Sway UI-scaling architecture introduced by commit `1a533b95dd9d6c8661b8f617b5914c0d3f369f6f`.
- Kept the 2026-10-23 workstation audit as the latest broad measured-system baseline while explicitly flagging post-audit audio/Dolby work for live revalidation.

## 2026-11-06

### rofi-games menu and game uninstallation cleanup

- Removed uninstalled entries for Grand Theft Auto IV, DARK SOULS III, and DS3 Randomizer GUI from `~/.local/bin/rofi-games`.
- Uninstalled 20 Minutes Till Dawn: removed entry from `~/.config/rofi/epic-games.list`, deleted files at `/mnt/Games/EpicGames/MinutesTillDawnxgosd`, removed Wine prefix `~/.local/share/legendary/compatdata/4656facc740742a39e265b026e13d075`, and updated `~/.config/legendary/installed.json`.

### Call of Duty: Modern Warfare Windows dual-boot retention and Proton incompatibility audit

- Downloaded (74.26 GB) and extracted (76.37 GB) Call of Duty: Modern Warfare (r4v3n singleplayer offline release) to `/mnt/Games/NonSteamGames/Call of Duty - Modern Warfare 4 (2026)`.
- Verified architectural incompatibility with Linux Wine/Proton due to hard dependency on Activision's Ricochet kernel anti-cheat driver (`Randgrid.sys` via `sc.exe create type= kernel`).
- Cleaned up all Linux-side test Wine prefixes (`compatdata/cod-mw4`) and logs, preserving the game installation intact on the NTFS partition for dual-boot Windows play via `!start_sp26.bat`.
- Documented findings, root cause analysis, and Windows launch steps in `docs/doesntwork/call-of-duty-modern-warfare-kernel-anticheat.md`.

### Bloodborne bbport and generic Proton game runner integration

- Integrated Supermedo's Bloodborne Windows port (`bbport`) with `GE-Proton11-7-x86_64`, DLSS upscaling, and ntsync.
- Added MangoHud telemetry integration to `bloodborne-run` and configured `~/.config/MangoHud/bb-probe.exe.conf` with horizontal layout and hotkeys (`Alt+3` toggle, `Alt+4` font presets).
- Created `proton-add-game` fish function (`~/.config/fish/functions/proton-add-game.fish`) and engine (`~/.local/bin/proton-add-game`) to automatically scan folders, configure isolated Proton prefixes, generate dGPU-optimized runner scripts, and register games dynamically in `rofi-games` (`Alt+G`) via `~/.config/rofi/custom-games.list`.
- Documented architecture and setup protocol in `docs/gaming/bloodborne-bbport.md`.

### Windows 10 IDD 8-minute relapse and guest display-idle experiment

- The Windows 10 B7-829 Looking Glass source lost LGMP frames again at ~19:58:52 IST, ~8 minutes 16 seconds after the preceding confirmed frame. The QEMU VM stayed running; a single Win+Ctrl+Shift+B Windows display reset shortcut did not restore it. A guest-only QEMU hard reset at 20:03:04 restored disk I/O and live 1920x1200 LGMP video.
- Injected `powercfg /change monitor-timeout-ac 0` into the guest via on-demand QEMU HMP input to test a possible Windows display timeout. **Guest-side execution and its effective power value are unverified**; the detailed runbook contains exact commands to verify/adjust within Windows and records possible IDD/driver alternatives. Do not treat the timing correlation as proof or describe the VM as permanently stable.
- Preserved the Intel VF/PF host bindings, Nano11, existing RAM/vCPU allocation, and all on-demand service rules. No automatic reboot, host boot change, or new daemon. Windows Store installation health and unsaved guest work after the hard reset remain unresolved.

### Windows 10 recurring IDD stall and confirmed manual recovery control

- At 19:46 IST on 2026-11-06, the X-Lite client's persistent splash and LGMP session loss recurred while QEMU remained running and disk I/O was unchanged. A harmless wake-key request and ACPI shutdown did not restore it. One deliberately issued QEMU `system_reset` at 19:50:07 restored guest boot activity and actual 1920x1200 LGMP video after brief reconnections; this was a guest-only **hard reset** and could lose unsaved guest work.
- Updated the source-managed `win10lab` launcher to warn when the latest Looking Glass source event is `primaryLost` even if a splash window remains open. Added a separately confirmation-protected **Recover frozen Windows 10 (hard reset)** action to the Windows/Fuzzel menu. No automatic reset or persistent monitoring service was introduced; a healthy existing client is still simply focused.
- Bash, ShellCheck, source/live launcher parity, menu output, on-demand service state, and the recovered guest video source were checked. Guest IDD event logs, possible forced-indirect-copy bandwidth effects, Store install health and long-term stability remain unverified. Windows 11/Nano11 and Intel host GPU bindings were preserved.

### Windows 10 Looking Glass client no-DMA fallback trial

- A user photograph at ~20:09 showed a recurring purple Looking Glass splash even though the running VM's log had previously briefly received LGMP frames. Repeated IDD host restarts and LGMP invalid-session messages suggest a Windows capture-side stability issue; root cause remains unconfirmed.
- Added validated `WIN10LAB_ALLOW_DMA=no` default to the source-managed Linux client with explicit `yes` rollback. A client-only reconnect at 20:15 confirmed a new 1920x1200 BGRA frame plus LGMP input/clipboard and exactly one Sway window, with no QEMU restart, GPU rebinding, or permanent service.
- The guest's enabled `Force indirect copy` and `Force full direct frame copies` checkboxes were observed only; they were not modified. Physical desktop visibility and long-term IDD reliability remain open acceptance tests.

### Windows 10 Looking Glass guest display restored after unresponsive guest

- At 17:06–17:08 IST, verified Windows X-Lite QEMU stayed alive but its IDD produced no LGMP frames and guest disk I/O was idle. One paced in-guest restart request was ignored; one **QEMU guest-only `system_reset`** at 17:07:05 restored guest boot activity and Looking Glass 1920x1200 BGRA frames. The matching B7-829 client on Sway workspace 5 became fullscreen and focused again; Intel host PF/VF ownership and Windows 11 were preserved.
- Verified `win10lab workspace` idempotence with three simultaneous launch/focus requests: they reused one Looking Glass client and the pre-existing on-demand file lock. No new daemon, automatic reset, VM hardware reconfiguration, disk image replacement, system reboot, or GPU rebind was introduced.
- Physical capture shortcuts, Microsoft Store installation completion after the guest hard reset, the Windows-side IDD stall cause, and longer-term stability remain unverified.

### Windows 10 Looking Glass source unavailable after launcher repair

- Late 2026-11-06 follow-up showed a separate guest display blocker: running X-Lite QEMU PID 142061 and its QEMU monitor/SPICE sockets remained healthy, but the B7-829 Looking Glass client logged `The transport source is not available`, timed out without a verified guest frame, and exited. The newly bound `Alt+W` launch path and Fuzzel menu correctly start/focus a temporary client, but guest video does not currently appear.
- Added bounded video-failure desktop notification to the `win10lab` source launcher; Bash, ShellCheck and source/live parity passed. No force-reset, synthetic guest keystrokes, VFIO binding changes, VM disk changes or interruption of the potentially active Store installer. The exact guest IDD/host failure is unverified; a safe in-guest recovery route or controlled restart remains pending.

### Windows 10 default Alt+W and shared menu visibility repair

- Corrected the legacy `Alt+W` binding from Nano11 to the running X-Lite VM on workspace 5; made `Alt+W` and `Alt+Shift+W` usable with shortcut inhibition. Nano11 remains available by `Super+Alt+W` when the Intel VF is free.
- Reworked the shared Fuzzel/Rofi Windows menu to show both VM names in every state, label the inactive one unavailable while the other holds the Intel VF, and explain this without stopping either VM. Running Windows 10 retains its focus/stop/restart and FPS controls.
- Validated shell syntax, ShellCheck, Sway config/reload (0 issues), live menu content and a direct `win10lab workspace` focus/launch test on workspace 5 reusing QEMU PID 142061. Physical keypress acceptance is still pending; the Windows guest, Windows 11 disk, and GPU binding were preserved.

### Windows 10 workspace 5 and Microsoft Store recovery research

- Verified Windows 10 Looking Glass moved live to workspace 5 and launcher Sway bindings now use `Super+5` to switch and `Super+Ctrl+5` to start/focus. Preserved existing `Super+Alt+5` network-menu shortcut and Nano11 on workspace 10. Sway/launcher syntax validation passed; QEMU remained running with 12 vCPUs, 4 GiB RAM and no diagnostic USB media.
- Restored normal guest keyboard-grab behavior; because Right Ctrl still failed in the user test, added a reversible Windows 10-only `KEY_F12` capture-release default (via the existing xremap `CapsLock+=` F12 mapping). Client-only relaunch logged F12, captured a real 1920x1200 frame, and left QEMU untouched; physical F12 acceptance is **not yet verified**.
- Recorded user-supplied Microsoft Store `Microsoft-Store.msix` version 22308.1401.6.0 framework-install progress and WinGet `msstore` `0x8a15005e` certificate-pinning error; success and root cause remain unverified. Compared the source-documented Store-client alternatives Raven, Alt App Installer, MSStoreHelper, MSStoreDownloader and MSStoreNoAuth; only the last still depends on WinGet's broken Store source. No third-party installer was installed; no Store services or framework dependencies were removed.

### Bookmarks and web favorites launcher restoration

- Restored dedicated bookmarks launcher `rofi-favorites` (with `rofi-bookmarks` symlink) bound to `Alt+u`, `Alt+b`, and `Alt+Shift+b` in `dot_config/sway/config.d/40-keybindings.conf`.
- Sourced bookmarks from `~/.config/rofi/favorites.list`, adding Amazon and annotating ASUS TUF Hardware & Drivers (Dolby) inventory. Uses Fuzzel layer-shell dmenu on Wayland with SVG icon hints (falling back to Rofi floating theme), opens the selected target in the browser via `xdg-open`, and focuses Workspace 2.
- Synchronized Fuzzel `.desktop` entries via `sync-fuzzel-favorites` (15 entries synced) and validated Sway config via `sway-check` and `sway-safe-reload`.

### Foot terminal URL mode execution fix

- Fixed `Alt+o` URL jump mode failing to launch links when pressing hint keys (e.g. `s`, `a`). Root cause was `foot-server.service` running in a systemd user environment with `PATH=/usr/local/bin:/usr/bin`, failing to find `foot-url-launch` in `~/.local/bin` (`spawn: foot-url-launch: failed to spawn: No such file or directory`).
- Symlinked `/usr/local/bin/foot-url-launch` to `~/.local/bin/foot-url-launch` for immediate live resolution in `foot --server`, added `dot_config/environment.d/05-path.conf` to persist `~/.local/bin` in the systemd user manager environment, and updated `foot-url-launch` to auto-discover `SWAYSOCK` and switch to Workspace 2 when web URLs open.

### Neovim smart file navigation and pathfinder.nvim integration

- Installed and configured `HawkinsT/pathfinder.nvim` via `lazy.nvim` (`dot_config/nvim/lua/plugins/pathfinder.lua`) providing visual jump targets (`<leader>pf`, `<leader>pF`, `<leader>px`) and multi-line file/URL scanning (`]f`, `[f`, `]u`, `[u`).
- Implemented `configs.smart_gf` (`dot_config/nvim/lua/configs/smart_gf.lua`) mapped to `gf`, `gF`, `g f`, `gx`, and `g x` in `dot_config/nvim/lua/mappings.lua`.
- Added support for `${VAR}` and `$VAR` environment variable expansion, shell variable assignment prefixes (`PATH=...`), colon-separated path lists, `file:line:col` coordinates, markdown links (`#L123`), and directory opening via `oil.nvim`. Added curly braces to `isfname` in `dot_config/nvim/lua/options.lua`. Verified in headless Neovim against `PATH=${HOME}/.local/bin:...` opening `oil:///home/onyx/.local/bin/`.

### Looking Glass Windows 10 keyboard capture correction

- Restored `input:grabKeyboard=yes` in the source-managed `win10lab` launcher after the earlier `no` setting interfered with capture/Right Ctrl behavior; preserved `input:ignoreWindowsKeys=yes`, Right Ctrl escape, and Sway's per-window shortcuts-inhibitor exception.
- Reconnected only the Windows 10 Looking Glass B7-829 Linux client, preserving the QEMU guest, Intel VFIO ownership and Nano11. Verified new LGMP 1920x1200 frames and input/clipboard negotiation, clean shell lint and source/live parity. Physical capture/release and host Super workspace behavior still require acceptance testing.
- The newly installed system `/usr/bin/looking-glass-client` B7 is distinct from the matched `~/.local/bin/looking-glass-client-idd` B7-829 used by this Windows 10 guest; no client-protocol upgrade was attempted. Guest-side IDD direct/indirect frame-copy options were not changed.

### Windows 10 guest display/input and clean-device usability

- Changed normal X-Lite QEMU boot to attach only its existing system disk; installation ISO and `XLITEDRV`/`WIN10RPT` USB media are retained on disk and now attach only in explicit `win10lab diagnostics` mode. Verified a clean shutdown, offline QCOW2 check and new guest boot with `media=none` and only `win10disk` in the QEMU monitor.
- Routed Windows 10 host Super shortcuts through Sway during Looking Glass capture, suppressed its capture notification, and added on-demand FPS/UPS measurement and diagnostics boot actions to the existing Windows/Fuzzel management menu. A fullscreen 1920x1200 BGRA frame was verified after the media-free guest reboot. Moving-frame smoothness and real keyboard behavior need user confirmation.
- Added a bounded post-stop Looking Glass/KVMFR release wait after observing one transient immediate-restart refusal. Source validation passed; repeat lifecycle test still pending. Clock-seconds registry cleanup was not injected into an actively used guest; the user-facing Windows command is documented in the virtualization runbook.
- Preserved the separate Nano11 VM, VF isolation, host NVIDIA/Sway and on-demand service policy. No host boot modifications, persistent service changes, or guest security-policy changes were made.

### Windows 10 X-Lite workspace / launch integration

- Added a dedicated workspace 9 Sway rule, Super+Alt+9 direct launch/focus, a Fuzzel/Rofi Windows 10 entry and a desktop application alongside the existing Nano11 workspace 10.
- Verified after a clean guest stop/restart: X-Lite QEMU runs 12 vCPUs (6 cores x 2 threads) pinned to P-core threads 0-11, retaining 4 GiB RAM and isolated VFIO/QCOW2; offline QCOW2 check passed. Looking Glass received real 1920x1200 frames fullscreen on workspace 9 with host-auto pacing (sustained 165 guest updates not verified).
- Kept guest starts on demand, cross-VM VF ownership checks, and the previously verified graceful shutdown fallback. Actual sustained 165 UPS, physical input, audio/clipboard and another host cold boot remain independent acceptance gates.

### ChatGPT Local Coder monitor 12-hour AM/PM timestamp formatting

- Updated `dot_local/bin/executable_local-coder-monitor` and live `~/.local/bin/local-coder-monitor` jq stream parser to convert UTC ISO-8601 timestamps from `.mcp-audit.log` into local 12-hour AM/PM time format (`%I:%M:%S %p`) via `fromdateiso8601 | strflocaltime`.
- Verified live rendering in `ChatGPT Local Coder Monitor` (`dc-term`) floating scratchpad (`Win + Alt + D`). Fallback protection preserves raw timestamp strings if parsing fails.

### Local Coder Policy Gateway production deployment and version switch

- Deployed secured Local Coder Policy Gateway to `/opt/local-coder-policygate` running under isolated system user `localcoder` (UID 947, GID 947) via `chatgpt-local-coder-policygate.service` on ports 3000 (MCP) and 3001 (Admin UI), preserving the existing Tailscale Funnel.
- Implemented `local-coder-switch` CLI supporting `new`, `legacy`, and `status` actions with automated health checks, port collision prevention, and automatic rollback to the previous version on failure.
- Implemented `policygate-project` CLI for scoped mapping of host project directories to `/srv/local-coder/projects/` under UID 947 and `ProtectHome=yes` using POSIX ACLs.
- Cleaned exposed tool manifest: permanently retired unsafe capabilities (`node_repl`, `ponytail_turn`) from the slim profile (33 tools active); verified `system_context`, `system_inspect`, `system_job`, and `chezmoi_inspect` are callable without deadlock.
- Dynamic security mode reporting: `agent_status` and permission metadata dynamically reflect active mode (`STANDARD`, `STRICT`, `YOLO`); verified `full_machine_access: false` unless an authorized YOLO lease is active.
- Verified cryptographic append-only audit ledger (`audit.jsonl`), Ed25519-signed operator approval workflow, YOLO lease activation/expiry, and 1.8-second version switching.

### BridgeDev clean reset, legacy removal and fresh portable reinstallation

- Created Snapper snapshot 598 and scoped backup archive `/var/backups/bridge-dev-reset-backup-20261114/backup.tar.gz` (mode 0600) before any destructive operations.
- Completely removed legacy ChatGPT Local Coder and obsolete gateway installations: stopped and disabled `chatgpt-local-coder-policygate.service`, staging units, and user `chatgpt-local-coder.service`. Removed systemd units, sudoers rules (`bridge-dev-controller`, `local-coder-policygate`), and filesystem trees (`/opt/bridge-dev*`, `/opt/local-coder-policygate*`, `/etc/local-coder*`, `/var/lib/local-coder*`, `/var/log/local-coder*`, `/srv/local-coder*`, `/usr/local/bin/*`).
- Completely removed Tailscale integration: reset Funnel, logged out tailscale, stopped/disabled `tailscaled.service`, uninstalled package `tailscale` via pacman, and purged state in `/var/lib/tailscale` and `/run/tailscale`. Confirmed `tailscale0` network interface is gone.
- Executed clean, reproducible portable BridgeDev installation from `github.com/kmanisk/bridge-dev` (main branch, commit `70f6b63`) via upstream installer.
- Verified single canonical launcher `~/.local/bin/bridge-dev` (0755), configuration `~/.config/bridge-dev/.env` (0600) with independent 32-byte hex credentials, runtime `~/.local/share/bridge-dev/app`, and restricted workspace `~/BridgeDevWorkspace` (0700).
- Verified security boundaries: Scoped Read & Write mode active; writes inside workspace succeed; writes outside workspace are denied with `POLICYGATE_OUTSIDE_WRITABLE_ROOTS`. Admin UI on port 3001 is authenticated and strictly bound to localhost loopback.
- Verified remote HTTPS connectivity without Tailscale: tested Cloudflare Tunnel (`cloudflared tunnel --url http://127.0.0.1:3000`), verified valid public HTTPS TLS, clean MCP Streamable HTTP session initialization, and Admin UI isolation.
- Verified Sway scratchpad integration: `Win + Alt + D` (`scratch-toggle dc`) displays live `bridge-dev status`.
- Verified installer idempotency: repeated installation preserves existing `.env` configuration and prevents duplicate launchers.

### BridgeDev Tailscale Funnel restoration and lifecycle integration

- Restored Tailscale package, operator privileges, and authentication on node identity `onyx.tail646579.ts.net` (100.69.114.96). Tracked `tailscale` under `packages/common.txt`.
- Removed temporary Cloudflare tunnel script from `package.json` in `kmanisk/bridge-dev`.
- Updated `src/cli.ts` to detect and report public Tailscale Funnel endpoints across all runtimes (`getTailscaleEndpoint()`), automatically configure Funnel on port 3000 during `bridge-dev start`, reset Funnel exposure during `bridge-dev stop` without killing Tailscale or affecting other tailnet traffic, and verify Admin UI loopback isolation in `bridge-dev doctor`.
- Executed full test suites (`test:cli`, `test:portable`, `test-install-portable`, `test:policy`, `test:extensions`, `test:integration`); all suites passed with exit code 0.
- Installed verified build into `~/.local/share/bridge-dev/app`.
- Validated end-to-end public ingress over Tailscale Funnel: `https://onyx.tail646579.ts.net/health` returned HTTP/2 200, unauthenticated requests returned HTTP/2 401, Admin UI returned HTTP/2 404 (strictly local loopback on 3001), Streamable HTTP MCP initialization returned HTTP/2 200 with 52 tools in slim profile, file write inside workspace succeeded, and path traversal outside workspace was rejected.
- Verified restart and session reconnection behavior across `bridge-dev start`, `stop`, `status`, and `doctor`.

### Katana S K2 Bluetooth keyboard auto-reconnect rewrite and dynamic discovery

- Diagnosed Katana S K2 auto-reconnect failure on idle sleep/wake. Previous configuration and daemon were pinned to obsolete MAC `CC:04:2E:90:66:02`, whereas active paired keyboard MAC is `6C:3A:B3:21:55:D5` (`/org/bluez/hci0/dev_6C_3A_B3_21_55_D5`). BlueZ rejected method calls on non-existent object path with `UnknownObject`.
- Rewrote `bt-keyboard-reconnect.c` to dynamically discover Katana keyboard object path over native D-Bus via `org.bluez.ObjectManager.GetManagedObjects` on `/` matching device name/alias containing `Katana`, with fallback to `dev_6C_3A_B3_21_55_D5`.
- Updated `on_interfaces_added` to discover and track dynamically paired or updated Katana addresses.
- Updated `~/.local/bin/bt-katana` to dynamically discover MAC via `bluetoothctl devices` with fallback to `6C:3A:B3:21:55:D5`.
- Audio devices (`Boult BassBox`, `soundcore Q20i`), refusal toggle (`bt-refuse-toggle`), and `bt-select` were strictly untouched and preserved.
- Verified service restart: `systemctl --user restart bt-keyboard-reconnect.service` cleanly discovered `/org/bluez/hci0/dev_6C_3A_B3_21_55_D5`, confirmed connection, and verified xremap layer attachment.
- Verified `bt-keyboard-reconnect --check` reported `keyboard_connected=yes`, `xremap_attached=yes`, `system_bus=ok`, `user_bus=ok`.
- Verified `bt-katana` cleanly reported `Katana S K2 (6C:3A:B3:21:55:D5) is already connected`.

### Speedtest MB/s unit formatting and Antigravity CLI default mode

- Created `~/.local/bin/speedtest` (tracked in `dot_local/bin/executable_speedtest`) wrapping `speedtest-cli`: transforms internal unit tuple from `('byte', 8)` to `('B', 8)` when `--bytes` is active, replacing verbose `Mbyte/s` with clean `MB/s` across download, upload, and simple output modes while preserving bits (`Mbit/s`) when explicitly running `speedtest-mbps` or passing `--bits`/`--mbps`.
- Updated fish shell configuration (`dot_config/fish/functions/agy.fish` and `dot_config/fish/conf.d/20-aliases.fish`) and binary launcher (`dot_local/bin/executable_agy` and `~/.local/bin/agy`) to launch `agy` by default in `--mode accept-edits` with `--dangerously-skip-permissions` (yolo auto-proceed mode), while allowing flag overrides (e.g. `--mode plan`). Verified with `fish -c "type agy"` and `agy --version`.

### BridgeDev v1 deployment handoff and live activity monitor scratchpad

- Deployed published release `0df3100bbe8b9dde52789ca2ff5726648dc79be9` to production persistent user service `bridge-dev.service` (PID 222611) using the rollback-protected updater with full acceptance testing (`checks.health_standard=true`, `mcp_authentication=true`, `privilege_and_destructive_denied=true`, `all_read_schemas=true`).
- Previous release `70f6b63ce6beda60069bfeb0b9cbcea93ee4021a` retained for rollback. Preserved Tailscale Funnel ingress (`https://onyx.tail646579.ts.net`), audit chain integrity (2919 entries), credentials, and loopback Admin UI isolation.
- Created `~/.local/bin/bridge-dev-monitor` (tracked in `dot_local/bin/executable_bridge-dev-monitor`) replacing one-time status check in the `Win + Alt + D` scratchpad (`dc-term`):
  - Renders keyboard-first interactive TUI in Foot terminal with ANSI color-coded telemetry.
  - Three views: `1: Activity Stream` (live SSE tool calls and events via `/api/activity/stream`), `2: Running Jobs` (live jobs from `~/.local/state/chatgpt-local-coder/jobs`), `3: Gateway Health` (runtime diagnostics).
  - Keyboard navigation: `Tab`/`1`/`2`/`3` (switch views), `j`/`k` (navigate rows), `Enter`/`Space` (expand parameters and details), `/` (search/filter), `l` (inspect job logs), `r` (refresh), `q` (quit).
  - Resource-minimal visibility detection: checks Sway IPC tree over native UNIX domain socket (`$SWAYSOCK`) in <1ms; automatically disconnects SSE stream and pauses polling when hidden in scratchpad (`__i3_scratch`), resuming immediately upon toggle.
  - Automatic credential redaction: filters out hex tokens and bearer credentials from parameters, summaries, and logs.
  - Updated `~/.local/bin/scratch-toggle` and `dot_local/bin/executable_scratch-toggle` to launch `bridge-dev-monitor`. Preserved 1500x950 centered geometry, 15 pt Iosevka font, and workspace 4 gaming guards.

### Xremap service attachment recovery and Katana auto-watchdog integration

- Diagnosed why `xremap.service` appeared not running to user: `xremap` was active but had only grabbed `/dev/input/event3` (laptop keyboard) and missed `/dev/input/event24` (Katana S K2) due to an evdev udev initialization race condition during Bluetooth reconnection. Because Katana input was not grabbed, custom shortcuts, CapsLock remap, and navigation were completely unresponsive.
- Restarted `xremap.service` (`PID 428865`) and verified it grabbed both `/dev/input/event3` and `/dev/input/event24`.
- Enhanced `bt-keyboard-reconnect.c` (and chezmoi source `dot_local/bin/bt-keyboard-reconnect.c`):
  - Updated `ensure_xremap` to schedule a follow-up verification check after `restart_xremap` instead of stopping prematurely.
  - Implemented a 30-second background watchdog while Katana is connected: continuously monitors `/proc/<pid>/fd` for Katana input attachment, automatically healing and re-attaching `xremap` if it ever loses the device.
  - Added retry loop with backoff (up to 5 attempts) to eliminate transient udev node permission races.
- Cleaned up lingering `wl-copy` process from `xremap.service` cgroup.
- Verified live: `bt-keyboard-reconnect --check` reported `keyboard_connected=yes`, `xremap_attached=yes`.

### Native zero-service alarm utility

- Created `~/.local/bin/alarm` (tracked in `dot_local/bin/executable_alarm`): ephemeral, native command using `sleep` and `mpv`. Accepts relative durations (`7h`, `30m`) and wall-clock times (`07:00`), calculates exact delay, loops alarm sound over default PipeWire audio sink (e.g. `Boult BassBox`), and stops with `q` or `Ctrl+C`. Zero background daemons or scheduled services.
- Verified system lid handling behavior: when `keep-awake` is active, `lid-handler` powers off internal screen (`eDP-1 dpms off`) without sleeping or suspending, allowing overnight alarms to ring through Bluetooth speakers with lid closed.

### Morning Undertaker theme alarm schedule and transient service

- Downloaded WWE The Undertaker Theme Song ("Rest In Peace") audio via `yt-dlp` to `~/Music/Alarms/undertaker.mp3`.
- Created `~/.local/bin/alarm-morning` (tracked in `dot_local/bin/executable_alarm-morning`): executes staggered alarms at 05:30, 05:35, 05:40, and 05:45 AM. Implemented dynamic audio routing prioritizing `Boult BassBox` (volume 90%, unmuted) with automatic fallback to built-in laptop speakers (volume 90%, unmuted) if Bluetooth drops. Plays Undertaker theme at 05:30, 05:35, and 05:40; plays `Satisfaction` (`~/Music/Alarms/satisfaction.mp3`) on continuous loop at 05:45 until dismissed.
- Created `~/.local/bin/alarm-stop` (tracked in `dot_local/bin/executable_alarm-stop`): instantly cancels morning alarms and kills active mpv audio.
- Launched via transient systemd user unit `alarm-morning.service` (PID 465114); runs in background independently of terminal/tmux sessions with zero persistent files. Verified active status and sleep timer waiting until 05:30 AM.

### 2026-11-20 BridgeDev / Local Coder project-checkout consolidation

- Preserved the dirty canonical `~/Projects/bridge-dev` source tree while switching from `chore/npm-beta-channel` to local `main` at the identical commit `b21616a`; backed up and verified all Git refs, worktree patch and untracked files before deleting five non-main **local** branch refs. No Git push or remote branch removal.
- Moved five separate clean BridgeDev clones into recoverable user Trash after verifying their commits were already reachable from canonical `main`. Archived the historical Rust rewrite, a Local Coder fallback clone, and three Local Coder linked worktrees outside `~/Projects`, preserving branch data, dirty changes, ignored runtime files and the 18 untracked policygate files. All recovery material and move manifests are under `~/.local/state/projects-cleanup-20261120-192301/`.
- Verified `bridge-dev.service` remains enabled/active, ports 3000/3001 still listen, the sole local BridgeDev branch is `main`, and Local Coder linked worktrees remain registered and intact. No service restart, chezmoi apply, package modification, commit, push or permanent destruction of archived project data.

### Aria2 persistent RPC daemon, storage routing and download ecosystem overhaul (2026-11-24)

- Uninstalled `zerx-lab-fluxdown-bin` and orphaned dependencies (`libayatana-appindicator`, `libdbusmenu-*`), eliminating background processes consuming ~1.04 GB RAM and 103 MiB NVIDIA VRAM. Removed Native Messaging Host manifests from `/etc/chromium/` and `~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts/`.
- Configured native `aria2c` as a zero-overhead persistent background RPC daemon via systemd user unit `aria2.service` (`PID 509204`). Added `disable-ipv6=true` and default download directory `/mnt/Games/Downloads` to `~/.config/aria2/aria2.conf` (tracked in `dot_config/aria2/aria2.conf`). Updated `~/.local/bin/aria2-daemon` to manage the systemd unit. Daemon runs at ~4.7 MB RSS, 0% CPU, and 0 MB VRAM.
- Integrated Brave browser via Aria2 Explorer extension with auto-capture threshold `>= 4096 MB` (4 GB), routing heavy archives and ISOs directly to `/mnt/Games/Downloads` (350+ GB partition) while retaining lightweight downloads in `~/Downloads`.
- Reorganized `~/Downloads`: offloaded 6.5 GB Windows ISOs to `/mnt/Games/Downloads/ISOs/` and symlinked `~/Downloads/ISOs -> /mnt/Games/Downloads/ISOs` and `~/Downloads/Games_Downloads -> /mnt/Games/Downloads`, preserving root NVMe storage. Categorized remaining files into `Game_Mods`, `College`, `Career_and_Resumes`, `Apps_and_Tools`, `Audio_and_Themes`, `Configs_and_Backups`, and `Docs_and_Scripts`.

### System Shock Remake non-Steam installation and registration (2026-11-24)

- Downloaded System Shock Remake direct archive via aria2c into `/mnt/Games/Downloads/` and decompressed into `/mnt/Games/NonSteamGames/System Shock Remake/` using 7-Zip throttled to 4 worker threads (`-mmt=4` under `nice -n 10` and `ionice -c 3`).
- Cleaned up source staging archive and loose `_CommonRedist` installers. Set executable permissions on game binaries.
- Registered title in `~/.config/rofi/custom-games.list` (`dot_config/rofi/private_custom-games.list`) and created desktop launcher with `--nvapi`, Steam AppID `482400`, and default LSFG 2x frame generation.

### RoboCop: Rogue City LSFG 3x multiplier configuration and frame pacing (2026-11-24)

- Audited active Unreal Engine 5 settings in `GameUserSettings.ini`: confirmed native 1920x1200 resolution, DLSS Quality, VSync OFF, and recommended Motion Blur OFF to prevent optical flow ghosting.
- Configured Lossless Scaling 3x multiplier (`--lsfg 3x`) in `~/.config/rofi/custom-games.list` and added game profile to `dot_config/lsfg-vk/conf.toml.tmpl`.
- Established frame pacing rules for 3x multiplier on 165Hz internal display: base engine framerate must be capped to 50–55 FPS ($55 \times 3 = 165$ FPS) to avoid exceeding panel refresh rate and causing presentation drops or stutter.

### Context-aware screenshot keybinding split and gaming workspace auto-save (2026-11-24)

- Refactored `~/.local/bin/screenshot-fullscreen` (tracked in `dot_local/bin/executable_screenshot-fullscreen`) to support intelligent context awareness:
  - Evaluates Sway binding state (`swaymsg -t get_binding_state`) and active workspace regex (`^(3|4)`).
  - Checks running game processes (`wine`, `proton`, `robocop`, `systemshock`, `sekiro`, `eldenring`).
  - When `--clipboard-only` is invoked (via `Caps + Space`), the script detects if the user is currently gaming (workspaces 3 & 4, gaming mode, or active game process): if gaming, it automatically saves the screenshot to `~/Pictures/Screenshots/Gaming/` and copies to clipboard; if on desktop, it copies strictly to the clipboard with zero disk clutter.
- Added `Caps + Enter` mapping in `~/.config/xremap/config.yml` (tracked in `dot_config/xremap/config.yml`) to invoke `screenshot-fullscreen` directly, ensuring an explicit save to `~/Pictures/Screenshots/` and clipboard is always available across all workspaces.
- Validated configuration with `xremap --validate-config` and restarted `xremap.service`.
- Updated documentation in `docs/system/desktop/clipboard-shortcuts.md`, `docs/system/desktop/xremap.md`, and `dot_agents/skills/60pct-keyboard-workflow/SKILL.md`.

### System debloat, orphan package removal and cache/backup cleanup (2026-11-24)

- Created Snapper pre/post snapshots (`687`–`690`) and removed 6 unused/orphan packages (`python-html2text`, `greetd`, `greetd-tuigreet`, `greetd-agreety`, `ly`, `gammastep`), preserving Helium browser, Emacs, and active `veyl` development toolchains.
- Pruned `/var/cache/pacman/pkg` via `paccache -r -k 1` and `paccache -r -uk0` (reclaiming `1.73 GiB`, reducing pacman cache from `3.8G` to `2.1G`), plus stale `~/.cache/*` (`makepkg`, `uv`, `ms-playwright`, `mongodb-binaries`, `yute`, `go-build`, `pip`, `golangci-lint`, `staticcheck`, `prisma`), npm cache, Trash, and stale `/tmp` directories older than 60 minutes (`/tmp` dropped from `921M` to `404M`).
- Removed uninstalled application directories (`vesktop`, `heroic`, `mozilla`, `google-chrome`, `zen`, `qutebrowser`, `lutris`, `.claude-server-commander`, Steam `compatdata/431960` and `compatdata/0`) and dead Dark Souls III remnants (`~/.wine-ds3rando`, `~/Games/CYCLES`, `~/Games/DS3Randomizer`, `~/.config/AmethystModManager`, `me3`/`me3-manager`, DS3 audit backup).
- Removed superseded consolidation/audit archives (`projects-cleanup-20261120-192301`, `media-consolidation-20261111`, historical `tele-*` audit state directories, `fonts-backup-orig`, and old non-save backup snapshots in `~/.backup` and `~/backups`) while keeping active game saves intact.
- Verified post-cleanup state: `pacman -Qtdq` returns zero orphans, `/dev/nvme0n1p6` improved from `108G` (`42G` free, 73%) to `103G` (`47G` free, 69%), and `~/.cache` dropped from `11G` to `5.7G`.

### Starship prompt full directory path display (2026-11-25)

- Diagnosed why nested directory paths (such as `/home/onyx/Projects/veyl/target/dev-preview.oTcBcNyB/source`) collapsed to show only `source`: Starship's directory module defaults to `truncate_to_repo = true`, which automatically truncates all parent path components when inside a git repository or cloned worktree, combined with `truncation_length = 2`.
- Updated `~/.config/starship.toml` (and chezmoi source `dot_config/starship.toml`) under `[directory]` to set `truncation_length = 0` (disables path length truncation) and `truncate_to_repo = false` (prevents repository roots from hiding the full parent directory path).
- Verified live rendering: `starship prompt` now displays the full path `~/Projects/veyl/target/dev-preview.oTcBcNyB/source`. Synchronized documentation in `docs/system/terminal/terminal-shell.md`.

### Sekiro: Shadows Die Twice uninstallation and save data archival (2026-11-25)

- Archived Sekiro: Shadows Die Twice save game files and graphics configuration into chezmoi repository under `saved_games/Sekiro/` and local backups under `~/backups/Sekiro_Saves_Backup/`:
  - Fresh save: `fresh_save/S0000.sl2` (SHA256: `f472ae7d94e4b8ed42218a4196099785cd49425444703636e3c655f53eca083b`) and `S0000.sl2.bak` from `~/.backup/sekiro-fresh-save/`.
  - Windows campaign save: `windows_save/76561197960267366/S0000.sl2` (SHA256: `f630c962b29c2b95a00e3b4983a53a862d3574e52e0b52e6d134e7bf565e05f7`) and `GraphicsConfig.xml` from `/mnt/windows/Users/Administrator/AppData/Roaming/Sekiro/`.
  - Created `saved_games/Sekiro/README.md` documenting file structure, hashes, and Wine/Proton restoration paths.
- Uninstalled Sekiro game files by removing `/mnt/Games/NonSteamGames/Sekiro`, reclaiming ~15 GB on `/mnt/Games` (usage dropped from 342 GB to 312 GB, 371 GB free).
- Cleaned up application launchers: removed `~/.local/share/applications/proton-sekiro-shadows-die-twice.desktop` and pruned Sekiro entry from `~/.config/rofi/custom-games.list` and `dot_config/rofi/private_custom-games.list`.

## 2026-11-29 — Sway tabbed focus shortcuts

- Win+J duplicates Win+H (focus left); Win+K duplicates Win+L (focus right). Arrow focus and Shift movement unchanged. Targeted chezmoi deployment, source/live parity, sway-check (0 failures/warnings), and both IPC registrations verified. No reload. Owner: `docs/system/desktop/sway.md`.

## 2026-11-29 — Focus-aware modifier-safe keyboard scrolling

- Fixed missing Sway socket in xremap-launched scroll clients and replaced brittle client-side coordinate lookup with daemon-side focused-window JSON parsing. Ctrl+Alt+J/K and desktop Caps+Alt/Ctrl+J/K release/restore exact modifiers and emit wheel events through the existing xremap output queue; guard checks decline stale, modified or untargetable requests. Retired the separate xscroll virtual pointer and auto-fork path; retained existing service, no new dependencies or services.
- Validated warning-free build, fixture tests, YAML, source/live parity, active config watch and actual Wayland up/down events with zero modifier flags. Only xscroll restarted; xremap PID preserved. Brave-specific physical-key behavior pending user confirmation. Owner: `docs/system/desktop/xremap.md`. Backup: `~/.local/state/xscroll-focus.0UJ7O7/`.

## 2026-11-29 — PdfCraft routing, Zathura removal, System Shock uninstall and input acceptance

- Preserved PdfCraft desktop PDF defaults and Brave's native PDF behavior; removed Zathura family and exclusively dependent libmupdf (57.98 MiB), stale MIME/desktop/config/window-rule entries. Snap-pac snapshots 748/749; MIME and Sway checks passed, no restart/reload. Browser download-click test pending.
- Uninstalled exact System Shock Remake directory (8.0 GiB); removed its custom-games registration and desktop entry, preserved prefix/saves. Alt+G capture-only menu test confirmed absence and preserved other games.
- User confirmed the keyboard scrolling upgrade working. Read-only health audit reported zero failed units/lifecycle findings; separate concerns recorded in SYSTEM_CONTEXT.md. No unrelated remediation, commit or push. Rollback config backup: ~/.local/state/pdf-game-cleanup.IuwjPt/. Owners: artcraft-suite.md, docs/system/storage/file-management.md, SYSTEM-REPRODUCIBILITY.md, docs/system/desktop/sway.md, docs/system/desktop/xremap.md, docs/gaming/nonsteam/nonsteam-game-download-install.md and nonsteam-run.md.

## 2026-11-29 — Stable fixed-refresh policy and complete System Shock removal

- Persisted both internal output configs with VRR off, render budget off and tearing disabled after reported flicker. Generic nonsteam-run defaults VRR off, with explicit experimental opt-in retained; menu label corrected. Source/live parity, Sway checks and pacing dry runs passed; existing live state preserved without reload.
- Removed remaining exact System Shock compatdata prefix (398 MiB), including saves, at explicit user request after active process and mount checks. No other prefix removed.
- Btrfs counters unchanged from October; identified 6 AGY and 12 Veyl temporary Brave roots. No filesystem repair, browser cleanup, driver change, commit or push. Owners: docs/system/desktop/sway.md, docs/gaming/nonsteam/nonsteam-run.md and nonsteam-game-download-install.md. Config backup: ~/.local/state/display-stable.4wW80S/.

## Windows launcher label

- Renamed the existing Alt+Space desktop entry to Windows. Targeted chezmoi deployment, desktop-file-validate and source/live parity passed. No VM operation or UI redesign. Owner: docs/virtualization/windows/nano11-native-qemu.md.

## 2026-11-30 — Direct Windows actions in Alt+Space

- Added Start Windows and Stop Windows desktop entries, using existing native Nano11 launch and graceful stop commands. Verified visible application metadata and managed/live parity; no VM start/stop, launcher redesign, new service, commit or push. Owner: docs/virtualization/windows/nano11-native-qemu.md.

## 2026-11-30 — Retired unused penetration-testing tools

- Removed exact packages nmap and shortscan-git with snapshots 750/751, nine verified standalone Go binaries and uv-managed cve2poc. Retired PHP2Shell checkout and scanner data to private recovery storage; preserved untracked work. PATH/package checks and residency audit passed. No unrelated packages, shared caches, firewall or SSH changes. Owner: SYSTEM-REPRODUCIBILITY.md. No commit or push.

## 2026-11-30 — Complete PHP2Shell removal

- Deleted the exact retired PHP2Shell checkout after path, mount and process checks. Active and archived paths verified absent; other recovery data preserved. Owner: SYSTEM-REPRODUCIBILITY.md.

## 2026-11-30 — Terminal game cleanup

- Removed snake-asm-bin via dependency-checked pacman transaction. Package and executable verified absent. No other confirmed installed terminal game found in inspected inventories. Kept Matrix animations, defensive tools and unrelated applications. Owner: SYSTEM-REPRODUCIBILITY.md.

## 2026-11-30 — Remove unused terminal apps

- Removed both Matrix animations, Arch Audit, packaged YouTube TUI and NChat. Retired their obsolete managed integrations and preserved personal app data in private recovery storage. Theme preflight, Fish syntax, Sway validation and source/live parity passed. Custom ytui/yute untouched. No restart, commit or push.

## 2026-11-30 — Scoped resource cleanup

- Cleaned ytui's ignored target directory (289.4 MiB), verified installed executables unchanged. Stopped 18 isolated orphan browser test scopes after ownership and activity checks; primary Brave and MCP gateways retained. RAM availability increased and zram usage decreased. No persistent system tuning, no user-profile deletion or unrelated service changes. Owner: SYSTEM-REPRODUCIBILITY.md.

## 2026-11-30 — Targeted storage cleanup

- Purged Pacman archive cache and 67 core dump files, removed GOverlay downloaded component payloads and profile duplicates, preserved profile configuration checksums and benchmark logs. Cache and core directories verified empty; installed GOverlay/kernel retained. Active Veyl compilation preserved. Immediate net filesystem free-space gain ~3.62 GiB. Owner: disk-cleanup-runbook.md. No commit or push.

## 2026-11-30 — Exclusive thematic wallpaper ownership

- Extended central wallpaper policy to 23 curated identities (21 installed), excluded protected donors and recipients and reserved 119 hashes from eligible shared assignments. Rebuilt and verified all 331 compiled themes; Batman 14 originals only. Existing maintenance remains on-demand, no service or watcher. Source/live parity and Batman preflight passed; no palette or image changes. Rollback: ~/.local/state/theme/wallpaper-exclusive.ninBRi. Owner: docs/theme/wallpaper-library.md.

## 2026-11-30 — Super+Escape power menu cancellation

- Fixed empty-selection Lock dispatch and ignored frontend failure status. Synchronized existing Fuzzel layout from live script to chezmoi, retained Rofi fallback, restricted acceptance to Enter, preserved five actions and appearance. 22 mock cases and source/live parity passed. No real power actions, compositor reload or services. Backup: ~/.local/state/powermenu-cancel.tOOith. Owner: docs/system/desktop/sway.md.

## 2026-11-30 — Fuzzel PNG application previews

- Fixed upstream SVG-only large-preview gate for Alt+Space via a local native 1.15.0 patch. Separate cached PNG previews with higher-resolution lookup on demand; preserved row icons and SVG previews. Verified real compositor A/B for Battlefield 4, WhatsApp Web, Aurora Store and GOverlay; launch disabled in tests. Stock checksum guard, fallback, config and source/live parity checked. No system package installs, services or UI layout changes. Build source/patch and binary managed, backup ~/.local/state/fuzzel-png-preview.HThNMs. Owner: docs/system/desktop/sway.md.

## 2026-11-30 — Fuzzel name-based search

- Restricted app matching to name and generic name, excluding generated desktop filenames. Both binaries validated, targeted config applied and parity verified. No launcher layout or service changes. Owner: docs/system/desktop/sway.md.

## 2026-11-30 — Recorder overlay shortcut

- Added Caps+Shift+S universal exact xremap chord and on-demand GPU Screen Recorder overlay helper; updated cheatsheet. Existing recording controls, screenshots and emergency kill unchanged. Validated installed YAML and source/live parity; no xremap restart or new service. Owner: docs/system/desktop/xremap.md.

- 2026-11-30: Changed recorder overlay chord to Caps+B, removed old three-key chord and redundant B passthrough. Updated cheatsheet and input docs; validated and applied without service restart.

- 2026-11-30: Changed recorder overlay chord to Caps+A, restored Caps+B passthrough, updated cheatsheet and input docs; validated and applied without service restart.

- 2026-11-30: User-approved Caps+8 overlay and Caps+9 recording toggle; restored Caps+A passthrough, replaced F8/F9 aliases, updated cheatsheet and input documentation. Validated and deployed without service restart or starting a capture.

## 2026-11-30 — GPU Screen Recorder native 165 FPS recording

- Regular recording profile set to 165 FPS, AV1 10-bit and Very High quality. Retained native monitor capture, MP4/AAC, limited SDR, native non-Vulkan encoding path and existing audio/shortcut/destination settings. Verified hardware capability, saved JSON parity and idle after config reload. No test recording, service change or GPU benchmark. Backup ~/.local/state/gsr-quality.xUuqm3/config_ui.before. Owner: docs/audio/obs-recording.md.

- 2026-11-30: GSR regular recording reduced to 60 FPS for delivery/storage efficiency. Preserved all other settings and physical display refresh. Validated exact config difference and reload; no capture or service restart.

- 2026-11-30: Organized five prior OBS recordings into Recordings/OBS; same-volume no-overwrite rename and inode/size verification. Updated both OBS output paths, preserved GSR and other media. Docs: audio/obs-recording.md, system/media-library.md.

- 2026-11-30: Compact shared Rofi menus to match Fuzzel's minimal visual style (single border, filled selection, dense rows). Updated menu-common and four wider menu overrides; all eight consumer themes parsed and source/live parity verified. Independent theme picker, main Fuzzel config and palette checksums unchanged. No menu behavior or services changed. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Implemented selected Concept D split-pane theme picker as on-demand native GTK3 layer-shell frontend, preserving existing theme backend and legacy Rofi fallback. Live searchable selection/palette preview and 331-theme index verified; no new dependency/service or real theme mutation during tests. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Added on-demand native GTK3 bookmark image preview and bottom web search with engine selector and explicit asynchronous suggestions. Preserved existing bookmarks, URL routing and legacy launchers. Native filter/preview/engine tests and source/live parity passed; no live URL or network test. No packages, services or unrelated menu changes. Owner: docs/system/desktop/sway.md.

- 2026-11-30: Improved existing Swaybar font and spacing, kept Alt+0 and hidden state, hardened native toggle against stale state. Fixed native bookmark/theme search ranking and tightened Rofi/Fuzzel matching. Verified live bar mode/size, Reddit regression tests across native ranker, 15 Rofi layouts, both Fuzzel binaries and GTK preview tests. No services, reload, palette or application action changes. Owner: docs/system/desktop/sway.md.

- 2026-11-30: Restored engine-first GTK web search with Google fallback, removed dropdown/engine-cycling UI, preserved direct bangs and explicit suggestions. Native tests passed; measured on-demand PSS and verified clean exit of all three GTK menus. No service changes. Owner: docs/system/desktop/sway.md.

- 2026-11-30: Enlarged native theme and bookmark pickers and fonts for readability, preserving layout, actions, bottom search sizing and Fuzzel. Native regression tests and source/live parity passed. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Fixed automatic highlighted engine acceptance in native web search; partial engine names select the engine instead of opening Google. Regression tests passed, no other menu changes.

- 2026-11-30: Theme picker only migrated to patched native Foto renderer with animated selection and split-pane metadata/palette previews, using existing theme backend. Coalesced animation timers, retained GTK/Rofi fallbacks; isolated action protocol and deployed adapter tests passed. Total measured isolated PSS 23.60 MiB, no persistent process. Alt+Space and all other menus untouched; actual theme mutations and physical scrolling not tested. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Extended shared patched Foto binary to bookmarks with live local SVG previews, name/host filtering and existing URL dispatch; deployed after isolated visual and selection tests. Full initial PSS 31.54 MiB; renderer after search 23.32 MiB vs GTK 55.25 MiB. Legacy fallback preserved. No other menu migrations, packages, services or keybinding changes. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Retired Velo and stock Foto launcher experiments and cleaned isolated Foto Cargo target at user request (~478.3 MiB allocated candidates). Preserved benchmark evidence, active Fuzzel/Foto binaries and their sources/rollback paths. No package or service changes; Rofi and GTK retained for existing consumers. Owner: docs/theme/theme-implementation.md.

- 2026-11-30: Consolidated ten menu entrypoints onto Fuzzel, keeping Foto for theme/bookmark previews. Preserved action dispatch and existing keybindings; added selection-only keyboard guards, retained clipboard custom actions and restored engine-first bottom search. Isolated selector and installed search-wrapper tests passed; no real system actions or network requests. Rofi screenshot-buffer and legacy fallbacks retained, GTK3 dependencies untouched. Owner: docs/system/desktop/sway.md.

- 2026-11-30: Consolidated the launcher implementation history and matched PSS/CPU/startup evidence into docs/system/desktop/launchers.md. Verified live/canonical parity, corrected stale default-backend descriptions and linked owning docs. Documentation only; no runtime change.

- 2026-11-30: Moved normal Foto bookmarks from Python adapter to native Rust --bookmarks mode; retained visual layout, dynamic colors and URL routing. Verified unit tests, isolated comparison, selection/cancel/theme regression and targeted deployment. Mean initial PSS 19.28 MiB, after search 27.86 MiB, compared with Fuzzel 20.70/21.15 MiB. No new services/packages. Owner: docs/system/desktop/launchers.md.

- 2026-11-30: Evaluated full Foto replacement in isolated tests. Real app catalog PSS 14.93–20.45 MiB animated, warm median 49.4 ms; selector contract 13/20 passed. Documented application search-field regression, missing icon metadata/custom exit codes/Tab navigation and screenshot multi-select blockers in docs/system/desktop/launchers.md. Production configuration unchanged.

- 2026-11-30: Deployed patched Foto for Alt+Space and seven plain-action entrypoints, correcting configured app search fields, PNG/SVG selected previews, Tab wrap and native palette/scale loading. Fuzzel retained for Windows, power and custom actions; Rofi retained for screenshot multi-selection. Seven unit, 22 isolated and five installed-wrapper checks passed; real system actions not triggered. Exact parity and unchanged residency verified. Owner: docs/system/desktop/launchers.md.

**Foto editing regression (2026-11-30):** Caps+U emits Ctrl+Backspace through unchanged xremap. Managed Foto list modes now handle Ctrl+Backspace, Ctrl+Left/Right, Ctrl+Delete and Ctrl+Shift+Backspace, with UTF-8-safe word boundaries and caret drawn at the actual cursor. One Rust unit test and five isolated Wayland key-output cases passed. Deployed binary and patch byte parity verified; physical Caps chords not injected, xremap service/config untouched. Ctrl+A still moves to beginning (also Fuzzel default); full selection/copy/undo parity is separate work. Build job f1d8687650d9443c exit 0, evidence ~/.local/state/foto-lab.nX6Dip/editing-test.json; backup ~/.local/state/theme/foto-editing.AD965k/.

- 2026-11-30: Deployed unified native Foto for all normal managed Wayland selector paths. Added custom codes, multi-select, keyboard-only confirmation, bottom prompt, editing and existing-seat clipboard fixes. 68 Rust/CLI, 33 Wayland, five synthetic screenshot dispatch and five installed checks passed. Old packages retained as rollback; no new dependencies, services, Sway/xremap changes or real destructive actions. Remaining hotplug limitation and benchmark scope documented in docs/system/desktop/launchers.md.

- 2026-11-30: Added automatic debounced Foto web autocomplete and grouped app process picker. 69 Rust/CLI and six isolated Wayland tests passed, five providers checked, grouped fixture and direct installed Google/YouTube suggestion selection verified. No process termination, services or keybinding changes. Combined synthetic wrapper test incomplete; physical verification pending. Owner: docs/system/desktop/launchers.md.

- 2026-11-30: Fixed Foto web-search resize flicker and engine-first latency with Google-first top panel, 150 ms debounce, bounded overlap and session cache; Ctrl+E preserves query when switching engines. 69 Rust/CLI, seven routing, six panel and five real-provider wrapper checks passed. Targeted deployment parity verified. Owner: docs/system/desktop/launchers.md.

- 2026-11-30: Optimized Foto renderer with direct SHM, compositor frame coalescing, lazy wallpaper workers and shared bounded icon rasters. 70 Rust/CLI, 33 interactions, six mocked suggestions and five pixel-identical settled visual checks passed; matched and native menu benchmarks recorded. Targeted deployment verified; Fuzzel navigation CPU remains lower. Owner: docs/system/desktop/launchers.md.

- 2026-11-30: Native Foto web search: 14 engines, seven verified suggestion providers, Amazon India/US, no Python in default web path. 72 offline and 11 interaction tests passed. Deployed with source/live parity. Owner: docs/system/desktop/launchers.md.
