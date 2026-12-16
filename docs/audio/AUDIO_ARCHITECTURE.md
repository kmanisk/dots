# CachyOS & PipeWire Unified Audio Architecture

**2026-12-09 MicStudio latency and release optimization (installed):** Native loopback requested buffering reduced from 100 to 40 ms for Bluetooth and 40 to 20 ms for built-in speakers; wired remains 20 ms. Each short 12-snapshot live PipeWire comparison at Bluetooth 100/60/40 and speaker 40/20 ms showed zero additional errors between running samples; startup errors and long-duration stability are not established. Bluetooth AAC device node requests 1024/48000 (21.33 ms quantum); microphone filter-chain ProcessLatency reports 2894 samples (60.29 ms at 48 kHz), not acoustic round-trip latency. Pulse latency queries returned zero and are not valid end-to-end measurements. Kept native DSP, 45 dB suppression, speaker AEC, -9 dB monitor-only speaker gain, safe analog gain and single-loopback lifecycle unchanged. Rust TUI/FFT cadence reduced from 30 to 20 Hz, peak-hold decay adjusted, redundant default sink query removed. Release profile opt-level 3, thin LTO, eight codegen units, stripped debuginfo, portable target and panic semantics unchanged. Two matched 8-second speaker PTY pairs measured TUI plus reaped child CPU 130→110 ms each (15.4%, not entire audio-stack CPU); terminal output mean 80598→65203.5 bytes. Binary 4555512→4443144 bytes for first optimized candidate. Builds used two jobs at nice 10, no global Cargo or scheduling changes. All 46 isolated tests passed; final installed actual speaker TUI V ON/OFF test confirmed one monitor at requested 20 ms, AEC and -9 dB, meter released on OFF. Lifecycle audit zero findings. Final binary SHA-256 126a1788f76ab532b88ffb94ec97f5249ecd92ddd994b14210b7541dd695b021. Final V OFF; public source ghelper-audio preserved. No additional daemon, package, service restart or publication. Real acoustic latency, Bluetooth long-soak stability and listening under sustained compilation load remain user acceptance items. Evidence/rollback: `~/.local/state/micstudio-latency-G2eAAQ63/`. Jobs de353cd9a08de658881dca4a560689da, fcf6347245016db4b2232ddfe4023bcd, cc0431db236489ead586433f9f936d75, 55739a576bb9f8d549c64b23bb8181ca, d48fe732961c29e6568bf14c93e0ca95 completed.

**2026-12-09 MicStudio V-mode telemetry and speaker audibility (installed):** Removed independent TUI meter toggle and stale persisted meter preference from normal UI behavior. The normal V mode now owns meter, live spectrum, and playback monitor; V OFF hides the entire meter header, clears readings, leaves fullscreen graph, joins telemetry worker and releases its PipeWire capture stream. The explicit standalone spectrum command remains available without sidetone; normal fullscreen shortcut requires V ON. Reduced live controls to five. Speaker-only monitor playback level changed from absolute -24 to -9 dB (15 dB louder), keeping 40 ms requested buffer, WebRTC AEC, public microphone gain, DPDFNet 45 dB, and Bluetooth 100 ms buffer unchanged. Actual PTY tests on laptop speakers passed two V ON/OFF cycles with meter capture and exactly one monitor module on, no meter/loopback off, -9 dB playback stream and AEC links. Final installed binary passed another real PTY ON/OFF cycle after user output changed to Bluetooth. 46 isolated regression tests and locked offline release build passed. Current default Bluetooth and public ghelper-audio retained; V left OFF. User acoustic speaker audibility/feedback acceptance pending; no sound recording or actual listening performed this turn. No new packages/services or audio restarts, no publication. Evidence and rollback: `~/.local/state/micstudio-v-mode-yEVdGUo8/`; jobs `96a5e29d47e0511d96ae086942c74bfa` and `45c130ee4ac45c70ba2178b9cd796d8f`.

**2026-12-09 MicStudio two-state smart monitoring (installed):** Hear Voice now has only ON/OFF, no speaker blocking or forced mode. Old force flag is ignored on load. All output routes use one owned native loopback: Bluetooth 100 ms requested latency, built-in speaker 40 ms with playback-only -24 dB attenuation, wired/other output 20 ms. Active TUI reconciles route changes every two seconds only while monitoring is enabled; standalone CLI does not follow later output changes until another sync. Existing monitor module is reused only if target/latency and exactly one tagged playback stream match; route changes remove owned module and legacy direct links before recreation. Laptop speaker live test showed a single stream into Dolby_Speaker, -24.00 dB, ghelper-audio-to-loopback capture, no direct parallel playback links, and active WebRTC post-Dolby reference; repeated ON preserved module and OFF removed it. Final follow-up fixed cumulative relative attenuation (previous -48 dB), uses absolute Pulse volume 26090 (-24 dB), and serializes concurrent TUI/CLI operations with a session-local file lock. Repeated recreation and concurrent ON verified exactly one module and one stream at -24 dB. This controls duplicate software paths, not bone-conducted voice or unavoidable acoustic/BT delayed self-voice. Actual acoustic feedback and output switching on final TUI not yet user-tested. Removed misleading post-DSP clipping/limiting text from TUI top bar; actual anti-shout compressor, -2 dBFS limiter, safe physical capture gain and 45 dB suppression remain. 46 isolated regression tests and offline release build passed; installed binary 1c7e60598767814b640d9d2bbfaa603c3298991e84742388ba528bc876cbc104. Older already-running TUI needs closing and reopening to use new UI. No additional service, global audio restart, dependency or publication. Rollback/evidence: `~/.local/state/micstudio-smart-monitor-yZFTmNN6/`.

**2026-12-09 MicStudio Bluetooth buzz and hardware clipping repair (installed):** User-authorized bounded local captures of physical microphone, ghelper-audio and Bluetooth playback monitor showed initial raw RMS -3.88 dBFS, peak 0 dBFS and 15.9223% samples above 0.99 full scale. ALSA Capture and Internal Mic Boost were both at +30 dB. Set only the built-in capture source to -36 dB relative to maximum using `pactl -- set-source-volume alsa_input.pci-0000_00_1f.3.analog-stereo -36dB`; actual Capture +24 dB and boost 0 dB; WirePlumber saved route channelVolumes [0.015849,0.015849]. Follow-up and final capture showed zero near-full-scale samples; final raw peak -21.90 dBFS, virtual peak -26.74 dBFS and playback monitor peak -5.85 dBFS. Speech activity and acoustic playback conditions were not controlled between captures; final virtual RMS -42.92 dBFS may be quiet and needs actual speech-level acceptance. No claim of perceptual listening or physical Bluetooth transducer measurement. Natural Clean now retains 80 Hz high-pass at zero FX, live readback verified; DPDFNet 45 dB and existing gain/limiter preserved. Direct Bluetooth sidetone reproduced 11 graph errors in short baseline; replaced with one tagged native Pulse-compatible PipeWire loopback (100 ms requested buffering, clock adaptation, fixed source/target); stable during the latter part of 28-sample observation, not zero errors across startup. Repeated enable preserves module ID, off unloads only tagged owned modules. Initial candidate duplicated loopbacks due to missing IDs in pactl JSON; removed both test modules and corrected parser to tab-separated module listing with regression test. Forced speaker monitor now uses one path instead of parallel direct links. Existing A2DP AAC codec, default Bluetooth output, ghelper-audio default and unmuted state preserved. 45 isolated regression tests passed and offline locked release installed; no daemon/package/service restart or commit/push. User listening test and matched speech recording remain pending. Private local audio/evidence and rollback: `~/.local/state/micstudio-buzz-W79UACcK/`; job IDs `99b571907ede93203bcf60e76a6b1f24`, `06b17ae62bae1fd4150315850e2f81f1`, `51879adf82b58a70706301bfcb277bd3`.

**Fresh-machine provisioning (2026-12-07/08, source):** portable audio packages retained; generic profiles exclude the ASUS DAX speaker runner/route and Katana-specific service. Source rendering verified; no changes to current live audio or Bluetooth services.

**2026-12-06 Katana reconnect hot-path optimization (deployed):** The existing native shared helper now checks xremap's actual systemd MainPID and input descriptors first, retaining the previous process-scan fallback; ignores BlueZ child-object additions for keyboard discovery; eliminates redundant Connected queries from scheduled retries; refuses to dial on a failed Connected query; and cancels pending connect timers when a connected signal arrives. Existing 2/5/10/30/60-second retry progression, 30-second attachment health check, xremap recovery fallback, and Soundcore connected-peer audio guard preserved. Strict C compilation and audio policy regression tests passed. Sixteen paired read-only --check runs: median 2.985 ms before, 2.166 ms after (27.4% lower), not a physical reconnect benchmark. Activated only bt-keyboard-reconnect.service at 22:41:43 IST; PID 147166 matches cached binary, audio D-Bus owner verified. Katana connected and attached, Soundcore connected; xremap PID 1243 and bluetoothd PID 765 unchanged. Idle RSS/PSS samples 3512/572 KiB before and 3568/774 KiB after, CPU reported 0.0% both; no claim of memory reduction. Service enabled, residency findings zero, no new Bluetooth or WirePlumber journal errors at immediate verification. Physical sleep/wake and profile-switch reconnect latency not retested. Backup: ~/.local/state/katana-reconnect-fast-3_20ekn1/.

**2026-12-06 Bluetooth connected-peer paging guard (deployed):** After unexpected Soundcore transport termination at 22:01:15 and eight missing-completion reports at 22:23:29-31, identified a remaining policy gap: idle connected audio peers still allowed 60-second background attempts to other selected devices. Native audio reconnect now refuses new automatic outgoing Connect calls whenever any paired audio peer is connected OR any media transport is busy, with event-driven rearming and no idle retry timer in either state. Incoming and explicit manual connects remain available; automatic retry resumes when all audio peers are disconnected and transport is idle. Existing in-flight calls are not canceled. Keyboard logic, pairing, refusal, routing and USB power policy unchanged. Four new policy truth-table assertions, existing tests, strict compiler and source/live parity passed. Rebuilt and restarted only bt-keyboard-reconnect at 22:32:37 IST (PID 133693, cached executable hash matches and D-Bus owner verified); Soundcore and Katana stayed connected, bluetoothd PID 765 and xremap PID 1243 unchanged. No new BlueZ or WirePlumber errors between activation and 22:34:42, residency findings zero. Earlier 22:29:55-56 brief routing transition preceded activation. RTL8852CE Wi-Fi on channel 11 at 2462 MHz, no same-SSID 5 GHz AP in cached scan; USB autosuspend off and suspended time zero. Missing HCI completion warnings suggest a separate controller/coexistence issue, not proof of firmware fault; permanent RF stability remains unverified. No firmware, Wi-Fi, codec or kernel changes. Rollback: ~/.local/state/bt-connected-peer-guard-c84tydyr/.

**2026-12-06 audio reconnect pacing correction (deployed and activated):** The original 2/4/8/12-second backoff, activated at 15:06 IST, caused repeated classic Bluetooth paging toward an offline BassBox. The live boot journal showed 3 Host-is-down failures before activation and 49 after, with a 17.229-second median interval (including the connection attempt). USB runtime power remained active, zero suspended time and no Bluetooth service restart. Existing headset transport failures also predated activation; repeated paging is a confirmed defect, not proof of the sole radio interruption cause. The corrected shared native helper uses 2/4/8/15/30/60-second backoff when no audio peer is connected and a 60-second delay when another audio device is connected. It checks MediaTransport1 State in the existing ObjectManager snapshot and suppresses new outgoing connects while any transport is active/pending (unknown states conservatively busy); State changes, invalidation and object changes re-arm it without a periodic timer during active playback. Existing in-flight connects are not canceled. Incoming connections remain permitted by BlueZ; classic remote power-on without an incoming connection is not reliably observable, so host-initiated reconnect may wait for audio to become idle and the retry deadline. The keyboard logic, pairings, block state, power rules, routing and service units are unchanged. Strict compiler and extended policy tests passed; read-only live snapshot reported active transport and suppressed outgoing BassBox connection; source/live parity, keyboard attachment and lifecycle checks passed. Cached binary rebuilt; user-authorized restart of bt-keyboard-reconnect.service verified at 15:30 IST with PID 77181, matching the cached executable and owning the audio reconnect D-Bus name. Katana and soundcore remained connected, xremap and bluetoothd active, live snapshot suppressed BassBox outbound paging during active media, lifecycle findings zero. End-to-end interruption and physical power-cycle verification remain pending. Rollback backup: ~/.local/state/bt-paging-fix.xvHxDa/.

**2026-12-06 Bluetooth reconnect repair (historical initial implementation, activated at 15:06; superseded by pacing correction):** Super+Shift+Enter now toggles the selected audio devices' Blocked permission rather than their connection state. Enabling never waits for an offline device; the existing native reconnect service is extended by `~/.local/bin/bt-audio-reconnect.h` to use BlueZ D-Bus property/object changes and selection-file notifications, with serialized asynchronous connects and 2/4/8/12-second retry delays only for selected, paired, trusted, powered, unblocked, disconnected audio devices. No extra permanent process, scanning or new service. An already-connected device, the keyboard, or refused/unselected device is excluded. No audio-routing or pairing changes. The launcher hashes both C sources. Native read-only inventory matched the old list, excluded the Katana, and took 5.15 ms median versus 132.20 ms in the initial paired benchmark; final installed wrapper list 25.29 ms vs 49.54 ms, dry-run 28.19 ms (different samples; not radio connection latency). Compiled with warnings as errors, policy fixture and all four shortcut dry-run cases passed, source/live parity verified. Existing helper PID 1018 remains running the old implementation; explicit activation requires `systemctl --user restart bt-keyboard-reconnect.service`, not a restart of bluetoothd or xremap. Until then enabling falls back to non-waited manual connection attempts. Physical power-cycle and actual retry latency remain unverified. Backup/fixtures: `~/.local/state/bt-reconnect-fix.MV1YTN/`. Roll back the three original source/live files from backup, remove the newly added header/test after verifying they have no other changes, and activate the restored helper only when authorized.
**2026-12-06 source/live reconciliation:** Captured the existing enabled balanced speaker voicing and matching active runner link in canonical source. Absolute home paths in speaker/runner configurations render through chezmoi templates; this host's rendered bytes were unchanged. Speaker doctor: 20 passes, zero warnings/failures. No routing, service or DSP restart was performed.
**2026-12-03 audio shortcut query optimization (deployed):** Output cycling reuses one short sink list and lazily collects one detailed sink snapshot, avoiding per-device queries; exact existing mutation, gaming exclusions, Dolby policy sync and sidetone logic preserved. Eleven isolated route selection/notification comparisons passed, including wired, Bluetooth, USB, HDMI and missing devices; ten paired live read-only preparation medians 20.11 -> 14.075 ms. Bluetooth headset profile discovery now queries PipeWire Device objects, and verification queries only the selected card ID. Live scoped/full device property parity verified; discovery median 60.885 -> 14.34 ms (no Bluetooth card connected during measurement). Seven isolated profile/failure cases preserved command effects and polling; no live route or profile mutations performed. Both scripts deployed with source/live hashes and compatibility aliases verified. No Foto/ROGTUI edits, services restarted or new dependency. Physical routing and actual headset switching remain untested. Backups and measurements: ~/.local/state/audio-controls-pass-w16ud6mr/.

**2026-12-03 hardware control follow-up (deployed):** Brave stream mute now skips unrelated MPRIS discovery and reads the stream list once rather than twice, preserving the existing target-selection, mute toggles and OSD behavior. Twelve isolated cases verified exact effects and non-mute command parity; 12 paired read-only live preparation samples gave median 43.71 -> 17.195 ms. Other media commands retain their intentional metadata settling delays. Volume query 8.67 ms, default sink 5.30 ms, night-light property 1.61 ms and saved vibrance read 1.85 ms (five-sample medians); no changes to their working paths. ROGTUI Aura status 120.69 ms, but this is not the brightness-write path; internal optimization not attempted. No live audio mutation, key injection, service restart, Foto change or VM interruption. Actual audible mute and physical shortcut acceptance remain untested. Source/live parity and scoped status verified. Backup and measurements: ~/.local/state/controls-followup-dtp8ea_m/.

**2026-12-03 DSP menu second latency pass (deployed and verified):** The previous menu still collected a full 839 KB PipeWire graph before rendering. New `spk menu-state` reads the configured preset, current physical route and authoritative live WirePlumber preference directly from small sm-settings metadata; missing or ambiguous settings fail closed. Opening/cancel/current-preset selection does not query the full graph; real mutations retain the previous detailed status/route/preference revalidation and existing CLI safeguards. Menu header explicitly reports preference, not verified active processing; external routes lock speaker controls. Ten-sample live median status probe 97.88 -> 19.62 ms. Eight-sample isolated whole-process benchmark 216.99 -> 141.94 ms (bench adapter includes process exit); five-sample native-adapter launch-to-first-buffer median 110.20 -> 78.32 ms, variable samples. Six state and ten menu fixtures passed, syntax and scoped apply dry-run passed. No policy, audio service, preset tuning or shortcut changes. Both optimized scripts deployed and source/live hashes verified; live preference and full graph state readable, audio service PIDs unchanged. Exact two targets and rollback copies: ~/.local/state/dsp-menu-fast-lcwq58hc/.

**2026-12-03 emoji picker and DSP menu latency (deployed):** New on-demand `emoji-picker` uses the existing Foto selector with a static local 3972-row catalog (Unicode emoji-test 18.0: 3963 fully-qualified sequences and nine components, English CLDR release-49 annotations). Display, search and output fields are separate; selection copies only the exact Unicode sequence through wl-copy. Fuzzel is the fallback. Super+Alt+E is registered in the running default Sway mode via IPC and persists in `41-emoji-picker.conf`; existing workspace/media bindings and unrelated blackout-binding drift preserved. Also available in palette and cheatsheet. No network at runtime, no new daemon; newest glyph rendering depends on font coverage. Ten scoped targets applied and verified; scoped chezmoi status empty. Speaker menu uses a single graph parse and combined route/status query (seven-sample median 304.2 -> 75.1 ms, 75.3% lower; excludes UI mapping). Existing five-field summary remains compatible; selected actions revalidate route/profile/preference. Speaker-only routing and tuning unchanged. 33 earlier isolated/read-only checks, native headless Foto search/selection, and end-to-end isolated clipboard copy passed; initial headless Enter timeout resolved by registering a virtual keyboard before launching and typing after mapping. Sway validation zero warnings/failures, zero residency findings, no reload or audio restart. Physical keypress on real desktop remains for user verification. Backups and logs: ~/.local/state/emoji-dsp-SLfwXf/.

**2026-12-03 speaker-only Dolby policy (deployed):** All 13 scoped files match source; WirePlumber restarted with user authorization (PID 1003 -> 9042), preserving PipeWire PID 1000 and speaker runner PID 1001. Native setting `dax.speaker.enabled` is authoritative, persisted as true in WirePlumber sm-settings, with legacy state.conf mirrored by spk on/off. Music preset preserved. Both live on/off tests passed, silent stereo playback verified pw-play -> Dolby_Speaker -> built-in ALSA, and headphone filter disabled. Ordinary external wired, Bluetooth, USB/HDMI and unknown routes are configured to bypass both Dolby filters; 12 mocked route/setting and 12 CLI cases passed, but physical external transitions remain untested. New initial node properties take effect upon subsequent filter recreation. No microphone or Peace gaming tuning change; default microphone remains ghelper-audio. No new daemon or dependency. Recovery: ~/.local/state/speaker-only-dsp-3oa8nwhk/.

**Historical 2026-12-02 wired route verification (superseded):** Wired playback was verified directly linked to ALSA; the previous Bluetooth headphone enhancement policy is superseded by the 2026-12-03 speaker-only policy above.

> Verified update, 2026-10-23: MicStudio now selects physical capture inputs using
> the existing WirePlumber process. User and model gain are applied before the
> final limiter, whose output gain remains unity. Earlier descriptions of an
> exclusive fixed input or post-limiter boosts are historical. See the
> [audit](../archive/audits/workstation-audit-2026-10-23.md) for measurements and rollback.

## 2026-10-23 input selection and restart verification

- `micstudio input` lists physical inputs; `micstudio input <node.name>` saves a
  preference. `micstudio input auto` restores automatic selection. Press `i` in
  the TUI to select with `j`/`k` and `Enter`.
- Policy sources: `~/.config/wireplumber/wireplumber.conf.d/51-micstudio-input.conf`
  and `~/.local/share/wireplumber/scripts/micstudio-input.lua`, both managed by
  chezmoi. WirePlumber saves `micstudio.input`; no resident helper was added.
- Synthetic-source integration verified selection, preference after a
  WirePlumber restart, fallback on disappearance, and restoration on reconnect.
  The final physical capture input remains the laptop analog microphone.
- Installed-LADSPA sine probe: +5 dB after the limiter produced +3.00 dBFS;
  the same boost before it produced -2.00 dBFS. `~/micstudio/src/config.rs` and
  `src/presets.rs` now set limiter input gain and force output gain to 1.0.
  This measures the limiter, not subjective speech quality or true-peak behavior.
- `asus-speaker-dsp.service` now has `PartOf=pipewire.service` and is wanted by
  PipeWire. Restarting PipeWire restored speaker DSP, gaming sink, and the
  single virtual microphone without duplicate paths.
- Silent streams verified CS2 identification routes to `sink.peace_gaming`;
  a desktop stream routes through `effect_input.Dolby_Speaker`. `audio doctor`
  returned zero errors and warnings. A2DP-only policy is preserved.
- Clock quantum 512 at 48 kHz represents a 10.67 ms processing period, not a
  measurement of end-to-end latency. Speech quality, Bluetooth reconnect audio,
  and suspend/resume were not tested in this audit.
- `51-micstudio-restore.conf` now runs `micstudio restore` once after graph
  creation, without a resident helper. Saved +5 dB gain and unity limiter output
  returned after repeated PipeWire restarts. Use an explicit argument array in
  `context.exec`; the initial shell-string form did not restore the values.

The custom setting uses the upstream [WirePlumber settings API](https://pipewire.pages.freedesktop.org/wireplumber/scripting/lua_api/lua_settings_api.html).
Limiter behavior was tested against the installed plugin; its controls are
documented in the [LSP limiter manual](https://lsp-plug.in/?page=manuals&section=limiter_mono).

**Target System:** CachyOS rolling · Sway (Wayland) / i3wm · Intel i5-13450HX + RTX 5050 Mobile (AsusMuxDgpu / Hybrid)  
**Primary Codec:** Realtek ALC256 HD Audio · Bluetooth A2DP (Soundcore Q20i)  
**Audio Framework:** Native PipeWire 1.6.9 + WirePlumber 0.5 (100% Daemonless & Headless DSP)  
**Document Location:** `~/.local/share/chezmoi/docs/audio/AUDIO_ARCHITECTURE.md`

---

## 1. Executive Architecture Overview

All system audio processing is managed natively inside the PipeWire multimedia graph using in-process SPA modules, LADSPA plugins, and WirePlumber 0.5 Lua event hooks. No background user daemons, external Python processes, or third-party runtime frameworks (such as HushMic or EasyEffects) run in the background.

```mermaid
flowchart TD
    subgraph CapturePipeline["Unified Microphone Capture Pipeline (40-mic.conf)"]
        HW_MIC["Internal ALC256 Mic<br/>(alsa_input.pci-0000_00_1f.3.analog-stereo)"] --> HPF_80["1. 80 Hz High-Pass Filter<br/>(bq_highpass, Q=0.707)"]
        HPF_80 --> DPDFNET["2. DPDFNet Neural Denoiser<br/>(libdpdfnet_ladspa.so, Attn=45dB)"]
        DPDFNET --> DELAY_80["3. Latency Compensation<br/>(builtin delay, 80 ms)"]
        DELAY_80 --> FX_CHAIN["4. Voice FX Processor (In-Chain Hot-Reload)<br/>(RubberBand, RingMod, Decimator, Flanger, Delay, FX EQ)"]
        FX_CHAIN --> EQ_CASCADE["5. Broadcast Parametric EQ<br/>(-2dB@80Hz, -1.5dB@400Hz, +1.5dB@3.5kHz)"]
        EQ_CASCADE --> COMP["6. Anti-Shout Compressor<br/>(LSP Mono, 5ms attack, 120ms hold, 500ms release)"]
        COMP --> LIM["7. Lookahead Peak Limiter<br/>(LSP Mono, -2 dBFS ceiling, +2dB model boost)"]
        LIM --> GHELPER_CLEAN["Virtual Source: ghelper-audio<br/>(MicStudio Unified Source, Priority 3000)"]
    end

    subgraph PlaybackPipeline["Playback & Routing Pipeline (30-peace-gaming.conf & WirePlumber)"]
        GAMES["Competitive Games<br/>(CS2, The Finals, PUBG, Apex, ARC Raiders)"] --> PEACE_SINK["sink.peace_gaming<br/>(Peace PUBG EQ + LoudMax Limiter)"]
        APPS["Desktop & Media Apps<br/>(Brave, Discord, Media Players)"] --> SMART_FILTERS["WirePlumber Smart Filters<br/>(dax-speaker-route.lua)"]
        
        SMART_FILTERS -->|External output or bypass| ACTIVE_SINK
        SMART_FILTERS -->|Internal Speakers| DOLBY_SPK["Dolby Speaker Correction<br/>(Internal ASUS Speaker Tuning)"]
        
        PEACE_SINK -->|Auto-Route| ACTIVE_SINK
        DOLBY_SPK -->|Auto-Route| ACTIVE_SINK
        
        ACTIVE_SINK{"Active Hardware Sink<br/>(WirePlumber Dynamic Priority)"}
        ACTIVE_SINK -->|Priority 2500: Connected| BT_SINK["Bluetooth A2DP Sink<br/>(bluez_output.B0_38_E2_78_9B_FE.1)"]
        ACTIVE_SINK -->|Priority 2000: Default Fallback| ALSA_SINK["Internal Analog Stereo<br/>(alsa_output.pci-0000_00_1f.3.analog-stereo)"]
    end

    GHELPER_CLEAN -.->|Sole Unified Input (Games, Discord, OBS, Browser)| APPS
```

---

## 2. Hardware Inventory & ALSA Base Configuration

| Device Role | Hardware Device Identifier | Driver / Node | Key Physical Settings |
| :--- | :--- | :--- | :--- |
| **Internal Mic** | Realtek ALC256 Analog Stereo | `alsa_input.pci-0000_00_1f.3.analog-stereo` | Capture: `23 (0.00 dB)`<br/>Internal Mic Boost: `1 (+10.00 dB)` |
| **Internal Speakers** | Realtek ALC256 Analog Stereo | `alsa_output.pci-0000_00_1f.3.analog-stereo` | ASUS TUF Laptop Internal Speakers |
| **Wired Headset** | Realtek ALC256 3.5mm Combo Jack | `alsa_output.pci-0000_00_1f.3.analog-stereo` | Auto-switches via ALSA jack detection |
| **Bluetooth Audio** | Soundcore Q20i (`B0:38:E2:78:9B:FE`) | `bluez_output.B0_38_E2_78_9B_FE.1` | High-fidelity A2DP (`AAC` / `SBC-XQ`) |
| **HDMI / DP Audio** | NVIDIA GB207 Audio Controller | `alsa_output.pci-0000_01_00.1` | GeForce RTX 5050 Mobile HDMI/Type-C DP |

---

## 3. Core PipeWire Clock & Latency Policies

Configured in [`~/.config/pipewire/pipewire.conf.d/10-low-latency.conf`](file:///home/onyx/.config/pipewire/pipewire.conf.d/10-low-latency.conf) and [`10-denormals.conf`](file:///home/onyx/.config/pipewire/pipewire.conf.d/10-denormals.conf):

```spa-json
context.properties = {
    default.clock.rate          = 48000
    default.clock.allowed-rates = [ 48000 ]
    default.clock.quantum       = 512       # 10.67 ms cycle @ 48 kHz
    default.clock.min-quantum   = 64        # 1.33 ms minimum
    default.clock.max-quantum   = 2048      # 42.67 ms maximum under load
    cpu.zero.denormals          = true      # Prevents DSP floating-point stalls
}
```

* **Rationale**: Quantum 512 ensures absolute glitch-free Bluetooth streaming under heavy multicore compilation or GPU load while maintaining low competitive gaming input-to-ear latency (~10.7 ms).

---

## 4. WirePlumber 0.5 Routing Policies & Device Switching

### A. Strict Bluetooth A2DP Policy (RULE 10 Enforcement)
File: [`~/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf`](file:///home/onyx/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf)

```spa-json
wireplumber.settings = {
  bluetooth.autoswitch-to-headset-profile = false
}

monitor.bluez.properties = {
  bluez5.roles          = [ a2dp_sink a2dp_source ]
  bluez5.hfphsp-backend = "none"
  bluez5.enable-sbc-xq  = true
  bluez5.enable-msbc    = false
  bluez5.codecs         = [ aac sbc_xq sbc ]
}

monitor.bluez.rules = [
  {
    matches = [ { node.name = "~bluez_output.*" } ]
    actions = {
      update-props = {
        priority.session               = 2500
        session.suspend-timeout-seconds = 0
        node.latency                   = "1024/48000"
      }
    }
  }
]
```
* **Behavior**:
  * Bluetooth headphones stay strictly locked in high-fidelity A2DP playback mode.
  * Auto-switching to low-bandwidth Hands-Free Profile (HSP/HFP, mSBC, CVSD) is completely disabled.
  * Voice input is always supplied by the internal laptop microphone through `ghelper-audio`.

### B. ALSA Hardware Jack Policy
File: [`~/.config/wireplumber/wireplumber.conf.d/10-alsa-policy.conf`](file:///home/onyx/.config/wireplumber/wireplumber.conf.d/10-alsa-policy.conf)

```spa-json
monitor.alsa.rules = [
  {
    matches = [ { device.name = "~alsa_card.*" } ]
    actions = { update-props = { api.acp.auto-profile = true api.acp.auto-port = true } }
  },
  {
    matches = [ { node.name = "~alsa_output.*analog-stereo" } ]
    actions = {
      update-props = {
        priority.session               = 2000
        session.suspend-timeout-seconds = 0
        api.alsa.headroom              = 1024
      }
    }
  }
]
```

### C. Output Device Priority Hierarchy
When multiple playback devices are connected, WirePlumber resolves sinks by `priority.session`:
1. **Bluetooth Headphones (`bluez_output.*`)** — Priority `2500`: Wins immediately on connection.
2. **Wired Analog Stereo (`alsa_output.*`)** — Priority `2000`: Default fallback when Bluetooth disconnects.
3. **HDMI / DisplayPort** — Priority `1000`: Secondary auxiliary display routing.

---

## 5. Output Playback DSP Pipelines

### A. Competitive Gaming Low-Latency Pipeline
File: [`~/.config/pipewire/pipewire.conf.d/30-peace-gaming.conf`](file:///home/onyx/.config/pipewire/pipewire.conf.d/30-peace-gaming.conf)  
Script: [`~/.local/share/wireplumber/scripts/gaming-audio-route.lua`](file:///home/onyx/.local/share/wireplumber/scripts/gaming-audio-route.lua)

* **Virtual Sink**: `sink.peace_gaming` (`Audio/Sink`, description: "Gaming Audio")
* **DSP Processing**:
  * Left & Right RBJ Biquad Parametric Curve (Peace PUBG Target):
    * 64 Hz High-Pass (Q = 1.41)
    * 125 Hz Peaking (−3.0 dB, Q = 1.41)
    * 250 Hz Peaking (−2.0 dB, Q = 1.41)
    * 800 Hz Footstep Peaking (+3.0 dB, Q = 1.41)
    * 1500 Hz Pinpoint Peaking (+4.0 dB, Q = 1.41)
    * 3000 Hz Peaking (+4.0 dB, Q = 1.41)
    * 4000 Hz Gunshot Crack Peaking (+2.0 dB, Q = 1.41)
  * Native Linux LoudMax LADSPA Limiter/Maximizer (`ldmx_stereo`):
    * Threshold: −15.2 dB
    * Output: −2.3 dB
    * Inter-Sample Peaks: 0.0 (OFF)
* **Automatic Game Interception**:
  * `gaming-audio-route.lua` hooks into WirePlumber stream creation and automatically routes explicitly detected games (`cs2`, `THE FINALS`, `ARC Raiders`, `Hunt: Showdown`, `PUBG`, `Apex Legends`) into `sink.peace_gaming`.
  * Outputs automatically track the currently selected user destination sink in real time via `default.audio.sink` metadata (Soundcore Q20i Bluetooth A2DP, Boult BassBox, 3.5mm wired headphones, or ALC256 internal speakers).
  * Seamlessly hot-reloads on `Alt + Shift + O` (`toggle-audio-sink`) with zero game disconnects or buffer interruptions.


### B. Device-Agnostic Dolby Enhancement & ASUS DAX3 Speaker DSP

Files & Services:
* [`~/.config/pipewire/pipewire.conf.d/42-dolby-headphones.conf`](file:///home/onyx/.config/pipewire/pipewire.conf.d/42-dolby-headphones.conf) (Dolby Headphone Filter Chain)
* [`~/.config/systemd/user/asus-speaker-dsp.service`](file:///home/onyx/.config/systemd/user/asus-speaker-dsp.service) (ASUS DAX3 Speaker Filter-Chain Runner)
* [`~/.config/pipewire/asus-tuf-dax/`](file:///home/onyx/.config/pipewire/asus-tuf-dax/) (`active-runner.conf` symlink + per-profile directories; profile selection recorded in `~/.config/asus-speakers/state.conf`)
* [`~/.config/wireplumber/wireplumber.conf.d/40-dax-speaker-route.conf`](file:///home/onyx/.config/wireplumber/wireplumber.conf.d/40-dax-speaker-route.conf) (WirePlumber 0.5 module trigger)
* [`~/.local/share/wireplumber/scripts/dax-speaker-route.lua`](file:///home/onyx/.local/share/wireplumber/scripts/dax-speaker-route.lua) (Live dynamic hardware-route switcher)
* [`~/.local/bin/rofi-speaker-dsp`](file:///home/onyx/.local/bin/rofi-speaker-dsp) & [`~/.local/bin/asus-speaker-doctor`](file:///home/onyx/.local/bin/asus-speaker-doctor) (Interactive voicing switcher & diagnostics)

#### 1. Dolby Headphone Enhancement (`effect_input.Dolby_Headphones`)
Retained legacy chain, disabled for all ordinary playback under the speaker-only policy. Historical processing stages:
* **Stage 1: Dialogue Clarity**: LSP 16-band Parametric EQ (+2 dB peaking boost centered at 3000 Hz, Q = 1.0) for vocal intelligibility in movies, shows, and podcasts.
* **Stage 2: AutoGain Leveler**: LSP AutoGain Stereo (Target: −18.0 dBFS, max boost +6.0 dB, threshold −70 dBFS) for broadcast-level consistency across disparate YouTube and media loudness standards.
* **Stage 3: Headphone Dynamics**: LSP Multiband Stereo Compressor (controlled 2:1 compression, 5 ms attack, 100 ms release) preventing harsh dynamics while keeping audio full and open.
* **Stage 4: Studio Limiter**: LSP True-Peak Limiter Stereo (ceiling −0.1 dBFS, 1 ms lookahead, 5 ms release) preventing inter-sample clipping on digital outputs.

#### 2. Dolby Speaker DSP (`effect_input.Dolby_Speaker`)
Powered by `asus-speaker-dsp.service` running a dedicated, low-overhead filter-chain instance isolated on CPU affinity 0–11:
* **Hardware FIR Convolver**: Direct convolution using factory-extracted Windows DAX3 impulse responses (`Dolby_Speaker.irs`), correcting chassis resonance and frequency response nulls inherent to laptop bottom-firing speakers.
* **16-Band Parametric EQ**: Frequency-tailored per voicing (`custom`, `dynamic`, `balanced`, `music`, `tuned`, `experimental`; historical voicings archived in `archive/`).
* **Multiband Compression & Loudness Limiter**: Maximizes perceived loudness and clarity from laptop drivers without causing distortion or excursion rattle.
* **Voicing Management**: Live-swappable on the fly via `rofi-speaker-dsp` or `spk` without restarting system audio.
* **Main-Graph Client Scheduling (verified 2026-10-17)**: `asus-speaker-dsp.service` runs `pipewire -c active-runner.conf`, which connects to the default server as a client and exports `effect_input/output.Dolby_Speaker` into the primary graph (confirmed via `pw-top` + client-PID match). The chain is therefore scheduled by the main server clock: 48 kHz, quantum 512. No separate clock tuning in `runner.conf` is required or effective.

#### 3. Strict Mutual Exclusion Routing (`dax-speaker-route.lua`)
WirePlumber dynamically monitors physical ALSA jack routes and Bluetooth states:
* **External or unknown output active (wired, Bluetooth, USB, HDMI)**:
  * `Dolby_Headphones` `filter.smart.disabled = true` (always bypassed).
  * `Dolby_Speaker` `filter.smart.disabled = true` (Speaker FIR completely bypassed).
* **Internal Laptop Speakers Active**:
  * `Dolby_Speaker` is eligible only with `dax.speaker.enabled=true` and the exact built-in ALSA speaker port.
  * `Dolby_Headphones` `filter.smart.disabled = true` (Headphone processing bypassed).
* **Competitive Gaming Exemption & Dynamic Tracking**:
  * When any competitive game (`cs2`, `THE FINALS`, `Apex Legends`, `PUBG`, `ARC Raiders`) launches, `gaming-audio-route.lua` routes it directly to `sink.peace_gaming`, entirely bypassing both Dolby filters for absolute zero-latency, unaltered binaural positioning.
  * In turn, `playback.peace_gaming` routes directly to the physical hardware sink selected via `Alt + Shift + O` (`default.audio.sink` metadata), re-linking live and seamlessly when switching across Soundcore, Boult BassBox, or internal speakers.


---

## 6. Krisp-Grade Microphone Stack (`40-mic.conf`)

Configured in [`~/.config/pipewire/pipewire.conf.d/40-mic.conf`](file:///home/onyx/.config/pipewire/pipewire.conf.d/40-mic.conf):

### A. Processing Stages & Verified Parameters

```text
[Hardware Microphone] (alsa_input.pci-0000_00_1f.3.analog-stereo)
        │
        ▼
Stage 1: 80 Hz Rumble Cut Highpass Filter (bq_highpass, Q = 0.707)
        │  • Eliminates mechanical desk vibration and laptop chassis fan rumble.
        ▼
Stage 2: DPDFNet Neural Noise Suppressor (libdpdfnet_ladspa.so, Attenuation Limit = 45 dB)
        │  • Upstream Ceva DeepFilterNet lineage model running via in-process ONNX.
        │  • 45 dB soft attenuation floor prevents digital-zero gating and consonant dropouts.
        ▼
Stage 3: Latency Alignment Delay Node (builtin delay, latency = 0.08 s)
        │  • Accurately reports the model's 80 ms declared context window to PipeWire.
        ▼
Stage 4: In-Chain Voice FX Engine (Single Linear PipeWire Filter Chain):
        │  • RubberBand Mono (pitch/formant), SWH RingMod, SWH Decimator, LSP Flanger Mono,
        │    SWH Delayorama (Delay/Echo), Biquad HPF/LPF/Peak Filters.
        │  • Pure single linear pipeline: zero parallel branch divergence, zero unaligned latency warnings.
        │  • Fully dry/bypassed on Natural Clean (Dry/Wet = 0.0, pitch = 0.0, delay = 0.0, flanger bypass);
        │    instantaneously engages on Creative Presets.
        ▼
Stage 5: Broadcast Parametric EQ Cascade (RBJ Biquads):
        │  • 80 Hz Low Shelf    : -2.0 dB (Q = 0.707)  — Sub-rumble control
        │  • 400 Hz Peaking     : -1.5 dB (Q = 1.0)    — ALC256 capsule boxiness cut
        │  • 3500 Hz Peaking    : +1.5 dB (Q = 0.8)    — Vocal clarity & intelligibility
        │  • 6k, 9k, 12k Highs  :  0.0 dB              — 100% neutral top end (zero hiss)
        │  • Automatically flattened to 0.0 dB when Creative Presets are active to preserve FX voicing.
        ▼
Stage 6: Studio Anti-Shout Compressor (LSP LADSPA compressor_mono):
        │  • Attack: 5.0 ms  |  Hold: 120.0 ms  |  Release: 500.0 ms  |  Ratio: 2.0:1  |  Knee: 3.0 dB
        │  • Clean Quiet Voice Boost (+4 dB Default on Natural Clean):
        │      Threshold dynamically drops to -18 dBFS (0.126 G) with +7.0 dB makeup gain (2.239 G)
        │      Lifts distant (~1 ft) or soft speech into audible broadcast range.
        │  • Dynamic FX Isolation: Makeup gain locked to 0.0 dB (1.0 G) on Creative Presets to eliminate noise floor rise.
        │  • Anti-Shout Protection: 5 ms attack + 120 ms hold + 500 ms release prevents shout distortion and pumping.
        ▼
Stage 7: Studio Lookahead Peak Limiter (LSP LADSPA limiter_mono):
        │  • Threshold: -2.0 dBFS (0.794 G)  |  Lookahead: 1.5 ms  |  Attack: 2.0 ms  |  Release: 30.0 ms
        │  • Reduced lookahead buffer from 5.0 ms to 1.5 ms saves 3.5 ms delay with unchanged -2.0 dBFS ceiling guard.
        │  • Sample-peak mode (0x oversampling to preserve lowest latency / CPU overhead).
        │  • Creative Model Voice Boost: +2.0 dB output gain (1.2589 G) on creative presets for punch & presence.
        │  • -2.0 dBFS sample-peak ceiling provides practical headroom guard against digital clipping.
        ▼
[Virtual Source: ghelper-audio] (media.class = Audio/Source, priority.session = 3000)
```

### B. Why 45 dB Attenuation Won Over 100 dB
In the engine code (`hushmic-denoiser/src/denoiser.rs`), `Attenuation Limit (dB)` blends the latency-aligned input back in:
* **100 dB (Hard Gate)**: Causes 35.0% exact digital silence in pauses and cuts word onset energy to only 14.3% (chopping word attacks).
* **28 dB (Under-suppressed)**: Allows laptop fan hum and room noise to leak through behind speech.
* **45 dB (Optimal Soft Floor)**: Wipes out mechanical typing and fan hum completely while preserving natural word beginnings (120.1% onset energy) and fading tails.

### C. Live Measured Performance (ITU P.835)
* **DNSMOS Speech Quality (SIG)**: `3.39`
* **DNSMOS Background Rejection (BAK)**: `4.12` *(Krisp-grade rejection)*
* **DNSMOS Overall Score (OVRL)**: `3.12`
* **Peak Output**: `-4.9 dBFS` *(0 clipping samples)*
* **Speech RMS**: `-31.3 dBFS`

---

## 7. Unified Voice FX Engine & Instant Hot Reload (MicStudio)

Formerly, creative effects ran in a secondary filter chain (`41-mic-fx.conf`). In competitive games like Counter-Strike 2, The Finals, and Apex Legends, audio streams lock to their initial capture node upon launch and do not follow OS default source changes. To solve this, all Voice FX stages have been **fully unified into `40-mic.conf`** directly feeding `ghelper-audio`.

1. **Architecture & Zero-Dropout Parameter Hot Reload**:
   * All voice morphing (RubberBand, RingMod, Decimator, Flanger, Delayorama, and Biquad FX filters) runs in-line inside `capture.ghelper-audio`.
   * When switching presets in MicStudio or via CLI (`mic voice "<Preset>"`), PipeWire parameters are updated atomically in sub-milliseconds without stream restarts, buffer drops, or device re-selection.
2. **Single Pure Linear DSP Architecture**:
   * All processing occurs in a unified sequential pipeline with zero branch divergence, ensuring 100% phase alignment and zero unaligned latency warnings across all 27 presets.
   * On Natural Clean, RubberBand is placed in pure dry passthrough mode (`pitch = 0.0, wet/dry = 1.0 (dry)`), SWH Delayorama is locked to `0.0`, and Flanger/RingMod/Decimator are bypassed.
3. **Sidetone Feedback Protection & Device Support**:
   * Sidetone monitoring (`v` key in MicStudio TUI or `mic hear on` CLI) routes the unified capture node to the default playback device (Bluetooth headsets/speakers, 3.5mm wired headphones).
   * Built-in laptop chassis speakers (`analog-output-speaker`) are suppressed to protect the hardware and user against high-frequency acoustic feedback loops, while 3.5mm wired headphones (`analog-output-headphones`) and Bluetooth endpoints (`bluez_output.*`) are fully supported.
4. **27 Production Presets**:
   * *Natural Clean, Deep Voice, Radio Announcer, Higher Voice, Gruff Growl, Chipmunk, Darth Vader, Megatron, Giant, Goblin, Child, Robot, Cylon, Daft Punk, Kraftwerk, Dalek, Walkie Talkie, Old Telephone, Megaphone, Cave, Stadium Echo, Sci-Fi Alien, Ghost, Demon, Cyber Chopper, Underwater, Lo-Fi Static.*
5. **Preset Level & Gain Architecture**:
   * **Isolated Quiet Voice Boost (+4 dB)**: Pre-FX compressor threshold lowering and +7.0 dB makeup gain is strictly isolated to **Natural Clean**, lifting soft conversational speech into nominal broadcast range.
   * **Creative Preset Isolation**: Creative presets inherit **0.0 dB** compressor makeup gain to prevent noise floor amplification, with a clean **+2.0 dB** boost applied post-effect at the limiter output stage (`limiter:Output gain = 1.2589 G`).
   * **Zero Repeating Voice / Echo Elimination**: SWH Delayorama `Dry/wet mix` is hard-coded to `0.0` on all 25 non-echo presets. Only dedicated delay presets (*Cave*, *Stadium Echo*) activate the delay tap matrix.
6. **Runtime Preset Hot Reloading**:
   * **TUI Hotkey**: Press **`F5`** or **`Ctrl+R`** in the MicStudio TUI to reload `~/.config/micstudio/presets.toml` from disk into memory without restarting PipeWire or MicStudio.
   * **CLI Command**: Run `mic preset reload` or `micstudio preset reload`.

---

## 8. Demand-driven WebRTC Acoustic Echo Cancellation (AEC)

**2026-12-09 MicStudio speaker AEC (installed):** WirePlumber loads the existing native WebRTC echo-cancel module in monitor mode only while the built-in microphone, physical speaker output route and an actual linked recording client are present. A coalesced 150 ms one-shot link check avoids resident AEC during playback-only, wired headphones, Bluetooth and USB input selection. The echo reference is explicitly pinned AFTER the Dolby smart-filter hook to the physical ALSA speaker monitor; incorrect pre-Dolby reference routing was reproduced and fixed. The public source remains `ghelper-audio` (node 45); the internal low-priority `micstudio-aec` exists only when needed. When either AEC upstream link is missing, use the existing physical microphone instead of a silent/cyclic path. DPDFNet remains 45 dB, WebRTC AGC and separate noise suppression disabled, existing voice/limiter/sidetone settings retained. In a private PipeWire/WirePlumber graph with simulated hardware and a smart speaker filter, near-only and simultaneous near/far synthetic signals were nonzero through AEC, correct post-filter reference and virtual-source identity verified; demand-load/unload tests passed. Echo rejection was variable (about 3 dB in a controlled delayed-echo run with DPDFNet off; stronger reductions in some earlier non-synchronized fixtures), not a real laptop acoustic performance claim. Final policy installed in canonical and live paths; three scoped WirePlumber restarts during iteration, desktop PipeWire PID 1026 and virtual source ID 45 unchanged, original unmuted state preserved, Bluetooth playback recovered after short route reconfiguration. Previous live intermediate revision demonstrated actual post-Dolby ALSA reference and AEC-to-ghelper links; final demand revision verified absent during playback-only speaker→Bluetooth transition, but actual final active recording on laptop speaker, sustained DSP CPU cost and acoustic/double-talk quality still need user testing. No new package, daemon, speaker DSP tuning, global PipeWire restart or commit/push. Control: `wpctl settings micstudio.aec.enabled` (default true); temporarily bypass with `wpctl settings micstudio.aec.enabled false`, restore with true. Evidence and rollback: `~/.local/state/micstudio-speaker-aec-Fcv99tVb/`. Final private qualification job `b852ddd1fd59593d11942ea49932d82a`, final install job `b44ca0d271719ee4a9428595eb08b9bf`.

The existing WirePlumber policy owns the module; do not manually run a separate
`pw-cli load-module` or select the internal AEC source in applications. Keep
`ghelper-audio` as the recording device. Laptop speaker sidetone remains guarded.
The earlier standalone AEC command and fixed CPU/latency claims are superseded.

---

## 9. Operational Verification Runbook

### Fast Status Inspection
```bash
# Check all active audio sinks, sources, filters, and streams
wpctl status

# Trace active PipeWire links
pw-link -l

# View live DSP parameters on the clean microphone capture node
pw-cli e $(pw-cli list-objects Node | grep -B1 'capture.ghelper-audio"' | head -n1 | awk '{print $2}' | tr -d ',') Props

# Check real-time PipeWire cycle latency and CPU consumption
pw-top
```

### Gaming & Voice Changer Configuration ("Set-and-Forget" Single Device)
* **Competitive Games (Counter-Strike 2, The Finals, Apex Legends, PUBG, Overwatch)**:
  * In the game's Audio Settings, set **Audio Input Device / Microphone** to **`MicStudio Unified (ghelper-audio)`** (or Default).
  * **Instant Voice Hot-Reload**: The entire DSP effect chain runs directly on `ghelper-audio`. You **never need to switch audio devices or restart the game**.
  * While playing, select any preset in MicStudio (`micstudio`) or via CLI/keybinding (e.g., `mic voice "Deep Voice"`). The transformed voice plays through the game immediately with sub-millisecond atomic property updates and zero buffer drops.
  * Return to pristine studio speech anytime with `mic clean`.

### Discord Configuration
* Under **User Settings → Voice & Video**:
  * **Input Device**: Set to `MicStudio Unified (ghelper-audio)` (or Default).
  * **Noise Suppression**: Set to **"None" / Disabled**.  
    *(DPDFNet in `40-mic.conf` already provides 45 dB Krisp-grade suppression; stacking Discord's internal suppressor causes double-denoising, dulling consonants and wasting CPU).*
  * **Echo Cancellation**: Disable if using headphones.

---

## 10. Complete Software Dependencies & Package Matrix

Every package, shared library, and neural model utilized across the audio subsystem:

| Package / Component | Exact Installed Version | Architecture / Type | Primary Purpose & Role in Subsystem |
| :--- | :--- | :--- | :--- |
| **`pipewire`** | `1:1.6.9-1` | Native Arch/CachyOS | Core multimedia graph server, SPA module host, real-time scheduling. |
| **`pipewire-audio`** | `1:1.6.9-1` | Native Arch/CachyOS | Audio subsystem support, filter-chain module, delay & convolver nodes. |
| **`pipewire-pulse`** | `1:1.6.9-1` | Native Arch/CachyOS | PulseAudio protocol server replacement (`pactl` compatibility layer). |
| **`pipewire-alsa`** | `1:1.6.9-1` | Native Arch/CachyOS | ALSA plugin redirecting legacy ALSA applications directly into PipeWire. |
| **`wireplumber`** | `0.5.18-1.1` | Native Arch/CachyOS | Modular session manager running Lua policy hooks & route monitors. |
| **`alsa-lib` & `alsa-utils`** | `1.2.16.1-1.1` / `1.2.16-1.1` | Native Arch/CachyOS | ALSA kernel userspace interface, mixer tools (`amixer`, `alsamixer`). |
| **`bluez` & `bluez-utils`** | `5.87-2.1` | Native Arch/CachyOS | Linux Bluetooth protocol stack daemon (`bluetoothd`) and CLI (`bluetoothctl`). |
| **`bluetui`** | `0.8.1-2.1` | Native Rust CLI / AUR | Interactive TUI for Bluetooth device scanning, pairing, and connection. |
| **`hushmic-bin`** | `0.10.3-1` | Pre-built binary package | Supplies `/usr/lib/ladspa/libdpdfnet_ladspa.so` and `/usr/lib/hushmic/libonnxruntime.so.1.27.0`. DPDFNet ONNX models live at `/usr/share/hushmic/models/` (`dpdfnet2_48khz_hr.onnx` — the variant the filter chain loads — and `dpdfnet8_48khz_hr.onnx`, available). *(App/GUI disabled; purely used as shared LADSPA plugin)*. |
| **`lsp-plugins-ladspa`** | `1.2.35-1.1` | Native Arch/CachyOS | Linux Studio Plugins LADSPA bundle: Vocal Compressor Mono, True-Peak Limiter Mono. |
| **`lsp-plugins-lv2`** | `1.2.35-1.1` | Native Arch/CachyOS | Linux Studio Plugins LV2 bundle: Parametric EQ 16-band, AutoGain Stereo, Multiband Dynamics. |
| **`la_LoudMax64.so`** | `LoudMax v1.44` | LADSPA Shared Library | Thomas Mundt's lookahead brickwall peak limiter/maximizer for gaming footstep curve (`~/.ladspa/`, `/usr/lib/ladspa/`). |
| **`swh-plugins`** | `0.4.17-7.1` | Native Arch/CachyOS | Steve Harris LADSPA plugins: Ringmod (`ringmod_1188.so`), Decimator (`decimator_1202.so`), Delayorama (`delayorama_1402.so`), Vocoder (`vocoder_1337.so`). |
| **`rubberband-ladspa`** | `4.0.0-2.1` | Native Arch/CachyOS | Breakfast Quay high-quality formant/pitch shifting LADSPA plugin for voice FX. |
| **`deepfilternet-ladspa`** | `0.5.6-1.1` | Native Arch/CachyOS | DeepFilterNet 3 neural noise suppressor fallback plugin. |
| **`rnnoise`** | `1:0.2-1.1` | Native Arch/CachyOS | Recurrent neural network noise reduction library (`librnnoise_ladspa.so`). |
| **`calf`** | `0.90.9-2.1` | Native Arch/CachyOS | Calf Studio Gear plugins (Filter, spatial effects). |
| **`webrtc-audio-processing-1`** | `1.3-5.1` | Native Arch/CachyOS | WebRTC acoustic echo cancellation library used in on-demand AEC module. |
| **`pavucontrol`** | `1:6.2-1.1` | Native Arch/CachyOS | GTK GUI volume mixer and per-application stream route manager. |
| **`upower`** | `1.91.5-1.1` | Native Arch/CachyOS | D-Bus system power service querying Bluetooth headphone battery levels. |
| **`rofi`** | `2.0.0-1.1` | Native Arch/CachyOS | Dynamic menu launcher powering `rofi-speaker-dsp`. |
| **`kitty`** | `0.49.2-1.1` | Native Arch/CachyOS | GPU-accelerated terminal retained for workflows that still require it; `bluetui` now launches through Foot client/server mode. |

---

## 11. Bluetooth Management Suite, TUI & Auto-Routing Policies

### A. Dedicated Bluetooth TUI (`bluetui`)
Rather than relying on heavy GNOME or KDE Bluetooth control panels, the system uses **`bluetui`**:
* **Invocation:** Launched through the Foot client/server path with a dedicated app-id and 15pt per-window font override:
  ```bash
  footclient --app-id=bluetui -o font="Iosevka Nerd Font Mono:size=15:style=Regular" bluetui
  ```
  Sway floats it at 900x600, centered.
* **Hotkey:** `$mod + Alt + 2` (`Super + Alt + 2`)
* **Capabilities:**
  * Real-time device scanning with RSSI signal indicators.
  * Instant one-key pairing, trusting, connecting, and disconnecting.
  * Device property inspection (battery percentage, MAC address, supported UUIDs).
  * Consumes 0.0% CPU and zero RAM when closed.

### B. Bluetooth Control Model (Daemonless, Manual-Only)
Historically, from 2026-10-19 until the 2026-12-06 reconnect repair, there were **no custom user Bluetooth audio automation services**: `bt-autoconnect.service` and `bt-auto-trust.service` were stopped, disabled, deleted from disk, and removed from chezmoi. BlueZ block state replaces background audio dialers.

As of 2026-11-02 the Katana S K2 BLE keyboard uses the event-driven `bt-keyboard-reconnect.service` to re-arm connection after extended sleep/wake cycles because BlueZ's native retry window can expire. The resident implementation is native C using `sd-bus`/`sd-event`; the managed source is `~/.local/bin/bt-keyboard-reconnect.c` and the launcher compiles a content-addressed cached binary only when that source changes. Live migration testing measured about 3.5 MiB RSS / 0.4 MiB PSS at idle, verified a forced disconnect was reconnected through the daemon's 2 s backoff, and verified the helper can restore `xremap.service` through user D-Bus when the Katana input node is missed. The keyboard udev rule remains an attachment backstop and `bt-katana` remains a one-shot manual/login fallback. Keyboard reconnect and audio permission policy remain separate logic; the 2026-12-06 candidate shares the existing native process with the audio reconnect module.

* **`bt-select` (`~/.local/bin/bt-select`)** - manual whiptail picker, audio devices only (input devices such as the Katana S K2 keyboard are never listed):
  * Checked devices are unblocked, then any disconnected selections are dialed concurrently with plain `bluetoothctl connect`. The script deliberately does not wrap BlueZ `Connect()` in an external `timeout`: killing `bluetoothctl` while the controller page is still active can leave a pending HCI connection and make the next attempt fail with `br-connection-busy` until the controller timeout expires.
  * Unchecked devices are blocked and disconnected before new dials begin.
  * The checked set is written to `~/.config/bt-autoconnect/selection.txt` (one MAC per line). If exactly one selected device is connected after the parallel dial phase, it becomes the default sink and existing streams are moved to it; when multiple selected sinks are live, the current default is left unchanged.
* **`bt-refuse-toggle` (`~/.local/bin/bt-refuse-toggle`)** - foreground selection toggle, bound to `$mod + Shift + Return` (section 13):
  * All selected devices blocked -> unblock all (auto-connect ON); the updated native worker dials when available, or the transitional fallback launches non-waited manual attempts until activation.
  * Otherwise -> block the whole selection (auto-connect OFF); BlueZ disconnects blocked devices, without an extra synchronous Disconnect call.
  * Helper modes: `--list`, `--selected`, `--dry-run`. Missing selection file = all paired audio devices; present but empty = nothing is toggled.
* **Retired scripts (kept on disk, not installed as services, no references found in sway, systemd, fish, zsh, udev, or autostart configs)**:
  * `bt-autoconnect` and `bt-auto-trust` - former D-Bus dialers whose services were deleted because they fought manual control.
  * `bt-profile` - one-shot PulseAudio card profile inspector.
  * `~/.config/bt-autoconnect/devices.json` - used only by the retired manual script.
* **`bt-battery-notify` (`~/.local/bin/bt-battery-notify`)**:
  * Dual-layer battery query tool: checks UPower `/org/freedesktop/UPower/devices/headset_*` first, falling back to `bluetoothctl info` battery percentages.
  * Dispatches desktop notifications via Mako with zero dropped devices.
* **`toggle-headset-mic` (`~/.local/bin/toggle-headset-mic`)**:
  * Hotkey: `$mod + Ctrl + M` (`Super + Ctrl + M`)
  * Dynamically toggles BlueZ card profile between:
    * **Hi-Fi Stereo Mode (AAC 48 kHz A2DP)**: Default playback mode, default recording locked to laptop array.
    * **Headset Mic Mode (mSBC Wideband Speech)**: Low-bitrate hands-free duplex mode when headset mic testing is required.
* **`toggle-audio-sink` (`~/.local/bin/toggle-audio-sink`)**:
  * Hotkey: `Alt + Shift + O` (`Mod1 + Shift + O`)
  * Sequentially cycles across connected audio endpoints:
    1. Laptop Speakers (ALC256 + Dolby DAX3 DSP)
    2. Wired Headphones (ALC256 3.5mm jack — verified with hardware jack detection)
    3. Bluetooth Devices (Soundcore Q20i)
    4. USB DAC / External HDMI
* **`bt-profile` (`~/.local/bin/bt-profile`)**:
  * One-shot script to inspect or switch active PulseAudio card profiles.

### C. A2DP Stability - Applied and Pending Changes (2026-10-20)
Full session log: [`2026-10-20_BLUETOOTH_AUDIO_STUTTER.md`](2026-10-20_BLUETOOTH_AUDIO_STUTTER.md)

| Status | Change | Detail |
| :--- | :--- | :--- |
| Applied 2026-10-19 | WiFi power save off (A1) | `sudo iw dev wlan0 set power_save off` plus NetworkManager `802-11-wireless.powersave 2` on profile UUID `2787a05e-c867-4d75-b138-155aa8446e90` (persistent, re-applies on every connect) |
| Proposed, not applied | Prefer SBC over AAC (A2) | Set `bluez5.codecs = [ sbc sbc_xq aac ]` in [`11-bluetooth-policy.conf`](file:///home/onyx/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf); drop `aac` entirely if it is still negotiated; requires a WirePlumber restart and a reconnect |
| Proposed, not applied | rtw89 power-state options (B) | `/etc/modprobe.d/rtw89.conf`: `disable_ps_mode=y` (`rtw89_core`), `disable_aspm_l1=y`, `disable_aspm_l1ss=y`, `disable_clkreq=y` (`rtw89_pci`) |
| Proposed, not applied | btusb autosuspend off (B) | `/etc/modprobe.d/btusb.conf`: `options btusb enable_autosuspend=N`, or a device-specific udev rule setting `power/control=on` |

Context: the RTL8852CE is a WiFi/Bluetooth combo sharing one 2.4 GHz front end. The pre-fix stutter signature was `hci0: link tx timeout` / `killing stalled connection` in the kernel plus `Missing completion reports for packet ... Bluetooth adapter firmware bug?` in WirePlumber. A1 is the only change applied so far; the rule during testing is one change at a time. All pending `modprobe` parameter names were verified with `modinfo` on kernel 7.2.11-1-cachyos, and neither `rtw89` nor `btusb` is in the initramfs, so a reboot is enough (no `mkinitcpio -P`).

---

## 12. Interactive Control Tools & Diagnostic Utilities

| Utility | Location | Key Commands & Syntax | Description |
| :--- | :--- | :--- | :--- |
| **`micstudio`** | `~/.local/bin/micstudio` | `micstudio`<br/>`micstudio voice "<name>"`<br/>`micstudio gain <dB>`<br/>`micstudio noise <dB>` | Native compiled Rust Ratatui TUI & CLI (`~/micstudio`). Controls 27 presets across 5 categories (DPDFNet attenuation 0–48 dB), 7 live audio controls, interactive DSP stage pipeline graph, parameter breakdown with units, peak & clip indicator, per-preset factory reset (`r`) & all-preset baseline reset (`R`), live write (`w`), hot-reload (`F5`/`Ctrl+R`), and real-time audio spectrograph (dual fullscreen `m`/`M`/`s`, embedded `g`/`G`, sidetone `v`). |
| **`mic`** | `~/.local/bin/mic` | `mic clean`<br/>`mic fx`<br/>`mic voice "Darth Vader"`<br/>`mic status`<br/>`mic doctor` | High-level CLI wrapper for `micstudio`. Zero background daemons. |
| **`spk`** | `~/.local/bin/spk` | `spk apply dynamic`<br/>`spk apply music`<br/>`spk apply custom`<br/>`spk status` | ASUS TUF DAX3 Dolby Speaker DSP profile switcher and state manager. |
| **`rofi-speaker-dsp`** | `~/.local/bin/rofi-speaker-dsp` | Executed via hotkey | Route-aware Foto menu for DAX3 speaker DSP voicing switching. |
| **`asus-speaker-doctor`** | `~/.local/bin/asus-speaker-doctor` | `asus-speaker-doctor` | Deep diagnostics for ALC256 DMI hardware detection, convolver nodes, and WirePlumber bindings. |
| **`audio`** | `~/.local/bin/audio` | `audio status`<br/>`audio doctor`<br/>`audio rollback` | Unified audio system status, 11-point health check, and backup snapshot rollback. |
| **`volume-notify`** | `~/.local/bin/volume-notify` | `volume-notify up`<br/>`volume-notify down`<br/>`volume-notify mute` | Original immediate PipeWire `wpctl` ±5% volume adjustment (max 100%), sink recovery and stacked OSD. **Mute is immediate.** The experimental 160 ms ramp was reverted on 2026-11-10. |

---

## 13. System Keybindings & Hotkeys Matrix (Sway / i3wm)

Configured in [`~/.config/sway/config.d/40-keybindings.conf`](file:///home/onyx/.config/sway/config.d/40-keybindings.conf):

| Shortcut | Bound Command | Functional Action |
| :--- | :--- | :--- |
| **`$mod + Alt + 2`** | `footclient --app-id=bluetui -o font="Iosevka Nerd Font Mono:size=15:style=Regular" bluetui` | Launch centered 900x600 Bluetooth TUI |
| **`$mod + Alt + 3`** | `pavucontrol` | Launch GTK audio mixer GUI |
| **`$mod + Alt + 4`** | `~/.local/bin/rofi-speaker-dsp` | Open ASUS DAX3 Dolby Speaker Voicing Menu |
| **`$mod + Alt + O`** | `~/.local/bin/rofi-speaker-dsp` | Open ASUS DAX3 Dolby Speaker Voicing Menu (mnemonic) |
| **`Alt + Shift + O`** | `~/.local/bin/toggle-audio-sink` | Seamlessly cycle active audio sink (Speakers / 3.5mm / BT) |
| **`$mod + Ctrl + M`** | `~/.local/bin/toggle-headset-mic` | Toggle Bluetooth Mode (Hi-Fi AAC Stereo ↔ Headset mSBC Mic) |
| **`$mod + Shift + Return`** | `~/.local/bin/bt-refuse-toggle` | Toggle auto-connect refusal for the selected Bluetooth audio devices (foreground, no daemon) |
| **`XF86AudioRaiseVolume`** | `~/.local/bin/volume-notify up` | Volume Up (+5%) with Mako OSD |
| **`XF86AudioLowerVolume`** | `~/.local/bin/volume-notify down` | Volume Down (-5%) with Mako OSD |
| **`XF86AudioMute`** | `~/.local/bin/volume-notify mute` | Toggle Audio Output Mute with Mako OSD |
| **`XF86AudioMicMute`** | `pactl set-source-mute @DEFAULT_SOURCE@ toggle` | Toggle Hardware Microphone Mute |

---

## 14. Automated Health Audits (`audio doctor` 11-Point Suite)

The `audio doctor` command performs 11 automatic audits on every run to ensure system invariants remain 100% intact:

1. **Systemd Audio Services:** Verifies `pipewire.service`, `wireplumber.service`, `pipewire-pulse.service`, and `asus-speaker-dsp.service` are active.
2. **Clock Rate & Quantum:** Confirms synchronization at 48000 Hz and quantum within configured boundaries (64–2048).
3. **Process Collision:** Ensures zero rogue, orphaned, or duplicated audio processes.
4. **Node Duplication:** Checks for duplicate smart filter nodes.
5. **Double Processing:** Verifies that streams do not route through both Peace Gaming EQ and Dolby chains concurrently.
6. **Gaming Audio Route:** Verifies `playback.peace_gaming` links to the valid physical hardware sink.
7. **Bluetooth Policy:** Verifies no `bluez_input` nodes exist and BlueZ is locked strictly to A2DP playback.
8. **Speaker FIR Isolation:** Proves `effect_input.Dolby_Speaker` cannot be linked while on headphones or Bluetooth.
9. **Microphone Invariant:** Validates `ghelper-audio` is locked as the system default source (Priority: 3000).
10. **Virtual Sink Policy:** Ensures `sink.peace_gaming` has `priority.session = -1` and never captures default desktop audio.
11. **Baseline Snapshot:** Confirms backup integrity in `~/.config/pipewire/backup/20261010_unified_audit`.

---

## 15. Production Guard Rails: Anti-Shout Protection & Honest Hardware ADC Detection

### A. The Challenge & Physical Acoustics
With **Quiet Voice Boost** active at `+4.0 dB` (threshold lowered to −18.0 dBFS, +7.0 dB makeup gain), soft conversational speech (~1 foot away from the laptop chassis) is cleanly lifted into the nominal conversational zone (−18 to −14 dBFS). However, during intense gaming moments (clutches in CS2, shoutouts in The Finals), users may suddenly shout or laugh near the microphone.

Without proper guard rails, aggressive speech spikes can either cause heavy compressor pumping (breathing artifacts) or drive the hardware analog pre-amplifier into clipping.

### B. Implemented Production Guard Rails

1. **Anti-Shout Compressor Envelope (Hold Window & Fast Attack)**:
   * **5.0 ms Fast Attack**: Catches sudden shouting, screams, and sharp consonant bursts before they blast through Discord or game voice chat.
   * **120.0 ms Hold Window (`hold_samples = 5760` at 48kHz)**: Prevents the compressor from releasing between vocal pulses. Shouts are smoothly held in attenuation rather than "pumping" or "flapping" during vocal pauses.
   * **500.0 ms Logarithmic Release**: Smoothly returns to nominal gain without jarring volume jumps.
   * **Soft Knee (3.0 dB)**: Transitions smoothly into gain reduction, avoiding audible compression onset artifacts.

2. **Input Clipping Detection vs Digital Limiting**:
   * **Physical Context**: High acoustic SPL or excessive analog capture gain can push incoming samples to digital full-scale rails ($\pm 1.0$). While flat-topped samples indicate probable preamplifier saturation or digital full-scale clipping, software analysis cannot definitively isolate analog ADC saturation from upstream digital boundary limits.
   * **Input Flat-Top Detector**: MicStudio's native DSP telemetry inspects raw incoming audio blocks. If **$\ge 3$ consecutive flat-topped samples** hit digital full-scale ($\pm 1.0$), it triggers:
     * Displayed in TUI Top-Bar as: `[Input clipping suspected — check microphone gain]` in bright Red/Yellow with a 1.5s visual hold.
     * Informs the user to inspect physical input levels (`amixer -c 0 sset Capture 23`) before altering digital DSP parameters.
   * **Digital Limiting Telemetry**: In contrast, when legitimate vocal peaks exceed −2.0 dBFS, the LSP limiter sample-peak mode clamps them. MicStudio displays `[DIGITAL LIMITING]` in Yellow (0.8s hold), confirming digital headroom protection is active.

3. **Dynamic Clean vs FX Leveling Isolation**:
   * **Natural Clean**: Inherits the Quiet Voice Boost (+4 dB leveling, −18 dBFS threshold, +7.0 dB makeup gain). Soft speech is amplified while normal speech stays balanced.
   * **Creative Presets**: Compressor makeup gain is locked to **0.0 dB** (1.0 G) and threshold to −12.0 dBFS. This prevents creative voice models from lifting background room noise or double-amplifying already modulated signals.
   * **Model Volume Boost**: Each creative preset receives a dedicated **+2.0 dB** boost via the stage 7 limiter output gain (`limiter:Output gain = 1.2589 G`), ensuring clear presence against game sound effects without clipping.

4. **Runtime Preset Hot Reloading**:
   * Users can tweak `~/.config/micstudio/presets.toml` (changing pitch semitones, EQ bands, resonance, delay times, etc.) at any time.
   * Pressing **`F5`** or **`Ctrl+R`** in the TUI or running **`mic preset reload`** re-reads the configuration file from disk into memory and applies the updated parameters live without restarting PipeWire, closing MicStudio, or disconnecting games.

---

## 16. Gaming Audio Zero-Tear Invariant & ALC256 Output Routing

### A. The Core Invariant: Zero Stream Interruption on Output Toggle
On ASUS TUF Gaming laptops (Realtek ALC256 codec), internal laptop speakers and wired 3.5mm headphones are exposed as two distinct routes/ports (`analog-output-speaker` and `analog-output-headphones`) on the exact same underlying hardware audio sink:
`alsa_output.pci-0000_00_1f.3.analog-stereo`

When cycling audio targets via `Alt + Shift + O` (`toggle-audio-sink`), the following invariants are strictly preserved:

1. **Same-Sink Link Preservation**:
   - Switching between `alsa:speaker` and `alsa:headphones` does **not** alter the destination hardware sink.
   - The competitive gaming stream (`playback.peace_gaming`) **must never be unlinked or re-linked** during this transition.
   - Brute-force `pw-link -d` operations are strictly forbidden when `NEXT_SINK == CURRENT_SINK`. This prevents broken pipe / socket teardowns in SDL3/CS2 and eliminates the need to "hard reload" games during output switching.

2. **Make-Before-Break External Sink Migration**:
   - When transitioning between the internal ALSA sink and an external sink (e.g. Bluetooth A2DP `bluez_output...`):
     - New links (`playback.peace_gaming:output_FL/FR -> target:playback_FL/FR`) are created **first**.
     - Old links are pruned only after the new target connection is established.
     - Games stream continuously across audio handoffs without audio thread stalls or xruns.

3. **Gaming Sink Volume Lock (100% / 1.0 Gain Ceiling)**:
   - `sink.peace_gaming` volume is pinned to `1.0` (0 dB) upon every sink toggle.
   - Ensures tactical game equalization (Peace PUBG EQ + LoudMax LADSPA limiter) operates with nominal digital headroom and is never inadvertently attenuated by system volume keys.

4. **Strict 100% Volume Ceiling for OSD (`volume-notify`)**:
   - Keybindings for `XF86AudioRaiseVolume` invoke `wpctl set-volume -l 1.0 @DEFAULT_AUDIO_SINK@ 5%+`.
   - The `-l 1.0` flag guarantees audio volume strictly clamps at 100% (0 dBFS), preventing software over-amplification, digital clipping, and hearing strain.

5. **ASUS DAX3 Dolby Speaker Filter Chain Dynamic Re-attachment**:
   - Speaker DSP filter runner configurations (`custom`, `dynamic`, `balanced`, `music`) declare `target.object = "alsa_output.pci-0000_00_1f.3.analog-stereo"` in `playback.props`.
   - WirePlumber's `dax-speaker-route.lua` registers dynamic `object-added` and `object-removed` listeners on all filter nodes (`speaker_node_om`, `spk_playback_om`, `hp_node_om`, `hp_playback_om`).
   - Profile switches via `spk <profile>` or `rofi-speaker-dsp` re-attach instantly with zero silence or need to cycle devices.

**2026-12-09 intermittent Caps chord repair (deployed):** BridgeDev inspection confirmed the native Katana reconnect helper was restarting xremap every two seconds in five-attempt bursts, repeating after a 30-second backoff. BlueZ reported the Katana connected but no readable Bluetooth Katana keyboard evdev existed; xremap already held the built-in keyboard and both SEMICO USB keyboard interfaces. The restart loop could discard an in-progress Caps/modifier chord. The helper now requires a matching readable Bluetooth evdev (name and bus type) before considering fallback recovery, gives xremap's existing device watcher a three-second grace period, and permits at most one fallback restart per observed HID presence epoch. No restart when the device is absent; recheck at the existing 30-second health interval, log absence once, and re-arm only on observed absence or disconnect. Existing audio reconnect header/policy, all xremap YAML mappings, Caps tap timing and game exclusions unchanged. Strict C build and isolated recovery policy tests passed (100 absent checks, grace, one restart, 100 backoff checks, attachment/reappearance); existing audio policy test passed. Restarted only bt-keyboard-reconnect; xremap PID 739037 unchanged over 56 seconds after activation, spanning the old burst/backoff interval; xremap and xscroll active, xremap config valid, source/live parity and residency audit zero findings. Physical keypresses and actual Bluetooth reconnect remain untested; the missing Bluetooth HID endpoint itself was not repaired, and no BlueZ restart or forced disconnect was performed. Backup: ~/.local/state/xremap-restart-loop-xxc6qxow/. BridgeDev deployment job 0994f247-22f0-4162-9b0c-e4ae11b794fc and verification job 04c5fe86-bd34-4011-8ce2-b67d368d3123 both exit 0. No commit or push.

**2026-12-09 state-aware Bluetooth reconnect (deployed):** The existing bt-keyboard-reconnect.service remains the sole native shared keyboard/audio reconnect helper. Keyboard discovery now requires a paired, trusted, unblocked Katana identity with HID UUID, excludes audio devices, prefers a powered adapter and an eligible connected profile before the known Fn+X address, and no longer invents a fallback pairing. It distinguishes BlueZ link, ServicesResolved, real readable keyboard evdev capabilities (A and CapsLock) and xremap attachment. Input-node changes trigger a fresh attachment check through an inotify watch; no key events are read. Missing HID does not restart xremap; the existing one-recovery-per-presence guard remains. Meaningful device property changes (including invalidation) re-evaluate state, RSSI changes do not. Adapter power-off prevents new keyboard dials; sleep pauses scheduling, resume re-arms keyboard and audio; BlueZ owner loss cancels stale scheduling and owner return re-discovers. Keyboard and audio automatic Connect method calls now exclude each other while outstanding; a keyboard Connected signal does not prematurely clear its pending method call. Keyboard call timeout increased from 15 to 90 s to allow BlueZ to finish, with existing capped 60 s retry pacing. Audio protects connected peers and busy transports, honors existing selection/trust/block policy, and extends repeated offline delays to 120 and 300 s (2/4/8/15/30/60/120/300). Existing manual picker/toggle and pairing/routing permissions unchanged. No second daemon, package, RF scan, forced disconnect, BlueZ restart or new input grab. Strict C builds and repository keyboard/audio fixtures passed: candidate selection exclusions, powered/preferred ordering, event filtering, mutual automatic-call/sleep/owner guards, missing-HID and bounded restart policy, audio selection and retry cap. An initial standalone audio test failed on missing mkdir declaration; header fixed and tests rerun successfully before deployment. Only bt-keyboard-reconnect restarted; Soundcore Q20i and Katana link remained connected, xremap PID 739037 and other monitored services unchanged. Actual Katana ServicesResolved=false and HID absent remain unresolved, deliberately not treated as functional Bluetooth input; USB/built-in input remains attached. Physical switching, actual suspend/resume, adapter power cycle, BlueZ restart and concurrent real connection attempts not exercised. Legacy root-owned /etc/udev/rules.d/99-xremap-keyboard.rules still requests xremap restart on keyboard add, independent of the native helper; privileged removal pending explicit approval. Veyl routine MCP GET 405 warning remains an expected rejection and any logger change requires its separately approved candidate; no production gateway change. Both failed-unit inventories empty, residency audit zero. Backup ~/.local/state/bt-smart-reconnect-gl79q_l9/. BridgeDev deployment 6625d145-d90e-4051-9c65-e424bb6cae0d and verification 87a2c866-dbf0-40ad-86d4-ae0c83bcd8d7 exit 0. No commit or push.

**2026-12-09 Katana connection contention repair (deployed; physical connection unresolved):** After user reported Bluetui In Progress, live BlueZ showed paired/trusted/unblocked Katana disconnected, Soundcore connected. Stopped only native reconnect helper, requested Disconnect for the exact Katana to clear pending operation, then ran one isolated bluetoothctl Connect without competing helper. It exited 1 with org.bluez.Error.Failed le-connection-abort-by-local; log and exit retained at ~/.local/state/katana-connect-test-nj9WvG8h/. Initial test launch lacked user bus environment and was corrected after confirming no unit existed. No BlueZ restart, re-pairing, audio disconnect or controller reset. Fixed native retry scheduling to advance backoff after completed failure, not during an outstanding Connect; missing connection after successful reply re-arms recovery. Added a local user-bus RequestKeyboardConnect endpoint and replaced bt-katana direct Connect/unblock with a request to the native owner (or start the existing service if inactive). Sway/manual/resume callers therefore no longer compete with that owner; independent Bluetui direct Connect can still report InProgress while an actual BlueZ call is pending. Strict C build, isolated keyboard tests and shell syntax passed. Restored enabled native service, PID 827093, and two consecutive live bt-katana calls returned already connecting with one submitted Connect log. Soundcore remains connected and xremap PID 739037 unchanged, other monitored service PIDs preserved. Actual BLE connection and HID remain unverified; wake/select the paired Fn+X profile and allow outstanding request to finish; no claim of successful wireless input. Legacy privileged udev rule unchanged. Deployment job 8b6d94c0-b7c3-4e99-a841-2c3da9376bfc and verification f60ff0a5-549f-42f7-85cd-6e5b10d593c6 exit 0. Backup ~/.local/state/katana-single-owner-b0xsl8ce/. No commit/push.

**2026-12-09 Katana Bluetooth recovery accepted (22:45 IST):** User manually unpaired and re-paired Katana S K2 after isolated Connect attempts failed with le-connection-abort-by-local and an adapter power cycle did not recover the link. Live BridgeDev verification fb1843cf-70cc-4b34-a830-572acf2dcd0b exit 0 confirmed the new BlueZ device address 0B:56:24:5C:85:AB (previous 6C:3A:B3:21:55:D5), connected=yes, ServicesResolved=yes, readable HID=yes, xremap_attached=yes; event24 keyboard and event25 mouse exposed. Existing reconnect helper PID 831044 dynamically discovered new eligible device at 22:45:03; xremap PID 831400 active after hotplug. Both systemd failed inventories empty. The original pairing/address no longer yielded a working connection; exact reason for BLE failure not proven. No new source/config changes or forced disconnect. Automatic rediscovery verified; a subsequent physical disconnect/reconnect cycle remains untested. Legacy udev restart rule remains unchanged.

**2026-12-11 Bluetooth discovery recovery (runtime verified):** User reported no devices visible in Bluetui and Soundcore multipoint reconnect failure. Live BlueZ had zero device objects and no saved pairing info directories, adapter powered/unblocked but Pairable=no, native reconnect helper active. Direct 7-second bluetoothctl scan detected zero devices (job 4eb6e328cc241aec9c0c9f0d37e2e64b). With no connected peers, temporarily stopped only bt-keyboard-reconnect.service, restarted bluetooth.service and ensured adapter power on; pairable restored and 12-second scan found four devices (72e803e5033f9d1e3b73e828ff2e1fb2). Restored existing reconnect helper; independent 10-second scan detected five devices, both services active/enabled, residency audit zero findings (9405ca0ea1feca02d3c09b0cc31c9cfd exit0). Discovery recovered; Q20i not advertised in test and paired count remains zero. Cause of missing pairing records and original discovery stall not established. No pairing records deleted, no configuration or driver changes, no reset of headphones. Re-pair devices when discoverable; actual Q20i multipoint connection remains unverified.

**2026-12-11 Katana profile-neutral reconnect (deployed):** Removed fixed MAC/Fn+X preference from native bt-keyboard-reconnect.c and K2-specific service/log labels. Same case-insensitive complete Katana name token matcher for BlueZ name/alias and evdev, retaining paired/trusted/unblocked HID-only eligibility, audio exclusion, Bluetooth bus and actual keyboard key-capability checks. Powered adapters and connected profiles preferred, resolved connected profile preferred on ties; offline eligible profiles rotate in stable object-path order after each attempted Connect, preserving existing serialized asynchronous calls and 2-to-60-second backoff. Selection cannot change while a Connect is pending; other-profile Connected events trigger re-evaluation. No auto-pairing, forced trust, disconnect, BlueZ restart, driver or udev changes. Keyboard tests cover K1/K2/K3, future/case-insensitive names, renamed aliases, rejection cases, nine round-robin selections and pending path protection; existing recovery and audio tests pass. Candidate compiled with -Werror; audio test-only unused-static warnings suppressed on second build (audio implementation untouched). Live deploy job 2f8451d22c329bbe14d1ca58db254cec exit0: current K2 connected, services resolved, readable evdev, xremap attached with same PID, connected device set unchanged, both D-Bus endpoints owned by same existing enabled native helper; residency audit zero. Physical switching to K1/K3 and reconnect after sleep not exercised; each profile needs a valid pairing. Recovery ~/.local/state/katana-profile-agnostic-3wre2ttz/receipt.json. Veyl goal storage full; private receipt retained instead. Supersedes previous fixed Fn+X preference. No commit/push.
