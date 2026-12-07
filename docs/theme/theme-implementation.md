# Desktop Theme Orchestration & Live-Reload Architecture

**2026-12-06 shared menu selection contrast (deployed):** Supersedes the picker-only guard below. The theme compiler derives menu_selection_bg/fg/match using the shared legibility.selection_colors function, preserving the original authored palette and non-menu colors. Generated fuzzel.ini feeds Foto desktop/dmenu/bookmarks and Fuzzel, GTK native fallback menus and the split picker. Generated rofi.rasi supplies the same selection roles; all six explicit Rofi selected-row layouts now use them rather than raw accent, dark text or background-alt. The split picker uses selection-text for focused labels. Foto's compatibility guard delegates to the shared function for older generated palettes and is idempotent. All 330 cached palettes and six regression tests passed; minimum selection/background 3:1, selected text/match 4.5:1. All 14 relevant Rofi configurations parsed. Isolated real Foto, Fuzzel and Rofi rendered the corrected Astral selection #626262 (previous #0e0e0e); only the two generated menu files were republished under the theme lock, with no whole-desktop switch, restart or daemon. Source/live parity verified. Backup and screenshots: ~/.local/state/theme/menu-contrast.ucgBGu/.

**2026-12-06 recorder shortcut labels:** Keyboard cheatsheet uses Alt+R/Caps+9 for recording and Alt+P for pause/resume, with obsolete overlay entries removed. The native settings UI is launched separately with gsr-config; Foto layout, colors and rendering are unchanged.

**2026-12-06 Foto selection contrast guard (deployed):** The on-demand native theme picker had nearly indistinguishable focused rows in monochrome palettes: Ash's #0d0d0d selection against #121212 background measured 1.037:1. The picker now reuses the existing legibility functions to enforce at least 3:1 selected-surface contrast and 4.5:1 for selected text and search matches, preserving hue where possible and leaving the menu background, normal rows, swatches, authored palettes and generated application colors unchanged. Ash's selected surface is #616161 (3.025:1). Tested all 330 cached themes; minimum selection/text/match contrast 3.0000/4.5009/4.5001. Isolated actual Foto renderer before/after verified distinct selection fill; current live Ash config and source/live parity verified. Four regression tests in scripts/test-foto-picker-contrast.py. No rebuild, daemon, theme switch or browser restart required; takes effect on next picker invocation. Backup and screenshots: ~/.local/state/theme/foto-contrast.lLpHvz/.

## Native GTK / Brave active-tab coloring (2026-12-06)

Foto now calls `theme_engine.gtk_native.apply` instead of the managed Brave seed adapter. The one-shot publisher writes GTK3 and GTK4 CSS into the inactive Foto-Native-A/B wrapper under XDG_DATA_HOME/themes (default ~/.local/share/themes), imports the appropriate packaged adw-gtk3 base, and changes the GTK theme name after publishing. The GTK3 user stylesheet is now a comment-only file to avoid stale palette overrides; generated GTK4 CSS remains available. UI-sync republishes on GTK font-size changes. Matching wrapper content skips writes and theme-name changes; color-scheme is checked separately. Brave uses native GTK (system_theme=1) and follows device polarity (color_scheme2=0).

The prior root-owned color.json was moved outside the managed directory to /etc/brave/policies/color.json.foto-native-backup; no other policy changed. The old adapter and scoped helper are retained only as rollback material, not called by theme-set. Do not provision the old seed policy when using this integration. Existing installations must retire their dedicated Foto color policy and select native GTK in Brave. Backups: ~/.local/state/theme/brave-native.GalYxy/. For rollback restore the backed-up compiler, UI-sync, GTK3 symlink source and policy, select the packaged GTK theme, and restart Brave if required.

Isolated browser tests passed dark-to-dark-to-light-to-dark on the same PID and reused a wrapper name with updated CSS. GTK3/4 parsers reported zero errors. One built-in restart of the actual Brave session discarded its stale cached CSS; playback resumed. The arc-blueberry live sample showed inactive #14161f and active #1e2533 (Brave derives the tint rather than using the exact accent). Current omarchy-gruvbox wrapper bytes match generated payloads; four palette preflights and no-op write guard passed. Full production theme-switch timing not measured. No extension, extra service or package added.

**2026-12-06 source/live reconciliation:** GTK4 now links to the generated `~/.local/state/theme/gtk4.css`. The theme compiler derives it from the same rendered, scale-preserving GTK3 CSS by removing only the unsupported GTK3 TreeView vertical/horizontal separator declarations. It stages both files in the existing transaction, and a change to either participates in existing GTK reload handling. `ui-sync` updates explicit font sizes in both files. GTK3 retains its compact TreeView rules. The previous shared stylesheet produced two GTK4 parser errors; the derived current stylesheet and three rendered palettes (Catppuccin Frappe, Phosphor Green, Venice from Above) produced zero. Both scale fixture updates passed. No new service, polling, or app restart. Live GTK4 link and compiler sources verified; physical visual acceptance after opening a GTK4 app remains pending. Restored the missing source-managed Terminator palette because there was no retirement record; did not switch the active palette or rebuild the library. Current Catppuccin Frappe seed matches Brave policy (#303446). Backups and candidates: `~/.local/state/chezmoi-reconcile.vE3dCR/gtk4-fix/`. Roll back by restoring the backed-up compiler, ui-sync, link template and old live GTK4 link, and removing only the generated gtk4.css if still owned by this change.
## Brave theme helper latency pass (2026-12-06; historical)

User confirmed the mixed light/dark appearance was Brave's forced Dark preference; Same as device is now verified as color_scheme2=0. GTK and portal previously agreed on light mode, so no extra GTK reload or appearance-policy changes were introduced. Optimized the existing root-owned seed writer, keeping the same fixed policy path, scoped sudoers rule, input/ownership/permission checks, exclusive staging, fsync and atomic rename. Common canonical JSON validation avoids loading pathlib, tempfile, re and json; noncanonical legacy input still receives JSON validation. Python runs isolated with site initialization disabled.

Isolated root-owned fixtures: 18/18 behavior/security comparisons passed, 15 paired samples each; unchanged helper 32.574 -> 11.650 ms, changed helper 31.899 -> 12.758 ms. Installed sudo unchanged helper (nine samples each) 45.363 -> 19.176 ms. Existing adapter no-op median 0.039 ms; browser refresh baseline 85.936 ms. Direct binary refresh experiment (86.812 -> 80.211 ms) rejected to preserve packaged launcher semantics; disabling site initialization alone produced no clear gain (46.506 -> 45.635 ms). No end-to-end visual-latency measurement. Five adapter tests, theme preflight, invalid argument rejection, sudoers validation, source/live hashes and active seed parity passed. Browser PID 5570 unchanged, no desktop theme switch or policy content change during deployment, no new dependencies/services. Backup and benchmark harness: ~/.local/state/theme/brave-mode-fix.tajm0E/. Roll back only the helper using brave-theme-policy.py.before in that directory, restore the source and atomically install a root:root 0755 copy at the existing runtime helper path. No sudoers changes needed.

## Brave Origin managed theme policy — historical, superseded (2026-12-06)

The existing serialized theme-set transaction calls `theme_engine.brave_policy.apply(r["bg"])` after GTK updates. The normalized background is the seed (following Omarchy); it is not an exact browser palette. The adapter uses only `BrowserThemeColor`: Brave Origin 1.100.62 reported that policy Mandatory/OK and rejected Omarchy's `BrowserColorScheme` as unknown. Existing GTK appearance mode remains unchanged.

User-side adapter: `dot_local/lib/theme_engine/brave_policy.py`. Root helper and scoped six-hex-digit sudoers source: `scripts/brave-theme-policy.py`, `scripts/brave-theme-policy.sudoers`. Runtime helper: `/usr/local/libexec/foto-brave-theme-policy`; policy: `/etc/brave/policies/managed/color.json`. The helper validates input and root-owned destinations, refuses unrelated existing policy content and atomically replaces only its fixed file. A matching policy skips sudo, process discovery and refresh. A changed seed refreshes an already-running default Brave Origin profile via `/usr/bin/brave-origin --ozone-platform=wayland --refresh-platform-policy --no-startup-window`; no browser is started just to refresh. No service, extension or polling.

Provisioning is explicit: validate the source sudoers with `sudo visudo -cf scripts/brave-theme-policy.sudoers`, install the helper with `sudo install -o root -g root -m 0755 scripts/brave-theme-policy.py /usr/local/libexec/foto-brave-theme-policy`, install the sudoers file with `sudo install -o root -g root -m 0440 scripts/brave-theme-policy.sudoers /etc/sudoers.d/foto-brave-theme-policy`, then `sudo visudo -c`. Do not make the policy user writable.

Verified: manual purple/green/purple policy refresh changed sampled browser colors while playback advanced and PID 5570 stayed unchanged; one-key policy page check OK; five isolated adapter tests; helper invalid-input rejection and unchanged inode/mtime; current Venice seed and repeat no-op; current/light and two dark palette preflights; source/live parity. Final interactive Foto dark-to-dark selection and every browser UI element remain unverified. Existing GTK3/GTK4 publication is intentionally untouched; Dusky A/B migration requires separate verification because cached user CSS can require app restart. Backup: `~/.local/state/theme/brave-adapter-backup.o47V5E` (original live and source theme-set). Evidence: `~/.local/state/theme/brave-policy-probe.d5CDp8`. Rollback: restore the two backed-up theme-set copies, remove only the newly added adapter and corresponding helper/rule/policy after verifying ownership and contents, validate sudoers and refresh the running browser. No commit/push.

**2026-12-03 system-wide Foto latency audit (deployed and verified):** Audited 16 normal launcher entrypoints using an isolated compositor and corrected child-trace instrumentation for Python wrappers; screenshot preparation separately tested on 33 disposable files. Most static menus already render quickly (roughly 13–25 ms in the initial three-run samples); no unnecessary renderer rebuild or service. Accepted changes: Alt+Space moves the old global fuzzel process scan into the explicit same-UID legacy fallback only; native Foto retains its own scoped toggle and workspace-4 guard. Theme picker caches compiled preview details by path/device/inode/size/mtime/ctime; live index/order/current palette remain fresh. All 330 preview rows match, four cache invalidation cases passed, metadata median 26.43 -> 4.585 ms; warm paired first-buffer medians 126.565 -> 89.1 ms (eight pairs, variable, cold build ~23 ms). Network menu skips unused IP and signal details, reuses active route metric and retains full action/diagnostic queries; displayed state parity, median 26.905 -> 16.005 ms. Screenshot row preparation uses one stat per file, shell time formatting and no redundant queue count; 33 exact rows match, 217.96 -> 36.87 ms. System palette uses a static shell argument table, no eval; all 26 actions matched in direct and simulated dispatch, 55 checks; --list median 30.31 -> 2.53 ms. Prior tested DSP pair included in activation. Process picker memoization improved grouping but regressed paired full launch (114.455 -> 131.63 ms), rejected; existing protection unchanged. Clipboard database read remains required (17.55 ms median), bookmarks/web search/power/games/Windows/mic/cheatsheet/wallpaper/emoji left unchanged where no verified bottleneck justified a rewrite. Initial theme stderr-buffered timing discarded, no physical-session latency claim. Eight scoped implementation targets deployed and hash-verified; Alt+Space registered via live Sway IPC and persisted by a one-line edit, with unrelated blackout binding drift intentionally preserved. Sway validation zero failures/warnings; all 330 live preview rows and 26 palette actions match. Audio service PIDs unchanged. No reload, audio restart, new dependencies or daemon. Physical shortcut acceptance remains untested. Activation and recovery evidence: ~/.local/state/foto-menu-audit-alkx0l4w/activate.py and accepted-manifest.json.

**Speaker menu (2026-12-02):** Super+Alt+O uses the existing Foto adapter with route-aware status, saved preset selection and an explicit speaker DSP bypass/enable action. Non-speaker outputs refuse speaker profile changes. No renderer/theme asset changes. See [audio architecture](../audio/AUDIO_ARCHITECTURE.md) for live verification and pending WirePlumber reload.

**Current workstation (2026-12-02):** Sway/Wayland, Fish, Foot and patched Foto are the active desktop stack. Alacritty/Kitty profiles remain authored theme inputs and compatibility targets, not proof those binaries are installed. Fuzzel/Rofi/GTK presentation notes refer to fallback or historical paths unless explicitly stated.

> **Target System:** CachyOS (x86-64-v3) · Sway / Wayland (with i3/X11 compatibility) · Fish / Zsh · Alacritty  
> **Philosophy:** Zero resident daemons, zero background polling watchers, atomic compilation, and bounded ordered IPC/RPC hot-reloading.

---

## 1. Architecture Overview

The system bridges Omarchy theme sources (`colors.toml`), Base46/NvChad themes, and desktop applications into a unified, instant-switching theme pipeline without running persistent watchers or background daemons.

```text
               OMARCHY / BASE46 THEME SOURCES
                              │
                    omarchy-import / theme-sync
                              │
                              ▼
                 ~/.cache/theme/themes/*.json
                              │
                    theme-set <name>
                              │
                    fcntl mutation lock
                              │
        ┌─────────────────────┴─────────────────────┐
        ▼                                           ▼
  STAGE COMPILATION (.next/)              ORDERED RUNTIME DISPATCH
  - Alacritty (alacritty.toml)            - Sway: swaymsg client.* / bar
  - Sway (sway.conf)                      - Neovim: RPC socket eval
  - Yazi (yazi.toml)                      - Zed: inotify touch
  - Zed (nvchad-system.json)              - btop: SIGUSR2
  - btop (btop.theme)                     - Mako / Dunst: makoctl / dunstctl
  - Mako (config)                         - Yazi: ya emit-to 0 app:theme (DDS)
  - Qt5/Qt6 (nvchad.conf)                 - GTK: gsettings color-scheme
        │
  ATOMIC PROMOTION (os.replace)
  ~/.local/state/theme/*
```

---

## 2. Omarchy Theme Importer (`omarchy-import`)

Located at: [`~/.local/bin/omarchy-import`](file:///home/onyx/.local/bin/omarchy-import)

Omarchy themes (designed for Hyprland/Arch) provide canonical palettes in `colors.toml`. The importer maps them directly into our native Base16 and Base30 schemas.

### What it does:
1. **Source Ingestion:** Accepts a local directory or GitHub repository URL (e.g. `https://github.com/omarchy/omarchy-batman`).
2. **Palette Normalization:** Converts `colors.toml` into:
   - Full Base16 mapping (`base00`–`base0F`).
   - Extended Base30 mapping (`black`, `white`, `folder_bg`, `grey_fg`, `one_bg`, etc.).
   - Explicit signature accent resolution (`folder_bg` / `base0D` priority).
3. **Asset Handling:** Extracts a preview for launchers and records all relevant deterministic wallpaper candidates it discovers. Conventional `backgrounds/`, `wallpapers/`, and `bg/` paths are authoritative: every image in those sets is retained with no numeric cap. Non-UI images elsewhere are used only when no conventional wallpaper path exists, preventing lock-screen/README/support artwork from being mixed into a valid wallpaper set. Selected image bytes are transactionally preserved under `~/.local/share/theme/wallpapers/upstream/<theme>/` before the temporary clone is deleted.
4. **Authored App Profiles:** Recognized Omarchy app files are parsed as inert structured color data and preserved under `apps.*` with their `source_file`. Exact profiles drive Alacritty, Kitty, btop, Cava, and Mako. Foot is intentionally an adapter over those author terminal profiles: `alacritty.toml` has first priority, `kitty.conf` fills missing color roles, and the normalized generated palette is the final per-value fallback. The port covers Foot background/foreground, cursor, selection, URL color where available, and ANSI 0-15; fonts, sizing, padding, keybindings and behavior remain locally owned. Ghostty, Chromium frame color, and icon-theme requests are retained for safe adapters/provenance. No commands, Hyprland configuration, arbitrary CSS behavior, or upstream Lua execution is imported. Fresh canonical imports carry `assets.upstream_apps_version = 3`; legacy imports hydrate the same small text profiles lazily through `theme-upstream-apps`.
5. **Neovim Lua Generator:** Writes `~/.config/nvim/lua/themes/<name>.lua` containing dual-cased Base16 keys (`base0A` and `base0a`) to ensure complete compatibility with NvChad's Base46 compiler.
6. **Theme Cache Update:** Writes the compiled JSON directly into `~/.cache/theme/themes/<name>.json`.

### `theme-sync` cache and uniqueness discipline
- Canonical JSON is emitted with deterministic key ordering and atomic write-if-changed semantics, so semantically unchanged themes keep their mtimes.
- Removed/renamed source themes are pruned from the canonical JSON cache, generated preview cache, and only those Neovim Lua files carrying the `theme-sync` generated header.
- Preview PNGs are regenerated only when canonical content changes; byte-identical previews are not rewritten repeatedly.
- `theme_engine.dedupe` suppresses exact duplicate palettes and same-family/light-dark near duplicates with mean Base16 RGB distance `<= 70`. The decision manifest is `~/.cache/theme/dedup.json`; source definitions remain intact for provenance and reproducibility.
- The 2026-11-01 reconciled fleet has 351 source files; provider/name reconciliation compiles 350 canonical inputs into 347 pre-dedupe cache names, and the picker exposes 327 unique themes after suppressing 20 exact/near copies. A no-change full `theme-sync --force` remains sub-second on this workstation, including dedupe and preview freshness checks.

### Interactive Omarchy browser (2026-11-27)

Running `omarchy-import` without arguments in a terminal opens an on-demand FZF browser. It reads the version-2 effective picker index (227 exposed Omarchy palettes at validation time), showing eight corrected terminal swatches per installed theme. Enter applies an installed theme or imports a selected new catalog repository; newly imported themes can be applied on the next open. Ctrl-R fetches the official catalog into `~/.cache/theme/omarchy-catalog.json`; `omarchy-import --browse --refresh` requests the same refresh before opening. Cached catalog entries are shown first when not already imported; repository identity suppresses duplicates, including locally imported themes hidden by palette dedupe. Unfetched remote entries have no fabricated swatches. Failed refresh retains the previous cache. Individual imports preserve registry commit pins and do not run the destructive full-catalog reconciliation. Existing URL, status, update, removal and catalog CLI modes remain available. Fish completions are installed separately and perform no network access. Validated all 227 local preview rows, real FZF filter/identity handling, mocked pinned remote import/local apply/cancel, and source/live parity. Online fetch and real remote import were not run in this deployment. No new packages/services or changes to the main Rofi picker.

### Custom Phosphor Green palette (2026-11-27)

Added `phosphor-green`, an original retro phosphor-inspired monochromatic green theme, via the color-only importer. Refined at user request using Ash's monochrome palette and surface hierarchy: one fixed green chromaticity with brightness-only variation. Background `#0a120a`, terminal foreground `#7be082`, accent `#5eaa63`, selection `#1a301c`; all 16 authored ANSI entries preserved, including six distinct normal chromatic roles. Supersedes initial multihue-green version. Refined source/live parity, preview and 322/322 preflight verified; rollback `~/.local/state/theme/phosphor-refine-5lyq6qi6`. Verified all ANSI values remain exact after compilation, all saturated compiled color roles are within the green hue range, contrast validation passes, and the effective picker swatches match. All 322 themes pass preflight; canonical/live palette files match. Active Ash theme unchanged; visual application not tested. No changes to shared engine, picker UI or dependencies.

### Curated dark palette additions (2026-11-27)

**User review:** Only Apathy was accepted. The other seven additions were removed from live and canonical chezmoi sources, and their generated cache, previews and Neovim themes pruned by theme-sync. The resulting 321 themes all pass preflight; active Terminus and the pre-existing library were preserved. Rollback: `~/.local/state/theme/curated-rejected-c70c7hw8`.

Added eight authored palettes from the cached Gogh (Sequoia Moonlight Dark, Acid Lime, Cyberpunk Scarlet Protocol, Purple Portal) and Tinted (Vice, Apathy, Tarot, 3024) catalogs at user request. Candidate screening used weighted OKLab distance across the eight effective terminal preview colors (minimum 0.085 from the existing 320 themes, minimum 0.08 between selected palettes), distinct chromatic roles and dark backgrounds. Preserved source palette data and provenance; readable ANSI values verified exact, existing contrast policy retained. Eight new source/live files match and all 328 compiled palettes pass preflight. Active Tokyo Night unchanged during import; no graphical theme application attempted. Receipt: `~/.local/state/theme/curated-dark-import-34425.json`. No new dependencies or services.

### Universal color-only importer (2026-11-27)

**Palette authenticity:** Imported color-only schemes retain source name, author, palette system, source provenance, authored background and ANSI colors. The exact-color policy now preserves every supplied color regardless of contrast. New color-only imports are exempt from same-family near-duplicate suppression and require matching Base16, polarity and authored terminal palette for exact deduplication among color-only schemes. This preserves distinct Hard/Medium/Soft and Base16/Base24 variants without changing legacy dedupe behavior. Verified 37 Gruvbox catalog variants, readable ANSI equality, distinct Hard/Medium/Soft variants, bright-color differentiation and unchanged dedupe decisions for all 339 existing cached themes. No existing palette replaced or newly selected.

`theme-import` opens an on-demand FZF source menu with Gogh terminal/TUI colors first, Tinted Base16/Base24 second, local files/GitHub, local image palette generation, and complete supported Omarchy theme discovery. `theme-import --source gogh|tinted|omarchy` selects a catalog; `--refresh` refreshes it explicitly. Gogh and Tinted cache validated effective palettes in `~/.cache/theme/color-catalog-*.json` (1,251 and 624 usable entries respectively at validation; six Gogh entries rejected; existing cached data retained on fetch failure). Only chosen palettes are installed. Local inputs include Base16/Base24 YAML, JSON/TOML palettes, Foot/Kitty/Alacritty/Ghostty, literal Xresources, KDE `.colors`, literal GTK named colors, and btop color files. Missing semantic ANSI roles for GTK/KDE/btop and local image input may be synthesized; no claim of exact whole-desktop recreation. `--wallpaper IMAGE` extracts colors without importing image assets. GitHub repository roots resolve an immutable commit and classify their tree. A recognized root primary palette identifies a complete theme pack: automatically use the native repository importer with installed-only app profiles and bundled wallpapers. Raw GitHub palette file URLs are accepted too; collections without an authoritative root palette retain a variant chooser. No upstream shell scripts, executable config, CSS rules, fonts, icons or window-manager behavior are installed. Selecting an Omarchy catalog entry now invokes the same native importer as `omarchy-import`, automatically detecting the primary palette, retaining supported authored app profiles and preserving selected wallpapers. No secondary file chooser. Generic local/GitHub palette inputs retain their chooser for ambiguous multi-palette sources. Both direct complete-repository URLs and Omarchy catalog selections from theme-import now keep installed application profiles only. Native Foot colors have precedence over portable terminal-color fallbacks; absent app configurations and icon profiles are omitted. Zed, GTK/Thunar, notifications and Sway continue to use generated local templates. Existing palettes without a native Foot profile are unchanged (326 compiler parity checks). Explicitly restored Venice From Above from pinned upstream commit f19b64add63932b855d9b3b4cd2cb8e46f16fdb3, with six original wallpapers (26,327,135 bytes), Foot/btop/browser color data and generated Cava profile; native Foot source, picker entry, contrast, chezmoi parity and 327/327 preflight verified. Removed only its exact retired repository entry; duplicate Venice alias remains retired. Active waveform-dark unchanged. No foreign scripts or new dependencies/services. Registry commit pins, retirement filtering, `--dry-run` and optional `--apply` are preserved. Dry-run/info analysis no longer copies upstream previews. Tested one-step dispatch, cancellation, failed import propagation and the actual isolated import pipeline with a local fixture repository (mocked clone), authored bright ANSI, wallpaper persistence, chezmoi, generated preview/index and preflight; scripts were not executed. Actual remote download through this new menu remains untested. Source/live parity verified.

`theme-import PATH_OR_URL [--name NAME] [--dry-run] [--apply]` uses `theme_engine.color_import` and `color_browser`. Imports live under `~/.config/theme/imported/colors`, synchronize through chezmoi, then use the existing theme compiler, duplicate suppression, contrast enforcement and picker index. Applying is opt-in via `--apply` or existing picker; existing notification, Thunar/GTK, terminal/TUI, Zed and other theme-set adapters are unchanged, including normal wallpaper policy. Fish completions require no network. Verified 11 input/generation fixture paths, actual Gogh/Tinted catalog downloads and effective-palette validation, FZF filter/ANSI handling, pinned GitHub/Omarchy dispatch with mock fetch, isolated real chezmoi import/compile/preflight/preview/deduplication and deployed source parity. No new palette installed or selected in the real user library during verification. Remote arbitrary repository import and visual reload of newly imported palettes still need real-use confirmation. No new packages or resident services.

### Omarchy catalog reconciliation
- `omarchy-import --catalog` prefers Omarchy's published validated registry catalog. Registry entries may pin a validated Git commit; the importer treats failure to fetch/check out that commit as an error rather than silently falling back to repository HEAD.
- If the registry CDN cannot be reached, the importer falls back to the current `omarchy.org/themes` gallery, then legacy catalog endpoints only as a final compatibility path.
- Each reachable catalog entry is refreshed from its Git repository with a shallow passive clone; one canonical JSON file is kept per repository and the resulting live import set is mirrored into chezmoi.
- Catalog names/provenance replace unreliable README title heuristics. Imports no longer listed are removed, except that an active-theme safeguard prevents deleting the live selection mid-run.
- During the 2026-11-01 live reconciliation, the registry hostname did not resolve from this machine, so the gallery fallback was used. It exposed 233 repositories; 232 were reachable. `https://github.com/ankur311sudo/gruvu` returned repository-not-found and is intentionally not replaced from an unofficial mirror.

### Wallpaper source policy (`theme-wallpaper-library` + `theme-wallpaper`)
- Repository discovery version 3 is theme-scope-aware: standalone repositories use their normal background directory, while themes inside shared monorepos are restricted to the canonical wallpaper root declared by that theme. Cached cycling applies the same filter, so even a legacy polluted manifest cannot expose sibling-theme images.
- The persistent root is `~/.local/share/theme/wallpapers/`. `assets/` is the shared matched/curated pool; `upstream/<theme>/` contains exact images shipped by repository-backed themes; `manifest.json` retains shared-library provenance/mappings.
- **Repository-backed Omarchy themes are repository-authoritative.** Community imports (`source.provider=omarchy`) and official GitHub-backed built-ins ignore the historical Wallhaven theme mapping and keep their own `upstream/<theme>/` images first; the unified offline index adds compatible local choices. Import/update now preserves those selected files before deleting the clone.
- First use remains daemonless but is now nonblocking: if the exact resolved Omarchy source lacks its local `upstream/` cache, or if its manifest predates repository discovery version 3, `theme-set` launches one detached `theme-wallpaper hydrate <theme>` worker and continues the local theme transaction. Legacy manifests are repaired with a blobless Git tree scan of the exact repository/ref; matching cached files are reused and only newly discovered backgrounds are downloaded. The worker runs network I/O outside the global theme lock, deduplicates concurrent hydration for the same selected palette, then takes `~/.local/state/theme/.lock` only for a required final wallpaper apply and re-checks active theme identity. A stale download can never overwrite a newer theme.
- **Wallpaper latency update (2026-11-26):** Wallpaper dispatch follows Sway border IPC and precedes GTK/editor reloads. Cold hydration attempts the first known scoped image with a bounded 12-second curl transfer, displays it under the active-theme lock, and repairs the provisional manifest using full discovery afterward. Transfer status is validated individually; a newer active theme cannot be overwritten. A short cold-loading notification and immediate solid fallback provide feedback. Display-sized derivatives were formerly prepared on demand. Superseded 2026-11-27: original-resolution images are displayed directly, no derivative resizing/recompression or warm workers; the persisted original pointer and source ownership are unchanged. See `wallpaper-library.md` for limits and evidence.
- Unified shared matching (2026-11-28): `wallpaper_match.py` reads a precomputed local index, max ten compatible individual images per theme. Own originals first; remembered compatible choice wins. No alias/semantic donor borrowing. Hard hue/lightness/chroma gates compare actual image pixels with the compiled palette. Twelve explicit solid palettes opt out; Venice engravings are exclusive. Missing/stale matches fail closed; existing import, sync and wallpaper-fetch workflows automatically refresh them on input change, without a watcher or service. No runtime image decoding for matching. See wallpaper-library.md.
- Non-repository palettes use the local color index or their own solid background. Repository hydration rechecks the current eligible list under the mutation lock. Historical Wallhaven theme mappings are ignored; vetted local images may be matched individually.
- Wallpaper binaries are local data and are not committed to Git. Repository candidate paths and theme source provenance remain in the managed theme JSON; shared-library source metadata remains in `manifest.json`.
- `wset` keeps wallpaper-change notifications intentionally minimal: successful image changes show only `Wallpaper changed`; raw filenames, extensions, and placement modes such as `webp (fill)` are not exposed in the notification UI.
- Sway binding: `Alt + Shift + M` opens `rofi-theme` (Ctrl+Shift+M released to Brave); `Win + Shift + W` and `Win + Ctrl + W` advance; `Win + Ctrl + Shift + W` goes backward.
- Full storage policy, commands, rebuild procedure, and verification are documented in [`wallpaper-library.md`](wallpaper-library.md).

---

## 3. Serialized Atomic Rethemer (`theme-set`)

Located at: [`~/.local/bin/theme-set`](file:///home/onyx/.local/bin/theme-set)

Correct ordering is preferred over detached fire-and-forget reloads. After change-aware promotion and reload gating, a verified same-theme no-op reapply on the live F16 took about **178ms** and changed no theme-state, Neovim-marker, or wallpaper mtimes. The verified dark -> light -> original round trip with two live Neovim instances took roughly **418-528ms per real switch**, while preserving Sway scale 1.30.

### Guarantees:
- **Single-Writer Mutation Lock:** `~/.local/state/theme/.lock` is held with `fcntl.flock()` across relative-theme resolution, staged compilation, atomic promotion, and live dispatch. Rapid or concurrent invocations serialize instead of sharing `.next/` concurrently.
- **Read-Only Preflight:** `theme-set --check <name>` and `theme-set --check-all` normalize palettes and render every template in memory without mutating live state. They reject invalid colors, unresolved template tokens, empty renders, or contrast-floor violations.
- **Author-App-Profile Precedence:** Per-app colors from the selected Omarchy repository override only that application's generated tokens; missing values fall back to the normalized palette. Workstation behavior remains authoritative. In particular, btop always keeps `theme_background=false` / `theme[main_bg]=""` even if upstream specifies a solid `main_bg`, preventing the known cached-background artifact.
- **Nonblocking Legacy Profile Hydration:** old imports without profile schema version 3 queue the one-shot `theme-upstream-apps hydrate <theme>` helper. It uses a blobless Git tree plus selected small blobs, runs outside the mutation lock, caches to `~/.local/share/theme/upstream-apps/`, and reapplies through normal serialized `theme-set` only when the same theme remains active. A measured legacy `all-hallows-eve` first switch completed in about 463 ms while its original app files hydrated afterward.
- **Two-Phase Staged Compilation:** All templates are rendered into the private, lock-protected `~/.local/state/theme/.next/` directory and validated before promotion. Private staging writes intentionally skip fsync because they are not live state; live targets still change only through the transactional promotion/rollback path. If any compile/preflight check fails, zero live files are modified.
- **Transactional Change-Aware Promotion:** Byte-identical targets are left untouched. Changed targets are promoted with `os.replace`, with private rollback copies retained in `.next/` until the whole promotion completes; a mid-promotion failure restores already-changed targets.
- **Scale-Ownership Preservation:** `theme-set` preserves the scale-derived Mako geometry, Swaybar font, and GTK font-size fields owned by `ui-sync`, so applying a theme changes colors without entering a template -> rescale -> template rewrite loop.
- **Change-Gated `/proc` Discovery:** Real theme changes scan `/proc` once for supported live applications; byte-identical same-theme reapplies skip the process walk entirely.
- **Payload-Aware IPC:** Commands that carry explicit theme values (Sway colors/wallpaper and GTK polarity/theme toggles) remain ordered under the mutation lock. Reload-current-config commands for Mako, Dunst, and Yazi are detached one-shots after atomic promotion because they contain no old theme payload; even if they finish later they reload the newest file. Generated-file consumers are dispatched only when their target changed. The expensive Gruvbox folder-icon recolor is likewise detached, but protected by its own file lock plus active-theme/accent checks so rapid switches converge to the newest theme.
- **Reliable Neovim Reload:** Live RPC calls surface Base46 errors, clear cached theme modules, and run to completion. A successful live RPC is also the disk-cache compile. When no Neovim socket exists, `theme-set` performs no invisible headless editor startup and intentionally leaves `~/.local/share/nvim/base46/current_theme` stale; `init.lua` already detects that mismatch and recompiles on the next editor launch. If live sockets exist but RPC cannot produce a valid cache, the bounded headless repair remains the fallback.
- **Cache-First Instant Picker:** `theme-sync` precompiles `~/.cache/theme/picker-index.json`; normal `rofi-theme` startup reads that compact row snapshot instead of reparsing 327 JSON files or scanning source trees for freshness. Existing cache is shown immediately; a missing cache is the only automatic recovery sync, while Ctrl+R is the explicit refresh. Enter emits no replacement rows and returns immediately, so the Rofi overlay disappears before application IPC begins. A detached one-shot `--apply-worker` runs the validated `theme-set` transaction; failures raise a notification and are persisted in `~/.local/state/theme/last-picker-apply.log`. A latest-request token drops stale not-yet-started workers and the mutation lock orders already-running transactions.

**Picker and dispatch update (2026-11-26):** The normal menu open reads the current name and compact index only, avoiding an active-palette parse and cache-directory scan. Errors and inspection still load the active palette as needed. The picker worker forwards the latest request token to `theme-set`, which checks it again inside the mutation lock; obsolete queued requests are skipped before mutation. The outer worker timeout was removed so a partially promoted transaction cannot be killed by that timeout; individual IPC/RPC operations retain their existing bounds. Foot palette updates remain first, and Sway/GTK/wallpaper dispatch now precedes Neovim RPC, with the mutation lock held throughout. Isolated testing with a simulated 400 ms editor stall moved the Sway call from 401.838 ms to 1.346 ms; this is dispatch timing, not measured display repaint or end-to-end switch time. Interleaved picker backend medians were 23.4 ms before and 25.2 ms after (five samples each), so no startup speedup is claimed. All three live files match their canonical sources; 339 picker rows, Rasi validation, dark/light preflight, stale-token and simulated ordering checks passed. Actual graphical acceptance and live switch timing remain to be measured. Active palette and all theme definitions remain unchanged.

Live profiling on 2026-11-03 measured the picker backend at about 25-42 ms typical (30 ms median, 57 ms worst in the sample), same-theme no-op apply at about 58-70 ms after GTK/no-op gating, and a real Blackgold <-> Cobalt2 round trip at about 84 ms per direction after moving the 300+ ms icon-tree recolor off the critical path.

---

## 4. Live Hot-Reload Mechanisms

| Application | Hot-Reload Mechanism | Latency | Details |
| :--- | :--- | :--- | :--- |
| **Sway** | Batched `swaymsg` IPC | ~8ms | Updates `client.focused`, `focused_inactive`, `unfocused`, `urgent` borders and swaybar statusline/workspaces without reloading the window manager. |
| **Alacritty** | File Watcher / Inotify | Instant | `~/.config/alacritty/alacritty.toml` imports `~/.local/state/theme/alacritty.toml`. Authored Omarchy ANSI/cursor/selection colors win when present; font/keybindings remain local. |
| **Kitty** | Config include + signal | Instant | `~/.config/kitty/kitty.conf` includes generated `kitty-colors.conf`; upstream ANSI, cursor/selection, tab, border, URL, and mark colors are preserved without importing font/window/keybinding settings. |
| **Foot** | Authored profile -> Foot config + server-owned PTY OSC broadcast | Instant terminal palette; TUI redraw app-dependent | `theme-set` ports authored Alacritty/Kitty colors into generated `foot-colors.ini`, then discovers the live session PTYs from **immediate child processes of `foot`**, not `footclient` (an IPC process with no PTY child). OSC 10/11/12/17/19 and all 16 OSC 4 entries update each live terminal before Neovim's RPC redraw. A source/live test delivered OSC to 2/2 Foot terminals; a single payload per PTY avoids resets and per-command relaunches. Foot's SIGUSR1/SIGUSR2 only select cached dark/light sections, not reload the generated include; the `footclient` wrapper includes current colors for new windows. Explicit RGB cells inside Codex/OpenCode/other TUIs still require that app to redraw. |
| **Neovim (NvChad)** | Verified RPC via Unix Domain Sockets | Bounded | Queries live sockets in `$XDG_RUNTIME_DIR/nvim.*`, clears the selected theme module from Lua's cache, reloads Base46 with `vim.g.system_theme_sync = true`, and treats the resulting shared Base46 disk cache as current only after RPC/headless compilation succeeds. |
| **Zed** | Atomic file + `os.utime` touch | Instant | Atomic rewrite of `~/.config/zed/themes/nvchad-system.json` followed by an `os.utime` touch on `~/.config/zed/settings.json`. |
| **btop** | Direct POSIX signal | ~2ms | Sends `SIGUSR2` directly to discovered `btop` PIDs via `os.kill`. |
| **Mako / Dunst** | Daemon Control CLI | ~5ms | Dispatches `makoctl reload` or `dunstctl reload`. Updates notifications, OSD sliders, and system alerts. |
| **Yazi** | Data Distribution Service (DDS) | ~4ms | Broadcasts `app:theme` to all active instances using `ya emit-to 0 app:theme`. |
| **GTK 3 / 4** | GSettings IPC / On-Launch | ~10ms | Updates GSettings `color-scheme` and `gtk-theme` over D-Bus for newly launched apps. Running GTK3 file managers (Thunar/Nemo) do not hot-reload in-place without a resident settings daemon (see Section 6). |

---

## 5. Legibility, Contrast & Styling Invariants

### 1. Exact authored palette policy (2026-11-27)
- User requires original developer colors without automatic contrast correction. Schema normalization, primary palette conversion and runtime compilation no longer adjust authored lightness, enforce surface polarity, or rewrite Base16 slots from Base30 aliases. Authored Base16, Base30, semantic and native app roles remain distinct; new normalized records retain original Base16 under authored.base_16. Missing UI roles can still be synthesized for local apps that lack upstream settings; these are not modifications of authored values.
- Authored palette contrast is diagnostic only. Low contrast, including intentional dim text and bright ANSI colors, is not a preflight failure. Generated menu selection roles separately enforce the shared focus contrast floor. Existing terminal, btop and Mako profiles retain supplied colors; btop explicit main_bg is honored, absent values inherit terminal background. Earlier contrast-floor documentation and checks are superseded.
- Base46 themes are rebuilt from original local Lua sources. Older Omarchy records recover primary roles where preserved in authored.semantic/base_30; original terminal profiles are used unchanged. Historic overwritten colors without saved originals cannot be guaranteed restored without retrieving upstream data. Venice From Above primary Base16 recovered from pinned colors.toml (f19b64add63932b855d9b3b4cd2cb8e46f16fdb3); all 22 explicitly authored Foot roles independently match pinned foot.ini. Other old imported sources have not been exhaustively fetched/reverified.
- Deliberately low-contrast fixture preserves ANSI 0–15, foreground and selection exactly and passes structural validation. Rebuilt 332 themes; all passed preflight, every picker swatch matches the effective runtime palette. Five distinct variants reappeared through existing dedupe rules (darcula-dark, flexoki, flexoki-light, solarized_light, tokyodark); previously retired themes remain excluded. Active theme changed during work; no forced application performed. Backup: ~/.local/state/theme/exact-palette-_d7lfshf.
- Wallpaper observation: Venice original 3160x2143 JPEG is intact; at inspection swaybg used a 1920x1302 quality-95 JPEG derivative on the 1920x1200 panel at scale 1.35. Superseded: user requested original-resolution rendering. Verified swaybg now opens original Venice image 04 (3160x2152); old derivative cache is inert. Offline comparison and rollback details in wallpaper-library.md.

### 2. Yazi Light & Dark Hot-Reload Contrast
- **The Problem:** In `~/.config/theme/templates/yazi.toml`, unstyled files previously had `{ mime = "*", fg = "{{white}}" }`. In light mode, this resulted in white-on-white unreadable text on running instances.
- **The Fix:** Changed fallback rules to dynamic `{{fg}}` (`{ mime = "*", fg = "{{fg}}" }`) and inverted bars to `{ fg = "{{bg}}", bg = "{{fg}}" }`.
- **DDS Reload:** `theme-set` broadcasts `ya emit-to 0 app:theme` on every switch so running Yazi sessions adapt immediately without restarting.
- **Manual Keybind:** Bound `<F5>` in `~/.config/yazi/keymap.toml` to `app:theme` for on-demand reload.
- **Square Geometry:** Yazi 26.9.1 separates indicator bar padding from styles. The shared template sets `[indicator].padding` to `▐` and `▌` for hard, rectangular selection ends and zero-width status separators via `[status].sep_left` / `sep_right`. `full-border` uses `ui.Border.PLAIN` in managed `init.lua`; it is applied on the next Yazi launch, independent of theme color updates. The old rounded glyphs `` / `` are no longer generated. On 2026-11-07 the **live** template was found out of sync despite the correct chezmoi source; theme switches thus restored the old glyphs. Synced source to `~/.config/theme/templates/yazi.toml`, explicitly cleared `[tabs].sep_inner` and `sep_outer`, then used `theme-set <current>` to regenerate the active theme without changing the selected palette. Verified `[indicator].padding`, `[tabs]` separators, `[status]` separators, and no rounded glyphs in the regenerated file. When the live template is stale, editing only the generated `~/.local/state/theme/yazi.toml` is not durable.

### 3. Historical Rofi theme picker and shared layout

The layout notes below describe the legacy renderer. Current default: patched Foto for all normal managed Wayland application and selection menus; Fuzzel/Rofi/GTK retained as fallback. See [launcher reference](../system/desktop/launchers.md) for the live routing and measured benchmarks.
- **Shared general menu layout (2026-11-27):** Nine Rasi files now share menu-common.rasi, derived from the unchanged theme-picker geometry. Iosevka 15pt, logical 640px default width (740px for long entries, 800px cheatsheet), 1px borders, dynamic list height, selected accent underline and active theme colors. Windows uses five icon rows; system palette, games/FPS, audio, mic and default bookmarks use Rofi. Clipboard, network, screenshot buffer and floating web search inherit the same layout. Specialized wallpaper grid, bottom web search, power tiles, main Fuzzel launcher and theme picker unchanged. Actual native Rofi dummy selection passed for Windows and system palette; mocked dispatch, Rasi parsing, source/live parity and zero lifecycle findings verified. Graphical screenshot capture unavailable; visual review still pending. No VM action invoked. Backup: ~/.local/state/theme/menu-unify-ryfz2j_k.
- **Exact-ID deletion (2026-11-27):** Ctrl+D now deletes the selected canonical theme ID even when active. `theme_engine.theme_delete` holds the shared theme-set mutation lock, validates and applies a fallback (prefer Ash, Gruvchad, default-dark, then another available theme) before removing an active palette. It backs up targeted live/chezmoi sources and retirement policy, removes exact imported/custom sources, retires upstream Base46 entries without changing the checkout, recompiles and verifies the remaining library. On failure it restores backed-up source files and attempts recompilation. Last usable theme and failed fallback remain protected. No picker layout change. Six isolated mocked deletion tests and live Rofi callback dispatch passed; source/live parity and Rasi validation verified. Actual user palette deletion not performed in testing. Backup of previous handler: `~/.local/state/theme/delete-handler-backup.ZDDfYR`.
- **Palette retirement (2026-11-27):** At user request, removed 19 imported palette files from live and canonical source, including an additional Venice alias exposed by recompilation; excluded upstream `rosepine-dawn` from compilation without modifying the Base46 checkout. The old hidden-palettes mechanism is removed. Managed `~/.config/theme/removed-palettes.json` records retired sources/reasons; normal full Omarchy reconciliation and catalog discovery skip these repository identities, while Base46 compilation skips the retired upstream entry. Explicit URL import remains possible. All 320 remaining compiled themes passed preflight; retired cache JSON, generated previews and Neovim artifacts are absent. Rollback files are in `~/.local/state/theme/retirement-backup.dX35iF`. Original wallpaper assets are untouched. Selected close matches and low-diversity themes were curated subjectively; established distinct variants remain.
- **Native ANSI fidelity (2026-11-27):** Omarchy importer now retains primary palette ANSI 0–15 and named normal/bright equivalents in terminal profiles when no authored app-specific override exists. Verified pinned upstream colors for `matrix` and `the-matrix`; their yellow roles are intentional, not generic engine substitutions. Restored bright yellow `#d4d66a` and `#e2ffb0` respectively, alongside other authored ANSI values. Adequate-contrast values remain exact; low-contrast roles retain existing accessibility policy. Both source palettes updated, all 320 themes validated, current `the-matrix` reapplied with `--no-nvim` and live Foot regular/bright yellow verified. Older imports other than these two have not been backfilled.
- **Typography:** `Iosevka Nerd Font Mono` matches the current system UI/terminal family. The picker uses 15pt body/prompt text and a 10pt hint row, with taller rows, a narrow active-theme marker, and aligned spectrum swatches.
- **Spectrum Swatches:** Shows eight effective Foot palette colors (background, ANSI 1–6, foreground) as compact circular glyphs in the same aligned columns and spacing. `theme_engine.picker_index` compiles the version-2 index from the same runtime normalization and merged app profiles as theme-set; `theme-sync --refresh-picker` rebuilds only this index from the existing cache. Successful theme apply refreshes its row after any lazy profile changes. Ctrl+I reads the effective normalized system palette. Square swatches remain rejected; layout unchanged. The list also displays dark/light polarity and the total number of themes.
- **Selection:** Selected items use accent-colored text and a thin accent underline instead of a solid selection fill; search and list are separately outlined with sharp corners.
- **Dynamic Active Marker:** The current theme family is first and the actual selected theme receives a compact `›` marker in a fixed-width column. Recognized `_light`, `-light`, `_lighter`, and `-lighter` variants are grouped after their base or dark counterpart using the visible name (ignoring `omarchy-`); even when the light theme is active, the dark/base row remains first. Fuzzy matching is retained but Rofi score sorting is disabled so filtering preserves this order.
- **Friendly Picker Names:** The visible picker label strips only the leading `omarchy-` provider prefix (`omarchy-everforest` displays as `everforest`). The Rofi row value, `info` metadata, index keys, active-theme identity, swatches, and apply/delete/HUD targets retain the canonical name. This is done in `rofi-theme` at display-render time so cache regeneration does not undo it and theme sources are never renamed.
- **Geometry:** The picker is 640px wide with seven visible rows, 12px vertical row padding, a restored 1px outer focus border, separate 1px search/list borders, thin row dividers and a 3px scrollbar handle (2026-11-27; supersedes the rejected 580px/14-row layout). The eight circular swatches, dark/light labels and keybindings remain unchanged. Pango measurements across 339 emitted rows at the configured font found a maximum width of 526px; both Everforest active-variant ordering cases, Rasi validation and deployed source parity passed. Actual compositor-rendered appearance awaits user review. Selection does not alter row geometry. `network-menu.rasi` follows the same Iosevka/sharp-corner language at 420px wide, while the bottom `tsoding.rasi` launcher remains full-width and intentionally compact.

### 3a. Compact Fuzzel App Launcher
- The `Alt + Space` application launcher keeps its compact 36-character width, 10-row list, sharp border, and scale-derived row/icon sizing.
- `image-size-ratio=0.58` enables Fuzzel's native large selected-application preview only when filtering down to a few matches, so a single result can show a larger application/logo preview without making the normal full app list bulky.
- Generated web favorites use explicit icon assets; for example, `GitHub Profile: kmanisk` resolves to the managed `github.svg`, so the GitHub logo is available to both the list row and the large preview.

### 3b. Shared Windows menu (current 2026-11-10)

The existing `rofi-windows` Fuzzel/Rofi styling and five compact, icon-backed action rows are preserved. Only the installed Nano11 VM is routed: Open Windows, Show Windows FPS / UPS (Right Ctrl+D hint), Stop Windows, Restart Windows and Force Stop Windows. The removed X-Lite guest is not displayed and cannot be recreated by the menu. The menu remains on-demand and themed; no new daemon or theme-template change.

### 4. Notification & OSD Styling (Mako)
- **Contrast Fix:** Replaced solid opaque background accents with translucent alpha fills (`progress-color=over {{accent}}45`) to prevent unreadable white text on bright yellow/gold accents.
- **Dynamic Theming:** Volume, Brightness, Screenshot alerts, and Night Light notifications dynamically inherit the active theme accent.

### 5. Sway Tabbed & Border Accents
- **Calm tab surfaces across all 339 themes (2026-11-07):** Base16 `BASE01` is sometimes a saturated palette color rather than a usable window-title background. Rebecca's original `#663399` tab with `#9a8ea7` text had only `2.72:1` contrast; Moonlight's `#403c64` tab with `#ef43fa` text had `3.35:1`, using a neon-pink `base_30.white` alias rather than intended `BASE05`. Six active-tab text combinations failed a `4.5:1` audit. Some themes (e.g. Gold Rush) also had overly bright/chromatic tabs despite adequate contrast.
- Sway-only `tab_active_bg` and `tab_inactive_bg` now blend the authored `BASE00` background with neutral white (dark themes: 12%/2.5%) or black (light themes: 8%/1.5%), keeping the original theme undertone but avoiding full-strength purple/gold/cyan surfaces. Selected titles use palette `BASE05` rather than aliased `white`/`BASE07`, and selected, inactive and urgent tab text is adjusted for at least `4.5:1` contrast against its **actual tab background**. Inactive titles use a dimmed `BASE05` rather than imported `grey_fg` aliases that could themselves be saturated gold/pink syntax accents. Application colors and original palette JSON are not changed.
- Focused borders retain the theme's authored accent hue and `3.0:1` contrast against the window background. Inactive borders retain the background/accent blend at `1.7:1`; the accent therefore appears as a narrow focus line rather than a saturated full-width tab. Swaybar focused/active/inactive workspace labels share these same legible text and surface roles.
- Live batched `swaymsg`, managed templates (`sway.conf`, `swaybar.conf`) and generated `80-theme-colors.conf` use matching roles and survive Sway reloads. `theme-set --check-all` and independent per-theme active/inactive/urgent text and surface tests passed **339/339**, including light themes, Rebecca and Moonlight. Applying the already-active theme regenerated the templates; the remote shell lacked `SWAYSOCK` during its first live-IPC attempt, so the matching 11 Sway color commands were applied directly under the existing theme lock with the verified socket. Live `get_bar_config` values then matched source tokens; `sway-check` passed with zero errors/warnings. This is a quantified contrast/consistency check, not a visual inspection of all 339 themes.
  ```text
  client.focused          {{border_focus}} {{tab_active_bg}} {{tab_active_fg}} {{border_focus}} {{border_focus}}
  client.focused_inactive {{border_muted}} {{tab_inactive_bg}} {{tab_inactive_fg}} {{border_muted}} {{border_muted}}
  client.unfocused        {{border_muted}} {{tab_inactive_bg}} {{tab_inactive_fg}} {{border_muted}} {{border_muted}}
  ```

### 6. btop Upstream Cache Bypass & Terminal Canvas Theming
- **The Problem:** 
  1. When switching from dark to light themes, `0.00W` retained a hardcoded black background block, and the CPU graph area showed a temporary dark block before its next collection tick.
  2. In upstream btop ([`src/btop_draw.cpp`](https://github.com/aristocratos/btop/blob/main/src/btop_draw.cpp)), `bat_meter` is declared as a function-local static variable: `static Draw::Meter bat_meter {10, "cpu", true};`. Unlike `cpu_meter` or `mem_meter`, `bat_meter` is never re-instantiated on reload or resize; its internal `cache` array permanently retains the first-rendered ANSI sequence ending in `Fx::reset`.
  3. When `theme_background = true`, `Fx::reset` bakes the dark 24-bit RGB background (`\x1b[48;2;...m`) into the cache. When drawing `0.00W` (which specifies only foreground color via `Theme::c("title")`), the text inherits the cached dark background. On AC power, watts and battery percentages are constant, keeping the stale block visible indefinitely.
- **The Fix:**
  - Configured `theme_background = false` in `~/.config/btop/btop.conf`.
  - Configured `theme[main_bg]=""` in `~/.config/theme/templates/btop.theme`.
  - When `theme_background = false` and `main_bg` is empty, btop outputs `\x1b[49m` (the ANSI sequence for "terminal default background").
  - This delegates background rasterization directly to Alacritty's active theme. `Fx::reset` caches `\x1b[49m` rather than a hardcoded dark RGB background, completely eliminating the dark block behind `0.00W` and preventing graph transition artifacts.
  - Live reloads continue via `SIGUSR2` dispatch in `theme-set`.

### 7. Historical WCAG Contrast Enforcement Engine (superseded by exact-color policy)
- **The Problem:** In monochrome or low-contrast imported themes, graph curves and box borders collapsed into visually identical or illegible shades against the background.
- **The Engine:** Implemented WCAG 2.1 relative luminance and contrast ratio calculations inside `~/.local/bin/theme-set`:
  - Enforces a minimum contrast ratio of `4.0:1` against the active background (`bg`) for all graph gradients and box borders.
  - If a color fails the threshold, the engine iteratively adjusts lightness in HSL color space until the target contrast ratio is met.
  - Distinct, dedicated color tokens are computed automatically across every theme (CPU: blue→yellow→red, Download: teal→cyan→blue, Upload: magenta→purple→orange, Memory/Disks: distinct dedicated gradients, Box borders: accent/teal/orange/purple) without manually editing individual theme JSON files.

---

## 6. GUI File Manager Runtime Theme Reload Investigation

Empirical evaluation to determine whether in-process runtime theme hot-reloading is possible for GUI file managers on vanilla Sway without a persistent daemon.

### Investigation & Baseline Results

| Metric | Thunar | Nemo | PCManFM-Qt |
| :--- | :--- | :--- | :--- |
| **Package / Version** | Thunar `4.20.10` (Xfce 4.20) | Nemo `6.6.4` (Cinnamon) | PCManFM-Qt `2.4.1` (LXQt) |
| **Toolkit** | GTK3 (`3.24.52`) | GTK3 (`3.24.52`) | Qt6 (`6.7.5` / `libfm-qt6`) |
| **Wayland Backend** | Native Wayland (`xdg_shell`) | Native Wayland (`xdg_shell`) | Native Wayland (`qt6-wayland`) |
| **PID Stability During Test** | `114677` (unchanged) | `134439` (unchanged) | N/A (tested restart) |
| **Did Theme Visually Change Live?** | **No** | **No** | **No** (requires restart) |
| **Did User `gtk.css` Reload In-Place?** | **No** (cached in memory) | **No** (cached in memory) | N/A (`qt6ct` palette) |
| **Window & Directory State Intact?** | **Yes** | **Yes** | **Yes** (if untouched) |

### Technical Root Cause in GTK3 on Vanilla Sway
1. **User CSS Caching:** In GTK3, `~/.config/gtk-3.0/gtk.css` is parsed once at application launch into the default CSS provider at `GTK_STYLE_PROVIDER_PRIORITY_USER` (800).
2. **Lack of Inotify Watcher:** GTK3 does not watch `gtk.css` on disk. When `theme-set` rewrites `gtk.css`, running GTK3 windows never re-parse the file.
3. **Overriding Theme Definitions:** Because `gtk.css` defines `@define-color window_bg_color ...`, its initial in-memory stylesheet continues overriding the system theme even if `GtkSettings` receives a property change.
4. **Wayland / Sway Architecture:** Outside of a desktop environment with a persistent settings daemon (`gsd-color`, `xsettingsd`), GTK3 applications only parse `settings.ini` and `gtk.css` from disk at startup.

### Decision Outcome: Decision C
```text
GTK3/THUNAR (AND NEMO) CANNOT RELIABLY HOT-RELOAD UNDER OUR CURRENT SWAY ARCHITECTURE
```
- No artificial reload is faked.
- Thunar is preserved as the default system file manager.
- PCManFM-Qt-specific restart wrappers have been stripped from `theme-set`.
- Zero resident daemons are introduced, honoring system resource invariants.

### Thunar Compact Presentation, Sidebar Theming, and Xfconf Baseline

To match standard GTK file chooser ergonomics and avoid bloated visual metrics:

1. **Sidebar Color Invariant:** In `dot_config/theme/templates/gtk.css`, sidebar items inherit `color: {{white}}` (theme foreground) rather than `color: {{accent}}`. Only the selected shortcut (`treeview:selected`) and active hover states receive background pill highlighting (`{{one_bg2}}` / `{{one_bg}}`).
2. **Compact Details View:** `~/.config/xfce4/xfconf/xfce-perchannel-xml/thunar.xml` enforces `last-details-view-zoom-level = THUNAR_ZOOM_LEVEL_25_PERCENT` (16px symbolic icons) and visible columns `THUNAR_COLUMN_NAME,THUNAR_COLUMN_SIZE,THUNAR_COLUMN_TYPE,THUNAR_COLUMN_DATE_MODIFIED`.
3. **Breadcrumb Pathbar:** `last-location-bar = ThunarLocationButtons` renders breadcrumb path buttons with subtle borders and theme-accented active path nodes. Both `.location-bar button:checked` and `:active` (along with nested `label` nodes) explicitly enforce `color: {{white}}` against `background-color: {{one_bg2}}` to prevent invisible text collisions in themes where `one_bg2` equals `accent` (such as `windows-dark-mode`).
4. **Clean Navigation Bar:** Toolbar items suppress new-tab, new-window, and split-view icons (`new-tab:0, new-window:0, toggle-split-view:0`), presenting only necessary navigation and search controls.
5. **Session Tab Hygiene:** `last-restore-tabs = false` prevents accumulated tabs from previous sessions from reopening upon launch.
6. **Dynamic Multi-Scale Folder Recolor Hook:** `dot_config/theme/hooks.d/executable_20-thunar-folder-color.py` iterates across all icon sizes in `~/.local/share/icons/Gruvbox-Plus-Dark/places/` (`16`, `22`, `24`, `32`, `48`, `scalable`), mapping `class="ColorScheme-Text"` paths on folders to `class="ColorScheme-Highlight"` and dynamically updating the highlight color to `target_accent`. This eliminates hardcoded Gruvbox cream/yellow icons (`#ebdbb2`) across compact list views.


---

## 7. Maintenance & Dotfile Safety

- **Chezmoi Invariant:** All configuration changes are tracked via `chezmoi add`.
- **MangoHud Invariant:** `~/.config/MangoHud/MangoHud.conf` remains protected and is never modified by automated retheming tools.
- **Resource Discipline:** Zero background daemons, cron loops, or resident inotify wrappers are introduced.

---

## 8. TUI Daily-Driver Expansion Roadmap

Candidate terminal applications for integration into the `theme-set` compiler pipeline, evaluated for daily utility, resource efficiency, and hot-reload mechanism:

| Application | Category | Hot-Reload Mechanism | Integration Feasibility | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **CAVA** | Audio Visualizer | POSIX Signal (`SIGUSR1`) | **Immediate / Native** | `pkill -USR1 cava` instantly reloads `~/.config/cava/config` with active theme gradients without stopping audio capture. Template already exists. |
| **FZF** | Interactive Fuzzy Finder | Shell Env File / Hook | **Instant** | Writes `~/.local/state/theme/fzf.sh` (or `fzf.fish`) setting `$FZF_DEFAULT_OPTS="--color=..."`. Sourced on shell prompt or subshell invocation; no restart required. |
| **BAT & DELTA** | Pager / Git Diff Viewer | Environment variable / Theme file | **Instant on invocation** | Generates dynamic tmTheme or passes `--theme` / sets `BAT_THEME` / `DELTA_FEATURES` dynamically based on dark/light mode. |
| **Lazygit** | Git TUI Client | Atomic config write (`config.yml`) | **On-focus / Launch** | Configures `gui.theme` palette dynamically. Light and responsive. |
| **Zellij** | Terminal Multiplexer | CLI Action IPC | **Instant** | Dispatches `zellij action switch-theme <name>` over runtime IPC socket to switch all panes and tabs live. |
| **Fastfetch** | System Information Fetch | Config generation (`config.jsonc`) | **Instant on invocation** | Injects theme primary accent into logo and key colors. |
| **Spotify-Player / NCspot** | Music Player TUI | Config rewrite + IPC | **Fast** | Generates TOML theme file; can be reloaded via IPC command. |

---

## 9. Future Plans: Dynamic Browser UI Retheming (Brave / Chromium)

### 9.1 Feasibility & Trade-Off Analysis ("Is It Worth It?")

Harmonizing browser window chrome (tab strip, toolbar, URL bar, bookmark bar) with active system themes (Nord, Gruvbox, Dracula, etc.) is a common rice goal. However, an objective engineering assessment reveals specific trade-offs:

1. **Surface Area Disparity:** In daily usage, web content accounts for >90% of screen area. Web pages render their own independent styles (e.g., GitHub dark, YouTube, docs), leaving only the top 70-80px window chrome responsive to theme colors. Without page-level retheming (such as Dark Reader or `omarchy-web-retheme`), high-contrast discrepancies can occur between browser chrome and page content.
2. **Reload Friction vs Zero-Daemon Invariant:** Modern Chromium processes do not monitor arbitrary user configuration files on disk. Live color updates require either browser restart, policy reload, or extension reload.
3. **Verdict:** Full unpacked extension generation (Matugen model) introduces significant reload friction for minimal visual payoff. Conversely, the **Enterprise Managed Policy model (Omarchy approach)** and the **GTK+ surface bridge** provide clean, zero-friction candidates suitable for an on-demand hook if browser accent matching is desired.

### 9.2 Architecture Approaches Evaluated

| Feature | Option A: Enterprise Managed Policy (`BrowserThemeColor`) | Option B: Matugen Unpacked Extension | Option C: GTK+ Theme Bridge |
| :--- | :--- | :--- | :--- |
| **Origin / Precedent** | Omarchy system architecture | Hyprland / Matugen rices | Native Chromium Linux integration |
| **Target Path** | `/etc/brave/policies/managed/theme.json` | `~/.local/share/browser-theme/manifest.json` | `~/.config/gtk-3.0/gtk.css` |
| **Color Generation** | Internal GM3 Material You engine calculates tints from seed hex | Exact RGB arrays defined in Matugen manifest template | Window controls and accent borders derived from GTK |
| **Hot-Reload Trigger** | Automatic on launch; `brave://policy` reload button live | Requires manual extension reload in `brave://extensions` | Window recreate or relaunch |
| **Privilege Scope** | Requires directory permission in `/etc/brave/policies/managed` | Pure user space (`$HOME`) | Pure user space (`$HOME`) |
| **UI Artifacts** | Displays "Managed by your organization" in settings | Requires persistent Developer Mode toggle | Clean native appearance |

### 9.3 Technical Specifications for Future Implementation

#### Approach A: Managed Policy Hook (Recommended for Automation)

Chromium supports setting a centralized theme color via the `BrowserThemeColor` enterprise policy. The policy accepts any valid hex string (e.g. `"#81a1c1"`).

1. **One-Time Provisioning:**
   ```bash
   sudo mkdir -p /etc/brave/policies/managed
   sudo chown -R $USER:$USER /etc/brave/policies/managed
   ```
2. **Theme Hook Integration:**
   An executable hook `dot_config/theme/hooks.d/executable_60-browser-theme.sh` consumes `$THEME_ACCENT` (or `palette.accent` from `~/.local/state/theme/colors.sh`):
   ```bash
   #!/usr/bin/env bash
   POLICY_DIR="/etc/brave/policies/managed"
   if [ -d "$POLICY_DIR" ] && [ -w "$POLICY_DIR" ] && [ -n "${THEME_ACCENT:-}" ]; then
       cat > "$POLICY_DIR/theme.json" <<EOF
   {
     "BrowserThemeColor": "${THEME_ACCENT}"
   }
   EOF
   fi
   ```
3. **Execution Contract:** Runs synchronously as part of `theme-set` execution, maintaining zero background daemons.

#### Approach B: Unpacked Extension Template (Recommended for Standalone User Space)

If system directory modifications are disallowed, Matugen can output an unpacked theme extension:

1. **Manifest Template:** `~/.config/matugen/templates/browser-theme/manifest.json`
   ```json
   {
     "manifest_version": 3,
     "name": "Dynamic System Theme",
     "version": "1.0",
     "theme": {
       "colors": {
         "frame": [{{colors.surface.default.rgb | replace: "rgb(", "" | replace: ")", ""}}],
         "toolbar": [{{colors.surface_container.default.rgb | replace: "rgb(", "" | replace: ")", ""}}],
         "tab_text": [{{colors.on_surface.default.rgb | replace: "rgb(", "" | replace: ")", ""}}],
         "tab_background_text": [{{colors.on_surface_variant.default.rgb | replace: "rgb(", "" | replace: ")", ""}}],
         "button": [{{colors.primary.default.rgb | replace: "rgb(", "" | replace: ")", ""}}]
       }
     }
   }
   ```
2. **Usage Flow:** The folder `~/.local/share/browser-theme` is loaded once via `brave://extensions` under Developer Mode.

## Exclusive Venice artwork

Venice From Above is an exclusive wallpaper owner (2026-11-28): its six original engravings are reserved for the exact canonical theme venice-from-above. It is excluded from shared light-artistic pools and alias/identity/semantic donor resolution, including alternate theme IDs for the same repository. Other light themes retain normal eligible donors and color-matched local artwork. All 332 compiled palettes were checked; the 11 former borrowers resolve to other donors, and all other donor assignments are unchanged. No artwork files deleted, palettes edited, or active wallpaper deliberately switched. Backup: ~/.local/state/theme/venice-exclusive.pdST8v. Actual desktop cycling not tested.

**Neo retirement (2026-11-30):** Removed the Neo-specific palette generator and staging block from theme-set after uninstalling both Matrix animation packages. Current-theme read-only preflight passed; active palette unchanged. No live theme apply or compositor reload.

**Exclusive wallpaper collections (2026-11-30):** Extended Venice-only protection to 23 curated identities (21 installed, two reserved retired themes). Central wallpaper_policy.py and shared matcher enforce original-only stacks and prevent shared export/import, including repository aliases and exact duplicate hashes in the eligible inventory. Policy-stamped indexes fail closed when outdated; existing maintenance rebuilds offline with cached profiles. All 331 compiled themes verified; Batman 14 original/0 shared, palette preflight PASS, active wallpaper unchanged. No palette definitions, UI, services or wallpaper files changed. See wallpaper-library.md.







**Search ranking convergence (2026-11-30):** Shared menu_search.py handles native bookmark and theme-picker ranking: literal visible name > literal metadata > fuzzy-only fallback, preserving unfiltered order. General Rofi normal matching and Fuzzel exact matching avoid scattered-character false positives; no layout, theme palette, or apply/delete backend changes. See docs/system/desktop/sway.md for verification and rollback.



**Foto theme picker (2026-11-30):** At user request, the existing rofi-theme entrypoint now prefers a dedicated locally patched Foto v0.2.5 Rust renderer (upstream c121939acce8e4cd3b2c38708d4daa80bf5a1646). Uses native Wayland software rendering with the 650x380 split pane, Iosevka 17px, current Fuzzel theme colors, active-first ordering and live selection swatches from picker-index. Ctrl+I toggles compiled/authored Base16 details, effective terminal BG/FG and authored accent (not the previous GTK full effective role inspector). Ctrl+R/D close the picker, dispatch the existing sync/delete backend and reopen with the refreshed index; Enter queues the existing ordered apply worker. No new mutation logic. Escape cancels. Name-first substring search and metadata fallback, no scattered-letter matching; Tab/arrows/page navigation. Coalesced selection animation timers prevent accumulating overlapping tick chains. Selection animation remains timer-based at approximately 60 Hz; true continuous pixel scrolling is not implemented. No permanent process, package installation or services. Python adapter remains on demand; no GTK in normal Foto frontend. Explicit rofi-theme --gtk and --rofi retain both previous frontends; missing/failed Foto renderer falls back to GTK. Existing Alt+Shift+M/Ctrl+Shift+M bindings unchanged. Alt+Space Fuzzel, bookmarks, web search and GTK/Rofi fallback source checksums unchanged. Canonical binary under dot_local/libexec/foto-theme, patch/license/rebuild instructions under dot_local/src/foto-theme, adapter under dot_local/lib/theme_engine/foto_picker.py. Build job 34e4a37bef674ab6 succeeded. Six synthetic action tests in isolated headless Sway passed (active and filtered apply IDs, sync/delete command protocol, info toggle and cancellation); deployed adapter selected current ID in --foto-test without mutation. 330 real rows built in 19.5ms. Renderer initial PSS 12.62 MiB, after 30 Down presses 13.65 MiB, 470ms CPU over 2.6s sample; deployed adapter + renderer 23.60 MiB PSS (10.85 + 12.75) in isolated compositor at scale 1, not directly comparable to earlier live GTK 65.36 MiB at scale 1.35. Actual live screenshot checked; first interactive test contaminated by a real keystroke, subsequent isolated tests corrected wtype modifier order. No real apply/delete/sync, physical scrolling or live-scale matched resource benchmark performed; interactive acceptance pending. Backup: ~/.local/state/theme/foto-picker-deploy.ZsVP0J/rofi-theme. Rollback by restoring this canonical launcher and targeted apply, or use --gtk immediately. Lab evidence: ~/.local/state/foto-lab.nX6Dip/.

**Foto bookmark preview (2026-11-30):** Extended the existing patched Foto renderer with a separate foto-bookmark-picker namespace, 640x380 logical split pane, 24px row icons and 120px selected logo. All 15 bookmark assets resolve to existing local SVGs; no network requests. Name-first literal search and hostname fallback, animated selection, custom input URL/Google fallback. Native adapter dot_local/lib/foto_bookmarks.py reuses existing bookmark parsing, URL routing and live generated theme palette, retains native-web-bookmarks lock and gaming workspace guard. Alt+B/Alt+Shift+B/Alt+U prefer Foto; --gtk, --fuzzel, --rofi remain available, automatic GTK fallback on renderer failure. Old GTK source untouched. Theme keybinding/backend and Alt+Space unchanged. Build c5bceafe1f474492 exit 0. Matched isolated scale-1.35 test: Foto renderer initial 18.94 MiB PSS, after navigation 25.16, after search 23.32; GTK bookmark frontend 56.71, 56.51, 55.25 respectively. Seven Down presses during sampled interval: Foto 230ms CPU, GTK 160ms. Full deployed bookmark shell+adapter+renderer initial 31.54 MiB PSS (not measured after navigation); GTK process-only figure includes its internal toolkit but not outer launcher shell. Visually inspected first and Reddit selected logo screenshots; generated trial palette differed from later GTK screenshot because active theme changed before test, deployment regenerates current palette at open. Both renderer selection and actual wrapper --foto-test returned correct Reddit URL; cancel, unmatched zzzz Google fallback and theme batman selection regression passed. Initial unmatched test linux correctly matched archlinux.org host rather than Google. No real URL or theme applied during tests. Substring filtering replaces GTK fuzzy-only fallback; continuous pixel scrolling not provided. No new dependencies/services, no remaining test processes. Backup ~/.local/state/theme/foto-bookmarks.Gz60dW; evidence ~/.local/state/foto-lab.nX6Dip/bookmark-benchmark.json and bookmark-deployed-test.json. User visual acceptance pending. At this stage web search and remaining Rofi menus were not migrated; the later consolidation below superseded this. GTK3 remains required by installed applications. Velo was test-only and not deployed.





**Native Rust bookmarks (2026-11-30):** The normal rofi-favorites path invokes the patched Foto binary with --bookmarks directly instead of Python. New local mode (not an upstream Foto option) uses src/bookmarks.rs and embedded src/bookmarks.kdl to read the existing favorites.list, generated Fuzzel palette, resolve local SVG icons, preserve name/hostname filtering, duplicate-menu flock and gaming workspace guard, then emit selected/custom URL. No temporary KDL or Python interpreter in the normal bookmark process tree. Shell retains browser/workspace dispatch and explicit GTK/Fuzzel/Rofi fallbacks; old Python adapter retained for rollback, and theme-management adapter unchanged. Offline locked release build and two Rust tests passed (URL cases, row validation and locking). Isolated matched benchmark: five warm startup runs to first full buffer submission, Native Foto median 101.0ms (38.5–124.5ms), Fuzzel 111.8ms (92.3–206.2ms). Two resource runs per backend, mean total PSS initial/navigation/search: Foto 19.275/27.795/27.855 MiB, Fuzzel 20.695/20.735/21.15 MiB; idle CPU 0 ticks both, navigation 340/20ms CPU, search 60/10ms CPU. Previous Python-backed Foto sample 31.12/39.64/39.70 MiB, historical nonconcurrent baseline. Same 15 bookmarks, seven Down presses and Reddit search, scale 1.35 headless Sway; no physical scrolling or visible-frame timing. No Python in measured native process tree. Reddit URL, unmatched zzzz Google fallback, cancellation and existing theme action-ID regression passed without real browser/theme mutations. Source patch reverse check and targeted deployment byte parity passed. Build job 5c0055bede7943ca and comparison job 05628acf9b484b4e exit 0. Evidence ~/.local/state/foto-lab.nX6Dip/native-bookmark-comparison.json and native-bookmark-bench.py; backup ~/.local/state/theme/foto-native-bookmarks.yY51KF/. No new packages/services or keybinding changes; live visual acceptance pending.

**Native desktop Foto extension (2026-11-30):** Existing patched renderer adds --desktop mode with direct generated palette/scale loading, literal configured app search fields, selected PNG/SVG previews and Tab wrap. Default app and seven plain-action frontends now use Foto. Theme and bookmark modes retained, existing custom-action backends unchanged. The renderer patch and build receipt include the new native modules; see docs/system/desktop/launchers.md for the exact test results and rollback. No additional toolkit or service.

**Unified native renderer (2026-11-30):** Added configurable action exit codes, multi-selection, bottom placement, keyboard-only sensitive menu mode, query editing and existing-seat clipboard support. All normal managed Wayland selectors now use the existing patched Foto renderer with live palette/scale. Theme management and other action backends retained. See docs/system/desktop/launchers.md.

Historical superseded selector experiments: [renderer history](../archive/system/launcher-renderer-history.md).
