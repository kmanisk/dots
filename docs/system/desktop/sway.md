# Sway Window Manager Architecture & Reference

**2026-12-09 Super+E PCManFM launcher (deployed):** Replaced Thunar launch with on-demand `pcmanfm "$HOME"` using native Wayland and no-repeat in `dot_config/sway/config.d/keybindings/10-launchers.conf`. Super+Shift+E (Yazi), Super+Alt+E (emoji) and default thunar.desktop folder association unchanged. Targeted source/live parity, sway-check zero failures/warnings, Sway reload successful with unchanged compositor PID/output mode/scale; exact launch command via Sway IPC mapped native xdg_shell PCManFM home window. Physical chord not injected. Backup `~/.local/state/pcmanfm-super-e-KpzBYr/`; activation job `f6bce696b9fd982eb54e2cf6182d468e` exit 0.

**Provisioning profile isolation (2026-12-07/08, source):** generic profiles leave output selection and GPU detection to wlroots; the ASUS-specific panel and DRM handling are conditional. Launch desktop defaults to Sway; missing theme/scale/chrome initialized after file deployment. Clean-home rendering and isolated headless Sway config validated. No current Sway reload or broad apply.

**2026-12-07 Telegram RS MIME retirement (deployed):** Removed the uninstalled Telegram RS desktop registration from canonical source and live applications directory; removed only its tg and telegram scheme entries from the managed mimeapps.list and unmanaged legacy applications/mimeapps.list. Rebuilt user desktop MIME cache. xdg-mime and GIO verify no Telegram RS handler for either scheme; source/live parity and Termgram tg --version passed. Other MIME defaults, opener script and session data preserved. No browser restart or direct profile modifications; browser prompt retest pending. Backup: ~/.local/state/telegram-rs-mime-retired-bvh47uai/.

**2026-12-07 Brave profile shortcut (deployed):** Removed the redundant Sway Control+Shift+m theme-picker binding from config.d/keybindings/10-launchers.conf to release Ctrl+Shift+M to Brave. Alt+Shift+M remains the theme-picker shortcut. Targeted source/live apply, successful live unbind, sway-check 0 failures/0 warnings and unchanged Sway PID 1178 verified. No Sway or Brave restart. Physical Brave shortcut test pending. Backup: ~/.local/state/sway-brave-profile-key-w300l9k5/.

**2026-12-06 presentation shortcut retirement (deployed):** Accidental presentation mode created HEADLESS-1 and moved workspace 2 and keyboard focus off the laptop panel; wl-mirror was itself on the virtual workspace. Restored workspace 2 to eDP-1, terminated only its matching wl-mirror process and verified HEADLESS-1 absent (unplug IPC reported false after removal; subsequent output query confirmed absence). Removed Super+Shift+M and Super+Shift+N from 95-presentation-reload.conf in canonical and live configuration and unbound both via successful live IPC. Super+Shift+R reload shortcut preserved. Source/live content matches, Sway validation exit 0, original Sway PID 1204 and Brave window ID 17 preserved. Existing manual presentation scripts and unrelated dirty edits retained, no Sway restart/reload. Backup: ~/.local/state/presentation-shortcuts-retired-XAmHqC/.

**2026-12-05 default application scaling adjustment (deployed):** Reduced the global Qt scale and GTK DPI multiplier from 1.75 to 1.50 at the user's request. Preserved Sway output scale 1.35 and all explicit per-app overrides. Canonical and live environment files match; systemd/DBus activation environment updated and verified. Already-running processes and direct launches from the current compositor can retain their inherited environment until next session. No new utility, service, reload or restart. Backup: ~/.local/state/default-app-scale-150-zDGnhW/. This supersedes the earlier 1.75 default.

**2026-12-05 default application scaling (deployed, no Sway restart):** Toolkit defaults in `~/.config/environment.d/20-scaling.conf` are now `QT_SCALE_FACTOR=1.75`, `QT_AUTO_SCREEN_SCALE_FACTOR=0`, `GDK_SCALE=1`, and `GDK_DPI_SCALE=1.75`. Sway output scaling remains `1.35`; this avoids forcing compositor-level scaling onto applications with their own controls. Explicit per-app overrides retain priority (for example OBS `1.0`, GOverlay `1.35`, FDM `1.75`), and ArtCraft suite internal `craft-scale` values were not changed. Canonical chezmoi source and live environment file are content-identical; current systemd/DBus user environment was updated to the new defaults. Existing processes are unchanged, and apps launched directly by the already-running Sway process may retain its inherited old environment until the next session. No `chezmoi apply`, Sway reload, or compositor restart was run. Backup: `~/.local/state/default-app-scale-en5qcQ/`.

**2026-12-04 native bottom bar cleanup (deployed):** Verified the sole registered tray item was Free Download Manager (PID 10002). Set native swaybar tray_output none to hide all system-tray icons on the bottom bar without stopping applications; widened workspace buttons from 24 to 28, increased status vertical padding from 2 to 3 and right-edge padding from 8 to 12. Preserved font, theme, status generator, bar position and dock/hide mode. Updated the managed theme template and generated runtime configuration; targeted apply and Sway config validation passed, live IPC verified all four settings and source/live parity. Sway and FDM PIDs unchanged; no compositor reload or added services. Visual rendering not independently checked. Rollback copies: ~/.local/state/bar-cleanup-6l66c4n7/.


**2026-12-03 Sway configuration organization (deployed and reloaded):** Stable top-level `30-window-rules.conf` and `40-keybindings.conf` are now ordered include indexes. Nine window-rule fragments in `config.d/window-rules/` cover layout, utilities, Waydroid, dialogs, file manager, browser/media, Steam, games, scratchpads. Eleven shortcut fragments in `config.d/keybindings/` cover launchers, system utilities, display/lighting, audio/media, capture, power/session, windows, workspaces, scratchpads, presentation/reload and emoji. The former standalone 41-emoji-picker fragment is included once at the end of the shortcut index. All 501 ordered non-comment directives and 248 bindsym/bindswitch entries match the canonical pre-split configuration; the already-pending blackout binding (--locked --no-repeat) is now deployed. The top-level glob retains existing generated theme/scale/chrome paths and load order. Session snapshots remain untouched. Isolated graphics test moved to `~/.config/sway/testing/graphics-test.conf`; its consolidated launcher path was adjusted and --check passed. Legacy unused ICC generator and three profiles plus relative symlink archived locally under `~/.config/scripts/archive/unmanaged/sway-icc/` with separate manifest; no active vibrance path modified. Initial scoped apply encountered missing destination parent directories and partially applied three indexes; inspected actual state, created the required parents and completed validated deployment before reloading. All 25 implementation targets hash-verified; no managed Sway drift; sway-safe-reload succeeded; zero warnings/failures; seven original windows retained, Sway and VM PIDs unchanged, 1920x1200@165.004 Hz scale 1.35 unchanged. No new service, Foto/ROGTUI change, or physical shortcut injection. Recovery and evidence: ~/.local/state/sway-organize-8vj0a5qe/.

**2026-12-02 live audit:** The primary renderer is the patched Foto fork. Foot is the installed primary terminal. The ordinary clipboard TUI remains separate. Meetingly AI and native ChatGPT executable are absent; the native setup is archived; chatgpt-focus now falls back to the default browser. See [launcher guide](launchers.md).

Architectural standards, window rules, workspace layout, and modular keybindings for Sway (Wayland) on CachyOS.  
Use this document as the single source of truth for window management and display orchestration. For current menu backends, benchmarks, rebuild and rollback, see [Desktop launchers and on-demand menus](launchers.md).

---

## 1. Modular Configuration Architecture (`~/.config/sway/config.d/`)

To ensure token efficiency for AI agents and maintainability for developers, the monolithic 680+ line configuration is structured into logical subcategory files:

| File | Purpose | Lines / Scope |
| :--- | :--- | :--- |
| `00-variables.conf` | Modifiers (`$mod = Mod4`), workspace definitions (`$ws1`–`$ws10`), font, defaults. | Variable declarations |
| `10-display.conf` | `eDP-1` display output mode, 165Hz refresh, cursor theme/size, border styles, theme colors, `apply-vibrance` reload hook. | Display pipeline |
| `20-input.conf` | Keyboard repeat rates, touchpad natural scroll, pointer accel, 3-finger/4-finger gestures. | Input devices |
| `30-window-rules.conf` (index; edit `window-rules/`) | Floating utilities (`bluetui`, `wifui`, `rofi-network`, `me3-manager`, `ds3-randomizer`, `cycles-installer`), Thunar rules, Brave tabbed view, Steam shell focus management, Workspace 4 gaming rules. | Window assignments |
| `40-keybindings.conf` (index; edit `keybindings/`) | Window navigation, workspace switching, scratchpad toggles, launchers (`rofi-network` on `$mod+Mod1+5`, `bluetui` on `$mod+Mod1+2`), current-theme wallpaper cycling (`Win + Shift + W` only), cursor theme/size hotkeys, validated reload on `Win + Shift + R`. Marks system removed 2026-10-18. | Key chords |
| `45-ui-scale.conf` | Output-scale keybindings backed by `ui-scale`; generated runtime state is written to `99-ui-scale.conf`. | Central UI scale controls |
| `50-gaming-mode.conf` | Passthrough gaming mode (`mode "gaming"` via `Alt + Shift + F`), muted shortcuts, game hotkeys. | Gaming isolation |
| `60-autostart.conf` | D-Bus/systemd session imports, daemons (`mako`, `polkit`), night light, wallpaper, game-workspace-daemon. One-shot initialization uses `exec` so ordinary Sway reloads do not restart long-running helpers. | Session bootstrap |
| `70-bar.conf` | Native `swaybar` inclusion and dock/hide state restore. | Status bar |
| `80-theme-colors.conf` | GENERATED by `theme-set` (do not edit). Tabbed windows retain their authored accent as a narrow focus border, but use calm, neutral-blended background surfaces and contrast-checked text for selected/unselected tabs. Generated and live IPC rules match, surviving Sway reloads. | Theme tab/border persistence |
| `99-ui-chrome.conf` | GENERATED by `ui-sync`; scale-adjusted Sway title/tab chrome. | Runtime-generated chrome state |
| `99-ui-scale.conf` | GENERATED by `ui-scale`; persisted runtime output scale. Deliberately not tracked as a fixed chezmoi state. | Runtime-generated scale state |

The root entrypoint (`~/.config/sway/config`) contains:
```ini
include ~/.config/sway/config.d/*.conf
```

---

**Notification startup ordering (2026-11-26):** `60-autostart.conf` runs `ui-sync --quiet` and then `exec mako` in a single shell command. Separate Sway `exec` directives were concurrent, not an ordering guarantee. Mako starts even if synchronization fails. Headless Sway validation and mocked sequencing/failure fallback passed. The new startup command takes effect on the next normal Sway session; no live reload or restart was performed.

## 2. Hardware & Display Pipeline

* **Display Output:** ASUS TUF Gaming F16 built-in display (`eDP-1` in the current 2026-10-31 session; connector names are not assumed permanent).
  * Resolution: `1920x1200` (16:10 aspect ratio).
  * Refresh Rate: approximately `165.004Hz`.
  * Current runtime UI scale: `1.30`.
  * `10-display.conf` owns mode/refresh/adaptive-sync/tearing policy; it deliberately does not hardcode scale.
  * `ui-scale` owns compositor scaling and atomically persists it in generated `99-ui-scale.conf`.
  * `ui-sync` derives scale-aware system chrome and skips writes/reloads when generated content is unchanged. Mako notification/OSD sizing is controlled by the `MAKO_*` values in `~/.config/ui-metrics.conf`; the current compact bases are font 15, padding/margin 8, width 440, and radius 6. With `CHROME_FOLLOW=0` these are divided by output scale, keeping brightness/volume/night-light/general notifications physically compact.
  * Adaptive Sync: `off` on eDP-1/eDP-2 (2026-11-29). Recurrent severe flicker with experimental VRR/render-time settings; fixed 165 Hz is the accepted baseline. Earlier successful short VRR trials are historical.
  * Allow Tearing: `no` on both internal outputs; `max_render_time off` on both. Existing CS2 window-level exceptions cannot override output prohibition. Do not re-enable VRR/tearing or a short render deadline automatically.
* **GPU Strategy:**
  * Machine supports `Integrated`, `Hybrid`, and `AsusMuxDgpu`. **Live hardware/firmware and the connected display are authoritative**; `/etc/supergfxd.conf` can say `AsusMuxDgpu` while the ASUS MUX is still Hybrid. The repaired `gpu-switch` now uses only ASUS's delayed `asusctl` firmware queue for changed attributes, verifies each D-Bus pending value, refuses a missing/short-timeout shutdown handler or active VM/VFIO, and reports failed post-reboot mode requests. Installed `supergfxctl 5.2.7` references an obsolete MUX sysfs path, so it is only a read-only status source, not the setter. The keyboard fzf menu uses J/K/Tab and Enter to queue plus request a reboot; direct mode subcommands queue without reboot. The custom `asus-shutdown.service` stop timeout was restored from 5s to the packaged 45s after a failed switch. The original `gpu` symlink and `gpu-mode` remain unchanged. Procedure, verification, and caveats: `docs/display/gpu/gpu-switcher.md`.
  * Direct dGPU MUX connects RTX 5050 Mobile directly to eDP-1 with hardware vibrance via `nvibrant`.
  * In `Hybrid` or `Integrated` mode, `sway-run` pins the compositor to the Intel iGPU to allow the RTX 5050 Mobile to power-suspend. `WLR_DRM_DEVICES` must never contain `/dev/dri/by-path/...` symlinks directly because PCI bus addresses contain colons (e.g. `pci-0000:00:02.0-card`), and wlroots splits `WLR_DRM_DEVICES` by `:` delimiter. The launcher resolves `readlink -f` to raw device nodes (e.g. `/dev/dri/card1`).
  * Session autostart on TTY1 (`40-login.fish`) runs without replacing the shell (`exec`) on failure, ensuring that a compositor startup exit drops into an interactive fish shell rather than causing rapid agetty restart loops (`start-limit-hit`). In addition, `getty@tty1.service.d/override.conf` enforces `RestartSec=2s`.

---

## 3. 60%-Ergonomic Workspace Layout

Workspaces are mapped directly under the home/upper row of the right hand to eliminate pinky reach:

| Workspace | Switch Focus Chord | Move Container & Follow |
| :--- | :--- | :--- |
| **Workspace 1** | `Win + u` | `Win + Shift + u` |
| **Workspace 2** | `Win + i` | `Win + Shift + i` |
| **Workspace 3** | `Win + o` | `Win + Shift + o` |
| **Workspace 4** | `Win + p` | `Win + Shift + p` |
| **Workspace 5** | `Win + [` | `Win + Shift + {` |
| **Workspace 6** | `Win + ]` | `Win + Shift + }` |
| **Workspaces 1–10** | `Win + 1..0` | `Win + Shift + 1..0` |
| **Toggle WS 2 & 4** | `Win + \`` | Instant switch between Browser (ws2) and Game (ws4) |

---

## 4. Window Navigation & Scratchpad Architecture

* **Vim-Style Focus:** `Win + h` (Left), `Win + j` (Down), `Win + k` (Up), `Win + l` (Right).
* **Move Windows:** `Win + Shift + h/j/k/l`.
* **Splits:** `Win + b` controls the current split orientation; the former `Win + Shift + b` split binding is intentionally removed to avoid accidental nested containers beside the browser launcher.
* **Fullscreen:** `Win + f` (Toggle fullscreen).
* **Tabbed focus navigation (2026-11-29):** `Super+H` and `Super+J` focus left; `Super+K` and `Super+L` focus right. Arrow-key focus and all Shift-modified container movement bindings retain their original directions. Both updated bindings registered through live Sway IPC without a reload; source/live parity and sway-check passed.
* **Floating / Tiling Toggle:** `Alt + Shift + Space` (toggles the floating STATE of the focused window).
* **Focus Layer Toggle:** `Shift + Space` (swaps focus between the foreground floating window and the background tiled/tabbed layer underneath, via toggle-floating-focus).
* **Smart Layout Toggle:** `Win + ;` (`~/.local/bin/smart-layout-toggle`) seamlessly toggles windows between side-by-side tiling (`splith`) and tabbed presentation (`tabbed`) in place. It operates directly on the shared parent container without container-nesting marks or `move to mark` wrapping, and flattens orphaned single-child split wrappers so single-window workspaces (such as Brave on Workspace 2) retain edge-to-edge presentation without container representation chrome (e.g. `H[T[...]]`). The legacy `$mod+Shift+b split h` binding adjacent to `$mod+b` (browser launcher) has been removed to prevent accidental container splitting.
* **Window Graceful Close:** `Win + q` (polite WM_DELETE close).
* **Window Force Kill:** `Win + BackSpace` (SIGKILL via `force-kill-window`).
* **Media Controls (Brave / Spotify & MPRIS):**
  * `Win + Alt + P`: Play / Pause toggle (`~/.local/bin/media-ctl play-pause`), reporting track title and artist via Mako OSD.
  * `Win + Alt + .`: Next Track (`~/.local/bin/media-ctl next`).
  * `Win + Alt + ,`: Previous Track (`~/.local/bin/media-ctl prev`).
  * `Win + Alt + /` or `Win + Alt + Shift + P`: Mute / Unmute Brave audio stream (`~/.local/bin/media-ctl mute`) via PipeWire sink-input toggling.
  The helper is one-shot with no resident process. Backward-compatible wrapper `media-play-pause` delegates to `media-ctl`. The Aura preset bindings remain on `Win + Alt + [` (previous preset) and `Win + Alt + ]` (next preset).
* **Windows:** Caps+Tab starts Nano11 when stopped, reconnects its display when missing, or toggles workspace 5 and the previous Linux workspace. Alt+Shift+W opens the management menu. These are the only Windows keyboard shortcuts; bare CapsLock remains Escape.
* **Current-Theme Wallpapers:** Super+Shift+W is the only wallpaper cycling key. Super+Ctrl+W and Super+Ctrl+Shift+W are unbound. Only distinct cached images owned by the active theme are cycled, under the theme mutation lock; zero/one unique image is a silent no-op. No shared wallpaper pool or synchronous network fetch. Use theme-wallpaper prev/random/fetch explicitly if needed. See docs/theme/wallpaper-library.md.
* **Animated Wallpapers (`oguri`):** For animated GIF backgrounds, `oguri` (`oguri-git`) runs on Wayland layer-shell (`ZWLR_LAYER_SHELL_V1_LAYER_BACKGROUND`). Controlled via `oguri-wallpaper` (`oguri-wallpaper <image>`, `--toggle`, `--stop`, `--status`) and on-demand `oguri.service`. When stopped, Sway's static wallpaper is immediately restored without flickering or compositor restart. See `docs/display/oguri.md`.


### Current Windows shortcut consolidation (2026-11-25)

Only Caps+Tab (start/toggle/reconnect through xremap) and Alt+Shift+W (Sway management menu) remain. Removed three redundant compositor bindings through targeted live unbinds, without reload. Updated canonical and live source, cheatsheet and helper. Live WS5 → WS2 → WS5 passed with QEMU PID unchanged; stopped and missing-display branches passed isolated tests. Physical chord/cold start acceptance pending.

### Launcher entry hygiene (verified 2026-11-10)

The application launcher is **Alt+Space** (Fuzzel), while **Ctrl+Space** opens the Foot scratchpad; those bindings are unchanged. Fuzzel reads visible XDG desktop entries from `~/.local/share/applications` and system application directories, plus a recency ranking file at `~/.cache/fuzzel`. An application uninstall does not necessarily remove a manually created desktop entry.

A targeted audit found two broken **visible** user entries and no broken top-level commands among visible system entries. The removed Vesktop package left behind an unowned `vesktop.desktop` pointing to missing `/usr/bin/vesktop`. Only that desktop file and its one Fuzzel recent-app cache line were deleted, without clearing other launch history. `dot_config/mimeapps.list` was updated so the `discord://` URL scheme opens the installed official Discord application; live MIME preferences for Codex and RAR were retained in chezmoi. btop is still installed, but its desktop entry used uninstalled `alacritty`; `dot_local/share/applications/btop.desktop` now runs `footclient --app-id=btop --title=btop -e btop`, retaining the existing floating Sway `app_id=btop` rule. No Waydroid exports, hidden file-type handlers, other installed applications, packages, or services were removed.

`proton-anger-foot.desktop` is now managed under `dot_local/share/applications/` as well. Its Alt+Space entry and the Alt+G `dot_config/rofi/custom-games.list` entry explicitly pass `--lsfg 2x`, while MangoHud remains disabled and the existing game prefix is unchanged. This is a configuration check, **not a successful in-game LSFG rendering test**. The updated desktop files passed `desktop-file-validate`; `update-desktop-database` refreshed the user applications directory; `xdg-mime query default x-scheme-handler/discord` returns `discord.desktop`. A rollback copy of the affected launcher, MIME, game registry and Fuzzel ranking files is at `~/.local/state/launcher-cleanup-20261110/`. No periodic scan or daemon is added.

### Unified command palette (2026-11-27)

Super+Enter (or Super+Ctrl+Space) invokes `system-palette`, a one-shot themed Foto menu (Fuzzel fallback; historically Rofi) with 25 fixed actions (including NVIDIA GPU features/profile status) covering appearance, development, power, audio, networking, gaming, packages and recovery. Existing launchers remain independent. Uses argv dispatch, never evaluates typed text as a shell command. Managed binding in 40-keybindings.conf; live binding registered by IPC without compositor reload. Sway validation and mocked selection dispatch passed.

### Alt+Space application launcher

Alt+Space uses native patched Foto --desktop through the argument-free fuzzel compatibility wrapper. Compact ten-row layout, literal name/generic filtering, PNG and SVG previews on narrow results, animated selection and wrapping Tab navigation. ui-sync owns generated scale metrics; no new theme owner or Sway binding. Explicit fuzzel --legacy-app retains the checksum-gated Fuzzel fallback. See [launchers.md](launchers.md) for build and filtering details.

### Bookmarks & Web Favorites Menu (Alt+U / Alt+B / Alt+Shift+B)

rofi-favorites opens the patched Foto split-pane bookmark picker by default, with local SVG icons and large selected logo. The existing favorites.list, direct URL/Google fallback, browser dispatch and workspace 2 routing remain. rofi-websearch (Alt+S / Super+/) instead uses the Fuzzel engine-first workflow. Explicit fallback options are documented in [launchers.md](launchers.md).

### Video Players & Media (`mpv`, `vlc`, `celluloid`, `totem`, `amberol`)

Media players open **tiled in tabbed view** (`floating disable, layout tabbed, focus`) on the active workspace. To prevent dropdown scratchpads (`scratch-term` via `Ctrl+Space`) from hovering over and obscuring the tabbed player when `mpv` is launched from the terminal, `~/.config/fish/functions/mpv.fish` automatically dismisses `scratch-term` into the scratchpad upon launch, immediately revealing the tabbed video surface. `mpv`, `vlc`, and `celluloid` are also protected in `~/.local/bin/scratch-utility-toggle` so `Win+Shift+-` cannot park active video playback into the utility queue.

### ChatGPT Window Rules & Scratchpad Protection

Native ChatGPT Wayland/Electron windows (`app_id="chatgpt"`) are not pinned to a static workspace, but open dynamically on whichever workspace they are launched from with `border pixel 2` and `floating disable` (preventing CSD borderless floating artifacts). ChatGPT is protected in `PROTECTED` within `~/.local/bin/scratch-utility-toggle` to prevent accidental scratchpad banishment. Summoning via `~/.local/bin/chatgpt-focus` (`Win+Alt+g`) discovers running instances and summons them to the current active workspace (`move to workspace current, focus`), or launches a new instance on demand.

### Media playback, browser audio streams, and MPRIS controls (verified 2026-11-13)

Global media controls and browser stream management are handled through the unified one-shot helper `~/.local/bin/media-ctl` (with backward-compatible alias `~/.local/bin/media-play-pause`):

* **Keybindings (60% ANSI ergonomics):**
  * `Win + Alt + P`: Play / Pause toggle (`media-ctl play-pause`). Queries MPRIS players targeting `brave,spotify` first, with global fallback. Displays a lightweight Mako OSD with track title and artist.
  * `Win + Alt + .`: Next Track (`media-ctl next`). Sends skip-forward and updates track OSD.
  * `Win + Alt + ,`: Previous Track (`media-ctl prev`). Sends skip-backward and updates track OSD.
  * `Win + Alt + /` or `Win + Alt + Shift + P`: Targeted stream mute/unmute (`media-ctl mute`). Queries PipeWire for all active sink-inputs matching `application.name = "Brave"` and toggles their mute state atomically without stopping track playback.

* **Browser Audio & PipeWire Architecture:**
  * Chromium/Brave registers all audio streams under generic process metadata (`application.name = "Brave"`, `media.name = "Playback"`) without exposing individual tab URLs or site domains to PipeWire. Consequently, stream muting silences the entire browser audio pipeline.
  * MPRIS controls (`playerctl`) interact with the browser's active HTML5 Media Session. Standard transport methods (`PlayPause`, `Next`, `Previous`, `Stop`) are supported. `LoopStatus` and `Shuffle` are omitted by Chromium for web tabs.
  * When a Bluetooth audio sink (such as `Boult BassBox`, `bluez_output.*`) connects, WirePlumber automatically switches the default audio sink to Bluetooth. Active browser streams follow the default sink. To redirect audio back to internal laptop speakers without disconnecting Bluetooth, set `pactl set-default-sink alsa_output.pci-0000_00_1f.3.analog-stereo`.

* **Web Apps (PWAs) & Window Merging:**
  * Websites installed as PWAs (e.g. Spotify Web App) run as standalone top-level Wayland windows without a browser tab bar.
  * Sway can group them into compositor-managed tabs via `smart-layout-toggle` (`Win + ;`).
  * To merge a standalone PWA window back into an internal tab within the main Brave browser window, use the window menu (three dots in the top-right header) and select **Open in Brave**. Alternatively, the browser extension *Window Merger* maps tab consolidation to an in-browser keybinding (e.g. `Alt + Shift + M`).

### Utility TUI Windows

The compact hardware/network TUIs use dedicated Foot client overrides instead of inheriting the global terminal font: `wifui` and `bluetui` use 15pt Iosevka Mono in centered 900x600 floats; `rogtui` uses the same 15pt override in a centered 900x680 float. This keeps utility panels readable at the current output scale without changing `foot.ini` globally.

### Scratchpads (`~/.local/bin/scratch-toggle`)
Canonical dimensions: `1700x1050` base geometry, centered on display. On scaled Wayland outputs (such as 1.30x on 1920x1200), `scratch-toggle` caps window dimensions to `SCRATCH_SCALE_PCT` (default 90%, producing 1328x830 logical pixels) to ensure full horizontal width for multi-column terminal applications (such as btop memory and disks meters) while remaining centered. Windows are **lazy-loaded on demand** on initial hotkey press to eliminate idle RAM waste:
1. **Terminal Scratchpad:** `Alt + \`` or `Ctrl + Space`. Its dedicated Foot override is 16 pt, slightly smaller than the global terminal so the scratch window fits more output without changing other terminals.
2. **Notes Scratchpad:** `Win + n` (Spawns/toggles Neovim on `~/notes.md`).
3. **Spotify Scratchpad:** `Win + m` (Spawns/toggles Spotify window).
4. **Video Player (mpv):** `Win + -` or `Win + _` (1280x720 floating scratchpad).
5. **ChatGPT Local Coder Monitor Scratchpad:** `Win + Alt + D` (1500x950 floating monitor streaming live ChatGPT tool-call activity, 15 pt font).

**Workspace Guard Rules:**
Scratchpad triggers are blocked strictly on **Workspace 4 (Gaming)**, or while a game window is focused (`steam_app_*`, `cs2`, `gamescope`, `eldenring`, `steam_proton`, `farcry3`, `gtaiv`). Scratchpads are permitted on all other workspaces (including Workspace 5 - Windows/Looking Glass, Workspace 3 - Steam, Workspace 1, Workspace 2, and empty workspaces when no window behind it is open).

### Session save/restore

**Deployed phase 06 source hardening (2026-12-02):** session saves are serialized,
validate the candidate and defer the Steam marker until successful save.
Restore rejects malformed entries and workspace identifiers before using
fallback snapshots. The event-driven game daemon handles truncated IPC
frames and uniquely discovers a same-user socket; the status bar uses a
private temporary FIFO directory. Live commands match the source and the
existing running processes were preserved; full session restoration and
new daemon behavior after relaunch remain untested. Sway config and live
output validation passed. See [script consolidation](script-consolidation.md).

`~/.local/bin/sway-session-save` and `sway-session-restore` are one-shot helpers; there is no resident session daemon. Startup restore is launched once from `60-autostart.conf`, while the enabled `sway-session-save.service` saves on user-manager shutdown and the powermenu saves before explicit logout/reboot/shutdown.

**Clean shell restoration and daemonless architecture (verified 2026-11-21):**
- All terminal windows restore strictly as clean, interactive Fish shells (`footclient -D <cwd>`) on their assigned workspaces. Saved sessions normalize terminals to `footclient` and never record or automatically relaunch CLI agents, conversations, or subshell tools (AGY, Codex, OpenCode, Claude, Gemini, Neovim, etc.). When the user manually opens or types `agy`, `codex`, or `opencode`, the tool starts interactively with existing authentication and history preserved.
- Foot client/server cwd handling: because all Foot surfaces share the server PID, working directories are recovered through a multi-tier pipeline:
  1. Fish/Pure window title parsing (`<cwd> - fish` or `<cwd>: <cmd> - <subcmd>`), with full support for paths containing spaces and `~` expansions.
  2. Process-tree descendant inspection (`find_foot_child_cwd`) under the Foot server PID for applications that override the window title (such as `btop`, `top`, or `nvim`).
  3. Safe fallback to `$HOME` if the directory does not exist or if the server reported root `/`.
- Self-healing snapshot loading: `sway-session-restore` automatically falls back to `session.json.prev`, then historical backups under `~/.config/sway/session/backups/`, if `session.json` is missing or corrupted.
- Cold-boot fallback: only runs when no valid session snapshot exists anywhere. When a valid snapshot is restored, intentionally closed applications are never resurrected.
- Focus restoration: snapshots record `focused_workspace` so restore returns focus directly to the user's active workspace.
- Duplicate prevention: real Foot windows are counted so multi-instance terminals are preserved without surplus tabs, and single-instance applications (such as Brave) are never duplicated.

**Authentication and GNOME Keyring resolution (verified 2026-11-21):**
- TTY1 autologin (`agetty --autologin onyx`) does not provide a password to PAM, leaving GNOME Keyring's `login.keyring` locked at boot.
- The recurring startup popup ("The login keyring did not get unlocked") was traced to `sway-session-restore` previously restoring `footclient agy` at boot, which queried Secret Service before the user logged in. By eliminating CLI auto-start at boot and because Brave uses `--password-store=basic`, no application queries Secret Service on startup, completely eliminating the startup prompt.
- For manual launches, `/home/onyx/.local/bin/agy` sets `antigravity-keyring-unavailable` when the keyring is locked, enabling AGY's composite token storage to load its valid file-based OAuth token (`~/.gemini/antigravity-cli/antigravity-oauth-token`) directly without blocking or prompting, preserving `login.keyring` encryption without weakness.
- **Concord-specific correction (2026-11-21):** The prior agent-added `~/.local/bin/concord` preflight still forced a GNOME unlock dialog on every locked-keyring session, so it was removed (live and chezmoi). Concord 2.7.1 now explicitly uses `credentials.store = "plain"` in `dot_config/concord/config.toml`, avoiding Secret Service on Concord startup while preserving passwordless TTY1 login and existing shortcuts. **Concord's Discord token will be saved unencrypted** under user-only `~/.local/state/concord` (`0700` parent, `0600` file). The original encrypted keyring remains intact; no password or token was exposed/migrated. One-time new Discord login may be needed, and this doesn't prevent other apps from requesting the locked GNOME keyring. See `docs/system/authentication/concord-keyring.md`.

Night-light session capture and restore read the applied `wl-gammarelay` D-Bus `Temperature` (`q` Kelvin), not whether a `wlsunset` process exists. Below 6500 K is enabled; 6500 K is off. If D-Bus is unavailable, the helpers fall back to `~/.config/nightlight_state` (`on`/`off`); unrecognizable state is left unchanged on restore. The gamma relay remains active even when night light is off because it also serves brightness controls. **Current 2026-11-10:** Night-light toggles and 100 K adjustments use the **original instant** `wl-gammarelay` D-Bus updates; the temporary ~280 ms ramp was removed. Brightness and PipeWire volume were also restored to their original one-step controls. No extra gamma daemon, compositor fade or new service was introduced. See `docs/archive/system/interactive-control-smoothing.md` for the rollback record.

`session.json` is replaced atomically only after the new snapshot has been fsynced. A validated current snapshot is atomically copied to `session.json.prev` and to a bounded history of the last 8 known-good snapshots under `~/.config/sway/session/backups/`; invalid snapshots are never promoted into backup slots. Runtime session files remain outside chezmoi. Detailed operation and recovery commands are in `~/.config/sway/SESSION.md` (source: `dot_config/sway/SESSION.md`).

### Cursor Controls (`toggle-cursor-theme` & `adjust-cursor-size`)

Verified 2026-12-01: user requested reverting the retro cursor experiment. Original Phinger Gruvbox Material Dark/Light assets restored byte-for-byte from backup. Active default is `phinger-cursors-gruvbox-material` at 24px. All newly installed Hackneyed, Retrosmart (including muted), and ModernXP variants are outside active icon search paths in `~/.local/state/cursor-backup-20261201/`.

- **Alt+Shift+C** toggles the original Gruvbox dark/light pair. Original `toggle-cursor-theme`, `adjust-cursor-size`, and `ensure-xcursor-fallbacks` helpers restored from the pre-experiment copies; experimental selection menu removed.
- **Alt+Shift+= / Alt+Shift+-** step through the native Phinger size ladder: 24, 32, 48, 64, 96, 128px. Use `adjust-cursor-size` without arguments or `toggle-cursor-theme status` to inspect settings.
- At rollback, Sway, GTK, GSettings, Xresources, session environment and both default cursor links were synchronized to Gruvbox Dark at 24px. Existing applications may retain cached cursor images until reopened.
- The optional original Phinger-only `build-cursor-sizes` helper is unchanged. No service, compositor restart or palette change was made.

---

## 5. Steam Routing (Workspace 3) & Gaming Isolation (Workspace 4)

### Steam Shell & Bootstrapper Routing (Workspace 3)
* **Main Client:** `class="steam"`, `instance="steamwebhelper"` assigns strictly to Workspace 3 with tiling enabled (`floating disable`).
* **Bootstrapper & Self-Updater Dialogs:** Steam's initial updater windows (`Updating Steam...`, `Steam - Self Updater`, `Extracting package...`, `Downloading update...`) map via Xwayland before `WM_CLASS` is populated by the client. Targeted title-based criteria route these windows directly to Workspace 3 as centered floats (`move to workspace number $ws3, floating enable, move position center`), preventing them from appearing on active desktop workspaces.
* **Steam Popups & Dialogs:** Settings, properties, non-steam game dialogs, Friends list, chat windows, and Steam Guard dialogs route to Workspace 3 with custom floating geometry.

### Gaming Rules & Isolation (Workspace 4)

**NumLock startup (2026-11-27):** Sway input type:keyboard sets xkb_numlock enabled in 20-input.conf, including the xremap virtual keyboard. Source/live configuration parity and Sway validation passed; actual lock state after next login is not yet tested. No session reload, key remap, or new service.

**Primary output frame scheduling trial (2026-11-27):** User requested deployment of additional presentation optimizations. Set max_render_time 3 on eDP-1 in 10-display.conf and live IPC; eDP-2 remains off because that connector path is untested. Source/live parity, sway-check (0 errors/warnings), and exact IPC state comparison passed; VRR, tearing policy, mode and scale unchanged. No recent GPU errors or lifecycle findings. This is a reversible experiment, not a measured latency improvement. Direct scanout is automatically selected when eligible and is not explicitly disabled; hardware cursor usage remains unconfirmed. No app-level frame callback delay, new service, or compositor restart. Restore max_render_time off in both canonical source and runtime if missed frames or artifacts occur. Backup: ~/.local/state/sway-render-budget.GPfaV9/10-display.conf. Earlier off recommendations below are historical.

**Primary-session hardware cursor trial (2026-11-27):** At user request, deployed hardware-cursor preference in the real `sway-run` startup path, not just the isolated test harness. Removed the global WLR_NO_HARDWARE_CURSORS=1 from environment.d/30-cursor.conf and its D-Bus/systemd import in 60-autostart.conf. The launcher explicitly unsets the inherited flag unless SWAY_SOFTWARE_CURSOR=1 or ~/.config/sway/force-software-cursor exists. Current running compositor still forces software cursors; the user manager also retains its older generated value despite unset-environment, so restart/reboot is needed to activate the new policy. New kernel 7.3.6-3 is installed; 7.3.6-1 remains running. Hardware cursor stability, actual cursor plane use and direct scanout are pending post-reboot verification. Direct scanout is not explicitly disabled by the primary configuration. Keep Vulkan, native-resolution game presentation, VRR on and tearing off. A live eDP-1 max_render_time 3 ms request was accepted with VRR unchanged and no recent GPU errors; restored off after a brief test because no latency/frame-drop benefit has been demonstrated. No extra service, driver flag, compositor reload or forced reboot. Three cursor-policy fixture cases, source/live parity and Sway validation passed. Recovery from a text VT if cursor problems recur: `touch ~/.config/sway/force-software-cursor`, then restart the session or reboot; remove the marker to retry hardware cursors. Backup: ~/.local/state/hardware-cursor-esdb19pb.

**Post-reboot verification (2026-11-27):** Kernel 7.3.6-3-cachyos now running; NVIDIA 620.73.04, Sway Vulkan and direct dGPU mode verified. Forced software-cursor flag absent from both compositor and user-manager environments. NVIDIA DRM plane 195 is the cursor plane for the active primary plane 65; eight samples after successful relative pointer motion showed only primary plane 65 active. Hardware cursor preference is applied, but actual hardware cursor usage is not demonstrated; possible fallback or client cursor visibility requires investigation. No direct-scanout improvement claimed. No NVIDIA Xid, modeset, API mismatch or flip errors found in boot journal. VRR on, tearing off, scale 1.35 and render budget off preserved. Source/live parity, Sway checks and residency audit passed. No additional graphics changes.

**Graphics A/B test harness (2026-11-27):** `sway-graphics-test hardware|software vulkan|gles2` is an opt-in physical-VT test launcher using standalone `~/.config/sway/testing/graphics-test.conf`; it never includes normal session autostart, refuses launch inside the active graphical session or a remote shell, checks active logind session and NVIDIA internal-panel ownership, and writes debug logs to `~/.local/state/sway-graphics-test/`. This harness originally made no default renderer/cursor changes; the later primary-session trial above is independent. After saving work and booting the newly installed kernel, switch to a separate text VT (Ctrl+Alt+F2), log in, and run hardware vulkan first. Super+Enter opens a bounded Wayland Vulkan cube; Super+Shift+Enter opens an X11 cube; Super+F toggles fullscreen; Super+1/2/3 select render budgets in milliseconds, Super+4 restores off; Super+Q closes the test window and Super+Shift+E exits the test compositor. Return to primary VT with Ctrl+Alt+F1. Compare with software vulkan; only then consider hardware gles2. Switching VT temporarily suspends the primary compositor's physical display access; do not test while important games or other display-sensitive work is running. Test config syntax, source/live parity and remote-launch refusal verified; actual second DRM session and hardware cursor not yet tested.

Earlier and still-running-session evidence: Sway Vulkan forces software cursors (WLR_NO_HARDWARE_CURSORS=1); installed wlroots contains explicit software-cursor direct-scanout rejection logging. NVIDIA exposes primary and cursor planes, but the active desktop used only its primary plane. Brief fullscreen native-resolution vkcube test at scale 1 with current software-cursor policy and with idle cursor hidden showed compositor-owned non-imported KMS framebuffers in sampled states; no positive direct-scanout evidence. Restored original workspace, scale 1.35, cursor timeout 0 and unchanged VRR-on/tearing-off/render-time-off. CPU compilation and package-update activity preclude meaningful comparative frame timing. Current loaded NVIDIA 620.73.04 matches installed packages; kernel upgrade installed 7.3.6-3 while still running 7.3.6-1, so repeat tests after reboot. No new services. Debug log search: `grep -Ei 'direct scan-out|software cursor|cursor plane|failed' ~/.local/state/sway-graphics-test/*.log`. Native fullscreen alone is not proof of scanout. SwayFX is not adopted: effects-oriented renderer fork, no measured benefit here.

**Steam native-resolution handling (2026-11-29):** Existing event-driven game-workspace-daemon now detects Steam game windows by exact `steam_app_<id>` or BF4 executable identifiers on workspace 4, temporarily acquires the existing game-display scale lock, sets that output to 1, and restores the previous scale after the last matching window closes if the persisted desktop scale and runtime scale still match ownership. Steam client, EA App, ordinary desktop windows and existing launcher-owned transactions are excluded. No additional daemon or polling. Optional `~/.local/bin/steam-native-scale %command%` applies the shared transaction before a game enumerates display modes, useful if window-map timing is too late; leaves command and arguments untouched. Mock detection, multiple-window, lock contention and manual scale ownership tests passed. Live wrapper IPC verified 1 -> 1.35 with 1920x1200@165.004 Hz and adaptive sync unchanged. Existing daemon replaced in place; no compositor reload. Actual BF4 resolution enumeration and automatic window lifecycle still need user verification.

**Native game display transaction (2026-11-27):** Generic Proton and Elden Ring launchers share game-display.sh to scope scale-1 bypass to workspace 4 output (or focused/sole active fallback), prevent overlapping cooperating sessions and restore only unchanged owned scale. No persisted scale writes, polling or compositor restart. Protected CS2 launcher unchanged. Vulkan renderer, VRR-on/tearing-off and max_render_time off remain the accepted baseline; hardware cursor preference is a pending startup trial with an explicit software fallback; direct scanout and lower render-time settings require actual game testing, not assumed gains.

All game processes and launchers are strictly confined to **Workspace 4**:
* Classes: `^steam_app_.*$`, `cs2`, `gamescope`, `eldenring`, `steam_proton`, `gtaiv`, `dyinglight`.
* Flags applied: `fullscreen enable`, `shortcuts_inhibitor enable`, `inhibit_idle focus`. Output-level `allow_tearing no` blocks asynchronous presentation on internal outputs, including CS2 / Steam app 730 despite their retained window-level exception rules.
* Game Launchers: Rockstar, Social Club, etc., move to Workspace 4 and float centered without stealing input focus (`no_focus`).
* **Gaming Mode (`Alt + Shift + F`):** Mutes all desktop hotkeys, passing input directly to the game. Workspace switching, hardware controls and emergency OBS shortcuts remain active; Super+Shift+S is unbound in gaming mode. Switching away from ws4 automatically returns to default desktop mode.
* **OBS Studio Shortcuts (`Alt + Shift + R` / `Alt + Shift + X`):** Controlled via `~/.local/bin/obs-record` using built-in OBS WebSocket v5 on `127.0.0.1:4455`. `Alt + Shift + R` starts recording (launching OBS if closed, or issuing `StartRecord` if open). `Alt + Shift + X` stops recording cleanly via `StopRecord` and notifies the user with the saved filename; if OBS is not running, it exits cleanly without spawning an unwanted duplicate instance dialog.


---

## 6. Pre-Completion Validation & Verification

Before modifying or reloading Sway configurations:
1. Run the read-only health check: `sway-check`.
2. For direct syntax validation, use `env WLR_BACKENDS=headless WLR_RENDERER=pixman sway -C -c ~/.config/sway/config` so a remote shell does not try to acquire Sway's active DRM/logind seat.
3. Reload through `sway-safe-reload`, which validates first and refuses to replace the working runtime configuration if validation fails.
4. `Win + Shift + R` is bound to `sway-safe-reload`; avoid raw `swaymsg reload` in normal maintenance workflows.

`sway-check` verifies syntax, generated UI scale/chrome state, the live output mode and scale, current binding mode, critical helper executables, and stale `ui-scale` temporary files. It is read-only. Both it and `sway-safe-reload` use headless/pixman validation so remote shells do not compete with the active DRM seat. When `SWAYSOCK` is unset, they discover a Sway IPC socket only if exactly one socket exists for the current UID under `XDG_RUNTIME_DIR` (otherwise normal IPC failure/warning remains); validation must pass before the reload helper sends any IPC reload request.

When staged Sway/UI source changes are committed from the live chezmoi repository, `scripts/git-hooks/pre-commit` runs this validation path and refreshes the auto-managed live Sway snapshot in `docs/system/SYSTEM_CONTEXT.md`. This keeps cross-agent current-state context synchronized without a resident watcher or background daemon.

---

## 7. System Diagnostics & Architectural Audit (`sway-diagnostics`)

A dedicated, non-invasive system diagnostics auditor is installed at `~/.local/bin/sway-diagnostics` (managed in chezmoi).

### Execution
```bash
sway-diagnostics          # Standard formatted table with ANSI status highlighting
sway-diagnostics -q       # Quiet exit-code mode (0 = healthy, 1 = required component failed)
sway-diagnostics --json   # Machine-readable JSON output for integrations
```

### Architectural Classification
* **REQUIRED CORE:** Sway Compositor (`swaymsg`, syntax validation), Wayland Socket integrity, and `xremap` key remapper.
* **DISPLAY & GPU:** `supergfxctl` mode, NVIDIA driver health/temperature/wattage, focused output mode/165Hz/tearing/scale filter, and hardware vibrance backend (`nvibrant` / `ctm-test`).
* **RESIDENT SERVICES:** Persistent infrastructure only: PipeWire, WirePlumber, XDG Portals (`portal` + `wlr`), `mako`, and `cliphist` (with live `wl-paste` watcher verification).
* **OPTIONAL DESKTOP LAYERS:** Terminal (Foot), File Manager (Thunar), Visualizer (Cava), Theme Engine (`theme-set`), and active wallpaper.
* **GAMING STACK:** CS2 launcher, Legendary, Proton runtimes, process niceness scheduler (`ananicy-cpp` vs `gamemoded` isolation), and protected MangoHud configuration.
* **HEALTH & STORAGE:** Failed system/user systemd units count and Btrfs root filesystem capacity/metadata status.

---

## 8. Idle Management, Screen Locking & Hardware Wakeup

Idle sequencing is managed by `swayidle` in [`~/.config/sway/config.d/60-autostart.conf`](file:///home/onyx/.config/sway/config.d/60-autostart.conf):
* **300s (5m):** Session locked via `swaylock -f -c 000000`.
* **600s (10m):** Output display DPMS disabled (`output * dpms off`).
* **Deep Idle / Suspend:** Hardware low-power sleep (`s2idle`) managed by systemd.

For full architectural breakdown of why only the USB mouse wakes the machine from `s2idle` while the internal keyboard and Bluetooth keyboard remain dormant, refer to [`swayidle-locking-wakeup.md`](swayidle-locking-wakeup.md).

---

## 9. Window Floating & Dialog Management Rules

**Workspace 2 Brave floating-state recovery, 2026-11-11:** The user reported that the main `brave-origin` window occupied almost the entire display while floating over other tabs. Fresh Sway IPC showed window ID **264**, `app_id=brave-origin`, on workspace 2 at `{x:17,y:-4,width:1480,height:927}`, with `floating=user_on` and **no tiled children**. This was an already-mapped window; Sway evaluates its `for_window ... floating disable` rules **only on map**, so those rules did not retroactively convert the existing float. The original action responsible for the manual floating state could not be recovered from the current tree.

Applied **only** `[con_id=264] floating disable` through live Sway IPC, without restarting Brave. Verification: the same ID **264** is now `floating=auto_off`, occupies the full workspace rectangle `{x:0,y:0,width:1476,height:923}` as a child of existing `layout=tabbed` container ID 427; workspace 2 has no floating nodes. The source and live window rules already match and retain `floating disable` on new browser maps; `00-variables.conf` retains `tiling_drag disable`, blocking Sway's ordinary tiling-to-float mouse drag, and `Alt+Shift+Space` invokes `toggle-floating-strict` (verified browser dry run chooses `retile`, not `toggle`). Real browser dialogs are still allowed to float. `sway-check` reported 0 failures/0 warnings; no config reload, daemon, browser relaunch, screen-scale change or extra process was needed. **Limitation:** Sway does not reapply `for_window` rules to existing windows following arbitrary external `swaymsg floating enable` commands; an absolute invariant against such out-of-band actions would require an event watcher, intentionally not added under the no-resident-service policy. `Win+Shift+Space` is the existing explicit retile escape hatch.

Workstation window assignment policy in [`30-window-rules.conf`](file:///home/onyx/.config/sway/config.d/30-window-rules.conf) enforces clean boundaries between persistent tiled productivity applications (e.g., Brave on Workspace 2, Neovim/terminals on Workspace 1) and transient utilities:

- **Yazi shortcut:** `Super+Shift+E` opens `yazi` in a new, normally tiled Foot client (`--app-id=yazi`, working directory `$HOME`, current Foot theme colors). It is on demand and introduces no background service.
- **Thunar Window & Dialog Invariant:** Standard Thunar windows (`app_id="(?i)^thunar$"`) open tiled into the default tabbed layout, taking the full workspace screen without floating over underlying applications. Bound to `$mod+e` (`thunar ~`).
- **Dialog & Archiver Isolation:** Child dialogs and transient prompts (PeaZip archive extraction, Thunar rename, properties, preferences, file operations, and progress dialogs) inherit explicit `floating enable, move position center` rules so progress bars and confirmation prompts remain compact floating overlays above the tiled window.
- **Managed Utility Scratchpad Queue:** `~/.local/bin/scratch-utility-toggle` parks multiple utility/progress windows (PeaZip, transfer dialogs, downloaders) without terminating their work. Only explicitly parked windows receive an ownership mark `__utility_queue_<con_id>`; the helper never adopts unrelated Sway scratchpad windows. It records an ordered, stale-pruned queue at `~/.local/state/scratch/utility-queue.json` with a short `flock` transaction and has no resident daemon. Only one queued overlay is displayed at a time; a focused parked window can be hidden again.
  - `Win + -` hides the focused eligible utility (or top eligible floating utility), otherwise restores the **last viewed** parked window.
  - `Win + Shift + -` / `Win + _` parks the focused eligible window explicitly, including eligible tiled utilities.
  - `Win + Ctrl + -` cycles to the next parked window, parking the currently visible managed one.
  - `Win + Ctrl + Shift + -` opens a Foto selector of currently managed windows for direct selection. `Win + Alt + -` is unchanged and still decreases global UI scale.
- **Scratchpad and Workspace Immunity:** `Ctrl+Space` (`scratch-term`), `Win+n` (Neovim notes), all other dedicated scratchpads, Foot terminals, Neovim/editor windows, and primary browsers are excluded. Browser assignment and tiling on Workspace 2 remain authoritative in `30-window-rules.conf`: neither utility hotkey moves Brave out of Workspace 2. The utility helper does not remove a foreign scratchpad entry even if the foreign window looks like a progress dialog.
- **Browser Workspace Assignment & Focus:** Primary browsers (`brave-origin`, `brave`, `firefox`, etc.) are assigned to Workspace 2 in `30-window-rules.conf` with `move to workspace number $ws2, floating disable, border pixel 2, layout tabbed, focus`. Additionally, `~/.local/bin/brave-origin` activates the running browser surface via Sway IPC (`swaymsg '[app_id="(?i)^brave(-origin|-browser)?$"] focus'`) on both fresh and subsequent launches. This prevents Chromium's single-instance background IPC from silently opening tabs on Workspace 2 while leaving the user on another workspace.
- **Presentation-mode output policy:** Meetingly AI is removed from the checked Linux environment. The retained wl-mirror window rule is tiled and borderless; meet-* helpers remain available for ordinary presentation use. No live presentation launch was tested.
- **Waydroid Tabbed Window Policy:** Waydroid container surfaces and individual Android application windows (`app_id="(?i)^waydroid.*"` and `class="(?i)^waydroid.*"`) are assigned `fullscreen disable, floating disable, layout tabbed, focus`. This keeps Android occupying the container space as a tab in the workspace's tabbed layout (allowing seamless tab navigation with the Sway tab bar visible) while strictly preventing side-by-side split tiling.
- **Global Floating Decor:** All floating windows inherit `border pixel 2` for crisp visibility against varied wallpapers.

---

## 10. ChatGPT access

The native ChatGPT application is absent. Super+Alt+G retains native-window focus if available and otherwise opens ChatGPT in the default browser. See [retired native-app setup](../../archive/system/chatgpt-native-history.md).

**Reader and input status (2026-11-29):** Removed obsolete Zathura window rules from managed source and installed config; no compositor reload. PdfCraft remains desktop PDF default. Win+J/K duplicate H/L focus in tabbed layout; Ctrl+Alt+J/K focused-window wheel upgrade accepted by user (see xremap.md). At reader cleanup, live eDP-1 was VRR disabled, max_render_time off and tearing disabled; the saved mismatch was subsequently resolved by the fixed-refresh policy below.

**Stable display policy (2026-11-29):** Both internal connector configs now use adaptive_sync off, allow_tearing no, max_render_time off. Live eDP-1 already matched; no reload or renderer/driver change. 1920x1200@165.004 Hz and scale 1.35 preserved. Generic Proton pacing presets no longer automatically request VRR; explicit NONSTEAM_VRR=on or auto remains available only for deliberate experiments. Sway manual documents hardware-dependent adaptive-sync flicker and missed frames with too-short render budgets (https://manpages.opensuse.org/Tumbleweed/sway/sway-output.5.en.html). Similar NVIDIA Linux reports exist (https://forums.developer.nvidia.com/t/linux-wayland-intermittent-black-frames-on-display-with-vrr-enabled-rtx-4090-driver-595-71-05/369187); no exact driver/panel defect proven. Source/live parity, sway-check zero errors/warnings, three default-off preset dry runs and explicit-on dry run passed. Earlier VRR-on and 3 ms recommendations are superseded. Backup: ~/.local/state/display-stable.4wW80S/.

### Power menu cancellation (2026-11-30)

Super+Escape invokes powermenu. The deployed Fuzzel menu previously ignored its exit status, and unset Rofi fallback glyph variables expanded to empty strings, causing Escape to dispatch Lock. Canonical source synchronized from the existing live Fuzzel implementation, retaining its five-row layout, icons, prompt and order. Both frontends now require successful nonempty exact selection; Enter/keypad Enter accept, Tab navigates in Fuzzel, alternative execution shortcuts and mouse acceptance disabled locally. Fuzzel configuration check, Bash syntax, 22 isolated mocked dispatch tests covering both frontends, and source/live parity passed. No real power/session/lock action executed during testing. Actual interactive Escape/Enter behavior awaits user acceptance. Backup: ~/.local/state/powermenu-cancel.tOOith.

### Fuzzel PNG selected-app previews (2026-11-30)

The installed Fuzzel 1.15.0 only renders the large selected-app preview when the resolved icon is SVG (render.c). PNG icons therefore showed only their row icon even with image-size-ratio=0.58. Built a local native patch using the checksum-pinned Debian repacked 1.15.0 source and tllist 1.1.0, existing Cairo/libpng/resvg/pixman/Wayland libraries, temporary uv Meson/Ninja, and two build workers. The patch uses a separately cached PNG preview, resolves higher-resolution named icons on demand, and preserves aspect ratio and existing SVG/row rendering. No desktop entries or icon files changed. The managed fuzzel wrapper selects ~/.local/libexec/fuzzel-preview/fuzzel (284 KiB) only for argument-free Alt+Space, checking the stock binary SHA-256; other invocations and mismatched stock builds use /usr/bin/fuzzel. Rebuild procedure and patch: ~/.local/src/fuzzel-preview/. Real compositor render comparison with launches disabled: Battlefield 4, WhatsApp Web and Aurora Store had empty preview regions on stock and populated previews on patched; GOverlay SVG pixel coverage unchanged. Config, linked-library resolution, checksum and source/live parity passed. No new system packages, daemon, reload or launcher layout changes. Build attempts initially lacked scdoc and had a temporary Python path; resolved without installing system packages. User visual acceptance remains pending. Backup and source/build receipt: ~/.local/state/fuzzel-png-preview.HThNMs.

### Fuzzel name-based filtering (2026-11-30)

Set fields=name,generic in the managed Fuzzel config so generated Waydroid desktop IDs no longer cause every Android app to match Waydroid. Human-readable names and generic names remain searchable; filename-only matches intentionally removed. Both stock and patched Fuzzel config validation passed, targeted apply and rendered source/live parity verified. Metadata audit: four named Waydroid actions match; 18 individual Android apps excluded from this query. No app entries, previews, geometry or services changed. Interactive filtering awaits user verification. Backup: ~/.local/state/fuzzel-fields.cPrCXT.



**Compact readable native swaybar and search regression (2026-11-30):** Retained existing swaybar and status generator, workspace numbering, bottom position and Alt+0. Base BAR_FONT 10->14 in ui-metrics.conf, current scale 1.35 yields live 10pt (previous 7pt). Template and generated swaybar config use workspace_min_width 24, status_padding 2, status_edge_padding 8; theme colors unchanged. Applied only bar IPC settings, no compositor reload. Native toggle-bar serializes with flock, reads actual bar mode and persists both existing state files only after successful IPC; legacy X11 branch retained. Existing bar starts hidden; live toggle test restored invisible and both state files false. No new service or bar process. Search: shared native menu_search.py ranks exact names, prefixes, contiguous matches then metadata; fuzzy abbreviation fallback only if no literal result. Empty input preserves existing order. GTK bookmark and theme pickers use shared ranking; Reddit no longer matches ASUS by scattered letters. Rofi general/explicit search settings now use normal token matching rather than fuzzy; existing no-sort ordering preserved for action menus. Fuzzel uses exact contiguous matching, sorted results, existing name/generic fields and PNG preview unchanged. Both stock and patched Fuzzel returned Reddit alone, 15 Rofi layout filter tests returned Reddit alone (legacy theme picker tested with its real key overrides), native search ranking and GTK preview tests passed. These are targeted synthetic and bookmark regression tests, not exhaustive every-menu action tests. Backup and path manifest: ~/.local/state/theme/search-bar.dTC2Cz/.





**Bookmark renderer update (2026-11-30):** Alt+B, Alt+Shift+B and Alt+U now prefer on-demand patched Foto with split-pane local icons and existing URL/workspace routing. Legacy GTK, Fuzzel and Rofi routes retained. See docs/theme/theme-implementation.md for tests and rollback. At this intermediate stage Win+/ still used GTK; the later Fuzzel consolidation below superseded it.



**Native Foto bookmark update (2026-11-30):** rofi-favorites now calls patched Foto --bookmarks directly; no Python in normal bookmark menu. Existing UI, keybindings, browser routing and fallbacks retained. See launchers.md for source patch, benchmark and rollback.



**Unified Foto (2026-11-30):** All normal managed Wayland selector routes now use the same native patched Foto renderer, including Windows/power, clipboard/process custom actions, bottom web search, screenshot queue multi-selection and utilities. Existing keys, domain dispatchers, xremap and Sway configuration preserved. Fuzzel/Rofi retained for explicit rollback; no daemon or package changes. See launchers.md for exact protocol, tests and limitations.

**Foto live web search and process picker (2026-11-30):** Selected supported web engines automatically suggest after 300 ms of typing inactivity; no manual trigger. Caps+W groups application owners/descendants, excludes protected headless/agent/build workloads and unowned helper rows. Existing shortcuts unchanged. See launchers.md for evidence and limitations.

**Google-first Foto web search (2026-11-30):** Win+/ and Alt+S open Google live autocomplete directly at the top; Ctrl+E selects an engine without losing text, explicit bangs retained. Fixed geometry, 150 ms debounce and bounded overlapping requests; other menus unchanged. See launchers.md.

**Foto renderer optimization (2026-11-30):** Direct SHM rendering, compositor-paced redraws, rapid-navigation animation suppression, shared bounded icons and lazy thumbnail workers; all normal menu bindings preserved. See launchers.md for measured PSS/CPU and remaining visual acceptance.

**Keyboard repeat (2026-12-01):** Reverted the temporary 150 ms/40 Hz settings at user request. Original 400 ms delay and 20 Hz rate restored in source, live configuration and all active keyboards via IPC; no reload.

Historical superseded selector experiments: [renderer history](../../archive/system/launcher-renderer-history.md).

## Workspace 3/4 screenshot archive

2026-12-08 — Workspace 3/4 screenshot archive (deployed): all managed fullscreen and region screenshot actions on exact focused Sway workspace numbers 3 and 4 now save one PNG under `/mnt/Games/Other/Media/Screenshots/Gaming/` (`~/Pictures/Screenshots/Gaming/`) and copy the same image to clipboard. Caps+Space retains its existing optional bounded queue; Caps+Enter never queues. Super+Alt+S remains clipboard-only outside WS3/4; Caps+S and Super+S/Control+S use the same region helper. Gaming-mode Super+Shift+S remains fullscreen capture; normal-mode OCR preserves text clipboard and archives source PNG on WS3/4. Shared `~/.local/lib/screenshot-workspace.sh` checks exact numeric focused workspace; no prefix matches such as 30/40. Fullscreen WS3/4 and clipboard-only paths skip window-tree/mode IPC. Existing mount-unavailable clipboard fallback, other workspace routes and shortcuts retained. Only managed desktop capture tools covered, not arbitrary game/Steam screenshot systems. Targeted chezmoi apply and source/live byte parity passed; xremap config valid, sway-check 0 failures/0 warnings. Binding commands unchanged, no compositor reload or service restart required. Nine isolated real headless Wayland capture tests with real grim and wl-copy/wl-paste verified file destination, byte-identical clipboard PNG, queue invocation, OCR text semantics (stubbed OCR and region selector), WS1/2/30/40 exclusions. Test fixture files cleaned, no user clipboard changed or live physical keypress simulated. Initial apply metadata prompt reconciled against saved originals before targeted force apply; initial isolated harness timeout caused by inherited clipboard-daemon pipe resolved using redirected output. Backup `~/.local/state/screenshot-ws34-7xi00yb_/`. Validation jobs `1126f133feb9469266271afa7a9dd21c`, `9cbd624adcff71496f08a5aff5510ab1`, exit 0.

## Gaming screenshot queue bypass

2026-12-08 — Gaming screenshot queue bypass and hotkey cleanup (deployed): exact WS3/4 fullscreen captures now set QUEUE=0 even for Caps+Space, preserving disk PNG + clipboard while skipping screenshot-buffer-maintain add, queue copy and queue-maintenance scheduling. Outside WS3/4 the existing optional Caps+Space queue is unchanged; existing queued shots are not deleted. Removed both ordinary and --inhibited Super+Shift+S bindings from Sway gaming mode and updated its entry notification; normal-mode Super+Shift+S OCR remains. Source/live parity, xremap validation, sway-check (0 failures/warnings), and live Sway reload passed. Five isolated real Wayland fullscreen captures verified archival and clipboard byte parity on WS3/4, no queue-helper invocation there, and continued queue behavior on WS1/30. Queue helper invocation was instrumented with a stub; physical keypresses not simulated. No new service or dependency. Veyl command access failed; BridgeDev executed as onyx. Rollback ~/.local/state/screenshot-ws34-noqueue-XKPfwd/. Apply/reload job 9906c994-b202-48e8-b5ea-f0601148ff9d and test job 14174b85-36d7-4c9d-ac6d-4314186a9ea5 both exit 0. Supersedes the previous WS3/4 queue and gaming-mode screenshot binding policy.


**2026-12-08 native game scaling:** Extends existing game-workspace-daemon scale ownership to recognized Steam and direct non-Steam game windows, on their actual output; excludes CS2 (existing dedicated launcher unchanged). Shared lock and guarded restoration retained. Known game wrappers acquire scale pre-launch; fallback only acts after window mapping. 15 classifier fixtures and real Sway IPC synthetic-window scale/restore tests passed. Existing daemon restarted only (PID 1392 -> 46315); no Sway reload, no game launch.

**2026-12-09 MangoHud preview shortcut removal (deployed):** Removed Alt+M (Mod1+m) from the managed Sway launcher fragment and live default binding mode via successful unbindsym IPC. The hudtest command and in-game MangoHud Alt+3 through Alt+8 controls are unchanged; Super+M Spotify and Super+Alt+M Aura remain bound. Headless Sway syntax and source/live parity passed. No compositor reload or application restart; physical keypress not simulated.

**2026-12-11 screen OCR and shortcut swap (deployed):** Normal-mode Super+S invokes ocr-snip; Super+Shift+S invokes screenshot-region (file + clipboard). Other capture bindings, including disabled gaming-mode chords, unchanged. New managed screen-ocr Python helper uses existing Pillow 13.0.0 and Tesseract 5.5.5 English LSTM: edge-based polarity, autocontrast, bounded Lanczos upscaling (2x, 5MP target), 12px padding, PSM 7/6 and confidence-triggered PSM 11 fallback, two OpenMP threads, 12s per recognition attempt. No new package installed; python-pillow explicitly listed in packages/sway.txt for reproducibility. Original raw PNG retained for WS3/4 only; private temporary captures otherwise cleaned, blank/cancel/failure preserve clipboard, explicit UTF-8 text MIME. No online OCR or resident service. Six synthetic Iosevka screen crops (355 normalized characters) yielded 25 -> 4 errors (7.04% -> 1.13%, 84% fewer errors), final regression median 174 -> 248ms; remaining errors include digits; synthetic results not a real-world accuracy guarantee. See https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html and https://tesseract-ocr.github.io/tessdoc/Data-Files.html. Canonical regression scripts/test-screen-ocr.py passed, seven isolated capture workflow tests passed using real OCR and stubbed capture/clipboard/mount commands, exact original archive bytes verified. Targeted apply initially stopped at drift prompt and Veyl admission busy; inspected effects, reconciled only exact known source/live files and completed targeted apply. Sway live reload and sway-check 0 failures/warnings, source/live parity, cheatsheet updated, residency audit zero. No physical keypress or live clipboard injected; no new daemon, commit or push. Recovery and benchmark logs ~/.local/state/screen-ocr-upgrade-bFAYos/. Jobs 88ee33474d2bd41a7d77a6863da6ae1f (regression passed, initial apply blocked), 4f186f10fa2a7f2cd314ec3bb5e57718 (apply), 664bb56a4e04776ad123eaedeef68e33 (reload), 601176b1e4a4ab493a25efa6718fa868 (workflow tests). Supersedes historical normal-mode Super+Shift+S OCR references.

**2026-12-11 region screenshot alias (deployed):** Added normal-mode Ctrl+Alt+S (Control+Mod1+s) as an additional binding for the same screenshot-region action as Super+Shift+S (selected region, saved PNG and image clipboard). Super+S OCR and all existing bindings, gaming-mode restrictions and workspace 3/4 archive routing preserved. No capture helper changes. Updated shortcut cheatsheet. Source/live parity, exact single-binding addition comparison, Sway reload and sway-check passed (0 failures/warnings); physical keypress not injected. Backup ~/.local/state/region-screenshot-alias-aXi9qK/; job de594cc1de4330f308b76c0c2756e07e exit 0.

**2026-12-12 Sway crash during RoboCop workload (diagnosis, no graphics change):** At 22:46:42 IST Sway PID 1185 dumped core, SIGABRT, __assert_fail in libwlroots-0.20.so+0x223de called from wlr_scene_output_build_state. Same kernel boot ID retained; new Sway session started, no kernel reboot. NVIDIA DRM NVKMS GEM allocation failures logged at monotonic 16794.25s, approximately 66s before coredump at 16860.61s. No kernel OOM kill, panic or thermal shutdown in inspected incident window. User screenshot near incident showed 7.8/8 GB VRAM, 13.3/15.2 GiB RAM, GPU 99% at 87C, CPU 95C, concurrent RoboCop, Brave, recorder and rustc. GPU allocation pressure is a plausible contributing factor, exact wlroots assertion predicate/trigger unverified. Installed sway 1:1.12-4.1, wlroots0.20 0.20.2-1.1, mesa 3:26.3.2-1, nvidia-open-dkms 620.73.04-1. Coredump preserved (PID 1185, 14.7 MiB). Post-crash game-killer exact-prefix fix already deployed/documented in nonsteam-run.md; independently revalidated source/live parity and full regression suite (c594b86224390c92385c3a4e8a063a66 exit0). No remaining game targets, residency audit zero. No driver, compositor, thermal limits, running build or unrelated apps modified. Avoid concurrent heavy GPU workloads and compilation until reproducible crash diagnosis; no forced reproduction under load.

**2026-12-12 xremap session recovery after Sway crash (deployed):** After Sway PID 1185 aborted and replacement PID 260746 started, persistent xremap PID 3780 and xscroll PID 1331 remained active with stale SWAYSOCK=/run/user/1000/sway-ipc.1000.1185.sock. User manager already held new live socket; old IPC connection failed. This broke application-aware mappings and paste-smart focus lookup, including Caps+. and terminal image paste. Restarted only xremap and xscroll; new PIDs 333411/333397 verified with current SWAYSOCK and WAYLAND_DISPLAY, xremap has input event3/event25 and uinput handles. KillMode=process preserved for xremap to avoid killing launched applications. Managed 60-autostart.conf.tmpl now sequences environment import before one-shot xremap/xscroll restart on each new Sway session; existing cliphist restart and foot socket startup retained, no exec_always or new daemon. Scoped chezmoi apply, rendered/live parity, sway-check and five isolated real Wayland clipboard tests passed (terminal text, image Ctrl+V and byte retention, GUI PNG/text, terminal guard); isolated compositor cleanup emitted broken pipe after passing tests, job exit0. First environment check required read-only sudo for proc environ; first sway-check without live IPC warned, repeated with correct environment. Current clipboard still advertises image/png. No clipboard injection into live session, physical keypress or specific application's image attachment tested; future crash recovery startup not deliberately reproduced. No Sway reload/restart or unrelated app termination. Recovery /home/onyx/.local/state/xremap-session-recovery-iNvY9j. Jobs deploy ee9072d6dc9a725893b5698efa80dff8 (restart succeeded, initial proc read denied), validation 230e336c9a6847c4e1f9ef9b2f60fbf1 exit0.

2026-12-14 — Compact GTK portal file chooser: Scoped Sway rule in `dot_config/sway/config.d/window-rules/30-dialogs.conf` matches `xdg-desktop-portal-gtk` and anchored common save/open/select/choose/upload file or folder titles; forces centered floating geometry at 70% width and height. Live GTK SaveFile probe previously covered 1422×871 logical pixels on the 1422×888 logical workspace (scale 1.35); after targeted chezmoi apply and Sway reload, disposable SaveFile and OpenFile portal requests both mapped at (213,133), 995×621, and closed without saving files. Brave Origin main window ID 64 remained tiled at 1422×888. Source/live parity and `sway-check` passed (0 failures/0 warnings). GTK preferences, global scale, browser rules and services were not changed. Arbitrary application-provided titles outside the matcher are not guaranteed compact. Backup and probe evidence: `~/.local/state/file-picker-compact-20261214/`.
