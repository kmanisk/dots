# Gaming on CachyOS — Experience & Documentation Hub

Welcome to the gaming knowledge base for the **ASUS TUF Gaming F16** (Intel Core i5-13450HX + NVIDIA GeForce RTX 5050 Mobile Blackwell `sm_120`) running **CachyOS (BORE/EEVDF)** under **Sway (Wayland)** and **i3wm (X11)**.

This directory contains battle-tested configurations, root-cause analyses, benchmark telemetry, and status reports for each configured game.

---

## 🎮 Game Directory Index

### 1. [Counter-Strike 2 (CS2)](./cs2/README.md)
- **Status:** **Working Flawlessly** (Native Linux Vulkan)
- **Performance:** **407.6 Avg FPS** / **170.3 1% Low FPS** (locked above 165Hz physical panel refresh)
- **Resolution & Scaling:** 1600x1200 4:3 stretched edge-to-edge (zero black bars) via native Wayland SDL viewport stretch; self-healing exclusive fullscreen enforcement in `cs2_video.txt`.
- **Audio Routing:** Automatically routed to `sink.peace_gaming` (Peace PUBG EQ + LoudMax limiter) via `gaming-audio-route.lua`
- **Documentation:**
  - [Status & Experience Log](./cs2/README.md)
  - [Native Wayland 4:3 Stretched Fix Log](./cs2/wayland-43-stretched.md)
  - [VProf Benchmark Telemetry Breakdown](./cs2/performance-benchmarks.md)

---

### 2. [Elden Ring](./elden-ring/README.md)
- **Status:** **Uninstalled (Base Game Removed 2026-11-30; Saves, Randomizer, ModEngine2 & Configs Preserved)**
- **Last Verified Live Stack (2026-11-24):** Proton CachyOS-SLR (VKD3D DX12) + LSFG-VK 2x (`multiplier=2`, `flow_scale=1.0`, `pacing_mode="vsync"`, patched 70.0 FPS base -> 140 FPS on 165Hz eDP-1, native 1920x1200 16:10 bypass, direct scanout, MangoHud enabled by default)
- **Randomizer & Mods Preserved:** Mod Engine 2.1.0.0 (`config_randomizer_stack.toml`), Item & Enemy Randomizer v0.12.2 (active seed `1079521189`), Fog Gate Randomizer (`fog/`), `RandomizerCrashFix.dll`, `DelayedModLoader.dll` -> `CameraFix.dll` + `PauseTheGame.dll`, `MapForGoblins.dll` v2.1.6, `ertransmogrify.dll` v2.4.14, `better_hud` v1.3, `detailed_desc` v1.3.4, prefix `2703476723` (.NET 8.0), and archived saves under `saved_games/EldenRing/` and `~/.local/share/EldenRing_Save_Backup/`
- **Documentation:**
  - [Status, Randomizer State & Experience Log](./elden-ring/README.md)
  - [Wayland & X11 Issue-by-Issue Fix Log](./elden-ring/wayland-troubleshooting-and-fixes.md)

---

### 3. [Dark Souls III](./dark-souls-3/README.md)
- **Status:** **Working Flawlessly** (Proton DXVK + ReShade Eden CYCLES + Mod Engine 3 + Randomizer + Camera Fix)
- **Performance:** 1920x1200 165Hz via Gamescope (`--mangoapp`) + LSFG-VK (2x Frame Generation) + RTX 5050 Mobile
- **Key Fixes:**
  - Multi-DLL proxy chainloading via `WINEDLLOVERRIDES="d3d11=n,b;dinput8=n,b;d3dcompiler_43=n,b;d3dcompiler_47=n;dxgi=n,b"`
  - Mod Engine 3 integration (`me3 launch -g darksouls3 -p darksouls3-default`)
  - Case-sensitivity directory aliasing for ReShade `shaders/brussell`
  - Automated randomizer seed sync on exit
  - `ADOF [qUINT_dof.fx]` toggle for depth of field control
- **Documentation:**
  - [Master Architecture & Modding Guide](./dark-souls-3/README.md)

---

### 4. [Grand Theft Auto IV: Complete Edition](./gta-iv/README.md)
- **Status:** **Working** (Proton DXVK + Gillian's 4.9GB Modpack)
- **Performance:** Locked at 100 FPS (with loading screens clamped to 30 FPS to prevent engine deadlocks)
- **Key Fixes:** In-game Graphics API Vulkan crash resolved, 32-bit VRAM integer overflow avoided, ASI modloader enabled via `WINEDLLOVERRIDES="dinput8=n,b"`
- **Documentation:**
  - [Status & Experience Log](./gta-iv/README.md)
  - [Full Modpack & Proton Installation Guide](./gta-iv/modpack-and-proton-guide.md)

---

## 🛠️ Global Gaming Invariants & Architecture

1. **Dynamic GPU Architecture (`supergfxctl`):**
   - **`AsusMuxDgpu` (Active Baseline)**: RTX 5050 Mobile connects directly to the 165Hz eDP-1 internal panel through the hardware MUX switch. Wayland compositor and video decode run on NVIDIA (`LIBVA_DRIVER_NAME=nvidia`). Hardware digital vibrance via `nvibrant`.
   - **`Hybrid`**: Desktop runs on Intel UHD Graphics (`LIBVA_DRIVER_NAME=iHD`). 3D games offload explicitly via `prime-run` (`__NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia`).
2. **Workspace 4 Isolation & Window Management:**
   - All games automatically route to **Workspace 4** (`assign [class="^steam_app_.*$"] workspace number $ws4`, `assign [class="(?i)^(cs2|gamescope|eldenring|darksouls.*)$"] workspace number $ws4`).
   - Modding utilities float on current workspace (`for_window [title="(?i).*(randomizer|cycles|reshade).*"] floating enable, move position center, focus`).
   - Notification OSDs (volume, brightness) are completely suppressed on Workspace 4 to prevent FPS drops.
   - Clean session teardown via `killgame` (`Caps + R` / hotkey), terminating all game processes without opening accidental menus.
3. **Low-Latency Display & Tearing:**
   - Sway internal outputs use `adaptive_sync on` and `allow_tearing no` (2026-11-27), following the user-verified desktop edge-artifact workaround. Window-level tearing exceptions do not override this output policy.
   - Fractional scale bypass via nested Gamescope sessions (`gamescope -W 1920 -H 1200 -w 1920 -h 1200 -f -r 165`).
4. **Competitive Audio Routing:**
   - WirePlumber hook `gaming-audio-route.lua` automatically routes competitive games to `sink.peace_gaming` (Peace PUBG EQ + LoudMax limiter), bypassing Dolby processing for unaltered 3D audio cues.
5. **MangoHud Protection (RULE 9):**
   - Global config at `~/.config/MangoHud/MangoHud.conf` is managed by chezmoi (minimal horizontal SteamOS-style HUD based on the Elden Ring per-game config; `pci_dev=0000:01:00.0`; starts hidden — `Alt+3` toggles while the app window is focused; logging disabled).
   - In-game keys (60% keyboard — no physical F-row): `Alt+3` HUD on/off | `Alt+4` font-size presets (hidden 15 / 20 / 30) | `Alt+5` HUD position | `Alt+6` reset FPS metrics | `Alt+7` frame-cap toggle (no cap defined — no-op) | `Alt+8` reload config. MangoHud debounces hotkeys ~0.4 s — press once, pause, press again; rapid taps count once.
   - `Alt+5` advances one of MangoHud's 8 position anchors per press. This HUD is a single full-width row, so the left/center/right anchors of a row render in the same spot — the visible change is the row: top → middle → bottom (then wraps back to top).
   - The global Alt+M preview shortcut was removed on 2026-12-09. Run `hudtest` explicitly to open the owned preview (spinning Vulkan cube via `prime-run`); it always forces the HUD visible (`no_display=0`). The Fish function delegates to the same launcher with `--no-toggle`, supports config paths/names and `--igpu` (default GPU selection without PRIME offload; not proof of iGPU rendering). A private runtime lock and Linux pidfd prevent the launcher from killing unrelated Vulkan cubes. Isolated process tests and live help passed on 2026-12-02; no graphical launch tested.
   - Elden Ring's variant (with LSFG status text) lives in the game directory and loads via `MANGOHUD_CONFIGFILE`; retired per-game overrides are archived under `~/.config/MangoHud/archive/`.
6. **Proton Prefix Dependency Management:**
   - [Proton Prefix Dependency Guide (.NET, VC++, & Runtimes)](./proton-prefix-dependency-management.md) — Reference for `protontricks`, `winetricks`, and prefix container setups.
7. **Steam Launch Options & Runtime Portability:**
   - [Steam Portable Launch Options & Architecture](steam/steam.md) — Standard `sh -c 'exec "$HOME/.local/bin/<script>" "$@"' -- %command%` pattern to resolve `$HOME` dynamically, avoiding Steam container `$PATH` stripping and eliminating hardcoded paths.


### [Grand Theft Auto VI — LARP experiments](./gtaVI/README.md)

- Current launch profile, environment, fork comparison and dated benchmark ledger.
