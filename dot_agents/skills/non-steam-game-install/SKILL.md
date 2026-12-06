---
name: non-steam-game-install
description: Automated pipeline for direct-download non-Steam game archives: high-speed multi-connection aria2c downloading, low-impact archive extraction into /mnt/Games/NonSteamGames, ProtonDB compatibility auditing, native 1920x1200 resolution scaling bypass, default LSFG 2x frame generation, MangoHud HUD, Alt+G Rofi menu integration, community modding and troubleshooting research, and archive cleanup without disrupting active gaming.
---

## Authority and freshness

This skill is procedural guidance, not a current machine-state authority. Before using any machine-specific path, device name, GPU mode, desktop/session, filesystem, version, or service-state claim below, read `~/.local/share/chezmoi/AGENTS.md`, `~/.local/share/chezmoi/docs/system/SYSTEM_CONTEXT.md`, `~/.local/share/chezmoi/docs/system/SUBSYSTEM_MAP.md`, the owning subsystem documentation, and current repo source; verify live state when available. Higher-authority evidence overrides this skill. Treat dated verification blocks as historical evidence unless re-verified.

# Non-Steam Game Direct-Download, Extraction, & Setup Pipeline

## Overview

This pipeline standardizes the acquisition, extraction, Proton configuration, native resolution handling, frame generation, community troubleshooting research, and desktop registration of non-Steam PC games on CachyOS/Sway. Whenever a direct-download link is provided, this pipeline executes the complete installation stack:
- Multi-stream `aria2c` bandwidth saturation.
- Resource-bounded archive decompression.
- ProtonDB compatibility auditing and runner selection.
- Community modding and limitation research (PCGamingWiki, CS.RIN.RU, Nexus Mods, Reddit).
- Automatic Sway fractional scale bypass for native 1920x1200 presentation.
- Out-of-the-box Lossless Scaling (LSFG 2x) and MangoHud overlay.
- Alt+G Rofi launcher and FreeDesktop menu registration.
- Automated archive cleanup.

## Machine Topology & Storage Rules

- **Downloads directory:** `/mnt/Games/Downloads/`
- **Game library root:** `/mnt/Games/NonSteamGames/`
- **Filesystem note:** `/mnt/Games` is mounted on an NTFS3 partition (`/dev/nvme0n1p5`). Initial allocations (`falloc`) flush dirty pages to NVMe; allow kernel writeback to complete.
- **Display baseline:** Native 1920x1200 at 165Hz internal panel (`eDP-1`), driven directly by RTX 5050 Mobile (`AsusMuxDgpu`). Desktop UI scale is 1.30.
- **Proton runner default:** `proton-cachyos-slr` (matches CachyOS BORE kernel), with fallbacks to `GE-Proton11-7-x86_64` and `Proton - Experimental`.
- **Compatdata prefixes:** Isolated under `~/.local/share/Steam/steamapps/compatdata/<slug>`.

## Core Invariants

1. **Never launch newly installed games automatically:**
   - If the user is currently gaming (e.g., Elden Ring, CS2), starting another Wine/Proton process can cause dGPU contention, audio conflicts, or compositor focus grabs.
   - Setup must conclude with dry-run registration validation, leaving actual launch control to the user.
2. **Resource-bounded execution during active sessions:**
   - Always run download and extraction tasks under `nice -n 10 ionice -c 2 -n 4`.
   - Restrict decompression threads (`7z x -mmt=4`) so background decompression does not starve active gaming threads on P-cores.
3. **Community knowledge & limitation auditing:**
   - For every game, research authoritative community resources (PCGamingWiki, CS.RIN.RU, Reddit) to identify whether the title has intrinsic crack limitations (e.g., always-online server architecture like Riders Republic's Zen Mode), available crackfixes, DLC unlockers, or savegame workarounds.
4. **Native 1920x1200 resolution guarantee:**
   - Sway's desktop UI scale (1.30) shrinks the Xwayland root window to 1476x923, which caps in-game resolution choices and causes blurry upscaled rendering.
   - `nonsteam-run` automatically drops Sway output scale to 1.0 upon launch so Xwayland exposes full 1920x1200 @ 165Hz with direct scanout (`allow_tearing yes`), and restores desktop scale (1.30) on game exit.
   - Inspect and patch in-game / prefix display configuration files (e.g., `options.ini`, `Settings.json`, `GraphicsConfig.xml`) to ensure `1920x1200` is initialized.
5. **Default LSFG 2x frame generation & MangoHud:**
   - All newly registered titles default to `--mangohud --lsfg 2x`.
   - LSFG-VK runs via environment overrides (`LSFGVK_ENV=1`, `LSFGVK_MULTIPLIER=2`, `LSFGVK_PACING_MODE=vsync`, `LSFGVK_PERFORMANCE_MODE=1`).
   - MangoHud hooks before LSFG, measuring base engine FPS ($Base \times 2 = \text{Displayed FPS}$).
6. **ProtonDB compatibility audit before registration:**
   - Discover official Steam AppID and query ProtonDB's compatibility summary.
   - Determine whether GE-Proton (`--ge`), CachyOS-SLR (`--slr`), or Proton Experimental (`--exp`) is required.
7. **Canonical registration (Alt+G & Desktop):**
   - Register through `~/.local/bin/proton-add-game` into `~/.config/rofi/custom-games.list` (`Alt + G` menu) and `~/.local/share/applications/proton-<slug>.desktop`.
   - Synchronize with chezmoi source (`dot_config/rofi/private_custom-games.list`).
8. **Archive hygiene:**
   - Once extraction is verified complete, delete the downloaded archive (`.rar`, `.zip`, `.7z`) and any `.aria2` metadata files.
9. **Strictly zero emojis:**
   - Never use emojis anywhere in scripts, documentation, desktop entries, or commit history.

## Standard Operational Procedure

### 1. Download via aria2c

Run aria2c with 16 connections, 16 splits, and disabled RPC so it exits automatically upon download completion:

```bash
nice -n 10 ionice -c 2 -n 4 aria2c \
  --enable-rpc=false \
  -x 16 \
  -s 16 \
  -k 1M \
  -c \
  --dir=/mnt/Games/Downloads \
  -o "<Archive-Name>.rar" \
  "<Direct-Download-URL>"
```

### 2. Low-Impact Extraction

Extract directly into `/mnt/Games/NonSteamGames/` with CPU thread throttling:

```bash
# Using 7z (4 threads to protect P-cores)
nice -n 10 ionice -c 2 -n 4 7z x -o"/mnt/Games/NonSteamGames" -mmt=4 -aoa "/mnt/Games/Downloads/<Archive-Name>.rar"

# Or using unrar
nice -n 10 ionice -c 2 -n 4 unrar x -o+ "/mnt/Games/Downloads/<Archive-Name>.rar" "/mnt/Games/NonSteamGames/"
```

### 3. Executable & Configuration Inspection

Inspect the extracted game directory:
1. Locate primary `.exe` executable (e.g., `<GameName>.exe` or `Binaries/Win64/<GameName>-Win64-Shipping.exe`).
2. Check for `steam_appid.txt` or crack/emulator configurations (`uplay_r2.ini`, Goldberg configs).
3. Ensure executable permissions: `chmod +x "<Game.exe>"`.

### 4. ProtonDB Compatibility Audit & Runner Selection

Query ProtonDB to identify game rating, optimal Proton runner, and engine quirks:

1. **Resolve Steam AppID:**
   ```bash
   appid=$(curl -s "https://store.steampowered.com/api/storesearch/?term=<Game+Name>&l=english&cc=US" | jq -r '.items[0].id // empty')
   ```
2. **Query ProtonDB Tier & Stability:**
   ```bash
   curl -s "https://www.protondb.com/api/v1/reports/summaries/${appid}.json" | jq '{tier, trendingTier, bestReportedTier, confidence, total}'
   ```
3. **Runner Decision Matrix:**
   - **Default:** `proton-cachyos-slr` (`--slr`). Synergy with CachyOS BORE kernel and host packages.
   - **Video / Cutscene Stalls (MFPlat):** If black screens or color bars occur during video playback, force GE-Proton (`--ge`). `GE-Proton11-7-x86_64` incorporates proprietary media codec patches.
   - **DirectX 12 Bleeding-Edge Patches:** If a game requires newer DXVK/VKD3D translation than system Proton, force Proton Experimental (`--exp`).
   - **Vulkan Layer Stalls:** If an engine (e.g., Unity) stutters with overlays, pass `--no-mangohud`.
   - **Frame Generation Instability:** If LSFG causes presentation crashes, pass `--no-lsfg`.
   - **DLSS / Reflex Support:** Enable `--nvapi` for compatible titles.

### 5. Native Resolution & Display Configuration Patching

1. **Sway Fractional Scale Bypass:**
   - Built directly into `~/.local/bin/nonsteam-run`. When launched on Sway, it dynamically switches output scale to `1.0`, expanding Xwayland to physical `1920x1200` @ 165Hz with direct scanout (`allow_tearing yes`), and restores the desktop scale (e.g. `1.30`) upon game exit.
2. **Prefix Display Configuration Verification:**
   - If a game creates its display configuration file before first launch or defaults to 1476x923, patch the config file to native `1920x1200`:
     - **Ubisoft / Riders Republic:** `Documents/My Games/<Game>/Default/options.ini` -> `DisplayWidth=1920`, `DisplayHeight=1200`, `WindowedWidth=1920`, `WindowedHeight=1200`.
     - **Unity / Anger Foot:** `AppData/LocalLow/<Developer>/<Game>/Settings.json` -> `"_width": 1920`, `"_height": 1200`, `"_refreshRate": 165`.
     - **FromSoftware / Elden Ring:** `AppData/Roaming/<Game>/GraphicsConfig.xml` -> `<Resolution-FullScreenWidth>1920</Resolution-FullScreenWidth>`, `<Resolution-FullScreenHeight>1200</Resolution-FullScreenHeight>`.

### 6. LSFG 2x Frame Generation & Frame Pacing

1. **Layer Ordering & Metrics:**
   - Vulkan layer sequence: $\text{Game} \to \text{MangoHud} \to \text{LSFG-VK (2x)} \to \text{Display (165Hz)}$.
   - MangoHud measures **base engine FPS**. Displayed FPS is always $Base \times 2$.
     - Base 60 FPS $\to$ Displayed 120 FPS.
     - Base 76 FPS $\to$ Displayed 152 FPS.
2. **In-Game Settings Guidance for User:**
   - **In-Game FPS Limiter:** Set to **60 FPS** for rock-solid 120 FPS output with low temperatures, or **Unlimited** for maximum fluid motion up to ~155 FPS. Avoid 90 or 120 caps (which produce 180 / 240 FPS, overflowing the 165Hz screen).
   - **In-Game VSync:** Set to **OFF**. Handled by LSFG's internal vsync pacing (`LSFGVK_PACING_MODE=vsync`).
   - **In-Game Motion Blur:** Set to **Low or Off** to keep optical flow tracking sharp and artifact-free.

### 7. Registration via proton-add-game (Alt+G & Desktop Integration)

Register the executable into the system:

```bash
# Dry run verification
proton-add-game --dry-run --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<Game.exe>" "<Game Title>"

# Live registration (automatically defaults to --mangohud --lsfg 2x)
proton-add-game --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<Game.exe>" "<Game Title>"
```

This automatically updates:
1. **Rofi Games Menu:** `~/.config/rofi/custom-games.list` (accessible via `Alt + G`).
2. **FreeDesktop Launcher:** `~/.local/share/applications/proton-<slug>.desktop` (searchable in application menus).
3. **Chezmoi Source:** `dot_config/rofi/private_custom-games.list`.

### 8. Verification & Archive Cleanup

1. Validate generated desktop file:
   ```bash
   desktop-file-validate ~/.local/share/applications/proton-<slug>.desktop
   ```
2. Verify launcher resolution without starting Proton:
   ```bash
   nonsteam-run --dry-run --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<Game.exe>"
   ```
3. Remove the staging archive from `/mnt/Games/Downloads/`:
   ```bash
   rm -f "/mnt/Games/Downloads/<Archive-Name>.rar" "/mnt/Games/Downloads/<Archive-Name>.rar.aria2"
   ```

### 9. Authoritative Sources for Game Modding, Fixes & Limitation Research

When a game exhibits limitations (e.g. offline locks, missing career progression, black screens, or missing DLC), use these authoritative resources in strict order of technical relevance:

| Resource | Scope / Use Case | Query Syntax Example |
| :--- | :--- | :--- |
| **PCGamingWiki** | Definitive technical encyclopedia for PC ports: config and savegame paths, FOV fixers, ultrawide patches, launch flags, offline limitations, and engine quirks. | `site:pcgamingwiki.com "<Game Title>"` |
| **CS.RIN.RU** | Steam Underground forum: authoritative source for P2P release threads, crack limitations (e.g., "Zen mode only" notices), crackfix releases, online-fix patches, and DLC unlocker configurations (`uplay_r2.ini`, Goldberg emu). | `site:cs.rin.ru/forum "<Game Title>"` |
| **ProtonDB** | Linux/Steam Deck runtime reports: community-tested Proton versions, required `winetricks` dependencies (.NET, Visual C++, Media Foundation), DXVK/VKD3D overrides, and swapchain fixes. | `site:protondb.com/app/<AppID>` |
| **Nexus Mods** | Community mods: asset replacements, standalone mod managers (e.g. `RRModManager`), graphics presets/reshades, gameplay tweaks, and community bugfix patches. | `site:nexusmods.com "<Game Title>"` |
| **Reddit** (`r/PiratedGames`, `r/CrackWatch`) | Live community intelligence: tracking whether an offline server emulator exists, identifying server-side vs client-side game architectures, and verifying repack integrity. | `site:reddit.com/r/PiratedGames OR site:reddit.com/r/CrackWatch "<Game Title>"` |
| **Fearless Revolution** | Memory modification & Cheat Engine tables: single-player offline trainers, speed/physics adjusters, freecam mods, and stat adjusters for sandbox modes. | `site:fearlessrevolution.com "<Game Title>"` |

When diagnosing a game limitation:
1. Search **PCGamingWiki** first to verify if the game's mode is inherently server-side or if an offline configuration flag exists.
2. Search **CS.RIN.RU** and **Reddit** to see if the cracked build is intentionally restricted to offline sandbox (like Riders Republic Zen Mode) or if a crackfix/server emulator exists.
3. Search **Nexus Mods** for community QoL or asset modification utilities.
