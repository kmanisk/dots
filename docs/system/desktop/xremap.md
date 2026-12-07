# xremap keyboard configuration

**Fresh-machine provisioning (2026-12-07/08, source):** generic xremap is permission-gated with capped retry bursts; the ASUS service behavior is retained. Generic hosts omit the Katana-specific service/autostart; absent xscroll executable skips its unit. No automatic input-group or udev permission changes. Profile rendering passed; physical generic input not tested.

**2026-12-06 Katana reconnect hot-path optimization (deployed):** The existing native shared helper now checks xremap's actual systemd MainPID and input descriptors first, retaining the previous process-scan fallback; ignores BlueZ child-object additions for keyboard discovery; eliminates redundant Connected queries from scheduled retries; refuses to dial on a failed Connected query; and cancels pending connect timers when a connected signal arrives. Existing 2/5/10/30/60-second retry progression, 30-second attachment health check, xremap recovery fallback, and Soundcore connected-peer audio guard preserved. Strict C compilation and audio policy regression tests passed. Sixteen paired read-only --check runs: median 2.985 ms before, 2.166 ms after (27.4% lower), not a physical reconnect benchmark. Activated only bt-keyboard-reconnect.service at 22:41:43 IST; PID 147166 matches cached binary, audio D-Bus owner verified. Katana connected and attached, Soundcore connected; xremap PID 1243 and bluetoothd PID 765 unchanged. Idle RSS/PSS samples 3512/572 KiB before and 3568/774 KiB after, CPU reported 0.0% both; no claim of memory reduction. Service enabled, residency findings zero, no new Bluetooth or WirePlumber journal errors at immediate verification. Physical sleep/wake and profile-switch reconnect latency not retested. Backup: ~/.local/state/katana-reconnect-fast-3_20ekn1/.

**2026-12-06 GSR pause/resume notifications (deployed):** Direct recording initializes paused=false in the per-recording runtime state. Alt+P sends explicit native IPC set-paused true/false, updates the state only after successful acknowledgement, and shows Recording paused or Recording resumed instead of the generic toggle message. State resets on each recording; no extra resident process. Temporary live AV1/AAC capture passed start, pause, resume, stop and ffprobe; Mako notifications 566-569 confirmed all four distinct titles. Temporary media removed, recorder idle with no processes. Native GUI capture retains its own pause control. Physical keypress not injected. Source/live parity and syntax passed. Backup: ~/.local/state/gsr-pause-state-nxknqtbk/.

**2026-12-06 GSR configuration-only GUI (deployed):** Alt+V and Caps+8 overlay shortcuts retired, with cheatsheet entries removed. Fish command gsr-config opens or closes the idle native UI. Alt+R/Caps+9 and Alt+P unchanged; Caps+8 is unassigned. Prior live GUI launch/close, watched xremap inode and zero idle recorder processes verified. Unsupported-profile messages now point to gsr-config. Supersedes earlier overlay hotkey entries. Backup: ~/.local/state/gsr-fish-config-lvrwqrwi/.

**2026-12-06 on-demand GPU Screen Recorder (deployed):** Existing xremap owns exact left Alt+V overlay, Alt+R record, Alt+P pause/resume and Caps+8/9 aliases. Idle native UI is closed; the one-shot `~/.local/bin/gsr-overlay-toggle` controller reads the existing record profile and starts the GPU engine only for an active capture in transient `gsr-gameplay.service` with private runtime IPC. Alt+V launches/closes idle UI through Sway; active native recording/replay/stream is preserved, and direct capture blocks opening a second UI until stopped. Current 15 Mbps AV1 10-bit, 60 FPS, default-output AAC, monitor and Games media destination preserved; game-folder naming uses focused workspace 4 window title (not native game tracker). Advanced capture profiles remain available through native UI. Disabled only the three corresponding app-owned hotkeys to avoid duplicate actions. Verified xremap configuration, matching source/live files and active config watch; start/pause/resume/stop tested with a 1.707 s private temporary recording, ffprobe confirmed 1920x1200 AV1 yuv420p10le and AAC, Mako history confirmed Recording started/ended, and the test file was removed. No recorder process or persistent service remains idle; previous aggregate idle RSS was 134652 KiB (~131.5 MiB). Physical keypress not tested. Backup: `~/.local/state/gsr-on-demand-JeK6SZ/`.

**2026-12-06 source/live reconciliation:** The active watched xremap configuration is the canonical baseline, now rendered from `dot_config/xremap/config.yml.tmpl`. Live and rendered source bytes match; `xremap --validate-config` passes. The source-only held-arrow navigation candidate was also syntactically valid but had not been deployed. It is preserved separately at `~/.local/state/chezmoi-reconcile.vE3dCR/remaining-backup/xremap-candidate.yml.tmpl` (rendered copy in the audit directory); it was not activated. No input service restart, keymap change or live reload was performed. The presentation shortcut retirement is documented in sway.md.
Verified 2026-11-27 against installed xremap-wlroots-bin 0.15.15-1, source YAML and Sway bindings. The configuration is the authority; the physical chords still require user acceptance.

## Runtime and ownership

- Source: `dot_config/xremap/config.yml.tmpl`; target: `~/.config/xremap/config.yml`.
- User unit: `xremap.service`, enabled and active, `--watch=config,device --allow-launch true --ignore "Pulsefire"`. KillMode=process preserves applications launched by the service when it is stopped. Do not restart it merely to refresh watched YAML.
- Katana 60% keyboard and built-in keyboard use the global modmap. CapsLock tap emits Escape (200 ms tap window); hold is a virtual CapsLock modifier. Right Alt becomes Right Super; Right Ctrl is unchanged for Looking Glass capture release. NumLock startup is owned by Sway `20-input.conf`, not xremap.
- The existing `bt-keyboard-reconnect.service` and `xscroll.service` provide reconnect and wheel emulation. xscroll now reuses the existing xremap virtual input device instead of creating a second uinput pointer. Do not add duplicate input daemons. See the historical input reference for the reconnect tests.

## Universal exact actions

| Chord | Action |
| --- | --- |
| Caps+Tab | Start/reconnect Nano11 or toggle WS5 and previous Linux workspace |
| Caps+[ / Caps+' | Brightness +5% / -5% |
| Caps+] / Caps+backslash | Volume up/down |
| Caps+x / Caps+z | NVIDIA vibrance up/down |
| Caps+Space | Fullscreen clipboard only, including games; never archive |
| Caps+Enter | Save fullscreen and copy |
| Caps+Shift+Space | Toggle screenshot buffer |
| Caps+9 / Left Alt+R | Start/stop on-demand GPU recording |
| Left Alt+P | Pause/resume GPU recording |
| Caps+r or Caps+Shift+r | Existing emergency game termination helper |
| Alt+Ctrl+j/k | Wheel down/up |
| Alt+BackSpace | Alt+Left |
| PageUp | Home |

## Desktop exact actions

These rules and the navigation layer below preserve the existing exclusions: cs2, gamescope, eldenring.exe, GTAIV.exe, and app IDs matching ^steam_app_.*. Exact launch rules precede the general navigation layer to prevent extra modifiers from accidentally running helpers.

| Chord | Action |
| --- | --- |
| Caps+w | Process picker (Enter SIGTERM, Shift+Delete SIGKILL) |
| Caps+q | Sway graceful close |
| Caps+BackSpace | Existing Sway force-kill-window |
| Caps+Alt+j/k or Caps+Ctrl+j/k | Wheel down/up |
| Caps+s | Save region screenshot and copy |
| Caps+e | Steam background launcher to WS3 |
| Caps+c | Clipboard picker |
| Caps+v | View current clipboard image in imv |

## Desktop navigation and editing

| Chord | Output |
| --- | --- |
| Caps+h/j/k/l | Left/Down/Up/Right |
| Caps+o/p | Ctrl+Left/Right |
| Caps+n/m | Enter/BackSpace |
| Caps+u/d | Ctrl+BackSpace/Delete |
| Caps+; | End, Enter |
| Caps+i | Ctrl+A, BackSpace |
| Caps+g | Ctrl+A, Ctrl+C, Right |
| Caps+y/f | Ctrl+Z/Ctrl+F |
| Caps+/ | Ctrl+Alt+q |
| Caps+, | Ctrl+A, Ctrl+C |
| Caps+. | Ctrl+V (not a smart-paste launcher) |
| Caps+1 through 7, 0, -, = | F1 through F7, F10 through F12 (8 unassigned; 9 reserved for GSR) |
| Caps+a/b/t | a/b/t |

Navigation retains its previous non-exact modifier behavior. The retired Thunar normal-mode block is not active. Sway owns Super+C/V/Y (clipboard picker), Super+Shift+V (Foto clipboard), Super+Q (close), Super+BackSpace (force kill), Alt+Shift+W (Windows menu) and Super+Enter (system palette). See [Sway](sway.md) and [clipboard shortcuts](clipboard-shortcuts.md).

## Focused-window scrolling (2026-11-29)

- Ctrl+Alt+J/K and the desktop Caps+Alt/Ctrl+J/K chords emit three wheel notches down/up, regardless of the original pointer position. Exact left/right modifier variants release and restore only the keys used by the chord. Right Alt remains remapped to Super.
- The former xscroll client relied on SWAYSOCK inherited from xremap (not present in its live launch environment), used an order-dependent JSON parser and throttled cursor placement for 400 ms. The daemon now resolves the focused view using Sway IPC and json-c, with an unambiguous runtime socket fallback. Every request targets the focused client area; empty workspaces, missing devices, stale requests, failed IPC and held output modifiers fail closed. No output-wide fallback, no background-window targeting, no polling daemon.
- Guarded events are injected into the existing xremap virtual evdev output queue, in the same queue as modifier release/restore. A bounded 4 ms pre-launch and 35 ms restore window applies only to these scroll chords; the request must be younger than 30 ms and neutral before and after target resolution. This trades a small chord-local delay for avoiding Ctrl+wheel zoom; the virtual device is checked, not every unmanaged physical keyboard. No new dependency installation (json-c is already installed).
- Canonical C source: `dot_local/src/xscroll.c`; managed executable: `dot_local/bin/executable_xscroll`. Build: `cc -std=c11 -O2 -Wall -Wextra -Werror ~/.local/src/xscroll.c $(pkg-config --cflags --libs json-c) -o /tmp/xscroll`. The existing systemd unit owns the single daemon; `xscroll --check` is read-only. Manual service control is via `systemctl --user start/stop xscroll.service`; the old auto-fork and separate uinput device are retired.
- Validation: warning-free build, xremap YAML validator, focused-floating/negative-coordinate/empty-workspace fixtures, source/live parity, watched file inode, and actual GTK4 Wayland scroll test with positive and negative deltas and zero modifier flags. Requests with held modifiers were declined during the test. The test window was temporary and exited. Existing xremap PID unchanged; only xscroll was restarted. Physical-key and Brave-specific behavior remain subject to user verification, particularly during long repeats or concurrent physical keyboard use.
- Rollback backup: `~/.local/state/xscroll-focus.0UJ7O7/` (source, binary, and YAML).

## Helper safety and validation

Caps+W uses PID/start-time revalidation, Linux pidfd signaling, verified descendant grouping and protected-workload checks. Duplicate menus are prevented by a runtime lock. Caps+V creates private per-invocation image files and removes them on viewer exit. See the archived guide for earlier implementation evidence.

The 2026-11-27 audit validated the installed YAML, confirmed all direct launch targets exist, retained every unique configured chord/action/application filter, removed duplicate case/order aliases, separated exact action maps from navigation, and updated the interactive cheatsheet. Source/live parity and active xremap PID unchanged; no physical keypress, destructive action, or service restart performed.

```sh
xremap --validate-config ~/.config/xremap/config.yml
systemctl --user show xremap -p ActiveState -p MainPID -p NRestarts
sway-check
```

Edit canonical source, validate, then apply only the intended file. Do not run a second grabbing xremap process. Rollback backup: ~/.local/state/input-docs-audit.nRERuk/xremap.yml. Historical input guide: [archive](../../archive/input/xremap-history-2026-11-27.md).

**User acceptance (2026-11-29):** The user reported the focused-window scroll upgrade working. Preserve the modifier-safe, focus-aware implementation as the accepted input baseline; timing under heavy load and arbitrary applications remains subject to normal testing.

**GPU Screen Recorder shortcut (2026-11-30):** Added exact universal Caps+Shift+S to call the one-shot gsr-overlay-toggle helper. Uses existing gsr-ui-cli status/toggle-show when running, otherwise launches gsr-ui launch-show via the session Sway IPC socket (including fallback for xremap environment without SWAYSOCK). Caps+S screenshots and Caps+R emergency termination remain unchanged. Updated interactive cheatsheet; Bash syntax, xremap validation and source/live parity passed. Existing watched xremap unit PID unchanged, no service restart. Recorder remains idle. Physical chord and cold launch await interactive verification. Backup: ~/.local/state/gsr-shortcut.YUWjSX.

**Shortcut revision:** At user request, replaced Caps+Shift+S with exact universal Caps+B for the same recorder overlay helper. Removed the redundant Caps+B letter passthrough; other chords preserved. YAML validation and source/live parity passed; watched xremap PID unchanged. Physical chord verification pending. Backup: /home/onyx/.local/state/gsr-caps-b.T38Jtj.

**Shortcut revision:** Replaced Caps+B with exact universal Caps+A for the recorder overlay and restored Caps+B letter passthrough. Former Caps+A letter passthrough removed. YAML validation and source/live parity passed; watched xremap PID unchanged. Physical chord verification pending. Backup: /home/onyx/.local/state/gsr-caps-a.JYyyd4.

**Right-hand shortcut revision (2026-11-30):** User approved Caps+8 for overlay and Caps+9 for recording toggle. Restored Caps+A letter passthrough; intentionally replaced Caps+8/9 F8/F9 aliases. Caps+9 calls existing gsr-ui-cli toggle-record and requires the recorder running; Caps+8 can open it on demand. No recording initiated during verification. YAML validation and source/live parity passed, watched xremap PID unchanged. Physical keypress verification pending. Backup: /home/onyx/.local/state/gsr-caps-89.shzZUn.

**Foto editing regression (2026-11-30):** Caps+U emits Ctrl+Backspace through unchanged xremap. Managed Foto list modes now handle Ctrl+Backspace, Ctrl+Left/Right, Ctrl+Delete and Ctrl+Shift+Backspace, with UTF-8-safe word boundaries and caret drawn at the actual cursor. One Rust unit test and five isolated Wayland key-output cases passed. Deployed binary and patch byte parity verified; physical Caps chords not injected, xremap service/config untouched. Ctrl+A still moves to beginning (also Fuzzel default); full selection/copy/undo parity is separate work. Build job f1d8687650d9443c exit 0, evidence ~/.local/state/foto-lab.nX6Dip/editing-test.json; backup ~/.local/state/theme/foto-editing.AD965k/.

**Unified Foto input parity (2026-11-30):** Caps+I, U, O/P, Y and copy/paste output sequences now supported by the native managed Foto renderer; xremap unchanged. Existing-seat clipboard initialization fixed. Isolated Wayland key-output tests passed; physical Caps chords and full keyboard removal/hotplug remain unverified (isolated SCTK/calloop repeat-data panic observed when all virtual keyboards removed). See launchers.md.
