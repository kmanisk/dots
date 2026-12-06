# System Philosophy, Core Needs & Performance Architecture

**Target Machine:** ASUS TUF Gaming F16 (Intel Core i5-13450HX + NVIDIA GeForce RTX 5050 Mobile)  
**OS/Desktop:** CachyOS rolling (x86-64-v3, BORE scheduler) · Sway (Wayland) @ 1920x1200 165Hz  

---

## 1. User Profile, Core Needs & Use Cases

* **Primary Purpose:** Ultra-responsive, low-latency, competitive and AAA gaming rig (CS2, Elden Ring, Sleeping Dogs, Dying Light) paired with rapid lightweight development/terminal workflows.
* **Display Output:** 1920×1200 native 165Hz panel driven at maximum fluidity with instantaneous input registration.
* **Workflow:** Keyboard-centric tiling window manager (Sway on Wayland), Foot terminal, Fish shell, Neovim/Zed, and custom patched Foto application/selector launcher (Fuzzel/Rofi retained as fallbacks).

---

## 2. Invariable Design Principles

### A. Zero Animations, Zero Eye-Candy Lag
* **No Window Transitions or Fading:** Any synthetic delay between a keypress and window presentation is eliminated. Windows map, tile, move, and vanish instantly.
* **Instantaneous UI State:** Compositor effects, blur shaders, window drop-shadows, and animation loops are disabled to conserve GPU cycles and eliminate presentation jitter.

### B. Pure Daemonless Architecture (Zero Unnecessary Daemons)
* **Ephemeral Over Resident:** Always prefer single-execution, on-demand scripts and CLI utilities (`slurp`, `grim`, `wlsunset`, `nmcli`) rather than persistent background system daemons or Electron tray backgrounders.
* **Zero Idle CPU/RAM Steal:** Background processes must not consume CPU cycles, lock memory pages, or trigger wakeups while the user is in-game.
* **No Heavy Display Managers:** Session launches directly via Getty autologin on TTY1 into Sway/i3, avoiding heavy DM memory footprints.
* **Headless Essential Services Only:** Only strictly necessary system-level components run in the background (e.g., PipeWire/WirePlumber, ananicy-cpp priority scheduler, udiskie automounter).

### C. Fast & Reliable Gaming Infrastructure
* **Direct Hardware Presentation:**
  * Prefer native-resolution fullscreen presentation and direct scanout when the compositor, client buffers, cursor and display pipeline permit it; do not assume fullscreen proves direct scanout.
  * Preserve reliable synchronized presentation at native panel refresh. Presentation feedback is not proof that composition or buffering was bypassed; measure latency and scanout before claiming improvement. See docs/system/desktop/sway.md for the isolated graphics A/B test.
* **Direct dGPU MUX / Dynamic GPU Architecture:**
  * Permanent display topology is `AsusMuxDgpu`: Dedicated RTX 5050 Mobile directly scans out `eDP-1` at native 165Hz with uncapped CS2 framerates.
  * In `Hybrid` mode (switchable via `supergfxctl`): Desktop and 2D surfaces run on the Intel Raptor Lake iGPU (`LIBVA_DRIVER_NAME=iHD`), keeping the RTX 5050 Mobile suspended in runtime D3cold until explicitly offloaded (`prime-run`).
* **P-Core CPU Pinning:**
  * Latency-critical titles (e.g., CS2) isolate execution to Intel Raptor Lake Performance cores (threads 0–11 via `taskset -c 0-11`), completely bypassing Efficiency cores to eliminate thread scheduling jitter.
* **Filesystem-aware game storage:**
  * The current Games volume is NTFS3, not Btrfs. Do not apply Btrfs NoCoW attributes to it. For Btrfs-hosted prefixes, verify the filesystem and existing policy before changing attributes.

---

## 3. Maintenance & Reproducibility Standard
* **Snapper Snapshot Baselines:** Maintain lean snapshot retention. Prune transient snapshots so exclusive Btrfs blocks do not bloat disk space.
* **Portable Chezmoi Source:** Retain zero hardcoded home paths (`$HOME` / `~`), zero personal credentials/tokens, and complete independence from machine-specific usernames.
* **Goal-driven maintenance:** Complete requested routine changes through implementation, targeted activation, validation and documentation. Prefer Veyl, fall back to BridgeDev, and follow root AGENTS.md for authorization and safety. Do not leave routine executable steps for the user.
* **Persistent task continuity:** Use tracked Veyl goals, relevant skills and authorized specialized tools for actionable tasks; record evidence and resume unfinished work without creating idle services.
