# Non-Steam Game Download, Extraction & Setup Guide

**2026-12-13 COP BASTARD — completed and removed (verified):** At owner request, removed `/mnt/Games/NonSteamGames/COP_BASTARD` (8,462,787,072 allocated bytes) and `~/.local/share/Steam/steamapps/compatdata/cop-bastard` (407,887,872 allocated bytes, including local prefix state). Verified exact paths, no nested mounts or active process references, both directories absent, all sibling installations preserved, and removal of exactly one menu entry plus its live/canonical desktop shortcut. Registry source/live parity passed. Games-volume free space increased by 8,462,786,560 bytes; home free space increased by 54,849,536 bytes during the operation (Btrfs sharing and concurrent activity may affect reclamation). No unrelated process termination, global configuration change or publication. Evidence: `~/.local/state/cop-bastard-retire-lfsdzQ/`; job `3190e599d3b34b3a05c9c51cc167ee5e` exit 0. Goal storage full; local receipt retained. Supersedes the earlier installation record.

**Non-Steam game skill auto-routing (2026-12-13):** Added an early mandatory routing rule to canonical `AGENTS.md` for ChatGPT web sessions using Veyl/BridgeDev. Automatically select and read the current installed skill for downloaded-game extraction/setup requests. The enabled Veyl snapshot was refreshed on 2026-12-13. Local CLI and authenticated ChatGPT MCP returned the same 6,664 bytes as the canonical skill (SHA-256 925b53ec12717fb0ffc4d88d85ebd7d9312dbd01122374f9fd57ba83cf3a7a98). No catalog permission, service, or launcher changes.

**Non-Steam install skill — extraction/setup scope (2026-12-13):** Updated the canonical and installed `non-steam-game-install` skill to prioritize existing archives, bounded staged extraction, existing Proton registration, static verification, and exact archive cleanup without automatic game launch. Downloading is optional only when requested. Personal Markdown copy: `docs/personal/non-steam-game-install.md`. Source/live/copy parity verified; no launcher behavior or game files changed.

**2026-12-13 COP BASTARD — non-Steam setup (static verification):** Extracted the existing user-provided archive to `/mnt/Games/NonSteamGames/COP_BASTARD/` using bounded 7z extraction; 293 game files, 8,462,136,712 bytes, CRC checks passed. Registered only the game executable with CachyOS SLR, MangoHud, LSFG 2x and isolated `cop-bastard` prefix; menu source/live parity and desktop validation passed. Native display handling uses existing launcher; in-game settings and actual launch remain untested. No authentication changes or bundled installer execution. Original archive removed after verification (2,419,646,385 bytes). Evidence and registry backups: `~/.local/state/cop-bastard-install-TQY6cl/`; extraction job `4567f66cd2a738141361523dcbfa2ee5` exit 0. Goal storage full; task-local record retained.

## Purpose & Scope

This document details the standardized workstation procedure for downloading, decompressing, configuring, and registering non-Steam Windows games on CachyOS/Sway. It ensures that downloads achieve maximum network throughput via multi-connection segmentation, extraction does not disrupt active gaming sessions (e.g., Elden Ring, CS2), Wine/Proton compatibility is consistently evaluated against ProtonDB, games render at true native 1920x1200 resolution at 165Hz with direct scanout, Lossless Scaling (LSFG 2x) and MangoHud operate out of the box, and full integration into the `Alt + G` Rofi launcher is maintained.

## Architecture & Storage Hierarchy

- **Storage Mount:** `/mnt/Games` (NTFS3, `/dev/nvme0n1p5`)
- **Staging Directory:** `/mnt/Games/Downloads/`
- **Installation Root:** `/mnt/Games/NonSteamGames/`
- **Compatibility Prefixes:** `~/.local/share/Steam/steamapps/compatdata/<slug>/`
- **Registry & Launchers:**
  - Dynamic Rofi Games Menu: `~/.config/rofi/custom-games.list` (`Alt + G`)
  - Desktop Entry: `~/.local/share/applications/proton-<slug>.desktop`
  - Canonical Launcher: `~/.local/bin/nonsteam-run`
  - Dependency Auditor: `~/.local/bin/nonsteam-deps`
  - Registrar: `~/.local/bin/proton-add-game`

## Critical Operational Invariants

1. **Active Session Protection:**
   - When the user is running an active game, background extraction or launching another Wine session can introduce frame pacing stutter or GPU memory pressure.
   - Background tasks must use `nice -n 10` and `ionice -c 2 -n 4`.
   - Never automatically launch newly installed games.
2. **Multi-Segmented aria2c Acquisition:**
   - Download links are pulled via `aria2c` with 16 connections (`-x 16 -s 16 -k 1M -c`).
   - `--enable-rpc=false` is enforced so `aria2c` exits immediately upon file completion rather than maintaining a persistent RPC daemon.
3. **Bounded Decompression:**
   - Decompression via `7z` or `unrar` must be constrained to avoid saturating all 16 host threads.
   - For `7z`, pass `-mmt=4` to keep workload predominantly on efficiency cores or bounded performance threads.
4. **ProtonDB Compatibility Audit:**
   - Always query Steam store search for the official AppID and evaluate ProtonDB's compatibility summary.
   - For rare titles with regressions or video decoder failures (Media Foundation / MFPlat), select the appropriate runner (`--ge`, `--slr`, `--exp`) and runtime flags before registration.
5. **Native-resolution presentation:**
   - Sway's desktop UI scale (1.30) causes Xwayland to create a downscaled logical root window (1476x923), which caps in-game resolution choices and causes blurry upscaled rendering.
   - Universal runner `nonsteam-run` requests scale 1.0 only on the gaming output through the shared game-display transaction and conditionally restores that output at exit. Native resolution becomes available to compatible games; direct scanout depends on the actual surface and compositor state. See nonsteam-run.md.
   - Prefix display configurations (`options.ini`, `Settings.json`, etc.) are patched to native 1920x1200.
6. **Default LSFG 2x Frame Generation & MangoHud:**
   - Newly registered games default to `--mangohud --lsfg 2x`.
   - MangoHud measures base engine FPS ($Base \times 2 = \text{Displayed FPS}$).
   - Pacing is managed via `LSFGVK_PACING_MODE=vsync` with in-game VSync OFF.
7. **Zero Individual Shell Wrappers:**
   - Do not generate custom per-game shell scripts.
   - All games register through `proton-add-game`, which manages `custom-games.list` and FreeDesktop `.desktop` entries.
8. **Disk Hygiene:**
   - Downloaded `.rar` / `.zip` archives and `.aria2` metadata files must be removed immediately after verified extraction.
9. **Strictly Zero Emojis:**
   - Adhere to repository documentation guidelines: zero emojis in documents, code, logs, and commit messages.

## Operational Workflow

### 1. Automated Fish Pipeline (`nonsteam-install`)

The autoloaded Fish function `dot_config/fish/functions/nonsteam-install.fish` (with completions in `dot_config/fish/completions/nonsteam-install.fish`) automates steps 1 through 8 from a single URL or local archive path:

```fish
nonsteam-install [OPTIONS] <URL|ARCHIVE_PATH> [TITLE]
```

It can also be invoked with no arguments to auto-detect a URL or archive path from the Wayland clipboard (`wl-paste`) or pick an archive from `/mnt/Games/Downloads/`, or triggered directly from `Alt+G` (`rofi-games` → `Install / Add Game (URL or Archive)`). It downloads URLs via `aria2c` into `/mnt/Games/Downloads/` using `--file-allocation=none --disk-cache=0` (required on `/mnt/Games` NTFS3 where `fallocate`/`ftruncate` and write-cache flush fail with `EINVAL`), extracts with `7z x -mmt=4` into an isolated staging directory under `/mnt/Games/NonSteamGames/`, strips root repack clutter (`_CommonRedist`, `CommonRedist`, `Redist`, `Read_Me_Instructions.txt`, `*.url`) when a game directory is present, cleans the inferred game title, locates and `chmod +x`s the primary `.exe`, resolves the Steam AppID (from `steam_appid.txt` or Steam Store search) and prints the ProtonDB summary, registers the game via `proton-add-game` (never auto-launching), validates the generated `.desktop` file, runs `nonsteam-deps` (`dot_config/scripts/gaming/executable_nonsteam-deps`) to scan PE32/PE32+ imports against the prefix (`system32`/`syswow64`) and automatically install missing PhysX, DirectX, VC++ runtimes, or OpenAL from bundled installers or `winetricks`, and removes the downloaded archive unless `--keep-archive` is passed.

### 2. Direct Download (Manual)

```bash
nice -n 10 ionice -c 2 -n 4 aria2c \
  --enable-rpc=false \
  --file-allocation=none \
  --disk-cache=0 \
  -x 16 \
  -s 16 \
  -k 1M \
  -c \
  --dir=/mnt/Games/Downloads \
  -o "Game-Archive.rar" \
  "<Download-URL>"
```

### 2. Extraction

```bash
nice -n 10 ionice -c 2 -n 4 7z x -o"/mnt/Games/NonSteamGames" -mmt=4 -aoa "/mnt/Games/Downloads/Game-Archive.rar"
```

### 3. Binary & Configuration Discovery

1. Inspect directory structure:
   ```bash
   find "/mnt/Games/NonSteamGames/<GameFolder>" -maxdepth 3 -iname "*.exe"
   ```
2. Verify executable permissions on Windows binaries:
   ```bash
   chmod +x "/mnt/Games/NonSteamGames/<GameFolder>/<GameExecutable>.exe"
   ```
3. Check for `steam_appid.txt` or crack/DLL overrides in the game directory.

### 4. ProtonDB Compatibility Audit & Runner Selection

Before registering, check the title against ProtonDB to select the appropriate Proton runner:

1. **Resolve Steam AppID:**
   ```bash
   appid=$(curl -s "https://store.steampowered.com/api/storesearch/?term=<Game+Title>&l=english&cc=US" | jq -r '.items[0].id // empty')
   ```
2. **Check ProtonDB Summary:**
   ```bash
   curl -s "https://www.protondb.com/api/v1/reports/summaries/${appid}.json" | jq '{tier, trendingTier, bestReportedTier, confidence, total}'
   ```
3. **Runner Decision Matrix for Rare/Difficult Titles:**
   - **Default:** `proton-cachyos-slr` (matches CachyOS BORE kernel and host packages).
   - **Black/Broken Video Cutscenes (MFPlat):** If user reports mention Media Foundation issues, force GE-Proton (`--ge`). `GE-Proton11-7-x86_64` incorporates proprietary media codec patches.
   - **DirectX 12 Agility / Newest Engine Patches:** If a game requires newer DXVK/VKD3D translation than the system Proton, force Proton Experimental (`--exp`).
   - **Swapchain or Presentation Stalls:** Games suffering from Vulkan overlay conflicts (e.g. Unity engines) must be registered with `--no-mangohud`.
   - **Frame Generation Issues:** Games where LSFG causes presentation crashes should pass `--no-lsfg`.
   - **DLSS / Reflex Support:** Enable `--nvapi` for compatible titles.

### 5. Native Resolution Configuration

1. **Sway Fractional Scale Bypass:**
   - `nonsteam-run` handles output scale switching dynamically.
2. **Patching Display Configs:**
   - For games that save resolution prior to first launch, configure native `1920x1200` @ 165Hz:
     - Ubisoft titles: `options.ini` (`DisplayWidth=1920`, `DisplayHeight=1200`).
     - Unity titles: `Settings.json` (`"_width": 1920`, `"_height": 1200`).
     - FromSoftware titles: `GraphicsConfig.xml` (`<Resolution-FullScreenWidth>1920</Resolution-FullScreenWidth>`).

### 6. LSFG Frame Generation (2x & 3x) & Frame Limiting

- **Metrics Interpretation:** MangoHud hooks before LSFG and shows base render FPS. On-screen FPS is $Base \times Multiplier$.
  - Under 2x:
    - 60 FPS in MangoHud = 120 FPS displayed.
    - 76 FPS in MangoHud = 152 FPS displayed.
  - Under 3x:
    - 40 FPS in MangoHud = 120 FPS displayed.
    - 50 FPS in MangoHud = 150 FPS displayed.
    - 55 FPS in MangoHud = 165 FPS displayed (exact panel refresh match for 165Hz display).
    - 60 FPS in MangoHud = 180 FPS displayed (overflows 165Hz panel).
    - 70 FPS in MangoHud = 210 FPS displayed (severe overflow leading to dropped presentation frames, frame stutter, and tearing).
- **In-Game Lock Setting:**
  - For **LSFG 2x**: Set in-game lock to **`60`** for rock-solid 120 FPS output, flat 16.6ms frametimes, and lower GPU temps. Avoid 90 or 120 locks (yields 180/240 FPS).
  - For **LSFG 3x**: Set in-game lock to **`50` or `55`** FPS (or driver frame limit) to match the 165Hz ceiling ($55 \times 3 = 165$). Do NOT lock to 70 FPS.
- **In-Game VSync:** Keep **OFF** (managed by LSFG vsync pacing).
- **In-Game Motion Blur:** Set to **Low or Off** (prevents optical flow smearing in frame generator).

### 7. Registration via proton-add-game

```bash
# Dry run verification
proton-add-game --dry-run --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<GameExecutable>.exe" "<Game Title>"

# Live registration (applies --mangohud --lsfg 2x by default)
proton-add-game --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<GameExecutable>.exe" "<Game Title>"

# Custom LSFG multiplier (e.g. 3x for heavier titles like RoboCop: Rogue City)
# Set in custom-games.list: nonsteam-run --mangohud --lsfg 3x ...
```

Registers to:
- `~/.config/rofi/custom-games.list` (`Alt + G`)
- `~/.local/share/applications/proton-<slug>.desktop`
- `dot_config/rofi/private_custom-games.list`

`rofi-games` (`Alt + G`) dynamically tracks `/mnt/Games/NonSteamGames`:
- Only games physically present in `/mnt/Games/NonSteamGames` are presented.
- Phantom and Steam-only entries (e.g. Bloodborne, Counter-Strike 2, Steam library) are omitted from `Alt + G`.
- Any unregistered folder placed in `/mnt/Games/NonSteamGames` is auto-detected on launch with a cleaned display title and optional `steam_appid.txt` lookup, and launched with `nonsteam-run --mangohud --lsfg 2x`.
- `Install / Add Game (URL or Archive)` prompts in `foto-menu` (with clipboard URL/archive and `/mnt/Games/Downloads` archive suggestions) and opens `foot` running `nonsteam-install` to automate download, extraction, title/AppID/ProtonDB lookup, bundled PhysX install, and registration.
- Bottom utilities (`Configure LSFG (GUI)` and `Kill game`) remain available.

#### Verified Profiles

- **RoboCop: Rogue City (Unfinished Business)**:
  - Binary: `/mnt/Games/NonSteamGames/RoboCop Rogue City - Unfinished Business/RoboCop/Binaries/Win64/RoboCop-Win64-Shipping.exe`
  - Engine: Unreal Engine 5.
  - Multiplier: `--lsfg 3x` configured in `custom-games.list` and `conf.toml`.
  - Settings: Native 1920x1200, DLSS Quality, VSync OFF, Motion Blur OFF. Base FPS capped to 50-55 FPS for 150-165 FPS presentation.
- **System Shock Remake**:
  - Binary: `/mnt/Games/NonSteamGames/System Shock Remake/SystemShock/Binaries/Win64/SystemShock-Win64-Shipping.exe`
  - Engine: Unreal Engine 4.
  - AppID: 482400.
  - Options: `--nvapi --mangohud --lsfg 2x`. Native 1920x1200, DirectX 11 / DXVK.
- **Far Cry 3**:
  - Binary: `/mnt/Games/NonSteamGames/Far Cry 3/bin/farcry3_d3d11.exe`
  - Engine: Dunia Engine 2 (DirectX 11 via DXVK).
  - AppID: 220240.
  - Runner: `proton-cachyos-slr` (Gold/Platinum tier).
  - Options: `--mangohud --lsfg 2x`.
  - Prefix Configuration: `GamerProfile.xml` located at `~/.local/share/Steam/steamapps/compatdata/far-cry-3/pfx/drive_c/users/steamuser/Documents/My Games/Far Cry 3/GamerProfile.xml` (`ResolutionX="1920"`, `ResolutionY="1200"`, `UseD3D11="1"`). Base FPS capped to 60 FPS in-game for 120 FPS output, VSync OFF.

### 8. Verification & Cleanup

1. Validate the generated desktop launcher:
   ```bash
   desktop-file-validate ~/.local/share/applications/proton-<slug>.desktop
   ```
2. Confirm menu entry exists in `~/.config/rofi/custom-games.list`.
3. Test dry-run launcher resolution:
   ```bash
   nonsteam-run --dry-run --appid "$appid" "/mnt/Games/NonSteamGames/<GameFolder>/<GameExecutable>.exe"
   ```
4. Remove the staging archive:
   ```bash
   rm -f "/mnt/Games/Downloads/Game-Archive.rar" "/mnt/Games/Downloads/Game-Archive.rar.aria2"
   ```

### 9. Authoritative Sources for Game Modding, Fixes & Limitation Research

When a non-Steam game exhibits limitations (such as offline career lockouts, missing DLC, black screens, or missing server connectivity), use these authoritative resources in strict order of technical relevance:

| Resource | Scope / Use Case | Query Syntax Example |
| :--- | :--- | :--- |
| **PCGamingWiki** | Definitive technical encyclopedia for PC ports: config and savegame paths, FOV fixers, ultrawide patches, launch flags, offline limitations, and engine quirks. | `site:pcgamingwiki.com "<Game Title>"` |
| **CS.RIN.RU** | Steam Underground forum: authoritative source for P2P release threads, crack limitations (e.g. "Zen mode only" notices), crackfix releases, online-fix patches, and DLC unlocker configurations (`uplay_r2.ini`, Goldberg emu). | `site:cs.rin.ru/forum "<Game Title>"` |
| **ProtonDB** | Linux/Steam Deck runtime reports: community-tested Proton versions, required `winetricks` dependencies (.NET, Visual C++, Media Foundation), DXVK/VKD3D overrides, and swapchain fixes. | `site:protondb.com/app/<AppID>` |
| **Nexus Mods** | Community mods: asset replacements, standalone mod managers (e.g. `RRModManager`), graphics presets/reshades, gameplay tweaks, and community bugfix patches. | `site:nexusmods.com "<Game Title>"` |
| **Reddit** (`r/PiratedGames`, `r/CrackWatch`) | Live community intelligence: tracking whether an offline server emulator exists, identifying server-side vs client-side game architectures, and verifying repack integrity. | `site:reddit.com/r/PiratedGames OR site:reddit.com/r/CrackWatch "<Game Title>"` |
| **Fearless Revolution** | Memory modification & Cheat Engine tables: single-player offline trainers, speed/physics adjusters, freecam mods, and stat adjusters for sandbox modes. | `site:fearlessrevolution.com "<Game Title>"` |

When diagnosing a game limitation:
1. Search **PCGamingWiki** first to verify if the game's mode is inherently server-side or if an offline configuration flag exists.
2. Search **CS.RIN.RU** and **Reddit** to see if the cracked build is intentionally restricted to offline sandbox (like Riders Republic Zen Mode) or if a crackfix/server emulator exists.
3. Search **Nexus Mods** for community QoL or asset modification utilities.

### System Shock Remake — uninstalled 2026-11-29

Removed only the installed standalone game directory `/mnt/Games/NonSteamGames/System Shock Remake` (8.0 GiB), after verifying the mount, exact path, no matching active game process and known save locations. The managed custom-games registration and generated application desktop entry were removed. Alt+G enumeration verified System Shock absent, with Elden Ring, RoboCop and Far Cry 3 preserved. The Proton prefix `~/.local/share/Steam/steamapps/compatdata/system-shock-remake` and known .sav files were initially preserved, then explicitly deleted at user request (398 MiB); verified absent. A future reinstall starts fresh. Earlier verified profile details above are historical, not an installed game. Reusable launcher code and saved profile options are retained for possible reinstall.
