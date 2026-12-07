# File Management & Editor Reference (Yazi + Zed + Thunar)

**Fresh-machine provisioning (2026-12-07/08, source):** additive manifests, pinned release files and opt-in hardware storage hook; no automatic partitioning, mount changes, VM data copying or credential migration. Existing non-empty No-CoW directories preserved.

**2026-12-07 Stream Tube installation (deployed):** Installed upstream stable v1.0.5 Linux x86_64 user tarball from https://github.com/Avaneesh-Inamdar/Stream-Tube-Desktop/releases/tag/v1.0.5; verified release SHA-256 06bec72aab659b63e98c4ae5e38c40358f231ddb50dd4c5d3f5da1db5a84d470. Reviewed upstream install.sh before executing unprivileged. Binary ~/.local/bin/streamtube (58825752 bytes), user icon and desktop entry; managed desktop template and streamtube scheme default synchronized, unrelated MIME entries preserved. Existing mpv 1:0.42.0-3.1/libmpv.so.2 and FFmpeg 2:9.1-2.1 reused; no system packages or services installed. Fish PATH, binary comparison, library resolution and desktop validation passed. Isolated transient startup produced native Wayland xdg_shell window app_id streamtube, Settings - Stream Tube, PID 258302; startup memory 366012 KiB RSS / 334680 KiB PSS. Test unit stopped, no remaining app process. Video playback and Google sign-in not tested; yt-dlp not installed (optional for downloads). Launch via app menu or streamtube; reinstall from verified upstream tarball. Archive and installer retained at ~/.local/state/streamtube-install-Hnl82Z/. No browser extension installed.

**2026-12-07 Telegram RS MIME retirement (deployed):** Removed the uninstalled Telegram RS desktop registration from canonical source and live applications directory; removed only its tg and telegram scheme entries from the managed mimeapps.list and unmanaged legacy applications/mimeapps.list. Rebuilt user desktop MIME cache. xdg-mime and GIO verify no Telegram RS handler for either scheme; source/live parity and Termgram tg --version passed. Other MIME defaults, opener script and session data preserved. No browser restart or direct profile modifications; browser prompt retest pending. Backup: ~/.local/state/telegram-rs-mime-retired-bvh47uai/.

**2026-12-04 FDM per-application scaling (configured):** Free Download Manager 6.36.0.7128-1 uses bundled Qt 6 and native Wayland. Live eDP-1 scale was 1.0 and the user reported tiny UI text. Added managed user desktop overrides for freedownloadmanager.desktop and freedownloadmanager_fdm_up.desktop, setting QT_SCALE_FACTOR=1.75 for normal and protocol launches, preserving executable arguments and association. Removed the duplicate StartupWMClass and corrected the Qt category in the normal entry. Desktop validation, targeted apply and source/live parity passed. Existing FDM PID 10002 retained to protect active download. New scale requires a fresh FDM process; rendering not yet verified. Vendor-generated protocol entry may be rewritten by FDM on launch; direct native-messaging launches may bypass desktop overrides. No global display scaling change or service added. Backup: ~/.local/state/fdm-scale-_fwpcpup/.


Architecture, keybindings, and typography standards for file management tools and secondary editors.  
Use this document as the single source of truth for terminal file navigation and Zed editor workflows.

---

**Web file and URL associations (2026-11-26):** `dot_config/mimeapps.list` and `~/.config/mimeapps.list` now point all 12 former `brave-browser.desktop` defaults to the installed `brave-origin.desktop` launcher. The old desktop ID no longer exists. HTTP, HTTPS and HTML default resolution verified with `xdg-mime`; other associations are unchanged.

## 1. Terminal File Manager: Yazi (`~/.config/yazi/`)

* **Configuration:** `~/.config/yazi/yazi.toml` & `keymap.toml`.
* **Pane Ratios:** `[ 3, 7, 8 ]` (parent 16.7%, active listing 38.9%, preview 44.4%). This balances readable parent filenames against a larger preview. Earlier live `[ 1, 3, 4 ]` (12.5%/37.5%/50%) clipped parent names, whereas `[ 2, 4, 3 ]` (22.2%/44.4%/33.3%) made the preview too narrow. Changes take effect on the next Yazi launch; no plugin or daemon required.
* **Display Defaults:**
  * Directory sorting: `sort_dir_first = true`.
  * Hidden files: `show_hidden = true`.
  * Viewport scrolling: `scrolloff = 5`.
  * Linemode: `none` (minimalist filename display).
* **Opener Invariants:**
  * Edit: `${EDITOR:-vi} %s` $\to$ automatically opens files in Neovim (`nvim`).
  * Media / Fallback: `xdg-open %s1`.
* **Neovim Integration:** Can be invoked inside any Neovim session via `<leader>fm`.
* **Square UI (2026-11-07):** `dot_config/yazi/init.lua` sets `full-border` to `ui.Border.PLAIN`; theme template `dot_config/theme/templates/yazi.toml` sets `[indicator].padding` to `{ open = "▐", close = "▌" }` to replace the rounded selection/hover pills, and `[status].sep_left` / `sep_right` to empty caps for rectangular status blocks. These are supported in Yazi 26.9.1. The live file `~/.config/yazi/theme.toml` is a symlink to the palette-managed `~/.local/state/theme/yazi.toml`. After a November 7 regression, we confirmed the live generator at `~/.config/theme/templates/yazi.toml` was still the old rounded variant even though chezmoi was updated; it has now been synchronized with the source. `[tabs].sep_inner`/`sep_outer` are also explicitly empty so defaults cannot reintroduce round caps. The selected `all-hallows-eve` theme was re-rendered successfully and all indicator/tab/status separator fields were checked. Do not edit only the generated file: theme switches regenerate it. Yazi must be reopened for changed `init.lua` plugins; if an instance is already running, `F5` or `ya emit-to 0 app:theme` reloads theme data. Yazi was closed during the update, so the next launch reads both files automatically.

---

## 2. GUI Editor: Zed (`~/.config/zed/`)

### Typography Standards (`settings.json`)
* **Buffer Dimensions:**
  * Font Size: `32.0` – `35.0` (standard high-DPI scaling on 1920x1200).
  * Line Height: `custom: 1.40` (strict vertical rhythm invariant).
  * Coding Ligatures: `calt = true` and `liga = true` enabled for programming symbols (`->`, `=>`, `!=`, `===`).
* **Active Fonts:**
  * Buffer: `Comic Mono` / `Iosevka Nerd Font Mono`.
  * Terminal: `Iosevka Nerd Font Mono` (custom line height `1.0`).

### 60% Ergonomic Leader Chords (`keymap.json`)
In keeping with the 60% keyboard philosophy, all editor operations use non-straining sequential leader chords (`Space` leader) in Normal mode:

| Chord | Action | Context |
| :--- | :--- | :--- |
| `Space d d` / `Space q` | Close current buffer / tab | Editor |
| `Space d f` | Delete file | Editor & Project Panel |
| `Space y y` | Yank current file path to clipboard | Editor & Project Panel |
| `Space y f` | Yank full file contents | Editor |
| `Space c p` | Copy absolute file path | Editor |
| `Space c n` | Copy relative file path | Editor |
| `Space Space` | Switch to alternate file | Editor |
| `Space ,` | Open quick tab switcher | Editor |
| `Space 1` .. `5` | Harpoon quick jump buffers | Editor |

---

## 3. GUI File Managers (Supplementary)

* **Thunar (`thunar.Thunar`):**
  * Lightweight GTK3 file manager used for external drives, graphical drag-and-drop, and visual file inspections.
  * Can be spawned directly from Neovim's Oil buffer via `<leader>oE`.
* **PCManFM-Qt:** Minimal Qt-based fallback file manager.

---

## 4. Ventoy GUI on Sway/Xwayland

The system package `ventoy-bin` supplies `/usr/bin/ventoygui` and `/usr/share/applications/ventoy.desktop`. Ventoy uses polkit (`pkexec`) to elevate its GTK3 GUI and forces `GDK_BACKEND=x11`; Sway's Xwayland ACL normally authorizes only the logged-in user, so an elevated Ventoy window may fail to map even after authentication.

The managed user command `~/.local/bin/ventoygui` (`dot_local/bin/executable_ventoygui`) grants `SI:localuser:root` using `xhost` **only** for the lifetime of the GUI, runs the unmodified `/usr/bin/ventoygui` with its normal polkit challenge, and revokes its own grant on exit. A nonblocking lock prevents overlapping wrappers from undoing each other's permission. The user desktop override at `~/.local/share/applications/ventoy.desktop` (source: `dot_local/share/applications/ventoy.desktop.tmpl`) routes the app launcher explicitly to the managed helper. Never use broad `xhost +` or bypass polkit. No Ventoy install/write command is run automatically.

Live verification on 2026-11-05: the GTK3 interface initialized, enumerated the host NVMe disk, found no Ventoy installation, and exited; no removable USB drive was attached and no disk was modified. The root-only X11 grant was observed during launch and absent again after exit. For normal use select only the intended removable USB disk in the GUI; never select the internal `nvme0n1` drive.

---

## Central photos and recordings (2026-11-11)

Personal loose recordings, screenshots, downloaded photos and small edited clips were consolidated under `/mnt/Games/Other/Media/`. Existing COD MW4, `Surya` and Android transfer folders remain untouched. The Sway screenshot path `~/Pictures/Screenshots` now symlinks to `/mnt/Games/Other/Media/Screenshots` for backwards compatibility, with a native home fallback if `/mnt/Games` is unavailable. OBS and GPU Screen Recorder UI save to separate subfolders of `Media/Recordings`; GSR screenshots save to `Media/Screenshots`. The extra `/mnt/Games/others -> Other` symlink was deleted; `/mnt/Games/other` is not a duplicate directory, but a case-insensitive lookup of the real `/mnt/Games/Other`. See `docs/system/storage/media-library.md` for paths, verification, backup, recording compatibility and rollback details.

---

## 5. Download Routing & Large File Storage Architecture (2026-11-24)

- **Storage Topology Separation:**
  - Root `/home` lives on `/dev/nvme0n1p6` (151 GB total, ~49 GB free).
  - `/mnt/Games` is on `/dev/nvme0n1p5` (682 GB total, ~349 GB free).
  - Massive downloads (ISOs, game archives, repacks) must never populate `~` or `~/Downloads` directly.
- **Directory Symlink Routing:**
  - `~/Downloads/Games_Downloads` symlinks directly to `/mnt/Games/Downloads`.
  - `~/Downloads/ISOs` symlinks directly to `/mnt/Games/Downloads/ISOs` (offloading 6.5+ GB Windows ISOs from root NVMe).
  - Structured categorization inside `~/Downloads`:
    - `Game_Mods`: Archive patches, DLL injectors, and loose game modifications.
    - `College`: Academic assignments and study materials.
    - `Career_and_Resumes`: Professional documents and resume drafts.
    - `Apps_and_Tools`: Standalone portable Linux binaries, AppImages, and scripts.
    - `Audio_and_Themes`: Audio clips, fonts, and theme assets.
    - `Configs_and_Backups`: Archival configurations and system backup archives.
    - `Docs_and_Scripts`: Documentation, guides, and temporary shell scripts.
- **Aria2 RPC Daemon (enabled, inactive at 2026-12-02 audit):**
  - Unit: `aria2.service` user unit managed via `systemd --user`.
  - Config: `~/.config/aria2/aria2.conf` (source: `dot_config/aria2/aria2.conf`).
  - Runtime: RPC listening on loopback `127.0.0.1:6800` (`rpc-listen-all=false`), with `disable-ipv6=true` to prevent bind failures on systems without IPv6 loopback.
  - Default download directory: `/mnt/Games/Downloads`.
  - CLI control: `aria2-daemon` script interfaces directly with `systemctl --user {start|stop|restart|status}`.
  - Historical running sample: ~4.7 MB RSS, 0% CPU, 0 MB VRAM. Inactive service does not provide RPC; browser capture was not retested.
- **Browser Download Capture (Brave + Aria2 Explorer):**
  - All GUI download managers (FluxDown) removed.
  - Browser extension: Aria2 Explorer in Brave connects to local RPC (`localhost:6800`).
  - Auto-capture threshold: Set to **`>= 4096 MB`** (4 GB).
  - Behavior: Normal lightweight files (< 4 GB) download natively through Brave directly into categorized `~/Downloads`. Large game archives, ISOs, and repacks (>= 4 GB) are intercepted and routed through aria2c's multi-segmented accelerator directly to `/mnt/Games/Downloads`.

---

## 6. Maintenance & File Locations

| File | Purpose |
| :--- | :--- |
| `~/.config/yazi/yazi.toml` | Yazi core settings and preview configurations |
| `~/.config/yazi/keymap.toml` | Yazi custom keybindings |
| `~/.config/zed/settings.json` | Zed typography, theme, and linter settings |
| `~/.config/zed/keymap.json` | Zed 60% ergonomic leader key mappings |
| `~/.config/aria2/aria2.conf` | Aria2 RPC daemon configuration |
| `~/.config/systemd/user/aria2.service` | Aria2 persistent systemd user service |

**PDF routing (2026-11-29):** PdfCraft remains the desktop default for local PDFs; Brave's own PDF viewer remains enabled by default. Browser-initiated PDF viewing must not be redirected globally to the desktop editor. Browser download-click behavior is pending a manual check. Stale Zathura associations and launchers were removed; non-PDF document formats formerly associated exclusively with Zathura have no replacement imposed. See artcraft-suite.md.
