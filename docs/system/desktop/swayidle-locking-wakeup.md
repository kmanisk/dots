# Swayidle, Screen Locking & Hardware Wakeup Architecture

Target machine: ASUS TUF Gaming F16 (FX608JH) · CachyOS Linux (Kernel 7.2.11-cachyos) · Sway (Wayland)

---

## 1. Overview & Pipeline Timeline

Screen locking, display power-saving (DPMS), and hardware suspension are governed by three interacting layers:
1. **Compositor Idle Daemon (`swayidle`):** Configured in `~/.config/sway/config.d/60-autostart.conf`.
2. **Session Locker (`swaylock`):** Invoked with `-f -c 000000` (black background, daemonized).
3. **System Power Management (`systemd-logind` / ACPI):** Manages `s2idle` hardware low-power states.

### Timeline of Inactivity
```
   0 min                  5 min                  10 min                   ~30 min
─────┼──────────────────────┼──────────────────────┼────────────────────────┼────────►
  Activity             swaylock               DPMS Off                  s2idle Suspend
                      (Screen Locked)       (Displays Off)             (Hardware Sleep)
```

1. **300 seconds (5 min):** `swayidle` executes `swaylock -f -c 000000`. The session is locked, but the display remains active.
2. **600 seconds (10 min):** `swayidle` executes `swaymsg "output * dpms off"`. Panel backlight and display outputs enter D3/DPMS off.
3. **Extended Inactivity:** `systemd-logind` transitions the system from idle into hardware suspend (`s2idle`).

---

## 2. Suspend to Idle (`s2idle`) vs Display DPMS Off

Understanding why input devices behave differently requires distinguishing between software DPMS off and hardware `s2idle`:

| State | Compositor & Drivers | Userspace Processes (`xremap`, `sway`) | Wakeup Mechanism |
| :--- | :--- | :--- | :--- |
| **DPMS Off** | Running | **Active** (listening to evdev) | Any Wayland seat input event wakes outputs via `swayidle resume`. |
| **`s2idle` (Suspend)** | Low-power / D3 | **Completely Frozen** (`PM: suspend entry`) | Hardware interrupts (ACPI GPE / PCI PME) only. |

When the laptop enters `s2idle`:
- The Intel SoC enters package low-power C10 state.
- All userspace processes are frozen (`Freezing user space processes completed`).
- Software key-remapping (`xremap`), libinput event dispatch, and Wayland compositor listeners are halted.
- The machine can only be woken by hardware interrupt lines physically routed to the ACPI wake controller.

---

## 3. Peripheral Wakeup Behavior & Root Causes

### A. USB Mouse (Working)
- **Interface:** Intel xHCI USB 3.0 Controller (`0000:00:14.0`).
- **ACPI Node:** `XHCI` in `/proc/acpi/wakeup` (`XHCI S3 *enabled pci:0000:00:14.0`).
- **Sysfs Wakeup:** `power/wakeup = enabled` on the USB mouse interface.
- **Mechanism:** Moving or clicking the mouse sends a USB resume signaling packet to the xHCI host controller. The controller fires a hardware PCI PME / ACPI GPE interrupt to the Intel SoC, immediately waking the system.

### B. Internal Laptop Keyboard (Ignored during Suspend)
- **Interface:** `i8042` PS/2 Controller (`AT Translated Set 2 keyboard`, IRQ 1).
- **Embedded Controller Routing:** Hardware keystrokes route through the ASUS Embedded Controller (EC).
- **Firmware Limitation:**
  - ASUS UEFI firmware for the TUF FX608JH does not map IRQ 1 (`i8042`) as an ACPI General Purpose Event (GPE) wakeup line.
  - While `/sys/devices/platform/i8042/serio0/power/wakeup` reports `enabled`, the underlying ASUS EC does not pass keyboard scan-codes as an unmasked wake interrupt while the CPU package resides in C10 sleep.
  - Consequently, pressing keys on the built-in keyboard cannot wake the hardware from `s2idle`.

### C. Katana S K2 Bluetooth Keyboard (Ignored during Suspend)
- **Interface:** Internal Foxconn/MediaTek Bluetooth 5.3 Adapter (`0489:e122`, USB bus 1, port 14).
- **Wakeup Policy (`/etc/udev/rules.d/81-bluetooth-wakeup.rules`):**
  ```udev
  ACTION=="add", SUBSYSTEM=="usb", ATTRS{idVendor}=="0489", ATTRS{idProduct}=="e122", ATTR{power/wakeup}="disabled"
  ```
- **Rationale:** Bluetooth wakeup is explicitly disabled to prevent rogue wake-loops (e.g. background peripheral reconnects or beacon scans waking the laptop inside a bag).
- **Mechanism:** During suspend, the Bluetooth radio powers down into low-power D3 state. The BLE connection to the Katana keyboard drops. The keyboard cannot communicate with the host until the host is already awake.
- **Recovery:** Persistent reconnect ownership is `bt-keyboard-reconnect.service`, a native C `sd-bus`/`sd-event` helper that subscribes to logind `PrepareForSleep` and re-arms Katana connection after resume. The existing `keep-awake`/`bt-katana` after-resume command remains a one-shot fallback, so recovery does not depend on only one path. Bluetooth wake itself remains disabled; these reconnect mechanisms run only after the host is already awake.

---

## 4. Hardware Wakeup Matrix

| Device | Subsystem | Wake State | Hardware / Firmware Condition |
| :--- | :--- | :--- | :--- |
| **USB Mouse** | xHCI (USB) | **Operational** | ACPI GPE enabled (`XHCI *enabled`). |
| **Power Button** | ACPI PNP0C0C | **Operational** | ACPI power button event line. |
| **Lid Open** | ACPI PNP0C0D | **Operational** | ACPI lid switch sensor (`PNP0C0D:01`). |
| **Laptop Keyboard** | `i8042` / EC | **Inert** | ASUS firmware does not map PS/2 IRQ 1 to ACPI wake in `s2idle`. |
| **Bluetooth Keyboard** | `btusb` (0489:e122) | **Inert** | Wakeup disabled via udev (`81-bluetooth-wakeup.rules`) to guard battery/thermals. |

---

## 5. Diagnostic Commands

Inspect active ACPI wakeup sources:
```bash
cat /proc/acpi/wakeup | grep -E "enabled|Device"
```

Inspect kernel wakeup sources and hit counters:
```bash
sudo cat /sys/kernel/debug/wakeup_sources | grep -E "serio|XHCI|0000:00:14.0"
```

Inspect recent suspend and resume transitions:
```bash
journalctl -b 0 | grep -iE "PM: suspend|nvidia-resume|nvidia-suspend"
```

---

## 6. Overnight Audio & Background Agent Mode (`screen-black`)

When playing long media (e.g. 10-hour rain videos/audio) while running background tasks:
1. **Trigger:** Press **`Win + Alt + L`** or run `screen-black`.
2. **Behavior:**
   - Panel backlight is immediately turned off via `swaymsg "output * dpms off"` in <5ms with zero sleep delays.
   - Pressing **`Win + Alt + L`** again instantly turns the display back on (`swaymsg "output * dpms on"`).
   - In the background, `systemd-inhibit --what=idle:sleep:handle-lid-switch --mode=block` prevents hardware `s2idle` suspend, logind timeouts, and lid-close suspension even if the laptop lid is shut.
   - Automatically pauses `swayidle` (`pkill -STOP -x swayidle`) while sleep mode is active so that idle timeouts, lock events, or switch triggers cannot awaken the screen or suspend the machine.
   - Audio playback (PipeWire/WirePlumber), browser/MPV media players, and Antigravity agents continue running indefinitely with the lid closed.
3. **Restoration:** Pressing **`Win + Alt + L`** cleanly restores DPMS to on, unpauses `swayidle`, releases the low-level inhibitor lock, and returns the workspace to active state.

---

## 7. Keep-Awake, Screen Dimming & Clamshell Mode (`keep-awake`)

To allow headless background execution (e.g. Desktop Commander, AI agents, long compilations) while still protecting the display panel and battery:

### Idle Profiles

| Feature | Keep-Awake Active (Default) | Keep-Awake Inactive (`Win + Ctrl + I`) |
| :--- | :--- | :--- |
| **Idle 120s (2m)** | Dims to 10% when no media is playing | Dims to 10% when no media is playing |
| **Idle 300s (5m)** | Turns off display when no media is playing | Locks session when no media is playing |
| **Idle 600s (10m)** | Display remains off (DPMS) | Turns off display when no media is playing |
| **Resume (Key/Mouse)** | Powers on display and restores brightness immediately; **no password prompt** | Powers on display; prompts for password |
| **Lid Closed** | Powers off `eDP-1` via DPMS; **laptop stays awake** | Powers off screen; **laptop suspends (`s2idle`)** |
| **Background Tasks** | **100% full speed** (CPU, WiFi, Desktop Commander unaffected) | Suspended upon lid close |

### Playback-aware idle handling

`~/.local/bin/media-idle-action` wraps each idle timeout configured by `~/.local/bin/keep-awake` for both keep-awake modes. It checks MPRIS `playerctl -a status` for `Playing` (including muted videos) and PipeWire's `pw-dump` for running application-owned `Stream/Output/Audio` nodes (including audio-only applications without MPRIS). Internal virtual DSP sink nodes without application ownership are excluded; an idle or paused stream does not hold the display awake.

If playback is running when the 120s dim, 300s DPMS/lock, or 600s DPMS timeout fires, that action is deferred. Only while media is actively playing *past an idle deadline*, a detached lightweight watcher polls every 10 seconds; when playback stops it performs the deferred action. Any mouse/keyboard activity triggers the `swayidle resume` hook to cancel pending actions and restore brightness; switching keep-awake modes also cancels watchers. No new permanent background service is installed. Manual `screen-black` (Super+Alt+L) explicitly cancels these watchers, preserving overnight audio/screen-off mode. This is independent of the systemd sleep/lid inhibitor.

Check detection without changing display settings:

```bash
media-idle-action check          # playing (exit 0) or idle (exit 1)
keep-awake status
pgrep -a swayidle
```

### Deployed source hardening (2026-12-02, phase 05)

The six idle/display helpers have been consolidated in
`dot_config/scripts/power/` with existing command aliases preserved.
The newer source synchronizes manual blackout, lid events and resume actions;
brightness recovery retains the exact raw backlight value until successful
restoration, preserves the NVIDIA 5% idle floor and supports old percentage
markers. Inhibitor scope and service transitions are checked. Twenty-three
isolated cases passed. All six live executables and aliases match the source;
Keep-Awake inhibitor and inactive blackout status passed. The running swayidle
process was preserved and still has its old callbacks. New callback activation
and physical lid/sleep/wake testing remain outstanding. See
[script consolidation](script-consolidation.md).

### Architecture
- **Inhibitor Unit:** `keep-awake-inhibitor.service` running `systemd-inhibit --what=idle:sleep:handle-lid-switch --mode=block sleep infinity`.
- **Lid Switch Hook:** Sway `bindswitch --locked lid:on` runs [`lid-handler close`](file:///home/onyx/.local/bin/lid-handler) and `lid:off` runs `lid-handler open`.
- **Systemd Logind Policy:** `/etc/systemd/logind.conf.d/10-lid-inhibit.conf` enforces `LidSwitchIgnoreInhibited=no`.
- **Event Logging:** All dimming, undimming, lid-close, and lid-open actions are timestamped in `~/.local/state/screen-dim.log`.
