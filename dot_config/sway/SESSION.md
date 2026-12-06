# Sway Automatic Session Save/Restore

On-demand session persistence. Zero daemon, zero idle overhead, stdlib-only.

## How it works

```
Sway starts → normal init → one-shot restore (bounded IPC wait, then exits)
user works normally (no background process)
logout/reboot/shutdown begins → one-shot save → Sway exits
```

- Save: `sway-session-save` reads `swaymsg get_tree` + `/proc` cmdlines,
  writes `~/.config/sway/session/session.json` atomically (tmp + fsync +
  rename), copies the previous valid snapshot atomically to `session.json.prev`,
  and keeps the last 8 valid snapshots under `session/backups/`.
- Restore: At graphical startup or manual call, `sway-session-restore --all`
  restores saved windows to their workspaces. Terminals restore strictly as clean,
  interactive Fish shells (`footclient -D <cwd>`), never automatically restarting
  saved agents, conversations, or TUIs. Already-running windows are not duplicated,
  and Foot restores cwd with explicit `footclient -D`, avoiding the shared Foot-server cwd.

## Why no daemon

A daemon would cost idle RAM and add shutdown races for no benefit: saving
takes <1s and is only needed at exit; restoring is only needed at startup.
Both are one-shot `exec` / `ExecStop` hooks that terminate immediately
(`pgrep -af sway-session` shows nothing after they complete).

## Why apps/workspaces, not layout trees

This Sway config forces fixed workspaces with tabbed layouts, so every
window on a workspace is a tab. Reconstructing nested split geometry
(`append_layout` trees) adds failure modes for zero visible benefit —
placing the right apps on the right workspaces reproduces the layout.

## Manual keybindings (unchanged)

| Keys           | Action                    |
|----------------|---------------------------|
| Alt+Shift+7    | Save all workspaces       |
| Alt+Shift+8    | Restore all workspaces    |
| Alt+Ctrl+7     | Save focused workspace    |
| Alt+Ctrl+8     | Restore focused workspace |

Status lines (`[session] saved/skipped/invalid/no running Sway session`)
go to stdout (journal for service runs) plus a desktop notification.

## Automatic hooks

- Startup: `exec sway-session-restore --all --quiet --wait-ready`
  in `~/.config/sway/config.d/60-autostart.conf` — waits up to 5s for Sway
  IPC, restores normal GUI apps and clean terminal shells, and exits. No saved
  terminal process, conversation or CLI login flow is automatically restarted.
  Accepts `--terminal-shells` as a compatible no-op flag.
- Graphical exit: `powermenu` saves first (Sway path on Wayland, i3 path
  on X11) before logout/reboot/shutdown. A manually typed `swaymsg exit`
  bypasses this and is NOT intercepted.
- systemd: `sway-session-save.service` (`--user`, oneshot,
  `RemainAfterExit`, `Before=shutdown/reboot/halt/exit.target`,
  `TimeoutStopSec=15`) runs the save during user-manager shutdown.
  Enabled via `run_onchange_linux-20-reconcile-services.sh`, same as the
  existing i3 unit. It self-discovers `SWAYSOCK` (no hardcoded UID/PID).

## Foot terminal cwd handling

With Foot client/server mode, every terminal surface reports the shared Foot
server PID to Sway. `/proc/<pid>/cwd` is therefore the server cwd, not the cwd of
the shell shown in that specific window.
Working directory recovery operates through a multi-tier pipeline:
1. **Title-based recovery:** Parses Pure/Fish window title format (`<cwd> - fish` or
   `<cwd>: <command> - <current-command>`). Handles paths with spaces and ~ expansions.
2. **Process-tree descendant inspection:** When an application replaces the window
   title (e.g. `btop`, `top`, `nvim`), scans all direct child processes of the Foot
   server PID and their descendants to match process names and recover `/proc/<child>/cwd`.
3. **Safe fallbacks:** Falls back to `$HOME` if the directory does not exist or if
   the server reported `/`.

## General terminal restore and duplicate prevention

- All saved terminals restore strictly as clean, interactive Fish shells in their
  saved working directories (`footclient -D <cwd>`). They never run AGY, Codex,
  OpenCode, Claude, Gemini, Neovim, or any other CLI tool automatically.
- When manually typing `agy`, `codex`, or `opencode`, applications launch normally
  with existing authentication and CLI history preserved.
- Already-running multi-instance terminals are counted as actual Sway windows,
  not distinct app IDs. Two live Foot windows cover two saved Foot entries;
  restores do not create surplus Foot tabs.
- `sway-session-save --help` and `sway-session-restore --help` are read-only.
- The shutdown unit calls `sway-session-save --all --quiet --shutdown`.
  When a valid snapshot was written within 90 seconds (by powermenu), the unit
  keeps it instead of overwriting it with a possibly partial shutdown tree.
- Snapshots record `focused_workspace` so restore returns focus to the exact
  workspace the user was working on.

## Authentication and GNOME Keyring handling

- The machine uses TTY1 autologin (`agetty --autologin onyx`), so PAM does not
  receive a user password on login, leaving GNOME Keyring's `login.keyring` locked.
- By ensuring that no CLI tool (such as AGY) is auto-launched at startup, and because
  Brave uses `--password-store=basic`, no application queries Secret Service on boot.
  The repeated "The login keyring did not get unlocked" prompt is eliminated.
- AGY's wrapper (`~/.local/bin/agy`) marks `antigravity-keyring-unavailable` when
  the keyring is locked, enabling AGY's composite token storage to load its valid
  file-based OAuth token (`~/.gemini/antigravity-cli/antigravity-oauth-token`)
  instantly without prompting or failing authentication.
- GNOME Keyring credentials and encryption remain intact and are never erased.

## Failure behavior and self-healing

- `sway-session-restore` self-heals: if `session.json` is missing or corrupted,
  it automatically tries `session.json.prev`, then the newest valid file in `backups/`,
  then legacy workspace files.
- Cold-boot fallback: ONLY triggers when no saved session exists at all. When a
  valid session snapshot is loaded, intentionally closed programs are never resurrected.
- Empty/malformed tree, no Sway socket, or write error → save aborts, `session.json` untouched.
- Ghost containers (placeholders without live views) are pruned before restoration.

## Recovery

Immediate rollback still uses the previous valid snapshot:

```
cp ~/.config/sway/session/session.json.prev ~/.config/sway/session/session.json
sway-session-restore --all
```

For an older known-good state, inspect the bounded history and copy the desired
file into place before restoring:

```
ls -lt ~/.config/sway/session/backups/
cp ~/.config/sway/session/backups/session-YYYYMMDD-HHMMSS-ffffff.json \
  ~/.config/sway/session/session.json
sway-session-restore --all
```

Session state is runtime data and is NOT tracked by chezmoi
(`.chezmoiignore` excludes `.config/sway/session/**`); only the scripts,
unit, and config are versioned.
