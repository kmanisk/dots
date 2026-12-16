# CachyOS Audio Stack & MicStudio Status

**2026-12-11 MicStudio 1.0.2 — accepted production baseline:** User designated the current working filter-chain configuration as the baseline. MicStudio `1.0.2` installed at `~/.local/bin/micstudio` and published as the stable GitHub release [v1.0.2](https://github.com/kmanisk/micstudio/releases/tag/v1.0.2), with Linux x86-64 executable and separate SHA-256 asset; local executable byte-identical to the downloaded release. Source main/tag agree at `3911a9b963500838c5459e5ec02cec525ebdc2e7`; added CLI `--version`. All 50 isolated Rust regressions, fault-injection/rollback checks and synthetic native-engine IPC/audio tests passed. Production remains the PipeWire filter-chain backend, DPDFNet saved/live 45 dB, V OFF; settings and presets preserved byte-for-byte, default devices, mute and audio-service PIDs unchanged during installation. No physical native-engine qualification or sustained latency benchmark claimed. Project-specific Cargo target cleaned only after publication, checksum verification and process/path safety checks: 2648719360 allocated bytes before cleanup, 7686 files removed; measured filesystem available-space increase 1945341952 bytes. Installed binary and configuration reverified after cleanup; project checkout clean and residency audit zero findings. No other project/cache or snapshots removed. Private baseline settings/presets, previous executable, release verification and build logs retained at `.local/state/micstudio-baseline-v1.0.2-vhLxUf5b` under HOME. Build job `efb1a3b4eed35ad208212d5232f1ae1f`, publication/install `570d8d384a37aa1e69412597216bd642`, cleanup `a6718a330943e4a974f791ec8d385265` all completed.

**2026-12-11 MicStudio reliability fixes (installed and pushed):** Production CLI/TUI verifies all requested scalar DSP controls and snapshots exact live values before an update. Failed/partial updates and failed CLI default-source selection restore previous controls when the capture node remains available; rollback failures are explicit. Native engine single non-RT loop owns the DSP pipeline and acknowledges only after application, cancels timed-out pending requests, protects existing IPC socket, bounds client I/O and joins IPC worker on shutdown. Native input fallback disabled. Prior bounded safe SPSC queue and monitor worker fixes retained. 50 isolated Rust tests passed; mock regression script verified missing node, rejection, ignored/partial updates, and default-source failure preserving live/disk state. Private filter-chain graph verified all presets, real readback rollback for pw-cli reject/no-op and wpctl reject, TUI save/reset and synthetic spectrum stream cleanup. Separate private native graph passed actual IPC acknowledgements, duplicate-instance protection, synthetic public-source capture (28,672 samples; peak 4949 s16), clean stop and socket removal; zero overrun/underrun samples, 1,792 deliberate stale-backlog discards in this short run. No physical native-engine latency/quality or extended soak qualification. Final locked release and all-target check passed. Local binary `~/.local/bin/micstudio` installed, SHA-256 `763557290bd199c56939344c25e7f9122c7aae9a35de41092eac8369a21674cf`; settings/presets hashes, default source/sink, mute and service PIDs preserved; DPDFNet 45 dB and V OFF. Published MicStudio main `032e6499f148b6139f4191e04b54b04e48f8dfea` after rebasing onto two newer documentation commits; remote ref verified and project tree clean. No new version tag/release, dependencies, audio-service restarts or dots publication. Private fixture startup initially failed due to client config scope and repeat run due to existing fixture directory; both corrected and repeated successfully. Evidence/rollback `~/.local/state/micstudio-final-GBpEt7wg/`; final build/test job `9d8d92bd537d1ffceefa57d51f0821d2` stopped at fixture setup, final verification/install/push job `7e32373ee89fa82ec6593a68fa9ae8c4` completed.

**2026-12-11 MicStudio source review reliability fixes (installed):** Reviewed GitHub commit `43c0d7a` against local checkout `addd6cd` plus existing uncommitted audio-stack fixes. CLI and normal TUI require successful PipeWire DSP update and matching readback of every requested scalar control before reporting success; readback checks named node and ID with bounded retries. Staged reset changes in memory until live update succeeds; rejected live control edits restore previous displayed values, explicit TUI save revalidates DSP. Missing virtual source, rejected pw-cli/reset, ignored updates and rejected wpctl preserve initialized saved configuration (first-use defaults can still be created; DSP already applied before a subsequent wpctl failure is not rolled back). Moved FFT and telemetry publication from real-time process callback to a 20 Hz timer on the existing non-RT monitor worker; fixed-size latest-window mailbox, removed watchdog thread. Replaced native engine unsafe overwrite buffer with bounded SPSC queue using atomic sample slots and uniquely owned producer/consumer endpoints; rejects full writes, counts overruns, underruns and intentional stale backlog discard, zero-fill on playback underflow. Counters reported on native engine shutdown. 50 isolated regressions passed (9 library, 26 DSP, 15 TUI); separate mocked CLI failure script passed. Private PipeWire graph verified all saved presets, failed/ignored update preservation, wpctl rejection, two successful TUI save/reset cases and actual synthetic meter capture (-22.27 dBFS), stream released on stop. Release build and all-target check passed; installed binary SHA-256 `3c2c897def8a87904981ac10ae0b36ff47f999cab73be39aeec96516e8acc89b`. Default source/sink, mute, PipeWire/WirePlumber PIDs and both saved config hashes unchanged; live DPDFNet 45 dB, V OFF. No dependencies, service restart, tuning change, commit or push. Native engine itself not live-qualified; its separate IPC acknowledgement path was not redesigned. No acoustic/latency benchmark this turn. Evidence, prior dirty diff and executable rollback: `~/.local/state/micstudio-review-HhwHFcYN/`; build job `cede230d0499f93e12ba9b97b63a9197`, private graph `f47287d6b31f1180982d787a9ce42dfc`, install `6941585a303b14c9e23e13e567be2e14`, corrected fault fixture `348eede80352a6dde5f7df592c76cde0`.

**2026-12-09 MicStudio latency and release optimization (installed):** Native loopback requested buffering reduced from 100 to 40 ms for Bluetooth and 40 to 20 ms for built-in speakers; wired remains 20 ms. Each short 12-snapshot live PipeWire comparison at Bluetooth 100/60/40 and speaker 40/20 ms showed zero additional errors between running samples; startup errors and long-duration stability are not established. Bluetooth AAC device node requests 1024/48000 (21.33 ms quantum); microphone filter-chain ProcessLatency reports 2894 samples (60.29 ms at 48 kHz), not acoustic round-trip latency. Pulse latency queries returned zero and are not valid end-to-end measurements. Kept native DSP, 45 dB suppression, speaker AEC, -9 dB monitor-only speaker gain, safe analog gain and single-loopback lifecycle unchanged. Rust TUI/FFT cadence reduced from 30 to 20 Hz, peak-hold decay adjusted, redundant default sink query removed. Release profile opt-level 3, thin LTO, eight codegen units, stripped debuginfo, portable target and panic semantics unchanged. Two matched 8-second speaker PTY pairs measured TUI plus reaped child CPU 130→110 ms each (15.4%, not entire audio-stack CPU); terminal output mean 80598→65203.5 bytes. Binary 4555512→4443144 bytes for first optimized candidate. Builds used two jobs at nice 10, no global Cargo or scheduling changes. All 46 isolated tests passed; final installed actual speaker TUI V ON/OFF test confirmed one monitor at requested 20 ms, AEC and -9 dB, meter released on OFF. Lifecycle audit zero findings. Final binary SHA-256 126a1788f76ab532b88ffb94ec97f5249ecd92ddd994b14210b7541dd695b021. Final V OFF; public source ghelper-audio preserved. No additional daemon, package, service restart or publication. Real acoustic latency, Bluetooth long-soak stability and listening under sustained compilation load remain user acceptance items. Evidence/rollback: `~/.local/state/micstudio-latency-G2eAAQ63/`. Jobs de353cd9a08de658881dca4a560689da, fcf6347245016db4b2232ddfe4023bcd, cc0431db236489ead586433f9f936d75, 55739a576bb9f8d549c64b23bb8181ca, d48fe732961c29e6568bf14c93e0ca95 completed.

**2026-12-09 MicStudio V-mode telemetry and speaker audibility (installed):** Removed independent TUI meter toggle and stale persisted meter preference from normal UI behavior. The normal V mode now owns meter, live spectrum, and playback monitor; V OFF hides the entire meter header, clears readings, leaves fullscreen graph, joins telemetry worker and releases its PipeWire capture stream. The explicit standalone spectrum command remains available without sidetone; normal fullscreen shortcut requires V ON. Reduced live controls to five. Speaker-only monitor playback level changed from absolute -24 to -9 dB (15 dB louder), keeping 40 ms requested buffer, WebRTC AEC, public microphone gain, DPDFNet 45 dB, and Bluetooth 100 ms buffer unchanged. Actual PTY tests on laptop speakers passed two V ON/OFF cycles with meter capture and exactly one monitor module on, no meter/loopback off, -9 dB playback stream and AEC links. Final installed binary passed another real PTY ON/OFF cycle after user output changed to Bluetooth. 46 isolated regression tests and locked offline release build passed. Current default Bluetooth and public ghelper-audio retained; V left OFF. User acoustic speaker audibility/feedback acceptance pending; no sound recording or actual listening performed this turn. No new packages/services or audio restarts, no publication. Evidence and rollback: `~/.local/state/micstudio-v-mode-yEVdGUo8/`; jobs `96a5e29d47e0511d96ae086942c74bfa` and `45c130ee4ac45c70ba2178b9cd796d8f`.

**2026-12-09 MicStudio two-state smart monitoring (installed):** Hear Voice now has only ON/OFF, no speaker blocking or forced mode. Old force flag is ignored on load. All output routes use one owned native loopback: Bluetooth 100 ms requested latency, built-in speaker 40 ms with playback-only -24 dB attenuation, wired/other output 20 ms. Active TUI reconciles route changes every two seconds only while monitoring is enabled; standalone CLI does not follow later output changes until another sync. Existing monitor module is reused only if target/latency and exactly one tagged playback stream match; route changes remove owned module and legacy direct links before recreation. Laptop speaker live test showed a single stream into Dolby_Speaker, -24.00 dB, ghelper-audio-to-loopback capture, no direct parallel playback links, and active WebRTC post-Dolby reference; repeated ON preserved module and OFF removed it. Final follow-up fixed cumulative relative attenuation (previous -48 dB), uses absolute Pulse volume 26090 (-24 dB), and serializes concurrent TUI/CLI operations with a session-local file lock. Repeated recreation and concurrent ON verified exactly one module and one stream at -24 dB. This controls duplicate software paths, not bone-conducted voice or unavoidable acoustic/BT delayed self-voice. Actual acoustic feedback and output switching on final TUI not yet user-tested. Removed misleading post-DSP clipping/limiting text from TUI top bar; actual anti-shout compressor, -2 dBFS limiter, safe physical capture gain and 45 dB suppression remain. 46 isolated regression tests and offline release build passed; installed binary 1c7e60598767814b640d9d2bbfaa603c3298991e84742388ba528bc876cbc104. Older already-running TUI needs closing and reopening to use new UI. No additional service, global audio restart, dependency or publication. Rollback/evidence: `~/.local/state/micstudio-smart-monitor-yZFTmNN6/`.

**2026-12-09 MicStudio Bluetooth buzz and hardware clipping repair (installed):** User-authorized bounded local captures of physical microphone, ghelper-audio and Bluetooth playback monitor showed initial raw RMS -3.88 dBFS, peak 0 dBFS and 15.9223% samples above 0.99 full scale. ALSA Capture and Internal Mic Boost were both at +30 dB. Set only the built-in capture source to -36 dB relative to maximum using `pactl -- set-source-volume alsa_input.pci-0000_00_1f.3.analog-stereo -36dB`; actual Capture +24 dB and boost 0 dB; WirePlumber saved route channelVolumes [0.015849,0.015849]. Follow-up and final capture showed zero near-full-scale samples; final raw peak -21.90 dBFS, virtual peak -26.74 dBFS and playback monitor peak -5.85 dBFS. Speech activity and acoustic playback conditions were not controlled between captures; final virtual RMS -42.92 dBFS may be quiet and needs actual speech-level acceptance. No claim of perceptual listening or physical Bluetooth transducer measurement. Natural Clean now retains 80 Hz high-pass at zero FX, live readback verified; DPDFNet 45 dB and existing gain/limiter preserved. Direct Bluetooth sidetone reproduced 11 graph errors in short baseline; replaced with one tagged native Pulse-compatible PipeWire loopback (100 ms requested buffering, clock adaptation, fixed source/target); stable during the latter part of 28-sample observation, not zero errors across startup. Repeated enable preserves module ID, off unloads only tagged owned modules. Initial candidate duplicated loopbacks due to missing IDs in pactl JSON; removed both test modules and corrected parser to tab-separated module listing with regression test. Forced speaker monitor now uses one path instead of parallel direct links. Existing A2DP AAC codec, default Bluetooth output, ghelper-audio default and unmuted state preserved. 45 isolated regression tests passed and offline locked release installed; no daemon/package/service restart or commit/push. User listening test and matched speech recording remain pending. Private local audio/evidence and rollback: `~/.local/state/micstudio-buzz-W79UACcK/`; job IDs `99b571907ede93203bcf60e76a6b1f24`, `06b17ae62bae1fd4150315850e2f81f1`, `51879adf82b58a70706301bfcb277bd3`.

**2026-12-09 MicStudio speaker AEC (installed):** WirePlumber loads the existing native WebRTC echo-cancel module in monitor mode only while the built-in microphone, physical speaker output route and an actual linked recording client are present. A coalesced 150 ms one-shot link check avoids resident AEC during playback-only, wired headphones, Bluetooth and USB input selection. The echo reference is explicitly pinned AFTER the Dolby smart-filter hook to the physical ALSA speaker monitor; incorrect pre-Dolby reference routing was reproduced and fixed. The public source remains `ghelper-audio` (node 45); the internal low-priority `micstudio-aec` exists only when needed. When either AEC upstream link is missing, use the existing physical microphone instead of a silent/cyclic path. DPDFNet remains 45 dB, WebRTC AGC and separate noise suppression disabled, existing voice/limiter/sidetone settings retained. In a private PipeWire/WirePlumber graph with simulated hardware and a smart speaker filter, near-only and simultaneous near/far synthetic signals were nonzero through AEC, correct post-filter reference and virtual-source identity verified; demand-load/unload tests passed. Echo rejection was variable (about 3 dB in a controlled delayed-echo run with DPDFNet off; stronger reductions in some earlier non-synchronized fixtures), not a real laptop acoustic performance claim. Final policy installed in canonical and live paths; three scoped WirePlumber restarts during iteration, desktop PipeWire PID 1026 and virtual source ID 45 unchanged, original unmuted state preserved, Bluetooth playback recovered after short route reconfiguration. Previous live intermediate revision demonstrated actual post-Dolby ALSA reference and AEC-to-ghelper links; final demand revision verified absent during playback-only speaker→Bluetooth transition, but actual final active recording on laptop speaker, sustained DSP CPU cost and acoustic/double-talk quality still need user testing. No new package, daemon, speaker DSP tuning, global PipeWire restart or commit/push. Control: `wpctl settings micstudio.aec.enabled` (default true); temporarily bypass with `wpctl settings micstudio.aec.enabled false`, restore with true. Evidence and rollback: `~/.local/state/micstudio-speaker-aec-Fcv99tVb/`. Final private qualification job `b852ddd1fd59593d11942ea49932d82a`, final install job `b44ca0d271719ee4a9428595eb08b9bf`.

**2026-12-09 MicStudio second qualification (installed):** Fixed startup recovery for empty successful pw-dump results and transient server connection failures (30 bounded attempts); optimized spectrum monitoring from 93.75 to 30 analyses/s using a fixed-size sample window, removed redundant manual-link worker, and pinned the monitor to ghelper-audio with no fallback/move and linger during source absence. WirePlumber previously destroyed the meter during a rescan; the explicit synthetic capture regression now passes. Read-only preset operations no longer rewrite valid preset data, and malformed presets are preserved with an error. On a private PipeWire/WirePlumber policy fixture with synthetic loopback (no access to actual microphone), the complete filter chain reduced noise from -22.50 to -61.81 dBFS (39.32 dB), reconnected a simulated input while retaining virtual node identity, restored saved 63 dB after delayed startup and private server restart, switched all 27 presets with unchanged virtual source and unity limiter output, and received a nonzero signal in the Rust meter. All 42 isolated regression tests passed plus one opt-in synthetic meter integration test; locked offline release build and Clippy completed (warnings remain). A 30-second spectrum replay benchmark, median of three each: 46.48 to 15.40 ms (66.9% reduction); this is analysis workload, not whole-system or DPDFNet CPU reduction. Atomically installed verified local 1.0.1 binary; live source 45, capture 44, ALSA links and 45 dB suppression confirmed, default ghelper-audio and original mute unchanged; desktop PipeWire/WirePlumber PIDs unchanged. No new dependency or daemon, no global restart or commit/push. Private policy fixture uses a simulated source and does not verify physical hotplug, actual startup context.exec timing, live conversational quality, or every creative effect acoustically. Short private runs showed record-side errors and one earlier fixture underrun; real-time load/long-soak qualification remains open. User listening test pending. Evidence and second-pass rollback: `~/.local/state/micstudio-e2e-9ZWFjn7T/`. Qualification job `53c4778165f1e81b5de296bb4e7e61c7` and install job `7eace8cf3640f7c369a7dc15fc142c1c` both exit 0.

**2026-12-09 MicStudio local repair (partial validation):** Rebuilt and atomically installed 1.0.1 from the local checkout at `~/micstudio` to `~/.local/bin/micstudio`. Targeted PipeWire capture-node queries replaced whole-graph dumps (12 paired runs: median 20.62 to 10.49 ms; JSON 570647 to 70352 bytes). This is control-plane latency, not DSP CPU usage. Noise commands now control DPDFNet attenuation (on 45 dB, off 0 dB, blend percentage scales attenuation); the legacy separate gate is unsupported. Startup restore retries node discovery; typed effect controls and preview/restore/save error handling corrected. FX strength scales individual controls, not a true parallel dry/wet bus. Live attenuation 45→0→45 dB and Deep Voice→Natural Clean verified against node properties; default `ghelper-audio` and original mute state preserved, physical ALSA capture linked, PipeWire/WirePlumber PIDs unchanged. Synthetic LADSPA noise fixture: -33.49→-73.09 dBFS, not a human speech recording. 41 isolated regression tests passed, offline locked release build and Clippy completed. No new service or dependency, no global audio restart, no commit/push. Initial baseline tests touched the live settings; observed original legacy RNNoise flag restored and preset file matches canonical source. Physical unplug/replug, restart recovery, in-call behavior, real speech quality and active DSP CPU/latency remain unverified; microphone currently muted. Rollback and logs: `~/.local/state/micstudio-repair-cm28A7Xg/`. Persistent goal `13b17fcd66ff628374a6c7ad47871d60` remains open for those tests.

**2026-12-03 speaker-only Dolby policy (deployed):** All 13 scoped files match source; WirePlumber restarted with user authorization (PID 1003 -> 9042), preserving PipeWire PID 1000 and speaker runner PID 1001. Native setting `dax.speaker.enabled` is authoritative, persisted as true in WirePlumber sm-settings, with legacy state.conf mirrored by spk on/off. Music preset preserved. Both live on/off tests passed, silent stereo playback verified pw-play -> Dolby_Speaker -> built-in ALSA, and headphone filter disabled. Ordinary external wired, Bluetooth, USB/HDMI and unknown routes are configured to bypass both Dolby filters; 12 mocked route/setting and 12 CLI cases passed, but physical external transitions remain untested. New initial node properties take effect upon subsequent filter recreation. No microphone or Peace gaming tuning change; default microphone remains ghelper-audio. No new daemon or dependency. Recovery: ~/.local/state/speaker-only-dsp-3oa8nwhk/.

**Historical 2026-12-02 wired route verification (superseded):** Wired playback was verified directly linked to ALSA; the previous Bluetooth headphone enhancement policy is superseded by the 2026-12-03 speaker-only policy above.

**Target Machine:** ASUS TUF Gaming F16 (FX608JH)  
**Hardware Codec:** Realtek ALC256 HD Audio · Bluetooth A2DP (Soundcore Q20i)  
**Display / Compositor:** Sway (Wayland) / i3wm (X11) on RTX 5050 Mobile (`AsusMuxDgpu`)  
**Core Framework:** Native PipeWire 1.6.9 + WirePlumber 0.5.18 (100% Daemonless & Headless DSP)  
**Last Updated:** October 17, 2026  

---

## 1. Executive Summary

The entire audio infrastructure is unified into a native, high-performance, daemonless PipeWire architecture:

1. **Legacy Suites Fully Retired**: All legacy Python daemons (`dusky_audio_studio.py`, `dusky-audio-dsp`), EasyEffects, and separate virtual source switching have been removed.
2. **Unified Single-Device Architecture (`ghelper-audio`)**: Games (CS2, Apex Legends, etc.), Discord, OBS, and browsers capture exclusively from node `ghelper-audio` (Priority 3000). Creative voice preset switching occurs live in-line without tearing down streams or changing devices.
3. **Universal DPDFNet Neural AI Denoising**: Upstream Ceva DeepFilterNet lineage model (`/usr/lib/ladspa/libdpdfnet_ladspa.so` via `hushmic-bin`) active across all presets with a 45 dB soft attenuation floor that eliminates keyboard and fan noise without cutting speech onset.
4. **Anti-Shout Guard & Quiet Voice Boost**: 
   - Anti-shout compressor (5ms attack, 120ms hold, 500ms release) and brickwall limiter (-2.0 dBFS ceiling) protect against clipping.
   - Low-level speech leveling (+4.0 dB boost) on Natural Clean lifts soft conversational speech into broadcast clarity.
5. **MicStudio v1.0.0 Deployed**: Native Rust binary (`~/.local/bin/micstudio` with wrapper `mic`) controlling 27 tuned voice models, 7 live audio controls, fullscreen dual-graph spectrograph, and safe sidetone monitoring.
6. **ASUS TUF DAX3 Dolby Speaker DSP**: Factory Windows DAX3 impulse response convolution (`Dolby_Speaker.irs`), 45 Hz driver excursion protection high-pass filter, and 6 tuned voicings:
   - `tuned`: Focused & Natural (default, slev 1.30 spatializer width, clean +11.6 dB presence curve).
   - `custom`: Windows Dolby Access Custom 2 profile (+11.6 dB presence peak).
   - `dynamic`: Windows DAX3 default (+9.0 dB makeup gain, slev 1.45, AutoGain Leveler + Spatial).
   - `music`: Windows DAX3 Audiophile (+11.0 dB makeup gain, uncompressed natural dynamics).
   - `balanced`: Reference Linux baseline (+9.0 dB makeup gain, slev 1.0).
   - `experimental`: Tuned curve with pre-convolver harmonic bass enhancement.
7. **Dynamic Active Target Preservation on Preset Switch**: Speaker preset changes require the built-in speaker port. Both Dolby filters bypass external outputs.
8. **Self-Healing Hardware Volume Control Guardrails (`volume-notify`)**: `resolve_physical_sink()` detects true hardware endpoints (`bluez_output.*` or `alsa_output.*`) using WirePlumber default metadata and active links. Automatically heals `pactl set-default-sink` if captured by virtual nodes, ensuring keyboard volume keys and OSD sliders always adjust the active physical device. Continuously pins all filter inputs (`Dolby_Speaker`, `Dolby_Headphones`, `sink.peace_gaming`) to 1.0 (100% unmute) to preserve full digital headroom.
9. **ALSA Port Authority & Jack State Availability**: Set `api.acp.auto-port = false` in WirePlumber to give WirePlumber direct authority over port selection. Overrode ALC256 speaker path jack conditions with `state.plugged = unknown` (`~/.config/alsa-card-profile/mixer/paths/analog-output-speaker.conf`), ensuring the internal speaker port is permanently available rather than falsely marked `not available` when the 3.5mm jack is unplugged.
10. **Legacy Dolby Headphones**: Retained chain, disabled under the speaker-only policy.
11. **Automated WirePlumber Route Switching**:
    - `dax-speaker-route.lua` enables speaker correction only on the exact built-in speaker port with persistent `dax.speaker.enabled=true`; both filters bypass external outputs.
    - `gaming-audio-route.lua` intercepts competitive games into `sink.peace_gaming` (Peace PUBG EQ + LoudMax limiter), bypassing Dolby processing for uncolored spatial positioning, and dynamically tracks `default.audio.sink` metadata so gaming audio hot-reloads seamlessly across devices selected via `Alt + Shift + O`.
    - Stream migration scripts (`toggle-audio-sink`, `spk`, `rofi-speaker-dsp`) strictly exclude the full competitive gaming tuple (`cs2`, `counter-strike`, `tslgame`, `pubg`, `r5apex`, `apex legends`, `discovery.exe`, `the finals`, `huntgame`).
12. **Strict Bluetooth A2DP Enforcement (RULE 10)**: Bluetooth headsets are locked to high-fidelity A2DP (`AAC`/`SBC-XQ`). Hands-free profile (HFP/HSP) is suppressed; all recording strictly uses the laptop microphone (`ghelper-audio`).
    - **Automated Reconnection**: `bt-autoconnect.service` monitors paired target devices (`Boult BassBox`, `soundcore Q20i`) via D-Bus and connects them automatically upon power-on or system resume without manual intervention.

---

## 2. Signal Routing Architecture

```
                                [ Hardware Microphone ]
                      (alsa_input.pci-0000_00_1f.3.analog-stereo)
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │    Unified Mic Pipeline (40-mic.conf)       │
                    │─────────────────────────────────────────────┤
                    │ 1. 80 Hz Sub-Rumble High-Pass Filter        │
                    │ 2. DPDFNet Neural AI Denoiser (45 dB Floor) │
                    │ 3. Latency Alignment Delay (80 ms context)  │
                    │ 4. In-Chain Voice FX Engine (27 Models)     │
                    │    (RubberBand, RingMod, Decimator, etc.)   │
                    │ 5. Broadcast Parametric EQ Cascade          │
                    │ 6. Studio Anti-Shout Compressor             │
                    │    (+4 dB Quiet Voice Boost on Clean)       │
                    │ 7. Studio True Peak Limiter (-2 dBFS Ceiling│
                    │    +2 dB Creative Model Boost on FX)        │
                    └─────────────────────────────────────────────┘
                                           │
                                           ▼
                             [ Persistent Virtual Mic ]
                                  (ghelper-audio)
                 (Exclusive input for Games, Discord, OBS, Browsers)

                                [ Application Playback ]
                                           │
               ┌───────────────────────────┴───────────────────────────┐
               ▼                                                       ▼
    [ Competitive Games ]                                   [ Desktop & Media Apps ]
  (CS2, The Finals, Apex, PUBG)                               (Brave, Discord, Media)
               │                                                       │
               ▼                                                       ▼
      [ sink.peace_gaming ]                                [ WirePlumber Smart Filters ]
  (Peace PUBG EQ + LoudMax Limiter)                           (dax-speaker-route.lua)
               │                                           ┌───────────┴───────────┐
               │                                           ▼                       ▼
               │                                  [ Dolby Headphones ]     [ Dolby Speaker DSP ]
               │                                 (42-dolby-headphones)     (asus-speaker-dsp)
               │                                           │                       │
               └───────────────────┬───────────────────────┘                       │
                                   ▼                                               ▼
                       [ Active Hardware Sink ]                       [ ALC256 Internal Speakers ]
                  (Soundcore Q20i BT / Wired Jack)                    (Dolby_Speaker FIR Corrected)
```

---

## 3. MicStudio TUI & CLI Architecture

### User Interface & Navigation
* **Presets View**: 27 factory presets across 5 categories (*Broadcast & Natural*, *Characters*, *Sci-Fi & Cyber*, *Retro & Comms*, *Creative FX*).
* **Live Audio Controls**: 7 real-time parameters adjustable via `h`/`l`/`←`/`→` (cycle via `Tab` or `Shift+J`/`Shift+K`):
  1. `DPDFNet Denoise` (0 – 48 dB attenuation floor, default 45 dB)
  2. `Quiet Voice Boost` (0 – 12 dB speech leveling, default +4.0 dB)
  3. `Output Gain` (-12 to +12 dB master volume trim)
  4. `Effect Mix` (0% – 100% wet/dry balance)
  5. `Hear Voice` (zero-latency sidetone monitoring)
  6. `VU Meter` (real-time RMS and peak indicator with clipping hold)
  7. `Spectrograph` (frequency spectrum or waterfall heatmap)
* **Fullscreen Dual-Graph (`m` / `M` / `s`)**: Fullscreen view displaying high-res RTA spectrum on top and Waterfall heatmap on bottom.
* **Embedded Mode Switch (`g` / `G`)**: Toggles side-pane spectrograph between RTA spectrum bars and Waterfall heatmap.
* **Inspect DSP Modal (`Space`)**: Opens modal detailing the 7-stage filter chain, active parameters, and telemetry.
* **Instant Revert (`c`)**: Reverts instantly to Natural Clean.
* **Factory Reset**: `r` restores highlighted preset; `R` (`Shift+R`) resets all 27 presets & clean mic to the factory baseline.
* **Hot-Reload (`F5` / `Ctrl+R`)**: Reloads `~/.config/micstudio/presets.toml` live from disk without restarting PipeWire.

### Configuration Files
| Path | Description |
| :--- | :--- |
| `~/.config/micstudio/presets.toml` | 27 voice model parameter definitions |
| `~/.config/micstudio/settings.toml` | Clean mic preferences (DPDFNet attenuation, boost, gain, sidetone state) |
| `~/.config/pipewire/pipewire.conf.d/40-mic.conf` | PipeWire filter-chain instantiating `ghelper-audio` |
| `~/.config/pipewire/pipewire.conf.d/30-peace-gaming.conf` | Peace Gaming competitive audio sink |
| `~/.config/pipewire/pipewire.conf.d/42-dolby-headphones.conf` | Device-agnostic Dolby Headphone enhancement |
| `~/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf` | Strict Bluetooth A2DP policy |
| `~/.config/bt-autoconnect/devices.json` | Configured Bluetooth auto-connect target audio devices |

---

## 4. Complete CLI Command Reference

All subcommands are accessible via `micstudio` or wrapper `mic`:

| Category | Command | Description |
| :--- | :--- | :--- |
| **Status** | `mic status` / `micstudio status` | Displays active default sink/source, DSP levels, and active preset |
| **Diagnostics** | `mic doctor` / `micstudio doctor` | Verifies ALC256 hardware mic, unified source, and speaker DSP |
| **Full Stack** | `audio doctor` | Runs 11-point health suite verifying services, routing, and invariants |
| **System Status** | `audio status` | Overview of gaming routes, smart filters, and Bluetooth profiles |
| **Bluetooth Auto** | `bt-autoconnect --status` | Live connection status of target Bluetooth audio devices |
| | `bt-autoconnect --list` | Lists configured target devices from `devices.json` |
| | `bt-autoconnect --add <MAC> <Name>` | Adds new device to auto-connect configuration |
| | `bt-autoconnect --remove <MAC>` | Removes device from auto-connect configuration |
| **Clean Mic** | `mic clean` | Reverts active microphone to Natural Clean broadcast speech |
| **Reset** | `mic reset` | Resets Natural Clean settings to default (+4dB boost, 45dB denoise) |
| | `mic reset all` | Resets all 27 voice models and clean mic to factory defaults |
| | `mic reset "<name>"` | Resets specific model parameters to factory defaults |
| **Presets** | `mic voice "<Preset>"` | Switches to named voice preset live (`mic voice "Deep Voice"`) |
| | `mic voice off` | Disables creative FX, returning to clean broadcast |
| | `mic list` | Lists all 27 presets with category headers |
| | `mic preset reload` | Hot-reloads `presets.toml` from disk |
| **Noise & Boost** | `mic noise <dB>` | Sets DPDFNet neural noise suppression attenuation (0–48 dB) |
| | `mic boost <dB>` | Adjusts Quiet Voice Boost speech leveling (+0 to +12 dB) |
| | `mic gain <dB>` | Adjusts studio master output gain |
| **Monitoring** | `mic hear on\|off` | Toggles zero-latency sidetone monitor loopback |
| | `mic spectrograph` | Opens standalone terminal FFT spectrum analyzer |
| | `mic spectrograph --waterfall` | Opens standalone waterfall heatmap spectrograph |
| **Speaker DSP** | `spk apply <profile>` | Switches ASUS TUF DAX3 speaker voicing (`music`, `dynamic`, `balanced`, `custom`, `experimental`) |
| | `spk status` | Displays active speaker profile and convolver state |
| | `rofi-speaker-dsp` | Route-aware Foto menu for speaker profile selection |

---

## 5. Automated Health Audits (`audio doctor` 11-Point Suite)

The system verification suite confirms all invariants are satisfied:

1. **Systemd Services**: `pipewire.service`, `wireplumber.service`, `pipewire-pulse.service`, and `asus-speaker-dsp.service` active.
2. **Clock Rate & Quantum**: Fixed single clock domain at 48000 Hz, quantum bounded between 64 and 2048.
3. **Process Collision**: Zero duplicate, rogue, or orphaned audio processes.
4. **Node Duplication**: Confirms single instance of `ghelper-audio` and smart filter nodes.
5. **Double Processing**: Verifies gaming streams do not concurrently route through both Peace Gaming EQ and Dolby chains.
6. **Gaming Audio Route**: Verifies `playback.peace_gaming` routes to the active output sink.
7. **Bluetooth Policy**: Verifies no `bluez_input` nodes exist and Bluetooth is locked to A2DP.
8. **Speaker FIR Isolation**: Proves `effect_input.Dolby_Speaker` cannot link while headphones or Bluetooth are active.
9. **Microphone Invariant**: Validates `ghelper-audio` is locked as the system default source (Priority 3000).
10. **Virtual Sink Policy**: Ensures `sink.peace_gaming` has `priority.session = -1` and never captures default desktop audio.
11. **Baseline Snapshot**: Confirms backup snapshot integrity at `~/.config/pipewire/backup/20261010_unified_audit`.
