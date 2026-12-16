---
name: bluetooth-autoconnect
description: Bluetooth auto-connect and refusal on this machine - the three dialers (bt-autoconnect, bt-auto-trust, blueman AutoConnect plugin), BlueZ block semantics, the audio-device refusal toggle (Win+Shift+Enter), and the bt-select TUI picker. Use when debugging Bluetooth reconnects, auto-connect behavior, block state, refusal, or device selection.
version: 1.6.0
---

## Authority and freshness

This skill is procedural guidance, not a current machine-state authority. Before using any machine-specific path, device name, GPU mode, desktop/session, filesystem, version, or service-state claim below, read `~/.local/share/chezmoi/AGENTS.md`, `~/.local/share/chezmoi/docs/system/SYSTEM_CONTEXT.md`, `~/.local/share/chezmoi/docs/system/SUBSYSTEM_MAP.md`, the owning subsystem documentation, and current repo source; verify live state when available. Higher-authority evidence overrides this skill. Treat dated verification blocks as historical evidence unless re-verified.

# Bluetooth auto-connect & refusal

Verified 2026-10-19 against live system (BlueZ 5.87, kernel 7.2.11-cachyos).

## Current policy (2026-12-11; supersedes historical fixed-profile and foreground-only sections)

Read current docs/system/desktop/xremap.md and docs/audio/AUDIO_ARCHITECTURE.md before changes. The single native bt-keyboard-reconnect.service owns both selected audio and trusted Katana HID reconnect. It serializes automatic connection calls, guards sleep/adapter/BlueZ state, protects existing audio peers, backs off offline audio to 300 s, and checks actual keyboard evdev instead of assuming a connected link is usable. Never force a disconnect, trust, unblock, or xremap restart merely to repair an absent HID endpoint. The legacy root-owned keyboard-add udev restart rule is still present and must not be changed without explicit privileged approval. Profile selection is independent of the hardware slot and address: any paired/trusted/unblocked Katana HID profile is eligible, connected profiles win, and offline candidates rotate after each attempt. Manual bt-katana submits a request to the same native owner. Physical hardware profile transitions remain unverified after the latest update. The older policy below is historical where inconsistent.

## Devices

- Adapter `AC:F2:3C:9F:5C:FE` (hci0, RTL8852). Adapter must stay powered.
- soundcore Q20i `B0:38:E2:78:9B:FE` - audio, switched per device by `bt-select`.
- Boult BassBox `9E:74:98:79:5D:15` - audio, switched per device by `bt-select`.
- Katana keyboard (K1/K2/K3 or future profiles): dynamically discovered by family name/alias and trusted paired HID capability, no fixed address or Fn-slot preference; never enumerated by audio refusal toggle.
- Any future paired audio device is picked up automatically: Audio Sink/Source (110a/110b), A2DP (110d), Handsfree (111e), Headset (1108) UUIDs, `audio-*` Icon, or Class major 4 (A/V). Audio wins over HID, so a headset exposing an HID profile is still refused.

## Auto-connect dialers (removed 2026-10-19)

The user asked for no background services. `bt-autoconnect.service` and `bt-auto-trust.service` were disabled, removed from `~/.config/systemd/user/`, and forgotten from chezmoi. No process dials devices now; the TUI runs in the foreground and nothing survives it. The scripts `~/.local/bin/bt-autoconnect` and `bt-auto-trust` remain on disk as manual tools only. `blueman-applet` is not running and its AutoConnect `services` list is empty, so the plugin is inert even if launched. A checked (unblocked) device can still reconnect itself when powered on, because BlueZ accepts incoming connections; block it to prevent that.

Re-confirmed 2026-10-29 for audio devices: no audio watcher was added; a proposed tiny D-Bus dialer was declined, so audio-device management stays foreground-only. Device-initiated reconnect is NOT reliable for the Boult BassBox: it stayed disconnected through a 45 s watch until `bt-select` or `Win+Shift+Enter` dialed it. The Katana keyboard is different: as of 2026-11-01 it relies on BlueZ's native BLE HID reconnect policy, not a custom resident Python daemon.

Historical behavior, kept for debugging if a dialer ever comes back:

- `bt-autoconnect.service` -> `~/.local/bin/bt-autoconnect --daemon` (targets from `~/.config/bt-autoconnect/devices.json`). Redials 2 s after any target reports `Connected: no`; retries offline targets with backoff 20 s -> 300 s cap; also on resume and adapter power-on. Patched 2026-10-18 to skip `Blocked` targets.
- `bt-auto-trust.service` -> `~/.local/bin/bt-auto-trust`. Trusts every paired device; at start+5 s dials (`bluetoothctl connect`) every paired+trusted+disconnected audio device; routes audio to it on connect. Patched 2026-10-18 to skip `Blocked` devices.
- `blueman-applet` (systemd user unit `blueman-applet.service`), plugin `AutoConnect`: dials every device in dconf key `org.blueman.plugins.autoconnect services` on startup, on adapter power-on, and **every 60 s** (`AutoConnect.py: GLib.timeout_add(60000, self._run)`). It does NOT check `Blocked`. The list was emptied on 2026-10-19 (`dconf write /org/blueman/plugins/autoconnect/services "@a(ss) []"`) because every audio device is now refuse-able; keep all audio devices out of it. If a device refuses to stay disconnected, check this key first.
- CLI: `bt-autoconnect -s` (status), `-o` (one-shot), `--add MAC NAME`, `--remove MAC`.
- Neither custom daemon's stdout reaches the journal on this system; verify behaviorally.

## BlueZ `block` semantics (kernel + BlueZ 5.87 source-verified)

- `bluetoothctl block <mac>` => MGMT_OP_BLOCK_DEVICE -> kernel `hdev->reject_list`.
  - Incoming BR/EDR connection requests from the device are rejected in `hci_conn_request_evt`.
  - BlueZ skips profile setup for blocked devices -> no A2DP, no PipeWire sink, no audio attached; a dialed blocked device shows a `Connected: yes` half-link with no audio plus `search_cb ... error updating services: Connection timed out` journal spam.
  - Outgoing `Connect()` is NOT filtered -> every dialer must skip `Blocked` itself. Daemons patched 2026-10-18; blueman's AutoConnect plugin cannot, so refused devices must stay out of its `services` list.
- Blocked state persists in `/var/lib/bluetooth/<adapter>/<mac>/info` (`Blocked=true`).

## Refusal toggle & picker

- `Win+Shift+Enter` -> `~/.local/bin/bt-refuse-toggle` (sway bind in `~/.config/sway/config.d/40-keybindings.conf`; chezmoi source `dot_local/bin/executable_bt-refuse-toggle`). One-shot foreground command; it acts on the user-selected set of audio devices.
- Selection: `~/.config/bt-autoconnect/selection.txt`, one MAC per line (`#` comments allowed). Missing file = every paired audio device (legacy behavior); present but empty = nothing is toggled, a notification asks to run the picker.
- Picker: `~/.local/bin/bt-select` (modern pure-bash TUI with Vim keybindings: `j`/`k` navigate, `Space` toggle, `a` toggle all, `Enter` apply, `q`/`Esc` cancel) lists paired audio devices with connection and refusal status. OK applies immediately and writes the checked MACs to `selection.txt`:
  - checked -> `bluetoothctl unblock` + parallel connect for every checked device that is disconnected. Each `bluetoothctl connect` is allowed to reach its own page timeout; there is no `timeout` wrapper (see the `br-connection-busy` note). Results are reported as `[ACTIVE]`, `[CONNECTED]` or `[OFFLINE] (powered off / out of range, stays allowed)`;
  - routing: if exactly one checked device ended up connected, its `bluez_output.<mac>.1` sink becomes the default and current sink-inputs are moved to it. Two live checked sinks are left alone so the existing default stands. Before 2026-10-29 routing only ran when exactly one device was checked, so "both checked, one actually on" got no routing at all;
  - unchecked -> `bluetoothctl block` + disconnect.
  It never lists input devices. Unchecking alone only removed the device from the keybind set, so the dialers or the speaker itself could still reconnect it; the apply step is what makes OFF durable.
- Read-only helpers: `bt-refuse-toggle --list` prints `MAC<TAB>NAME<TAB>blocked<TAB>connected`; `--selected` prints the effective selection. Single-pass inspection eliminates redundant BlueZ queries.
- Refused state = every selected device has `Blocked: yes` -> pressing allows: unblock all + non-blocking background connect each (zero UI lag, and no external `timeout` wrapper so the dial ends at the BlueZ page timeout instead of being killed mid-page). Anything else -> pressing refuses: block all + disconnect each. Notification lists the device names.
- Historical keyboard auto-connect (fixed preference superseded 2026-12-11): Katana S K2 (`6C:3A:B3:21:55:D5`, dynamic discovery) uses BLE HID over GATT (HoGP UUID `00001812-0000-1000-8000-00805f9b34fb`). As a BLE peripheral, it advertises when awake. Auto-connect relies on:
  1. `/etc/udev/rules.d/50-bluetooth-power.rules`: keeps the Realtek RTL8852 Bluetooth radio available for wake advertisements.
  2. `~/.local/bin/bt-keyboard-reconnect` & `bt-keyboard-reconnect.service`: Dedicated, ultra-lightweight native C D-Bus daemon. Discovers Katana profiles via `org.bluez.ObjectManager.GetManagedObjects` and favors paired Fn+X (`6C:3A:B3:21:55:D5`) if multiple matching objects exist. Watches disconnects, BlueZ daemon ownership/restart, resume, session unlock, adapter power-on, and new device objects; retries non-blocking `Connect()` with a 2-to-60-second backoff, continuing indefinitely while offline. BlueZ native `ReconnectAttempts=7` expires after its configured 127-second attempt window. Reconnection cannot occur while the peripheral is off or selected on another hardware profile, but retries continue for when Fn+X is advertised again.
  3. `xremap.service`: runs `--watch=config,device`, so it dynamically discovers input devices without requiring full restarts; the reconnect daemon checks `/proc/<pid>/fd`, waits for a second check two seconds later if still unattached, and only then restarts xremap through user D-Bus if needed.
  4. `/etc/udev/rules.d/99-xremap-keyboard.rules`: retained as a hardware-level attachment backstop for newly added keyboards.
  5. `~/.local/bin/bt-katana`: one-shot manual/login/resume fallback with discovery (`bluetoothctl devices`) that prioritizes paired Fn+X, without external timeout wrappers (which previously caused `br-connection-busy`).
- Logging: normal connection retries and timeout/in-progress responses no longer spam logs. Diagnostics remain at `~/.local/state/bt-keyboard-reconnect.log` (64 KiB rotation plus `.old`), with state changes and deduplicated unusual errors; the user journal was not available in the current inspection. Startup's compiled-binary cache no longer requires a C toolchain unless rebuilding. Live startup, `--check`, and manual helper passed 2026-11-15. Physical Fn+Z/C to Fn+X and extended-sleep acceptance remains untested after this hardening.
- Safety: the selection is intersected with `audio_devices()`, so the Katana S K2 (or any input-only device) is never blocked or disconnected even if its MAC is hand-added to `selection.txt`.
- `bt-refuse-toggle --dry-run` previews without changing state. Notifications via mako (`x-canonical-private-synchronous:bt-refuse`).
- Verified 2026-11-02: audio auto-dialer services remain completely absent and foreground-only (`bt-select` / `bt-refuse-toggle`). The Katana BLE keyboard auto-reconnect is handled by `bt-keyboard-reconnect.service` and verified live upon wake.

## Debugging quickies

- State: `bluetoothctl info B0:38:E2:78:9B:FE | grep -E "Blocked|Connected"`.
- Allow: `bluetoothctl unblock <mac>`; refuse: `bluetoothctl block <mac>`.
- Unknown dialer hunt 1 (userspace): `sudo dbus-monitor --system "destination='org.bluez'"`, then resolve the sender: `busctl --system call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus GetConnectionUnixProcessID s ":1.x"`.
- Unknown dialer hunt 2 (kernel): `sudo btmon` - host dials show `HCI Command: Create Connection` plus `Connection Locally Initiated`; device-initiated pages are rejected by the kernel block.
- Journal: `avdtp_connect_cb ... Host is down` / `search_cb ... Connection timed out` = something is dialing an offline/blocked device.
- `br-connection-busy` on connect (2026-10-29 root cause): a previous `bluetoothctl connect` was killed by an external `timeout N`. Killing the client does not cancel the in-flight HCI Create Connection, so the kernel keeps the page pending and every later attempt on that device returns `br-connection-busy` until it expires. Never wrap `bluetoothctl connect` in `timeout`; let `Connect()` return `br-connection-page-timeout` on its own (~5-20 s). Both `bt-select` and `bt-refuse-toggle` were fixed accordingly, and back-to-back dials of an offline device now return clean page timeouts.
- False negative "device offline" while it sits at RSSI -46: a 5 s connect window is too short for the BassBox, and the killed client left the busy state. Verify with an un-timed `bluetoothctl --timeout 30 connect` before concluding a device is off.
- bluetui has no block/refuse action (connect/disconnect/pair/trust only); its disconnect is a one-shot hang-up that auto-dialers intentionally undo.
