# ROGTUI: High-Performance Hardware Control Center

**2026-12-11 ROGTUI v0.1.7 upgrade handover patch:** Installed corrected daemon launch path for unlinked executable images; exact Unix path normalization shared with process identity, fail on missing replacement, propagate spawn/stop errors. Real procfs atomic replacement fixture and missing-executable tests passed; 109 total tests, strict Clippy, fmt, all-target check, locked release build, compatibility and mock ROG passed. Diagnostics recognized the still-running previous daemon PID 398472, saved AmbientAudioSync, brightness 2, mode 0. Existing daemon left untouched; full physical handover/soak remains unqualified. No new dependencies, permission changes or publication. Installed SHA-256 e0f1eeeb613f00f51e312e534736bcf9d86d81d5de303d477227e83aba0b7564; backup/evidence `~/.local/state/rogtui-handover-Zo0d4p/`.

**2026-12-11 ROGTUI v0.1.7 local feature candidate:** Installed versioned build incorporating all reliability and redraw/capture patches plus named power profiles (platform mode/charge limit only, validated apply/readback/best-effort rollback), existing-DSP audio spectrum meters, and battery diagnostics with no fabricated health/cycle/charge values. 107 tests, strict Clippy, fmt, all-target check, locked release build, compatibility/mock ROG, isolated read-only profile save/list/show with name close and duplicate rejection, and mock PTY battery/spectrum render passed. Live battery 88.347/90.004 Wh, 98% health, reported zero cycles; no discharge estimate. Physical profile apply/rollback, fan writes, firmware readback, multi-battery aggregation, device switching/handover/soak and actual capture cost remain unqualified. No dependencies, permissions or publication changed. Existing UI preserved; public v0.1.6 unchanged. Local SHA-256 6ee47f74cbe75917ca2fba346117241dabc6ff8c566654cdd7e7640c3cbed42b; backup/evidence `~/.local/state/rogtui-v017-9TzlH9/`.

**2026-12-11 ROGTUI redraw/capture recovery candidate (installed locally):** Redraw only for visible changes instead of every software-effect frame; retain live mic meter/status updates, cap AC polling at 250ms. Capture pipe read deadlines 2s for audio blocks and screen frames, preserve 10ms PCM and 33ms reactive cadence. 102 tests, strict Clippy, fmt, all-target check, locked build, compatibility, diagnostics and mock passed. One 5s mock PTY Color Cycle A/B per binary: CPU 30->10ms, write syscalls 113->72, PTY bytes 820->0; not measured real capture cost. Existing AudioPulse daemon left running, next launch uses candidate. No permission/dependency changes or release. Physical capture stall/handover, LED latency and active CPU/RAM/soak remain unqualified. SHA-256 0066b6d9573c1978de2e9262aa3cfb529a95be00af6fe1c72126bc2bc529b9f5; rollback/evidence `~/.local/state/rogtui-perf-1wwfda/`.

**2026-12-11 ROGTUI hardware write reliability candidate (installed locally):** Shared checked RGB edits and failure reporting, fan snapshot/activation/readback with verified best-effort rollback, firmware brightness/power checks, bounded RGB failure retries, safe non-mutating --close, mock command isolation, --diagnostics. 100 tests passed after correcting intermittent lease reacquisition with explicit flock unlock; strict Clippy, fmt, all-target check, release build, compatibility, mock ROG, isolated stale-PID CLI and installed diagnostics passed. Actual saved AudioPulse, brightness 2, native mode 0; existing UI left running. No physical fan or GPU writes, permission changes, new dependencies or publish. Fan PWM rollback is percentage-based; physical fan/firmware persistence, exact volatile RGB readback, full device switching/handover/soak unqualified. Installed SHA-256 3d18e7da124c488ecad1147a22e80076d55e7700fc7356a9766bbaf4896cd0b2; rollback/evidence `~/.local/state/rogtui-controls-rh8Ao7/`. Manifest remains v0.1.6.

**2026-12-11 ROGTUI reliability candidate (local patch):** Installed uncommitted v0.1.6-based reliability changes from ae38001: role/engine leases, validated process identity and pidfd stop, removed automatic sudo/chmod fallback, layout-aware ambient capture and asynchronous bounded audio source rediscovery. 96 tests, strict Clippy, fmt, all-target check, release build, installed compatibility/ROG mock and 4s live capture worker probe passed (first ambient color 100ms; both stops 0ms at integer-ms resolution). No new dependencies or changes to existing sysfs permissions; no session forcibly terminated. Live audio-device switching, multi-output hotplug, UI/daemon handover, remaining write-error handling and long soak unqualified. Local executable hash 2c32803e0f805874c909fe1a897ba4e25fde077e42de971819a1a3c582bd38ae; public GitHub/crates.io v0.1.6 unchanged. Rollback/evidence `~/.local/state/rogtui-reliability-lapep7/`.

**2026-12-11 ROGTUI clean v0.1.6 baseline:** Scoped cargo clean removed the project target directory (16,069 files; Cargo reported 8.4 GiB; du before 8,469,549,056 bytes). Measured filesystem available space increased from 6,217,469,952 to 9,669,111,808 bytes (3,451,641,856 bytes). Btrfs accounting may differ from file totals. Installed v0.1.6 hash and Git status unchanged, release archive checksum and installed compatibility verified. Source, release assets, rollback backups, dependency cache and other projects preserved. Next build will recreate target. Evidence: ~/.local/state/rogtui-v016-DVYs4l/target-cleanup.log.

**2026-12-11 ROGTUI v0.1.6 crates.io publication:** Published the unchanged GitHub tag ae38001 with cargo publish --locked; packaged 56 files, package verification passed, registry publication and cargo search confirmed 0.1.6. GitHub Actions completed successfully (run 48733621640). Local binary, GitHub and crates.io synchronized; no source, hardware or release-asset changes. Evidence: ~/.local/state/rogtui-v016-DVYs4l/crates-publish.log. Physical ROG and end-to-end LED latency remain unqualified.

**2026-12-11 ROGTUI v0.1.6 (GitHub release and local deployment):** Main/tag ae38001; version-only release title, concise Improved/Fixed changelog and CHANGELOG.md. Includes hardware-authoritative RGB shortcut sync, atomic state writes, reactive audio cadence and contextual RGB controls. 90 tests, strict Clippy, fmt, all-target check, locked release build, package listing and live compatibility/mock checks passed. Linux archive and separate SHA256SUMS verified against GitHub asset digests. Installed binary matches release; SHA-256 fc47adff3a8fb4fd6872b573e39b3fc3c42ea59c8fa5305de3113bae9376c192. Existing RGB daemon upgraded with Audio Wave and High brightness, saved configuration preserved. No new hardware changes or dependencies. ROG-only hardware remains experimental, physical LED latency/active-effect CPU/RAM unqualified. Crates.io unchanged (GitHub-only scope). Backup/evidence `~/.local/state/rogtui-v016-DVYs4l/`.

**2026-12-11 ROGTUI contextual RGB controls (installed local patch):** Footer/help/CLI status and supported field checks reflect selected effect; no manual preset/picker/hex for automatic colors. Disabled shortcut and stale editor guards, contextual navigation, actual animation speed/direction support, software palette sentinel fix. 90 tests, strict Clippy, fmt, all-target check, locked release build and live compatibility/mock checks passed. Earlier 33ms reactive timing and Fn-key sync preserved. User confirmed latency improved; no new physical effect-latency measurement. Atomic local executable replacement; running session left untouched. SHA-256 df5c531104195edf0984a58045aa0854148666a17380eb45821b471ed5900e96. Rollback/evidence `~/.local/state/rogtui-contextual-rgb-dL85l6/`. No push/release; public v0.1.5 unchanged.

**2026-12-11 ROGTUI reactive RGB latency (installed local patch):** Voice/audio/ambient-audio 10ms PCM blocks, requested parec latency 15ms/process 10ms; shared 33ms frame target vs 50ms, normalized decay, improved Audio Wave attack. Actual monitor probe median block delivery 21.36 -> 10.70ms, first 42.76 -> 30.84ms; not end-to-end latency. Ambient grim measured median wall 81.07ms/child CPU 71.12ms; retain crop/scale, min period 140ms and sleep >=2x capture duration (adaptive duty bound, no measured CPU reduction), failure backoff 1s, new frame weighting 35->65%, clear stale worker sample. Live monitor+ambient worker probe 4s, first valid ambient color 60ms, both stops <1ms at integer-ms resolution. 86 tests, strict Clippy, fmt, all-target check, release build, installed compatibility/mock pass. No RGB hardware writes in capture probes; no mic recording, audio/image storage, routing, permission/service changes. Physical mic/screen-to-light latency, active CPU/RAM A/B, gaming FPS impact and long soak unverified. Prior hotkey fix preserved. Installed SHA-256 7b9a5a9ae6798220bfb21f8fe2ac8f030c50181cc885be380887bf87fc27d221; rollback/evidence `~/.local/state/rogtui-reactive-kaxjZd/`. Local/uncommitted, public v0.1.5 unchanged.

**2026-12-11 ROGTUI RGB hotkey synchronization (installed local patch):** Confirmed hardware brightness 3 vs stale rgb_state.toml brightness 0; old CLI falsely reported Off. Shared readback reconciliation makes hardware brightness/native mode authoritative, preserves compatible software intent, polls hardware at 500ms plus file changes, and suppresses software writes after read failure. Atomic state writes and bounded lock serialize shortcut/RGB edits; brightness clamps supported levels without rewriting native mode/colors. Existing Fn+F2/F3/F4 Sway bindings already invoke down/up/next-mode; live and managed config match, unchanged. 84 tests, strict Clippy, fmt, all-target check, release build, installed compatibility/mock checks passed. Isolated real terminal acceptance verified visible selection for all four brightness levels, direct D-Bus changes without TOML writes, Static -> Breathe via Aura command, and concurrent down commands; original brightness 3, mode 0, original mode/Breathe data, user RGB state, Balanced/60% restored. Physical keypresses not tested; exact volatile RGB colors not independently readable. Installed SHA-256 ace4da74f7df54caeb56f37b5aae1aa853644f39213ac6372aea5dcd05c30a4a. Rollback/evidence `~/.local/state/rogtui-rgb-sync-5E1Ztg/`. Changes local/uncommitted, public v0.1.5 unchanged.

**2026-12-10 ROGTUI v0.1.5 (GitHub release and local deployment):** All pending hardware qualification and memory improvements published on main/tag 107dfea; version-only title v0.1.5, Linux x86_64 archive and separate SHA256SUMS verified against GitHub asset digests. Cargo manifest, lockfile and PKGBUILD bumped. 80 tests, strict Clippy, fmt, all-target check, locked release build, package file listing, compatibility and mock ROG checks passed. Installed executable matches release; SHA-256 154d09a77c7e1b56daee3c192ef0e4eb718d8b7b85a04705604df113efa7bf1c. Prior live measurements: ~8.45 MiB sustained Dashboard PSS (70.4% below baseline); transient NVML peak ~29 MiB and higher active-monitoring CPU. Optional resident mode retained. ROG-only lid features implemented but not physically tested. CI workflow added; hosted run not yet qualified. Crates.io unchanged at 0.1.4 (this request scoped to GitHub). Backup/evidence `~/.local/state/rogtui-v015-xBCaho/`. No unrelated changes.

**2026-12-10 ROGTUI lazy NVML memory optimization (installed local candidate):** Real-backend NVML init isolated as dominant PSS cost; scoped samples default, three-second cache, PCI bus-ID lookup, optional `ROGTUI_NVML_RESIDENT=1 rogtui` retains context only during GPU demand. No NVML init on connection or non-GPU sensor reads; Dashboard/Fan/Heatmap/logging request GPU metrics, other effects and idle tabs avoid NVML. Live actual GPU temperature/utilization/power and library lifecycle verified in both policies. Final PTY Dashboard PSS median 28.54 -> 8.45 MiB (70.4% lower), RGB/System 8.47 MiB. Resident Dashboard 29.50 MiB; releases to ~8.4 MiB on idle tabs. Scoped active CPU tradeoff: baseline 0.265%, final scoped 1.527%, resident 0.579% of one core in short sequential samples. 60s real Dashboard soak: PSS median 8.46 MiB, observed peak 29.03 MiB, CPU 1.665% one core, clean exit. Sustained memory improved, not guaranteed peak RAM or active-monitoring CPU. 80 tests, strict Clippy, fmt, all-target check, locked release build, installed compatibility and ROG mock passed. Balanced, 60% charge, AC and RGB brightness Off preserved. No new dependency/service/GPU-mode change, actual suspended/multi-GPU and physical ROG/audio/ambient qualification pending. Binary SHA-256 9333863878399b01292596f3bc66474fc00cc067f62d45336ef953f45bd4c1b1. Rollback/evidence `~/.local/state/rogtui-memory-opt-NDiPNJ/`. Source changes local/uncommitted, based on main 221a503; no version bump/push/release.

**2026-12-09 ROGTUI hardware qualification/reliability (installed local candidate):** Based on main 221a503; 77 tests, locked all-target check, fmt, strict Clippy, release build and installed compatibility passed. Reversible actual backend tests Quiet/Balanced, charge 60/65/60 and keyboard brightness Off/Low/Off independently checked with sysfs/D-Bus; original Balanced, charge 60%, AC connected, RGB mode 0 and brightness 0 restored. Discrete controls check readback; AC/battery choices use advertised profiles; failed writes and partial policy updates reconcile state in tested UI paths. Static System About data cached, display is session snapshot. In 3 mock PTY runs per build with 100 System selection events over 5.01s, median TUI+reaped child CPU fell 1810 to 50ms (97.2% specific workload; not whole-app speed). Replaced previously yanked pin-project-lite 0.2.17 and serde family 1.0.229 with non-yanked 0.2.19/1.0.230. Added CI workflow (local equivalent verified, hosted not run). ROG lid controls experimental: implemented, but not tested on real hardware; mock unchanged. No real fan-curve writes, GPU changes, ROG lid writes or physical capture quality tests. Additional model/version compatibility, multi-device selection, hotplug, image/GIF playback, ScreenPad/XG Mobile remain unqualified or unimplemented as documented. Installed binary SHA-256 5449e24fbd52e91d1abd728c3d1843a51a3127bb6e17a11d29ad1a87d1aef9a4. Rollback/evidence `~/.local/state/rogtui-qualification-oyTIXa/`. Changes local/uncommitted; no version bump, push or release; published v0.1.4 unchanged.

**2026-12-09 ROGTUI capability-aware local build (installed):** Startup discovery uses asusd ObjectManager for Aura device paths, advertised modes/brightness/power zone, Armoury nodes, and typed AniMe/Slash lid properties. RGB shows supported lid controls only; `rogtui --capabilities` inventories hardware; `rogtui --mock-rog` simulates lid controls without capture or persistent state. Live asusctl 6.5.0 TUF detected four native modes/brightness levels, eleven Armoury objects and zero lid controls. 74 tests, strict Clippy, fmt, release build, real and synthetic PTY smoke, installed compatibility check passed. Balanced/60% limit unchanged. Physical ROG lid writes not tested; discovery is startup-only; unimplemented attributes remain diagnostic. Capability changes committed and pushed to GitHub main `221a503` after 74 tests, all-target check, fmt and strict Clippy passed again. No version bump or new release; published v0.1.4 unchanged. Backup/evidence: `~/.local/state/rogtui-capabilities-gVCtOa/`; binary hash f9f87c72806cf67aacb5bf05f4eb227dde2612ab33064c103ba22c426bcaf475.

## Verified release v0.1.4, 2026-12-09

**2026-12-09 ROGTUI v0.1.4 (deployed and published):** GitHub main/tag `e9a2984`, version-only release title `v0.1.4` and verified Linux x86_64 archive/checksum assets; crates.io `0.1.4` published and searchable. Atomically installed matching release at `~/.local/bin/rogtui`, original Balanced profile and 60% charge limit restored after actual Dash/Power h/l tests. 69 tests passed in debug and release, formatting, warning-denied Clippy, all-target check, package verification, compatibility and 62.4-second isolated mock PTY soak passed. Real idle RGB median main-thread context switches 37.17 -> 10/s and process CPU 1.00 -> 0.167% of one core (three 6-second samples per build); PSS 29226 -> 30206 KiB, startup median 65.38 -> 86.33 ms with substantial variation. No startup/memory gain or physical audio/display quality claim. Idle polling 250ms, active animation 50ms; capture worker cancellation, EOF/backoff, buffer reuse, theme cache and mock isolation; automatic profile transitions reload fan curves and discard stale edits with status. No new dependency/daemon or GPU change. Cargo publish warned about pre-existing locked yanked pin-project-lite 0.2.17, serde/serde_core/serde_derive 1.0.229; publication succeeded, update/requalify for next version (do not rewrite immutable tag or crate). Rollback and evidence: `~/.local/state/rogtui-v014-wd9Zv3/`. Binary SHA-256 `fa32c519bd066ae62655a01cd03a3e0686536942b5e0e2d84b7378ab5b0ad408`.


## Verified deployment, 2026-12-09

**2026-12-09 ROGTUI performance and profile navigation (deployed):** `~/Projects/rogtui` main `a50a26b` pushed to GitHub and matching release executable installed atomically to `~/.local/bin/rogtui` (version remains 0.1.3). Median live telemetry refresh 28.708 -> 8.721 ms (8 samples per build); non-telemetry RGB views skip full sensor polling. Mock dashboard rendering median latency reduced 4.7–8.9% across three terminal sizes with identical pre-footer-change buffer hashes. Dash h/l and arrows now cycle profiles; Power profile row shares the same implementation and unsaved fan-curve guard. Actual h/l Quiet/Balanced transitions verified on both tabs via sysfs and asusd; original Balanced profile and 60% charge limit restored. 61 tests, check, Clippy with existing warnings, release build, compatibility check and diff check passed. Pre-existing global formatting debt remains. No new daemon or dependency, no version/release publication, no GPU change. Rollback executable: `~/.local/state/rogtui-phase2-dneQkB/rogtui.previous`. GitHub screenshot rollback preserved; previous local commit retained in backup branch. Benchmark limitations and reproduction in project `docs/telemetry-performance.md`.


## Verified corrections, 2026-10-23

`~/Projects/rogtui` commit `8ea021a` corrects the compatibility check to query
`xyz.ljones.Asusd`, matching both the backend and the observed system bus.
The installed release now reports asusd correctly.

Mock backends no longer save into live RGB preferences. Persistence tests use
an explicit temporary path; theme tests read an explicit home path instead of
changing process-wide `HOME`. The former parallel suite failed at state loading;
the corrected suite passed 57 tests with isolated state. Hardware profiles,
charge limit (60%), fan curves, MUX mode, and lighting were not changed.

The initial test run did overwrite saved mock RGB preferences before this bug
was discovered. Lighting remained off; the exact earlier saved RGB preference
cannot be recovered from the collected evidence. See the
[audit](../archive/audits/workstation-audit-2026-10-23.md) for this limitation and binary rollback.
The saved brightness was aligned with the observed firmware Off state after
confirming it still matched the test output; this did not write hardware.

The current UI still has a 50 ms ticker with throttled hardware refreshes;
earlier claims that all static views block solely on input are not verified by
the current source. No idle-performance improvement is claimed.

A lightweight, zero-overhead Terminal User Interface (TUI) for ASUS ROG and TUF gaming laptops running Linux (CachyOS / Arch Linux).

rogtui interfaces directly with `asusd` (v6.5+) and `supergfxd` (v5.2+) via asynchronous system DBus calls (`xyz.ljones.Asusd`, `org.supergfxctl.Daemon`), sysfs attributes, and Linux hwmon interfaces. It provides a keyboard-driven alternative to heavy graphical software like ASUS Armoury Crate or G-Helper, consuming approximately 4 MiB of resident memory and 0% CPU during idle navigation.

---

## Architecture Overview

### Event-Driven Scheduling & Dynamic Refresh

Unlike traditional game loop TUIs that poll at a fixed 60 Hz or 120 Hz, rogtui runs an event-driven architecture built on Tokio and Ratatui:

1. **Idle State (0.0% CPU):**
   When navigating static tabs (Dashboard, Power Profiles, Fan Curves, GPU Control, Armoury Attributes), the render loop blocks asynchronously on terminal input events (`crossterm::event::EventStream`). Hardware sensor reads (`/sys/class/hwmon`) are throttled to a background 1.0 Hz tick strictly when monitoring views are visible.

2. **Dynamic Effect Ticker:**
   When an active animated or dynamic software lighting mode is selected on the Aura tab, rogtui automatically switches its tick rate to match the workload:
   - **Audio-Reactive Presets (`VoicePulse`, `AudioPulse`, `AudioWave`):** 50 ms (20 Hz) tick.
   - **Procedural Animations (`RainbowFlow`, `FireFlicker`, `BreathingColor`, `Clouds`, `ThemeSync`):** 70 ms (~14 Hz) tick.
   - **Wayland Screen Synchronization (`AmbientSync`):** 100 ms (10 Hz) tick.
   - **Static / Firmware Modes:** 1000 ms (1 Hz) tick.

3. **Volatile vs Persistent EC Writes:**
   All real-time frame updates (audio, ambient, color animations) send volatile EC commands (`cmd = 0`) directly to `/sys/devices/platform/asus-nb-wmi/leds/asus::kbd_backlight` or via `asusd` volatile DBus endpoints. BIOS flash wear is prevented by design. Non-volatile flash writes only occur when the user explicitly triggers a profile save (`w`) and confirms the action.

---

## Aura Keyboard Lighting Subsystem

rogtui features a 4-tier lighting architecture supporting 18 distinct lighting modes:

### Tier 1: Hardware Firmware Modes (Zero Host Overhead)
These modes run autonomously inside the Embedded Controller (EC) without consuming CPU cycles or holding userspace daemon threads:
- **Static:** Single solid color across all keyboard zones.
- **Breathe:** Hardware-timed brightness breathing cycling between Color 1 and Color 2.
- **Rainbow:** Native hardware rainbow wave traversing the keyboard matrix.
- **Pulse:** Quick periodic hardware flash pulses.

### Tier 2: Procedural Software Animations
Client-rendered procedural lighting calculations executing in sub-millisecond frames:
- **RainbowFlow:** High-speed HSV rainbow sweep using cubic trigonometric phasing.
- **BreathingColor:** Deep two-tone sine-modulated color transitions between user-defined swatches.
- **FireFlicker:** Dual-stage organic flame simulation using randomized red-orange-yellow embers.
- **StarryNight:** Deep velvet midnight blue background with twinkling bright stellar nodes.
- **SpectrumCycle:** Smooth 360-degree color wheel transition across the full spectrum.
- **Clouds:** Dual-harmonic wave blending soft cyan (`#00E5FF`), sky blue (`#4FC3F7`), and misty cloud white (`#E0F7FA`).

### Tier 3: Audio & Visual Synchronization
Real-time environmental synchronization ported from G-Helper:

#### 1. Ambient Screen Sync (`AmbientSync`)
Directly replicates G-Helper's `ApplyAmbient` algorithm for Wayland compositors (Sway / wlroots):
- **Crop Geometry:** Uses `grim` with `-g "0,400 1920x770"` on a 1920x1200 panel, intentionally skipping the top window titlebars / browser tabs and bottom panel.
- **Downscaling:** Captures at a downscale ratio of `0.05` to minimize memory bus transfer.
- **Dominant Color Extraction:** Parses raw PPM binary bytes to compute arithmetic mean RGB.
- **Saturation Boost:** Applies HSV saturation boost of `+0.3` to compensate for ambient keyboard diffusers.
- **Exponential Smoothing:** Smooths color transitions using G-Helper's `smooth = 0.65` coefficient across frames:
  `C_current = C_prev * 0.65 + C_target * 0.35`
- **Asynchronous Execution:** Runs in a persistent background capture thread communicating via atomic locks (`AtomicU32`), ensuring zero frame drops or input stutter in the TUI event loop.

#### 2. PipeWire Audio Reactive Presets
- **`VoicePulse` (Microphone Reactive):**
  Uses the laptop internal microphone (`alsa_input.pci-0000_00_1f.3.analog-stereo` via `ghelper-audio`). Runs a persistent 25 ms slice reader streaming raw 16-bit PCM mono @ 8000 Hz.
  Includes dynamic Automatic Gain Control (AGC) with an adaptive rolling peak tracker and exponential decay (0.96) to compensate for low hardware microphone gain levels. A baseline noise floor filter prevents background ambient hum from triggering the LEDs. Applies G-Helper cubic easing curve (`brightness^3`) for responsive vocal pulses.
- **`AudioPulse` (System Playback Reactive):**
  Monitors PipeWire default audio sink output. Scales backlight intensity dynamically based on music and game audio dynamics.
- **`AudioWave` (Music Frequency Split):**
  Splits low-frequency bass impact into deep warm tones while mid/high frequencies trigger vivid accent lighting.

#### 4. Dynamic Desktop Theme Sync (`ThemeSync`)
Reads the active desktop palette dynamically from `~/.local/state/theme/colors.sh` (e.g. Gruvbox, Catppuccin, Nord, Tokyo Night). Adjusts keyboard backlighting to match active terminal and window theme accents with subtle breathing pulsation.

### Tier 4: System Telemetry Reactive Modes
- **CpuTemp:** Dynamic thermal gradient (35 C green -> 65 C yellow -> 85 C red -> 95 C flashing critical).
- **GpuTemp:** Real-time NVIDIA RTX 5050 dGPU thermal monitor.
- **BatteryLevel:** Visual state-of-charge indicator (100% emerald -> 50% amber -> 20% critical crimson).
- **CpuLoad:** CPU usage monitor tracking aggregate core utilization.

---

## One-shot usage profiles (2026-11-27)

`power-mode status|battery|daily|development|gaming|night|auto` uses the existing ASUS controller and Sway IPC. Battery/night select Quiet and native 60 Hz; daily/development Balanced and native 165 Hz; gaming Performance and native 165 Hz. Auto evaluates AC state once. Supports --profile-only and --dry-run. Validates native panel mode before changes and attempts rollback of profile/refresh on failure. Scale, brightness, charge threshold, fan curves, VRR policy and MUX remain untouched. No new daemon or timer; existing ASUS AC/Battery preferences unchanged. Live dry-run for all six modes, mocked apply and rejected-display rollback passed. Actual hardware mode changes not performed during verification.

## Game-specific profile transactions (2026-11-27)

Heavy-title launches through nonsteam-run (RoboCop Unfinished Business and System Shock Remake) and Elden Ring use the shared game-power.sh helper, with exact prior-profile restoration, lock ownership and verification. Far Cry 3 retains the existing profile. CS2 remains separately managed by its protected launcher. Existing AC/Battery preferences are unchanged. See docs/gaming/nonsteam/nonsteam-run.md for test evidence and limitations.

## Power Profiles & Battery Health Management

### ASUS Platform Profiles
Direct ACPI platform profile switching through `asusd`:
- **Quiet:** Lowers fan acoustic limits, caps package TDP, and prefers energy-efficient CPU governor policies.
- **Balanced:** Standard daily operational profile with balanced boost curves.
- **Performance:** Unlocks full 115W/140W cross-load TDP for CPU and GPU with aggressive fan profiles.

### Battery Health Charge Limiting
- **Hardware Charge End Threshold:** Configures `/sys/class/power_supply/BAT1/charge_control_limit_max` (or through `asusd` DBus proxy).
- Limits maximum charge level (default: 80%) to significantly reduce lithium-ion electrolyte degradation when docked on AC power.
- **Full Charge Override:** Temporary one-shot toggle to allow 100% charge for travel.

---

## Interactive Fan Curve Editor

rogtui features a high-resolution Braille-canvas fan curve editor (`src/ui/fancurve.rs`):

- **Sub-Pixel Resolution:** Renders 141 interpolated sub-pixel points (0.5 C steps) using Unicode Braille patterns (`Marker::Braille`).
- **Live Operating Point Indicator:** Displays real-time operating point (`Marker::Block` in green) showing exact live fan PWM at current temperature.
- **Crosshair Navigation:** Dynamic horizontal and vertical crosshairs indicating active temperature and PWM thresholds.
- **Hardware Safety Validation:**
  - Enforces monotonic non-decreasing curves (PWM must never decrease as temperature increases).
  - Mandatory thermal safety floor: Clamps fan speed to minimum 30% for temperatures at or above 80 C.
  - Hard limit verification to prevent zero-RPM runaway under heavy thermal load.

---

## Dynamic GPU Mode Architecture (`supergfxctl`)

rogtui interfaces directly with `org.supergfxctl.Daemon` to control dynamic graphics switching on dual-GPU Optimus systems:

| Mode | Desktop Compositor | dGPU State | Notes |
| :--- | :--- | :--- | :--- |
| **Integrated** | Intel UHD Graphics | D3cold (Powered off) | Maximum battery runtime; lowest thermals. |
| **Hybrid** | Intel UHD Graphics | Suspended / On-demand | 2D on iGPU; 3D/CUDA offloaded via `prime-run`. |
| **Dedicated** | NVIDIA RTX 5050 Mobile | Fully active | Legacy mode; dGPU drives render pipeline. |
| **AsusMuxDgpu**| NVIDIA RTX 5050 Mobile | Direct eDP-1 MUX bypass | Panel wired directly to NVIDIA dGPU; requires reboot. |

rogtui verifies hardware-supported modes prior to presenting options, preventing invalid state requests. Confirmation modals are enforced for actions requiring session logout or system reboots.

---

## Keyboard Controls & Navigation

### Global Navigation
- `1` - `5` : Instant tab switching (Dash, Power, Fan, RGB, System).
- `Tab` / `Shift+Tab` : Cycle tabs forward / backward.
- `p` : Quick cycle platform profile (Quiet -> Balanced -> Performance).
- `?` : Toggle keyboard shortcuts help overlay.
- `q` / `Ctrl+C` : Clean exit with state restoration.

### RGB Tab
- `j` / `k` (or `Down` / `Up`) : Select control row.
- `h` / `l` (or `Left` / `Right`) : Adjust brightness, cycle modes, tweak color channels, or toggle power states.
- `c` : Open interactive 24-bit RGB/HSV Color Picker modal.
- `w` : Save settings to hardware flash (triggers confirmation modal).

### Fan Tab
- `h` / `l` (or `Left` / `Right`) : Select control point (1 to 8).
- `j` / `k` (or `Down` / `Up`) : Adjust target fan speed (-1% / +1%).
- `H` / `L` : Adjust control point temperature (-1°C / +1°C).
- `s` : Cycle fan curve presets (Quiet, Balanced, Performance).
- `f` : Switch active fan target (CPU Fan <-> GPU Fan).
- `w` : Save custom fan curve to hardware profile.

---

## Sway Integration and Read-Only Battery Display

The Sway launcher keeps `rogtui` isolated from global terminal sizing: `Super + Alt + 4` starts `footclient --app-id=rogtui -o font="Iosevka Nerd Font Mono:size=15:style=Regular" $HOME/.local/bin/rogtui`, and `30-window-rules.conf` floats the window centered at 900x680. This is presentation-only and does not change rogtui's hardware-control behavior.

Fastfetch's battery row now calls the one-shot `~/.local/bin/battery-meter` helper. It only reads `/sys/class/power_supply/BAT0/{capacity,status}` and renders a compact slider-style state-of-charge meter; it does not write the ASUS charge limit or invoke rogtui. Battery charging policy remains owned by the hardware-control paths documented above.

## Verification & Build Details

```bash
# Verify formatting and lints
cargo clippy --all-targets --all-features

# Run test suite (19 automated tests)
cargo test

# Build optimized release binary
cargo build --release

# Install binary to user PATH
install -m 755 target/release/rogtui ~/.local/bin/rogtui
```


2026-12-08 — Both active experimental GTA VI/LARP menu wrappers now opt into the existing heavy-game ASUS Performance transaction, restoring the prior profile on exit. No global policy, fan curve, AC/battery preference or other game profile change. Live dummy-session tests verified Balanced -> Performance -> Balanced and scale 1.35 -> 1 -> 1.35.
