# Audio & PipeWire Architecture Reference

**2026-12-03 speaker-only Dolby policy (deployed):** All 13 scoped files match source; WirePlumber restarted with user authorization (PID 1003 -> 9042), preserving PipeWire PID 1000 and speaker runner PID 1001. Native setting `dax.speaker.enabled` is authoritative, persisted as true in WirePlumber sm-settings, with legacy state.conf mirrored by spk on/off. Music preset preserved. Both live on/off tests passed, silent stereo playback verified pw-play -> Dolby_Speaker -> built-in ALSA, and headphone filter disabled. Ordinary external wired, Bluetooth, USB/HDMI and unknown routes are configured to bypass both Dolby filters; 12 mocked route/setting and 12 CLI cases passed, but physical external transitions remain untested. New initial node properties take effect upon subsequent filter recreation. No microphone or Peace gaming tuning change; default microphone remains ghelper-audio. No new daemon or dependency. Recovery: ~/.local/state/speaker-only-dsp-3oa8nwhk/.

**Historical 2026-12-02 wired route verification (superseded):** Wired playback was verified directly linked to ALSA; the previous Bluetooth headphone enhancement policy is superseded by the 2026-12-03 speaker-only policy above.

Comprehensive reference for the system's low-latency audio stack, PipeWire configuration, headless DSP microphone filtering, and WirePlumber routing policies.  
Use this document as the single source of truth for all audio routing and latency invariants.

---

## 1. Core Audio Architecture

* **Sound Server:** PipeWire (with `wireplumber` session manager and `pipewire-pulse` compatibility daemon).
* **Clock & Quantum Tuning (`~/.config/pipewire/pipewire.conf.d/10-low-latency.conf`):**
  * Sampling Rate: `48000 Hz` (fixed single clock domain).
  * Default Quantum: `512` (10.7ms buffer @ 48kHz).
  * Allowed Rates: `[ 48000 ]`.
  * Quantum Range: Min `64`, Max `2048`.
  * **Rationale:** Provides rock-solid Bluetooth audio stability without dropouts under heavy CPU/GPU load while delivering ultra-low latency for competitive gaming (CS2).
* **Denormals Mitigation (`~/.config/pipewire/pipewire.conf.d/10-denormals.conf`):**
  * `cpu.zero.denormals = true` prevents CPU floating-point underflow stalls across LADSPA and LV2 DSP plugins.

---

## 2. Headless Microphone Processing (`40-mic.conf`)

* **Role:** High-performance, in-process LADSPA neural denoiser and vocal DSP chain hosted directly inside PipeWire's `libpipewire-module-filter-chain`.
* **Virtual Source Node:** `ghelper-audio` (Priority 3000, locked as default system recording device).
* **Footprint:** Extremely lightweight:
  * Memory: **< 40 MB RSS** (in-process shared memory).
  * CPU Usage: **< 1.5%** of a single CPU core.
* **DSP Processing Stages:**
  1. 80 Hz Sub-Rumble High-Pass Filter (RBJ biquad)
  2. DPDFNet Neural AI Denoiser (`libdpdfnet_ladspa.so` from `hushmic-bin`, 45 dB soft attenuation floor)
  3. Latency Compensation (80 ms model context reporting)
  4. In-Chain Creative Voice FX Engine (RubberBand pitch/formant, RingMod, Decimator, Flanger, Delayorama, FX EQ)
  5. Broadcast Parametric EQ Cascade (ALC256 capsule correction: -1.5 dB @ 400 Hz, +1.5 dB @ 3.5 kHz)
  6. Studio Vocal Compressor (Anti-shout dynamic protection: 5ms attack, 120ms hold, 500ms release, +4 dB Quiet Voice Boost leveling on Natural Clean)
  7. Studio Lookahead True Peak Limiter (-2.0 dBFS ceiling, +2 dB creative model boost)
* **System Invariant (User Rule):**
  > **NEVER spawn external background daemons or switch virtual recording nodes.**  
  > All creative voice transformations and clean microphone processing occur in-line within `ghelper-audio`. Applications (Discord, Steam, CS2, OBS) stay locked to `ghelper-audio` without stream drops.

---

## 3. Playback DSP & Dynamic WirePlumber Routing

### A. Device-Agnostic Dolby Headphones (`42-dolby-headphones.conf`)
* **Node:** `effect_input.Dolby_Headphones`
* **Stages:**
  1. Dialogue Clarity: LSP 16-band Parametric EQ (+2 dB peaking boost at 3000 Hz, Q = 1.0)
  2. AutoGain Leveler: LSP AutoGain Stereo (Target −18.0 dBFS, max boost +6.0 dB)
  3. Multiband Dynamics: LSP Multiband Compressor (2:1 dynamic control, 5ms attack, 100ms release)
  4. Studio Limiter: LSP True-Peak Limiter Stereo (−0.1 dBFS ceiling)

### B. ASUS TUF DAX3 Dolby Speaker DSP (`asus-speaker-dsp.service`)
* **Node:** `effect_input.Dolby_Speaker` via standalone user service on CPU affinity 0-11
* **Stages:** Direct convolution using factory Windows DAX3 impulse response (`Dolby_Speaker.irs`), 45 Hz driver excursion protection high-pass filter, 16-band parametric EQ per voicing, and multiband limiter.
* **Profiles:**
  1. `tuned`: Focused & Natural (default, slev 1.30 spatializer width, clean +11.6 dB presence curve).
  2. `custom`: Windows Dolby Access Custom 2 profile (+11.6 dB presence peak).
  3. `dynamic`: Windows DAX3 default (+9.0 dB makeup gain, slev 1.45, AutoGain Leveler + Spatial).
  4. `music`: Windows DAX3 Audiophile (+11.0 dB makeup gain, uncompressed natural dynamics).
  5. `balanced`: Reference Linux baseline (+9.0 dB makeup gain, slev 1.0).
  6. `experimental`: Tuned curve with pre-convolver harmonic bass enhancement.
* **Control:** Managed via `spk` CLI or `rofi-speaker-dsp`.

### C. Competitive Gaming Low-Latency Bypass (`30-peace-gaming.conf`)
* **Node:** `sink.peace_gaming` (Priority -1, passive playback)
* **Stages:** 7-band RBJ Biquad footstep peaking curve (Peace PUBG target) + LoudMax lookahead limiter (`ldmx_stereo`, -15.2 dB threshold, -2.3 dB output).
* **Dual-Layer Interception:** `cs2-launch` initializes `PIPEWIRE_NODE="sink.peace_gaming"`; WirePlumber hook `gaming-audio-route.lua` (Hook 2) automatically routes competitive games (CS2, The Finals, Apex, PUBG, Hunt: Showdown, ARC Raiders) into `sink.peace_gaming`, completely bypassing Dolby processing.
* **Dynamic Target Tracking:** Hook 1 dynamically routes `playback.peace_gaming` directly to the active hardware sink (`bluez_output.*` on Bluetooth, `alsa_output.*` on headphones/speakers), re-linking cleanly on `Alt + Shift + O`.
* **Migration Immunity:** All stream relocation scripts (`toggle-audio-sink`, `spk`, `rofi-speaker-dsp`) strictly exclude competitive game streams.

### D. Dynamic Target Preservation & Mutual Exclusion (`dax-speaker-route.lua` & `spk`)
* **Dynamic Preset Switching:** Allowed only on the exact built-in speaker route; external outputs refuse speaker preset changes.
* **Speaker-only policy:** Both Dolby filters bypass external or unknown outputs. The speaker filter engages only on the built-in speaker port when enabled.
* **User Bypass Sync:** Persistent WirePlumber setting `dax.speaker.enabled` controls eligibility. `spk on/off` saves and verifies it; per-node metadata is a derived mirror.

### E. Self-Healing Hardware Volume Control (`volume-notify`)
* **Physical Sink Resolution:** Resolves the true hardware sink (`bluez_output.*` or `alsa_output.*`) via WirePlumber default metadata and active links. Never targets virtual filter nodes or gaming sinks.
* **Self-Healing Anchor:** If `pactl get-default-sink` is ever erroneously captured by a virtual node, `volume-notify` immediately restores the default sink to the physical hardware device.
* **Filter Headroom Pinning:** Volume on `effect_input.Dolby_Speaker`, `effect_input.Dolby_Headphones`, and `sink.peace_gaming` is pinned to 1.0 (100% unmute) on every volume event.

---

## 4. Visualizer: Cava Integration & Retheming

* **Configuration:** `~/.config/cava/config` (templated from `~/.config/theme/templates/cava.conf`).
* **Visual Invariants:**
  * **Original spectrum at 120 FPS (2026-12-01):** `framerate = 120`, `bars = 0`, `bar_width = 2`, `bar_spacing = 1` in `dot_config/cava/config` and live config. Restores all original non-color settings except the increased framerate; active theme colors are preserved. Stereo, PipeWire input and active theme colors unchanged. `theme-set` preserves non-color sections. Source/live non-color parity verified; actual rendering rate and visual acceptance pending.
  * **No Rainbow Gradients:** `gradient = 0`.
  * **Solid Accent Foreground:** Renders using the active theme's prominent primary accent color (`foreground = '{{accent}}'`).
  * **Terminal Transparency:** `background = 'default'` allows the terminal's native background and opacity to show through cleanly without solid bounding boxes.
* **Live Reloading:**
  * Whenever a new theme is applied via `theme-set`, `theme-set` dynamically rewrites the `[color]` section and issues `killall -SIGUSR2 cava`.
  * Cava reloads colors instantly without restarting the audio capture stream.

---

## 5. Bluetooth Audio: Policy & Management (RULE 10)

### 5.1 Strict A2DP Policy (`~/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf`)
* **A2DP Playback Locked:** `bluez5.roles = [ a2dp_sink a2dp_source ]`
* **Hands-Free Backend Suppressed:** `bluez5.hfphsp-backend = "none"`
* **Codecs:** High-fidelity AAC and SBC-XQ (`bluez5.codecs = [ aac sbc_xq sbc ]`).
* **No Profile Degradation:** Bluetooth headphones (e.g., Soundcore Q20i) **never** switch into low-bandwidth HSP/HFP mode (`mSBC` or `CVSD`).
* **Microphone Authority:** Voice recording always uses the laptop's internal microphone via `ghelper-audio`.

### 5.2 Bluetooth TUI Manager (`bluetui`)
* Launched via Foot client/server mode: `footclient --app-id=bluetui -o font="Iosevka Nerd Font Mono:size=15:style=Regular" bluetui`; Sway floats it centered at 900x600.
* Bound to `$mod + Alt + 2` (`Super + Alt + 2`).
* Zero background daemons, zero resident memory when closed.

---

## 6. Maintenance & File Locations

| File | Purpose |
| :--- | :--- |
| `~/.config/pipewire/pipewire.conf.d/10-low-latency.conf` | Quantum and sampling rate latency rules |
| `~/.config/pipewire/pipewire.conf.d/10-denormals.conf` | CPU denormals zeroing for DSP plugins |
| `~/.config/pipewire/pipewire.conf.d/30-peace-gaming.conf` | Peace Gaming competitive audio sink |
| `~/.config/pipewire/pipewire.conf.d/40-mic.conf` | Unified DPDFNet microphone & voice FX filter chain |
| `~/.config/pipewire/pipewire.conf.d/42-dolby-headphones.conf` | Device-agnostic Dolby Headphone enhancement |
| `~/.config/wireplumber/wireplumber.conf.d/10-alsa-policy.conf` | ALSA auto-profile and jack policy |
| `~/.config/wireplumber/wireplumber.conf.d/11-bluetooth-policy.conf` | Strict Bluetooth A2DP policy |
| `~/.local/share/wireplumber/scripts/dax-speaker-route.lua` | Dynamic speaker / headphone mutual exclusion switcher |
| `~/.local/share/wireplumber/scripts/gaming-audio-route.lua` | Dynamic competitive game audio router |
| `~/.config/micstudio/presets.toml` | MicStudio 27 voice model definitions |
| `~/.config/micstudio/settings.toml` | MicStudio clean mic telemetry & leveling settings |
| `~/.config/cava/config` | Cava audio visualizer configuration |
| `~/.config/theme/templates/cava.conf` | Theme template for Cava |
