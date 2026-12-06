# Anger Foot on CachyOS / Sway

This document records the installation, Proton configuration, dGPU offload, root-cause fixes, and launcher integration for Anger Foot (Steam AppID 1978590).

## 1. Overview and Architecture

- **Game Engine**: Unity (`UnityPlayer.dll`, MonoBleedingEdge, DirectX 11 via DXVK).
- **Location**: `/mnt/Games/NonSteamGames/Anger Foot/`
- **Main Executable**: `/mnt/Games/NonSteamGames/Anger Foot/Anger Foot.exe`
- **Proton Compatibility Layer**: `GE-Proton11-7-x86_64` (with `ntsync` support enabled).
- **Proton Prefix**: `~/.local/share/Steam/steamapps/compatdata/anger-foot`
- **Steam AppID**: `1978590` (configured in `steam_appid.txt` and exported via environment variables).

## 2. Launch Wrapper and Optimization

- **Runner Script**: `~/.local/bin/nonsteam-run` (single wrapper; Anger Foot no longer generates a dedicated `anger-foot-run`). See `docs/gaming/nonsteam/nonsteam-run.md` for safe prefix and runtime options.
- **Key Features**:
  - Automatically switches to Sway Workspace 4 (`swaymsg "workspace number 4"`).
  - Uses native NVIDIA rendering on current AsusMuxDgpu; sets PRIME offload only when the panel is Intel-driven (Hybrid mode).
  - Leaves ASUS power profile untouched (Performance profile switching is reserved exclusively for high-demand titles like Elden Ring).
  - Sets `PROTON_ENABLE_NVAPI=0` (avoids Blackwell RTX 5050 NVAPI initialization deadlocks).
  - Uses `MANGOHUD=0` by default to avoid the previously reproduced Vulkan presentation stall; only explicit `--mangohud` enables it.
  - **2026-11-10 update:** The user explicitly selected `--lsfg 2x` for Anger Foot. Both the Alt+G registry and the Alt+Space `proton-anger-foot.desktop` entry now pass the flag to `nonsteam-run`; MangoHud is still off, ASUS Performance remains unrequested, and the existing `anger-foot` Proton prefix is unchanged. The LSFG configuration (`lsfg-vk-cli validate`) and argument-resolution dry run passed; this is not evidence of successful in-game frame generation or a fixed black screen.
  - Desktop integration: `~/.local/share/applications/proton-anger-foot.desktop`.

## 3. Black Screen Root-Cause Diagnosis and Fixes

Initial launch resulted in a persistent black screen with only the mouse pointer visible. Reverse-engineering revealed three distinct root causes:

1. **Unity Intro Video Hang (`LogoScreen`)**:
   - `LogoScreen.IntroRoutine` played an intro WebM clip (`Assets/Art/Video/Angerfoot_Logo_Intro.webm`) via `UnityEngine.Video.VideoPlayer` and executed `yield return new WaitUntil(() => this._videoPlayer.isPrepared)`.
   - Because Wine's GStreamer backend failed to prepare the WebM video in the container, `isPrepared` never returned true, locking the coroutine indefinitely on a black surface.
   - **Fix**: Patched `LogoScreen.Start` in `Assembly-CSharp.dll` to directly call `LoadTitleScreen(3)` (`LoadingTransition.FadeFromBlackOnly`). The game now bypasses the video stall and boots into `Title Screen New` in under 2 seconds. A clean backup is preserved at `Assembly-CSharp.dll.bak`.

2. **Xwayland Exclusive Fullscreen Mode Switch Freeze**:
   - Unity's default `Settings.json` requested `ExclusiveFullScreen` at `1476x923 (165Hz)`. Under Sway with 1.3x fractional scaling, Xwayland mode-switching deadlocked the presentation thread.
   - **Fix**: Created `/mnt/Games/NonSteamGames/Anger Foot/dxvk.conf` disabling fullscreen exclusive mode (`dxgi.allowFse = False` and `d3d11.enableExclusiveFullscreen = False`), and configured `Settings.json` with `"FullScreenMode": "FullScreenWindow,1"`.

3. **Vulkan Swapchain Presentation Stall (MangoHud)**:
   - MangoHud hooked into the Vulkan queue before swapchain recreation (`Present mode is not supported: VK_PRESENT_MODE_FIFO_RELAXED_KHR`), causing black frame presentation.
   - **Fix**: Default `MANGOHUD=0` in the generic `nonsteam-run` wrapper; overlay requires an explicit `--mangohud`.

## 4. Alt+G Game Menu Registration

The game is registered dynamically in `~/.config/rofi/custom-games.list`:
```text
Anger Foot|nonsteam-run --lsfg 2x "/mnt/Games/NonSteamGames/Anger Foot/Anger Foot.exe"
```
Selecting **Anger Foot** in `rofi-games` (`Alt + G`) immediately launches the runner in a detached background subshell.

**2026-11-10 audit:** The previous generic `nonsteam-run` used `pgrep -f "Anger Foot.exe"`, which could match the launching shell itself and skip launching Proton. The new wrapper uses a per-prefix file lock, preserves the existing `anger-foot` prefix and patched DLL (different SHA256 from its `.bak`), respects `steam_appid.txt` and the game's existing `dxvk.conf`, and does not kill wineserver. A synthetic-Proton integration test verifies command dispatch; the current Anger Foot title screen has **not** been revalidated in a new real game session, so earlier black-screen diagnoses remain possibilities rather than a newly confirmed working launch.
