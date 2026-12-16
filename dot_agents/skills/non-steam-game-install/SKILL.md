---
name: non-steam-game-install
description: Extract an existing non-Steam game archive, configure the existing Proton launcher, verify registration, and clean up the archive without launching the game.
---

# Non-Steam Game Install

## Scope

When asked to install a game from an existing archive, perform the extraction and setup directly. Do not download the archive again, launch the game, conduct unrelated research, or change unrelated system settings. Use a direct-download URL only when the user explicitly requests downloading.

Follow the current workstation AGENTS.md, system context, subsystem map, owning gaming documentation, and live launcher source. Prefer Veyl; use BridgeDev as the permitted fallback. Check actual host access and current jobs before starting or retrying. Execute routine scoped setup without unnecessary confirmation. Preserve unrelated files, games, processes, prefixes, and configurations.

## Paths and defaults

- Existing archives: `~/Downloads/` or `/mnt/Games/Downloads/`.
- Installation root: `/mnt/Games/NonSteamGames/`.
- Launcher: `~/.local/bin/nonsteam-run`.
- Registration: `~/.local/bin/proton-add-game`.
- Compatibility prefix: `~/.local/share/Steam/steamapps/compatdata/<slug>`.
- Games menu: `Alt+G`, backed by `~/.config/rofi/custom-games.list`.
- Canonical registry: `~/.local/share/chezmoi/dot_config/rofi/private_custom-games.list` (verify actual source path).
- Desktop entry: `~/.local/share/applications/proton-<slug>.desktop`.
- Default runner: CachyOS SLR (`--slr`).
- Default overlays: `--mangohud --lsfg 2x`.
- Display target: native 1920x1200 at 165 Hz through existing launcher display handling; verify live topology rather than assuming it.

## 1. Locate and inspect

Find the exact requested archive, confirm download completion, verify the destination mount and free space, and check that the intended game directory and launcher entry will not overwrite existing data. Record the archive identity and inspect its file listing, expanded size, paths, and link entries. Reject unsafe paths, traversal, unexpected links, or case-insensitive collisions. Select the actual game directory and exclude unrelated promotional files or bundled installers.

If a direct download is explicitly requested, use the existing low-priority download workflow:

```bash
nice -n 10 ionice -c 2 -n 4 aria2c \
  --enable-rpc=false -x 16 -s 16 -k 1M -c \
  --dir=/mnt/Games/Downloads -o "$archive_name" "$url"
```

## 2. Extract

Use a unique staging directory on the destination filesystem, not the final game directory. Do not overwrite an existing installation. Prefer a supervised unprivileged job for large archives; record the job ID, status and log path.

```bash
root=/mnt/Games/NonSteamGames
stage=$(mktemp -d "$root/.game-stage-XXXXXX")
nice -n 10 ionice -c 2 -n 4 7z x -mmt=4 "-o$stage" "$archive"
```

For an archive containing a known game subdirectory, restrict extraction to that directory with a verified archive-member pattern. Use `unrar` if 7z cannot handle the format. Require a successful extraction exit status, archive CRC/integrity checks, expected file layout and primary executable. Move only the verified staged game directory into its final unused destination. Preserve the archive on any failure.

## 3. Configure

Identify the primary Windows executable, excluding crash handlers, uninstallers and installers. Verify its file type and make it user-executable where necessary. Use an isolated prefix derived from the title. Do not run bundled executables during setup.

Use the installed CachyOS SLR runner by default. If necessary, perform a brief ProtonDB compatibility check against the verified Steam AppID to choose `--ge` for known media compatibility issues or `--exp` for a documented newer runtime requirement. Use `--no-mangohud`, `--no-lsfg` or `--nvapi` only when required by a known game-specific issue or the user's request. A Steam AppID lookup is compatibility metadata; use an explicit AppID only where appropriate for the installed edition.

Keep existing display handling in `nonsteam-run`: it manages the gaming output scale at launch and restores it on exit. If a genuine, already existing game configuration exposes display settings, back it up and set 1920x1200 where supported. Do not fabricate a config or launch the game to generate one. Native resolution availability does not prove the game is actually rendering at that resolution. Default LSFG is 2x; MangoHud reports base FPS. Do not change global GPU, compositor, or audio settings.

## 4. Register

Use the existing registration helper. Supply the exact executable and title; use the same options for dry-run and live registration.

```bash
proton-add-game --dry-run --slr --mangohud --lsfg 2x "$exe" "$title"
proton-add-game --slr --mangohud --lsfg 2x "$exe" "$title"
```

Back up the current game registry before editing. Verify source/live parity before registration. Preserve all unrelated entries. Keep the generated desktop launcher and its canonical chezmoi source synchronized, using a home-directory template if necessary. Use the existing helper rather than creating a new per-game runner.

## 5. Verify without launching

Confirm the extraction job exited successfully, the installed game files and primary executable exist, the resolved Proton runner is installed, and the exact registered options match the dry-run. Validate the desktop entry with `desktop-file-validate`; verify the single intended menu entry and matching chezmoi source. Use `nonsteam-run --dry-run` with the same runner, overlay and prefix options when needed. Do not invoke the real game launch. Do not claim runtime performance, FPS, resolution or controller behavior was tested.

## 6. Cleanup

Only after successful extraction, registration, and validation, check that the original archive is unchanged and no longer open. Delete only that exact archive and its matching `.aria2` metadata if present, as authorized by the install request. Verify archive absence. Retain task logs and registry backups; document verified durable changes under the owning gaming docs and system change log. Never delete unrelated downloads, existing games or saves.

## Completion

Report only the useful result: game name, installation directory, runner, LSFG/MangoHud settings, Alt+G registration, archive cleanup, and any genuine blocker or verification limitation. Do not launch the game automatically, perform unsolicited troubleshooting, or add unrelated commentary. No commit or push unless explicitly requested.

Reference: `~/docs/gaming/nonsteam/nonsteam-game-download-install.md` and `~/docs/gaming/nonsteam/nonsteam-run.md`.
