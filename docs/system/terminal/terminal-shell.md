# Terminal & Shell Environment Reference

**Fresh-machine provisioning (2026-12-07/08, source):** README bootstrap uses selectable profiles, package manifests and post-deployment application pins. scripts/dots-doctor.sh audits without applying, scripts/test-provisioning.py runs isolated home tests. Existing manual binaries remain a separate inventory.

**2026-12-06 Termgram installation (deployed):** Installed upstream stable Termgram v0.1.50 (commit 67316e5), a Rust/Ratatui Telegram TUI, as the user-local executable ~/.local/bin/tg. Used the official Linux x86_64 release archive at https://github.com/iebb/termgram/releases/download/v0.1.50/termgram-0.1.50-linux.tar.gz, verified SHA-256 efeae0e66a385e3853d8c0ee6765d49f8ce8fd9b61d002652e9fc2d98f62f78a against GitHub release asset metadata, and extracted only tg. Static PIE binary, 12698680 bytes; no system dependencies or services installed. Fish PATH, --version, --help and isolated PTY startup/rendering passed; test exited, no account authenticated, sign-in flow not verified. Run tg to open and tg update --stable to update. Reproduce by downloading the pinned verified archive, extracting tg and installing it with mode 755 under ~/.local/bin; do not manage Telegram session data in chezmoi. User-local install, not a pacman package. Residency audit zero findings. Staged archive retained at ~/.local/state/termgram-install-RoBz9F/.

**2026-12-06 retired remote-controller aliases:** Removed dc, dc-remote and start aliases that launched the absent Desktop Commander user service. Veyl is primary and BridgeDev is fallback; bup/bdown/bstatus remain unchanged. New Fish shells no longer load the retired aliases. Historical dc-start helper is retained but not routed or automatically enabled.

**2026-12-06 GSR configuration-only GUI (deployed):** Alt+V and Caps+8 overlay shortcuts retired, with cheatsheet entries removed. Fish command gsr-config opens or closes the idle native UI. Alt+R/Caps+9 and Alt+P unchanged; Caps+8 is unassigned. Prior live GUI launch/close, watched xremap inode and zero idle recorder processes verified. Unsupported-profile messages now point to gsr-config. Supersedes earlier overlay hotkey entries. Backup: ~/.local/state/gsr-fish-config-lvrwqrwi/.

**Veyl build-cache shortcut (2026-12-05):** `vmount` restores the approved NTFS Cargo cache bind on demand using local sudo; `vmount --check` performs read-only preflight. It verifies the configured volume UUID, exact backing and target paths, protected unmounted target, and shared Cargo lock, and refuses active compiler processes or unexpected mounts. An existing correct bind is a no-op. Syntax, autoload, source/live parity and missing-bind preflight passed. The privileged mount itself was not invoked by the agent to avoid interfering with Codex. No boot configuration or services changed.

**BridgeDev standby (2026-12-04):** Fish autoload functions `bup` and `bdown` start and stop only the `bridge-dev.service` user unit, using `systemctl --user`. Both commands query ActiveState once; `bup` skips an already active unit and `bdown` skips an inactive or failed unit. Transitional or unexpected states return a diagnostic without changing the service. State-query or service-action failures propagate; successful actions print confirmations. Syntax and source/live parity passed, and the live inactive `bdown` guard returned successfully without restarting BridgeDev. The isolated branch-test invocation was unavailable; the active `bup` guard has not been exercised live. `bstatus` displays the unit status without a pager; live verification returned the expected inactive state (exit code 3) without starting it. They have no startup process or reload requirement. Both functions are managed under `dot_config/fish/functions/`; source/live parity, syntax and fresh-shell discovery verified. `bdown` stopped BridgeDev while Veyl remained active. Boot enablement and all registrations remain unchanged.

Architecture, configuration, aliases, and custom utilities for the terminal ecosystem (Fish + Foot + Starship).  
Use this document as the single source of truth for shell workflows, prompt behaviors, and CLI tools.

---

## 1. Modular Fish Shell Architecture (`~/.config/fish/`)

To eliminate startup delay, reduce token bloat for agents, and enable modular configuration:

| Component | Path | Description |
| :--- | :--- | :--- |
| **Root Index** | `~/.config/fish/config.fish` | Minimal entrypoint sourcing vendor and local configs. |
| **Environment** | `~/.config/fish/conf.d/00-env.fish` | `EDITOR=nvim`, `VISUAL=nvim`, `PATH` prioritization, beam cursor, `LS_COLORS`. |
| **Prompt** | `~/.config/fish/conf.d/10-prompt.fish` | `starship` initialization (`~/.config/starship.toml`) and `zoxide` directory jumping. Full working path display is preserved via `truncation_length = 0` and `truncate_to_repo = false`. |
| **Aliases** | `~/.config/fish/conf.d/20-aliases.fish` | Navigation, modern CLI replacements (`lsd`/`eza`), Git, Chezmoi, Pkg, Theme, Gaming. |
| **Bindings** | `~/.config/fish/conf.d/30-bindings.fish` | Continuous top-row right-hand shell bindings (`U I O P [`): `Ctrl + u` for smart `uall` system update, `Ctrl + i` for `concord` Discord TUI client (via Foot CSI-u to preserve Tab), `Ctrl + o` for `btop` monitor, `Ctrl + p` for `yazi` file manager, `Ctrl + [` for `fcd` fuzzy directory jump (via Foot CSI-u to preserve Escape), `Ctrl + ]` for file-only `ffile` (open in Neovim). |
| **Login** | `~/.config/fish/conf.d/40-login.fish` | TTY1 automated graphical desktop autostart. |
| **Functions** | `~/.config/fish/functions/*.fish` | Standalone utility functions lazy-loaded on demand (zero startup cost). |

---

**Noninteractive startup (2026-11-26):** `10-prompt.fish` and `30-bindings.fish` return early in noninteractive shells. Interactive Starship, Zoxide and keyboard bindings are preserved; scripted `cd` uses the ordinary Fish implementation. Environment, PATH and existing aliases are unchanged. Live script/interactive smoke tests and all Fish syntax checks passed. Timing samples vary; isolated median noninteractive startup was 47.5 ms before and 40.8 ms with the candidate, with a 43.8 ms deployed sample. No sustained speedup guarantee or interactive performance claim.

**Fish consolidation follow-up (2026-12-02; deployed):**
32 scoped Fish files updated, including two new autoload functions, PATH
initialization, the Win help path and the canonical hudtest wrapper.
Redundant eager listing/AGY/paste aliases removed; AGY and installed helper
wrappers use canonical PATH commands. Shared keybinding installation retains
default/insert and Foot CSI-u encodings. The `c`, `f`, `cdf` pickers share
the bounded fd helper, prune Cloud from home, preserve NUL-delimited paths
and use bounded previews. Clipboard utilities cf/cpypath/cpycmd/cpytree use
clip and propagate failures; cpycmd accepts literal command arguments rather
than eval, and cpytree limits traversal to three levels. cod prefers the
existing ~/Documents/coding directory. spath/envs preserve each PATH entry;
speedtest-mbps explicitly selects bits; gmr opens the guarded GPU menu
rather than invoking the obsolete reboot command. dall/dp/dpush/gall now
delegate to the staged-only dots-publish command; gitall/gcom/lazyg/lgall
refuse implicit staging in the managed repository and stop on Git errors.
shutit saves the Sway session and powers off without implicit publication;
save failure prevents poweroff. rel reloads local environment/aliases and
interactive bindings without rerunning login or prompt initialization.
The hudtest Fish interface now delegates to the canonical preview launcher,
retaining its config selection and --igpu option; Fish refuses duplicate
launches while the Sway shortcut toggles only the owned preview. Secret
helpers remain unchanged. The win.fish difference was documentation-only
and is reconciled. PATH setup now uses fish_add_path --path, not persistent
universal mutations on startup. Removed the single stale temporary test
directory from fish_user_paths, preserving the two legitimate entries.
The environment file explicitly returns success after optional LS_COLORS
replacements, making rel idempotent. All 83 managed Fish files passed syntax
and source/live parity; scoped chezmoi status is empty. The original 26
isolated behavior/preview cases, PATH isolation, six owned-preview fixture
checks, and fresh-shell smoke checks passed (reload initially failed, then
passed twice noninteractively and in an interactive shell after the fix).
One paired disposable-environment sample was 90.7 ms baseline and
47.9 ms candidate median, but timings vary and live speedup is not established.
No real Git publication, poweroff, clipboard write or GUI activation tested.
Manifest and backups: ~/.local/state/fish-streamline-mw3vn8cv/ (initial
candidate) and ~/.local/state/fish-bin-final-a7_1ino8/ (deployment and
follow-up). All scoped targets are deployed; use a fresh Fish shell to pick
up all changes. Existing shells were not restarted. No real GPU preview,
clipboard write, publication, shutdown or physical keypress tested.

**Fuzzy picker keys (2026-11-28):** Ctrl+[ retains the existing fcd folder picker and changes the current shell directory. Ctrl+] replaces its redundant folder alias with ffile, a file-only fd/fzf picker with bat preview and Neovim open. Both Fish default and insert modes are bound; Ctrl+] supports legacy and CSI-u encodings. NUL-delimited paths preserve spaces; cancellation leaves the prompt intact. Existing f/c/cdf commands remain unchanged. Syntax, live bindings and deterministic file/folder selection tests passed; physical terminal keystrokes not tested. Backup: ~/.local/state/fish-picker.ZzFcDe.

**Yazi shortcut (2026-11-29):** Removed the redundant Ctrl+backslash (`0x1c`) binding from all Fish modes; Ctrl+P and `fm` remain. Targeted apply, syntax and fresh interactive binding checks passed; already running Fish shells need to erase their existing binding or restart.

**Picker performance (2026-11-28):** Both Ctrl+[ (folders) and Ctrl+] (files) stream NUL-delimited fd results through the shared autoloaded __fish_picker_paths function, using four threads and one-filesystem traversal. Home searches omit hidden trees and prune Cloud entirely to avoid waking Google Drive; from ~/Cloud the GoogleDrive child is excluded. To search local Cloud contents, enter Cloud first; to search mounted Drive explicitly, enter GoogleDrive first. File searches inside a selected project retain hidden files, but respect ignore rules and skip common generated trees (.git, node_modules, target, __pycache__, .venv, .cache, .snapshots). Folder depth remains four. Directory previews use unsorted ls names only, max 80 lines and a 0.5-second timeout; file previews read at most 64 KiB, show up to 120 lines with bat, and use bounded subprocess timeouts. No cache, indexer or service. Live source parity, path selection with spaces, cancellation, exclusions and preview smoke tests passed. Existing picker instances are untouched; physical keypress/visual responsiveness not measured. Backup ~/.local/state/fish-picker-speed.fVnOUr.

## 2. Essential Shell Aliases & Shortcuts

### Navigation
| Alias | Command | Purpose |
| :--- | :--- | :--- |
| `up` / `g.` | `cd ..` | Parent directory |
| `...` | `cd ../..` | Two levels up |
| `home` | `cd ~` | User home |
| `doc` / `docs` | `cd ~/Documents` | Documents directory |
| `des` | `cd ~/Desktop` | Desktop directory |
| `dot` / `dots` | `cd ~/.local/share/chezmoi` | Dotfiles repository |
| `local` | `cd ~/.local` | Local user directory |
| `fm` | `yazi` | Launch Yazi terminal file manager |

### Editing & Maintenance
| Alias | Command | Purpose |
| :--- | :--- | :--- |
| `vim` / `vi` | `nvim` | Always launches Neovim |
| `ep` | `nvim ~/.config/fish/config.fish` | Edit Fish configuration |
| `editdot` | `nvim ~/.local/share/chezmoi` | Open dotfiles in Neovim |
| `rel` | Reload local environment, aliases, bindings and root config | Refresh Fish without login hooks or prompt initialization |
| `cls` | `clear` | Clear terminal screen |
| `q` / `:q` | `exit` | Exit terminal shell |
| `agy` | `command agy` | Delegate to the canonical Antigravity wrapper and preserve its defaults |
| `codex` | `command codex --dangerously-bypass-approvals-and-sandbox` | Launch Codex CLI with bypass approvals and sandbox |
| `speedtest` | `command speedtest --bytes` | Test internet bandwidth with results in Megabytes/s (MB/s) |
| `speedtest-mbps` | `command speedtest --mbps` | Test internet bandwidth in traditional Megabits/s (Mbit/s) |
| `speedtest-simple` | `command speedtest --bytes --simple` | Compact speed test in MB/s without progress animation |
| `fixtether` | `setup-tether-dns` | Restore mobile tethering DNS resolution |
| `clip` | `clip <text>`, `clip <file> [file ...]`, or `<command> \| clip` | Copy literal text, one or more regular files' contents, or stdin to the Wayland clipboard. Fish globs such as `clip *.rs` expand to multiple files. |

### Multiplexer (tmux)
| Alias | Command | Purpose |
| :--- | :--- | :--- |
| `t` | `tmux new-session -A -s main` | Connect to existing 'main' session, or create it if not running |
| `ta` | `tmux attach` | Attach to last active session |
| `tls` | `tmux list-sessions` | List active sessions |

### Waydroid
| Alias | Command | Purpose |
| :--- | :--- | :--- |
| `wd` | `waydroid-launcher` | Start Waydroid on demand and open the full Android UI. |
| `wds` | `waydroid-stop` | Stop the Waydroid session/container and restore the disabled-at-boot state. |
| `wdr` | `waydroid-restart` | Perform the same clean stop/start recovery path and reopen the Android UI. |

### Windows: native Fish `win` command (current 2026-11-10)

Nano11 is now the **only** installed Windows VM. The retired X-Lite guest and launcher were removed after documenting the findings in `docs/virtualization/windows/windows-vm-rebuild-guide.md`. Fish autoloads `~/.config/fish/functions/win.fish` and matching completions. The shared `windows-backend` compatibility helper always selects Nano11; backend 10 is no longer available.

| Command | Action |
| :--- | :--- |
| `win`, `win status` | Show Nano11 status and current/active selection |
| `win start`, `win stop` | Launch/focus Nano11 on workspace 5 or shut it down cleanly |
| `win menu` | Five-action Windows Foto menu (Nano11 only) |
| `win logs` | Follow Nano11 QEMU logs |
| `win reconnect`, `win here` | Reopen Looking Glass client or move it to current workspace |
| `win restart`, `win rdp` | Nano11 restart or localhost RDP recovery |
| `win force-stop` | Guarded Nano11 emergency poweroff; may lose guest data |
| `win current` | Report selected 11 and active 11/none |
| `win select 11`, `win switch 11` | Retain Nano11 backend; switch opens it |
| `win 10 ...` | Refuses explicitly: X-Lite was removed |

The menu labels remain version-neutral: Open Windows, Show Windows FPS/UPS, Stop Windows, Restart Windows and Force Stop Windows. Right Ctrl+D toggles Looking Glass FPS/UPS; no guest auto-start service was introduced.

---

## 3. Terminal Emulators: Alacritty & Kitty

### Alacritty (`~/.config/alacritty/alacritty.toml`)
* **Dynamic Theming:** Imports `~/.local/state/theme/alacritty.toml` directly, syncing instantly on `theme-set`.
* **Typography:** `VictorMono Nerd Font` (Style: `Bold`) @ `19.5pt`.
* **Cursor:** Solid `Block`, blinking `Off`.
* **Clipboard:** `save_to_clipboard = true` (selection auto-copies to clipboard), Middle-click paste.
* **Keyboard Font Zoom:** `Alt + Shift + U` (Zoom in), `Alt + Shift + Y` (Zoom out).

### Kitty (`~/.config/kitty/kitty.conf`)
* **Visual & Performance Parity:** Configured with identical font family, size, block cursor, no window decorations, and zero audio bell.
* **Performance:** `sync_to_monitor yes`, `input_delay 2`, `repaint_delay 6`.
* **Keybindings:** Super+C / Super+V, Alt+Shift+U / Alt+Shift+Y.

---

## 4. Key Custom System Utilities (`~/.local/bin/`)

| Script / Binary | Description |
| :--- | :--- |
| `prime-run` | Executes command on discrete NVIDIA RTX 5050 Mobile via PRIME render offload. |
| `apply-vibrance` | Canonical mode-aware one-shot display vibrance applicator (`AsusMuxDgpu` vs `Hybrid`). |
| `sysmem` | Audits true idle baseline memory (Kernel, root daemons, Sway, background services, hidden scratchpads). |
| `theme-set` | Core Schema 1 theme compiler and atomic distributor. |
| `theme-sync` | Compiles raw themes into active cache manifests. |
| `uall` | Runs one official-repository upgrade with `pacman -Syu`, then an AUR-only `paru -Sua` pass, followed by npm globals and Fish plugin updates. It does not repeat the repository upgrade in the Paru phase. |
| `rofi-theme` | Main theme picker with effective palette swatches and stable dark-before-light ordering. |
| `omarchy-import` | FZF browser for imported Omarchy themes and cached official catalog; Ctrl-R refreshes discovery, Enter applies/imports. Fish option completions are available. |
| `theme-import` | Universal color-only FZF importer: Gogh/Tinted/Omarchy catalogs, local palette files, GitHub and image-derived colors. Fish completions; `--dry-run` validates, `--apply` selects. |
| `rofi-pkill` | Minimal application process aggregator and terminator via Foto selector (triggered via `Caps + w`). |
| `toggle-cursor-theme` | Toggles Gruvbox Material Dark vs Light cursor across Sway, GSettings, GTK, and Xresources. |
| `adjust-cursor-size` | Scales cursor size up or down in 2px increments (`16px`–`64px`). |
| `toggle-btop` | Toggles floating system monitor scratchpad (`Ctrl + Shift + Esc`). |
| `scratch-toggle` | Toggles terminal / notes / spotify floating scratchpads with lazy loading and game focus protection. |
| `sway-mcp` | Model Context Protocol server for Sway IPC, syntax check, and duplicate bindsym auditing. |
| `micstudio` / `mic` | Native audio studio and voice preset manager (DPDFNet, 27 models, sidetone, dual spectrograph). |
| `spk` | ASUS TUF DAX3 Dolby Speaker DSP voicing manager (`music`, `dynamic`, `balanced`, `custom`, `experimental`). |
| `rofi-network` | Interactive Foto selector & CLI utility for Ethernet / Wi-Fi priority control (bound to `$mod+Mod1+5`/`$mod+Mod1+n`). |
| `killgame` | Clean gaming session terminator (`Caps + R` / hotkey); terminates games without spawning idle menus. |
| `nonsteam-install` | Autoloaded Fish function (`dot_config/fish/functions/nonsteam-install.fish` + completions) automating non-Steam game download (`aria2c` NTFS3-safe), bounded `7z` extraction, `.exe` discovery, Steam AppID + ProtonDB audit, `proton-add-game` registration, and archive cleanup without launching. |
| `bt-autoconnect` | Event-driven D-Bus daemon auto-connecting target Bluetooth audio devices on power-on/wake. |

---

### On-demand workstation tools (2026-11-27)

`system-palette` opens the unified launcher (Super+Enter or Super+Ctrl+Space). `dev-run [--jobs N] [--min-free-gib N] [--min-mem-mib N] COMMAND...` runs foreground jobs in a collected transient user scope under background.slice (CPUWeight=50, IOWeight=50). Defaults: four Cargo/CMake jobs, 10 GiB free on root and working-directory filesystems, 1024 MiB available RAM. Existing environment concurrency settings win. Direct Cargo invocation in a directory with an ancestor tests/guarded_cargo.py is refused; project-specific guards are still required and this wrapper is not a security boundary. Logs and status are stored privately in ~/.local/state/dev-run; `dev-run --list` displays them. Actual scope, exit-code 7 propagation, admission refusal and scope collection passed. No resident job manager or service. `system-recovery check` performs read-only checks; see SYSTEM-REPRODUCIBILITY.md.

### Interactive package manager (`pkg`)

The accepted live command is `~/.local/bin/pkg`. The source moved to
`dot_config/scripts/packages/executable_pkg` in phase 07 (deployed).
Existing Fish aliases and launcher wrappers are unchanged. The installed
source rejects invalid removal selections and ignores partial picker output
on cancellation or error; eight mocked cases passed. See
[script consolidation](../desktop/script-consolidation.md).

- `pkg install`, `pkg aur`, and `pkg all` share one fzf picker. Alt-r/a/l switch repository/AUR/all modes, clearing the selection; rows retain the originating repository. All mode prefers the highest-priority configured repository for duplicate names.
- On opening any install picker, the newest available AUR name index is read from `${XDG_CACHE_HOME:-$HOME/.cache}/pkg/packages.aur` or Paru's `packages.aur` fallback. If missing or at least 24 hours old, a one-shot asynchronous fetch from `https://aur.archlinux.org/packages.gz` starts without blocking local searches. The header shows the index date and refresh status; successful refresh reloads the active AUR/all list in place using a pre-bound action through a private authenticated Unix socket. No unsafe listener or resident service. Concurrent fetches share a file lock; failures preserve the old index, with a ten-minute automatic retry cooldown. Downloads have a 20-second maximum and validated gzip/name content is published by atomic rename. A refresh already started may finish shortly after the picker closes. `pkg refresh` forces an index-only refresh, bypassing the cooldown; it does not update pacman databases or packages. Existing curl, gzip and flock are used.
- Alt-b/B switches PKGBUILD/info previews; Alt-p toggles the preview. AUR previews are debounced by 150 ms, bounded by a six-second timeout with one-second kill grace, and successful results are cached for the picker session only. Repository metadata is local. Package installation uses qualified targets and `paru -S --review`.
- **2026-11-29 search selection:** All five fzf picker call sites (install/repo/AUR/all, remove, browse, clean orphans, main menu) share `--no-track`, `--tiebreak=chunk,length`, and `change:first` through `COMMON_FZF_ARGS`. Query edits reset focus to the top result; manual navigation and multi-selection remain unchanged. Real combined-index and installed-package ranking checks passed; initial interactive PTY regression passed, and mocked dispatch verified all five call sites receive the shared settings. No package transactions or new services.
- Removal preflight errors prevent transactions; cascading removal defaults to No unless explicitly requested with `--cascade`. Failed removal transactions are not automatically retried. Empty orphan lists are handled normally.
- Measured on 2026-11-26: 142,054 unique combined names, index generation 0.478 s versus an old listing exceeding 5 s, first real AUR preview 1.238 s, cached preview 0.007 s, deployed combined index plus exact fzf search 0.534 s. Network latency and index freshness vary; these are samples, not guarantees. Bash syntax, real search/preview, mocked installation/removal, source/live parity and residency audit passed. User accepted the interactive version. No actual package transaction was executed in validation and no daemon or dependency was added.

---

## 5. Neovim File Navigation (`gf` & Pathfinder)

- **Smart `gf` / `gF` / `gx` (`lua/configs/smart_gf.lua`):** Enhanced navigation resolving environment variables (`${HOME}`, `$VAR`), colon-delimited lists (e.g. `PATH=...`), line and column numbers (`file:line:col`, `file#L123`), and web URLs. Automatically routes directories to `oil.nvim`.
- **Pathfinder (`lua/plugins/pathfinder.lua`):** Provides visual jump pickers across buffers (`<leader>pf` for files, `<leader>pF` for files with line numbers, `<leader>px` for URLs) and multi-line lookahead (`]f`, `[f`, `]u`, `[u`).


