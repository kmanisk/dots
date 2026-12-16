# Central Theme Wallpaper Library

This document owns wallpaper source selection. Current policy (2026-12-09): original theme-owned artwork only, otherwise a solid palette background. Palette compilation remains separate. No shared downloader or matcher.

## Current policy (2026-12-09)

Only the selected theme's own repository artwork is eligible. A theme without its own source uses its palette background as a Sway solid color; explicit solid-only palettes still opt out. Repository hydration remains lazy, scoped to the exact repository/ref and conventional background path. Theme wallpaper cycling and selection are local when originals are cached. No cross-theme sharing, alias/identity/semantic donor fallback, pooled artwork, color profiling, shared downloads, or background workers for sharing. Existing explicitly authored per-theme wallpaper paths remain supported. The previous color-matched library below is historical, not an active feature.

The active storage root is ~/.local/share/theme/wallpapers/upstream/<theme>/, with per-theme repository manifests. Selection state is ~/.local/state/theme/wallpaper/<theme> and the active image pointer is ~/.config/current_wallpaper. Theme-owned originals are displayed at original resolution. theme-wallpaper-match, theme-art-match, and theme-wallpaper-library now report retirement and do not generate/download a pool. theme-sync no longer launches the matcher. The managed preferences file records own-only policy; the alias map is empty.

### Wallpaper cycling (2026-12-09)

Super+Shift+W is the sole cycle shortcut. Super+Ctrl+W and Super+Ctrl+Shift+W have been removed from source and live Sway mode.

**2026-12-09 wallpaper cycling transaction (deployed):** Fixed rapid-keypress race: next/prev/random now resolve active theme, cached images, current pointer and target under the existing theme mutation lock. The displayed pointer takes precedence over stale remembered selection. Stable repository-order dedup collapses identical paths/bytes (hashes only same-size files). Zero or one unique cached image is a silent no-op, with no download, notification, apply or swaybg restart. Cycling never hydrates synchronously; explicit fetch/refresh and theme-set hydration remain available. Re-selecting the displayed path is also a no-op. Live ristretto-light next/prev and four concurrent next requests passed, final wallpaper restored; same-image set preserved swaybg PID. Seven isolated cycle tests and seven retirement regression tests passed; no new dependency, daemon or keybinding changes. Backup: ~/.local/state/theme/wallpaper-cycle-vepts70b.

The cycle commands are intentionally local-only even for a cold or partially populated cache. Use theme-wallpaper fetch to populate it explicitly. Exact duplicates are eliminated from cycle choices, not deleted from disk; perceptually similar but differently encoded images are not compared. Tests: python3 scripts/test-theme-wallpaper-cycle.py. No physical keyboard input was simulated.

### Theme deletion and cleanup

**2026-12-09 own-only wallpaper policy and retirement (deployed):** All 300 palette IDs unchanged. Removed cross-theme color matching, donor/alias fallback and shared library hydration/rebuild paths; original theme-owned repository images or solid palette background only. Retired 17 exact-ID upstream directories (77 images, 80,502,896 bytes), 80 shared-pool images (49,244,547 bytes), shared manifests/indexes, 21 retired and 37 cross-theme selection records into recoverable private storage. Future picker deletion moves exact owned wallpaper directory and selection into its recovery receipt under fetch/mutation locks, restoring on failure. Active milkmatcha-light palette retained; Sway IPC and swaybg verified displaying its own repository image. All 300 live palette lists validated: 212 own sources, 88 solid fallback, 101 locally hydrated owners, zero shared options. Seven isolated regression tests passed. One unmatched catppuccin-dark cache directory and inert historical render derivatives preserved because ownership cannot safely be attributed. No new service or publication. See docs/theme/wallpaper-library.md.

The live cleanup included older documented retirements as well as the recent light/dark batches; names had to be absent from the live palette index and present in the existing retirement policy. Every moved upstream directory had a matching owner manifest. The exact directory and saved selection are moved, not permanently erased. Unknown ownership is left alone. The old artwork and Wallhaven assets, their managed provenance manifests, and color-match/profile indexes are retired from live/chezmoi storage. Original wallpaper images of all retained owners remain in place. Stale saved paths referring to other themes or the former pool are cleared.

Future deletion uses theme_engine.theme_delete.wallpaper_retirement_paths and move_wallpaper_path: exact IDs only; no symlink traversal, wrong manifest ownership, displayed image or explicit references from other installed themes. A busy per-owner fetch lock triggers rollback. The existing theme mutation lock protects deletion and fallback. The deletion receipt now has a wallpapers path-to-backup map in addition to palette files. Restore these moved paths and palette backups to their recorded originals, then recompile with theme-sync --force if a retirement must be reversed.

Batch recovery receipt: ~/.local/state/theme/owned-wallpaper-only-u4kugz6o/receipt.json. Contains original source/live file backups, moved asset paths and validation. The 157 original image files total approximately 123.7 MiB; they no longer occupy the active library but still consume disk space in the private recovery directory. No permanent deletion or claimed free-space recovery. The old inert derivative cache remains outside the active library; it was not used or altered.

Validation: source/live parity, syntax, all 300 cached wallpaper lists and owner resolution, no remaining shared pool or index after forced theme-sync, active Sway image, seven isolated tests (python3 scripts/test-theme-wallpaper-retirement.py) covering own-only resolution, exact deletion, rollback on busy fetch, displayed image guard, explicit reference guard, wrong owner and symlink guard. Existing blossom_light contrast warning remains unrelated. No physical hotkey input was simulated, no live retained theme was deleted during testing, and no network fetch was performed.

## Historical sharing policies (superseded 2026-12-09)

Everything below describing color-matched art, donor pools, historical Wallhaven mappings or automatic matcher maintenance is retained only as historical provenance. Do not re-enable or execute those old sharing workflows.

## Unified color-matched stack (2026-11-28)

The managed `wallpaper_match.py` provides runtime index lookup; `theme-wallpaper-match --rebuild` builds it offline from local images. `theme-art-match` is now a compatibility alias. The old --manifest workflow and donor rules are superseded. Image profiles use a 160x100 16:10 crop, weighted 16-color OKLab clusters, measured mean lightness/chroma and canvas tone from the darkest/lightest 35%. Light/dark is required; ambiguous midtone images are not shared. The actual compiled UI accent and BASE0D signature color guide hue compatibility, with background undertone, chroma coverage and saturation gates. A chromatic accent needs a substantial compatible image-color area; high hue clash is rejected even if other dimensions score well. Muted warm parchment requires a compatible warm surface/earth or sage signature. Exact duplicate content is excluded per list; differently encoded near-duplicates are not guaranteed to be eliminated. Scores are heuristics, not a substitute for visual curation. Original theme-owned images are preserved even when the shared matching rules would reject them.

The builder validates repository/ref/scope, curated hashes and stored historical Wallhaven provenance, caps input files at 50 MiB/64 megapixels, and skips unreadable or unqualified inputs. It writes atomically to ~/.cache/theme/wallpaper-profiles.json and wallpaper-matches.json; uses stat stamps for incremental rebuilding and a single nonblocking maintenance lock. Runtime validates palette fingerprints and indexed file stamps, without decoding images or accessing the network for shared matching. The original repository hydration mechanism remains independent. No new dependencies, daemons, image copies or palette modifications.

Verified across 332 themes: 564 profiled assets including six exclusive Venice images; 558 nonexclusive candidates, 262 distinct referenced image paths and 3,168 shared assignments, 320 matched themes and 12 explicit solid themes. Three candidate files failed profiling (two OSError, one ValueError); non-manifest/invalid-scope files are not shared. First profile/index build 39.66s as a bounded low-priority job (0ed675efeb9b4b29, exit 0); cached scoring pass 0.74s. Runtime index 196 KiB, profile cache 788 KiB; measured CLI listing 90–190ms including process startup, not end-to-end display latency. All assigned pairs, exact hash dedup, fingerprint checks, Venice hashes, actual selection path and live lists were verified. Antique world map appears in Everforest Light, Mapquest, Milkmatcha Light, Quattrocento Light, Rose of Dune and Venice From Above; absent from Catppuccin Latte and Ayu Light. Negative synthetic pink-accent test passed. Existing active Everforest Light map selection was preserved. Physical cycling/display and subjective aesthetic acceptance not yet tested. Backup: ~/.local/state/theme/wallpaper-match.fgwsc0.

```sh
theme-wallpaper-match             # inspect existing index
theme-wallpaper-match --rebuild   # optional forced maintenance, not normally needed
theme-wallpaper list everforest_light
```

Rebuilds run automatically during existing import and maintenance operations, never as a persistent service. No full clone or bulk download is required.

### Automatic maintenance (2026-11-28)

No manual rebuild is needed in normal supported workflows. Existing theme-sync (including unchanged-source and explicit picker refresh paths), theme import/delete via theme-sync, repository wallpaper fetch/refresh and completed hydration, and shared-library sync/fetch invoke the incremental matcher via wallpaper_maintenance.refresh(). No new service, timer, watcher or extra resident process. Ordinary theme selection and warm wallpaper cycling remain index-only; the existing exceptional cold fetch path refreshes after downloading. A maintenance subprocess runs at nice +15 with a 120-second limit; its existing nonblocking rebuild lock prevents simultaneous writers. Input identity includes compiled theme contents, candidate provenance, and image size/mtime/resolved path. Unchanged input skips decoding, scoring and rewriting; changed input reuses unchanged pixel profiles. An input change during a build rejects publication; failures retain the prior index and report a warning, with stale per-theme/file matches still rejected. Another normal maintenance operation retries if inputs remain changed. A raw file copied without source metadata is not an eligible asset, and arbitrary filesystem edits are not continuously monitored; use the normal import/maintenance workflow. The diagnostic command and optional forced rebuild remain available.

Verified deployed theme-sync automatically refreshed 564 cached profiles in 0.87s; immediate subsequent ensure skipped the rebuild. Isolated fixtures confirmed unchanged inputs do not decode or rewrite, palette-only changes reuse profiles, replaced images reprofile, removed images disappear, and failures are nonfatal. Active theme and wallpaper preserved, source/live parity checked, lifecycle audit zero findings. Actual new network imports and concurrent writer race not exercised. Backup: ~/.local/state/theme/wallpaper-auto.koYf9y.

## Original-resolution wallpaper rendering (2026-11-27)

At user request, original artwork is always sent directly to swaybg, with fill placement unchanged. The display-sized derivative cache is disabled: wallpaper_render.choose returns the original path and no warm task, queue is a no-op, and wset ignores legacy render-path overrides. Existing derivative files are retained inert for rollback, and the old active marker is cleared after a successful apply. theme-set handles migration even if the original wallpaper pointer has not changed. No new daemon or converter process. Cold hydration and source ownership remain unchanged.

Live verification: Venice From Above image 04, 3160x2152 JPEG (3.95 MB), now used by swaybg instead of 1920x1308 derivative (1.53 MB); active palette unchanged. On the 1920x1200 panel, an offline Pillow Lanczos fill comparison gave mean absolute RGB difference 4.154/255 and PSNR 31.70 dB. Three-trial median decode+fit times: original 99.7 ms, derivative 14.7 ms. These measure file processing, not compositor repaint or subjective sharpness. Visual preference remains for user verification. Backup: ~/.local/state/theme/wallpaper-original-9fdwfdoi.

## Historical render cache and first-image latency (2026-11-26; derivative cache superseded)

The deployed `theme_engine.wallpaper_render` stores display-sized derivatives under `${XDG_CACHE_HOME:-$HOME/.cache}/theme/wallpaper-render/`, keyed by source identity and active physical output dimensions. Cache policy: 96 MiB / 64 entries, one low-priority bounded converter using two threads; the active derivative is protected. First use displays the original while conversion warms the cache; unknown or larger output geometries fall back to originals. No resident service or eager bulk conversion. `wset` persists the original pointer atomically. Cold repository hydration attempts the first known scoped image before full discovery/downloads and reuses downloaded bytes. Stale selections are guarded by the existing mutation lock. All 339 theme preflights passed at deployment. A real 5760x3240 PNG decode/scale sample improved from 692 ms to 78 ms using a 2133x1200 derivative (21.13 to 3.29 MiB). Actual display repaint timing and visual acceptance remain unmeasured. All four live files were rechecked against canonical source on 2026-11-26.

## Local artistic supplement (2026-11-27)

Reintroduced a local-only curated supplement following the user's request for painting, artistic photography, and antique-map wallpapers. Selected 17 images (8 dark, 9 light) from pinned Git trees of dusklinux/images, Soliprem/wallpapers and makccr/wallpapers after visually reviewing contact sheets. The Art Institute of Chicago API returned HTTP 403 from the laptop, so no museum API images were imported. One antique map was skipped because its normalized file exceeded the 2 MB per-image budget.

Files live once in `~/.local/share/theme/wallpapers/artistic/`; the managed `~/.config/theme/curated-artwork.json` records source URLs, source and stored SHA-256 hashes, dimensions, file sizes and polarity. Total stored image bytes: 18,182,931 (17.34 MiB). Small JPEGs retain their source bytes; larger images were resized without upscaling to at most 3200x2400 and encoded WebP at high quality. A small existing source up to 3840x2560 can remain unchanged. Original-resolution display policy means these installed assets are passed directly to swaybg, not that larger remote originals are retained. No repository clone, binary commits, or network access on theme switching/cycling.

Repository-scoped images remain first in each eligible theme's list. Local art of matching light/dark polarity and qualifying color score is appended to the interactive list; it never changes a theme palette, and explicit solid-only themes opt out. A remembered local selection can be restored on theme changes; repository hydration respects selected local art. Explicit repository fetch/refresh remains repository-scoped. Existing default repository choice is preserved. Local supplements are shared across themes, not duplicated per theme.

Verified source/live parity, asset SHA-256 integrity, polarity counts, solid opt-out, remembered selection lookup, and actual dark/light CLI list output. No wallpaper was deliberately switched during installation; physical shortcut/display acceptance remains untested. The manifest records provenance but is not a downloader or a guarantee that third-party image redistribution is licensed. Images are for private local use; do not publish them without checking their rights.

Use `theme-wallpaper list`, `theme-wallpaper next`, or `theme-wallpaper set N`. Backup of previous scripts: ~/.local/state/art-curation.vDGhha/. Earlier Dusk supplement documentation referred to files absent at this audit; this entry describes the actual new implementation.

## Historical 17-image artwork assignment (2026-11-27; superseded 2026-11-28)

Historical baseline (not current runtime policy). Replaced the initial polarity-only supplement with actual pixel-to-palette matching. `theme-art-match` profiles the installed image's 16:10 fill crop at 160x100 using 16 weighted color clusters in OKLab, plus the darkest and lightest pixel quartiles. The runtime matcher uses the compiled theme's authored Base16 background, signature accent and syntax colors: 52% accent distance, 28% weighted dominant-color distance, 20% background-tone distance. Light/dark polarity is mandatory; explicit solid palettes are excluded. Each image qualifies only for scores at or below its best-quarter cutoff among eligible same-polarity palettes (absolute score ceiling 24). Each theme gets at most three qualifying images, ranked by score, after repository defaults. No forced weak matches. Runtime reads only the small managed manifest and local paths, without image decoding, internet or a resident worker.

Verified against all 332 compiled palettes: 320 eligible, 195 receive artwork (66 with one, 36 with two, 93 with three), 125 eligible receive none, 12 solid themes excluded. All 17 assets are used; disk bytes and SHA-256 hashes unchanged. Example: Apollo After Dark → The Ninth Wave; Forest Green → Nighthawks; Venice From Above → The Flying Carpet and two Dusk landscapes. This is a numerical color heuristic, not guaranteed aesthetic judgment; manual review remains appropriate. Existing wallpaper pointer unchanged and no saved art selections existed before deployment. Source/live parity, color math, polarity, cutoff, cap, image integrity, and live list tests passed. Actual wallpaper cycling/display not exercised. Backup: ~/.local/state/theme/art-color-match.yA5E5v.

### Expansion resources and workflow

- [Dusk Linux images](https://github.com/dusklinux/images) — dark/light folders; numbered filenames require contact-sheet review. Pinned source f2ba457a316fc0c72346e7ff10309017ba461e28. Do not clone its roughly 2.7 GiB Git history.
- [Soliprem wallpapers](https://github.com/Soliprem/wallpapers) — `art/` named classical paintings. Pinned source 3cef3266e28a0dee8402578d6027fa6f5508ba3e.
- [makccr wallpapers](https://github.com/makccr/wallpapers) — `wallpapers/art/`, `wallpapers/maps/`. Pinned source 8564f362310e8a3480ed313e0cf436548ca9e8dc. Some works overlap Soliprem, so deduplicate.
- [Art Institute of Chicago collection](https://www.artic.edu/collection), [API documentation](https://api.artic.edu/docs/) — public-domain artworks and IIIF image sizes; API returned HTTP 403 from laptop in the prior attempt. Retry only explicitly.
- [Wallhaven](https://wallhaven.cc/) / [API](https://wallhaven.cc/help/api) — existing historical curated pool; use the provenance safeguards below, not an unfiltered bulk import.

Future expansion: inspect Git tree metadata without cloning; download only promising individual pinned blobs with size limits, review contact sheets, and prefer identifiable human-authored art or museum public-domain scans. Check rights before any redistribution. Select landscape images suitable for 1920x1200; preserve compact originals, otherwise resize without upscaling (target box 3200x2400) and encode high-quality WebP. Aim for <=2 MB per file and an explicit batch storage budget, skip oversize/duplicates. Store once in ~/.local/share/theme/wallpapers/artistic/; add unique art-*.jpg/webp entries to the canonical curated-artwork.json with polarity, source/download URL, source/stored dimensions, byte count and SHA-256 hashes. Do not commit image binaries. Review near-duplicates visually as well as exact hashes. After adding eligible assets and deploying their provenance metadata, use the ordinary theme-sync workflow (matching is automatic):

```sh
# Deploy any reviewed canonical provenance manifest edits first.
theme-sync
theme-wallpaper-match
theme-wallpaper list
```

The rebuild verifies curated asset hashes and writes local generated indexes atomically. It does not download, convert, delete or change wallpapers. Update this document and changelog after an accepted expansion.

## Curated source policy

The **shared matched library only** uses Wallhaven's public API because it provides searchable resolution/aspect/color metadata plus per-wallpaper tags and source attribution. This policy does not replace artwork bundled by repository-authoritative Omarchy themes. The maintenance helper uses:

- category: General only;
- purity: SFW only;
- minimum source resolution: 1920x1200;
- aspect ratios: 16:9 or 16:10;
- ordering: favorites first;
- source discovery: nearest Wallhaven discrete color buckets are used only to build a conservative candidate pool;
- search exclusion: `AI art`;
- full metadata rejection for known AI-generation tags and known AI-generation source domains;
- conservative upload cutoff: only Wallhaven uploads dated before 2022-01-01 are eligible for automated selection.

The cutoff is deliberately conservative. Metadata and dates cannot mathematically prove human
authorship, but the combination avoids the modern generative-AI period and independently rejects
explicit AI metadata. Newer wallpapers can be added manually only after human review; automated
sync never selects them.

## Palette matching and deduplication

Historical maintenance algorithm (not the current runtime matcher): the shared-library maintenance manifest uses Wallhaven's discrete color buckets for conservative source discovery, but bucket membership is not authoritative for assignment and the resulting mapping is ignored by repository-authoritative Omarchy themes. After assets are local, `theme-wallpaper-library sync` profiles the actual image pixels with a small
ImageMagick histogram and records dominant/chromatic colors, mean luminance, and mean saturation.
Each theme is then scored globally against all vetted assets using:

1. the theme accent against actual image colors;
2. several authored Base16 syntax/accent hues against the actual image colors;
3. theme-background versus image mean luminance;
4. theme-accent versus image mean saturation; and
5. only a small source-bucket prior.

The first wallpaper is always the absolute best visual score. The second and third choices stay
inside the strongest visual shortlist but receive a modest global reuse penalty so broadly
compatible images do not dominate hundreds of themes. Assets remain keyed by Wallhaven ID and
stored once globally. On the verified 2026-11-01 mapping all 63 curated assets are used; 48 appear
as at least one theme's first choice, and the maximum all-slot reuse is 35 assignments.

## Local image normalization

Source images are downloaded only by the explicit library maintenance helper and normalized with
ImageMagick to:

```text
format: WebP
quality: 92
maximum dimensions: 2560x1600
upscaling: disabled
```

The source search already requires at least 1920x1200. This retains enough detail for the native
1920x1200 panel while avoiding the disk cost of retaining 4K/8K originals. `imagemagick` is declared
in `packages/sway.txt`, so the `magick` conversion dependency is restored by normal package reconciliation.

## Commands

```bash
# Read-only fleet/color-bucket plan
theme-wallpaper-library plan

# Build/update source selection, local assets, and theme mappings
theme-wallpaper-library sync

# Force source re-selection for every used color bucket
theme-wallpaper-library sync --refresh

# Check coverage and local disk use
theme-wallpaper-library status

# Verify mappings, actual-pixel profiles, asset files, upload cutoff, and AI metadata policy
theme-wallpaper-library audit

# Hydrate mapped files already recorded in the manifest
theme-wallpaper-library fetch <theme>
theme-wallpaper-library fetch --all
```

Normal desktop use remains:

```bash
theme-wallpaper next
theme-wallpaper prev
theme-wallpaper random
theme-wallpaper set 1 <theme>
theme-wallpaper list <theme>
```

Wallpaper notifications are intentionally terse: normal wallpaper application shows only `Wallpaper changed`; implementation details such as source filename, image format, and Sway fill mode are not exposed in the desktop toast. Automatic first-use hydration is silent while downloading, so it does not add a progress toast; manual fetch operations and actionable failures remain diagnostic.

**No-op on singleton/solid wallpapers (2026-11-07):** The three interactive cycling commands (`theme-wallpaper next`, `prev`, `random`) return successfully and silently when the active theme explicitly declares `assets.background_mode="solid"`, when exactly one valid scoped cached image exists, or when no valid cache exists and the effective repository candidate set contains at most one image. These paths never start Git discovery, downloader, `wset`/Sway reapplication or a notification, and do not update the wallpaper pointer. Even if an incomplete multi-image fetch yields just one cached file, cycling leaves it alone. Explicit `theme-wallpaper fetch`/`refresh` still downloads on request, and themes with two or more images continue cycling normally; the normal `theme-set` hydration lifecycle is separate from this shortcut. This is a local fast-path guard, not a network check.

Current cycling uses own repository images plus compatible local index choices. Non-repository palettes use only the local index or solid fallback. Own repository hydration remains on demand and nonblocking during theme application, and rechecks the active theme and current ownership before applying.

## Verified state, 2026-11-01

Live verification after the initial strict build:

```text
exposed themes:               327
mapped themes:                327
choices per theme:              3
used color buckets:            24
unique curated assets:         63
assets used by mappings:        63
unique first-choice assets:     48
maximum all-slot reuse:         35
curated asset size:          29.6 MiB
oldest selected upload:      2014-02-07
newest selected upload:      2021-10-11
minimum local width:         1920 px
minimum local height:        1200 px
maximum local dimensions:    2560x1600
audit:                       PASS
```

All 63 selected assets are pre-2022 and passed the stored explicit-AI tag/source check. The fleet
contains uploads from 2014 through 2021 only.

The shared-library audit above remains valid for its 327 historical mapping entries, but those entries are no longer runtime authority for any theme. Repository-authoritative behavior was separately verified on 2026-11-01: `windows-dark-mode` preserved all 6/6 files from `OldJobobo/omarchy-windows-dark-mode-theme`, ignored its legacy Wallhaven mapping, and applied `upstream/windows-dark-mode/01-01-midnight-ninja-cat.jpg`; an uncached `alberta` theme fetched exactly its four repository backgrounds and exposed no curated asset as local state.

## Source of truth and Git policy

`manifest.json` is managed by chezmoi and records provider page, download URL, original source URL,
uploader, upload date, resolution, source palette metadata, actual-pixel visual profiles, tags,
source bucket, per-theme match scores, and the final theme mappings.

The image binaries under `assets/` and `upstream/` are local data and are not placed in Git. This
keeps the dotfiles repository small while preserving enough metadata to rebuild the library.

## Failure behavior

- Selection is completed before a replacement manifest becomes authoritative.
- Downloads use temporary files and only replace completed local assets.
- A failed hydration aborts the sync rather than publishing a partially available mapping.
- Obsolete curated assets are pruned only after all replacement assets have hydrated and the new
  manifest has been written.
- The currently displayed wallpaper is preserved during pruning even if a catalog refresh no
  longer references it, preventing a broken `current_wallpaper` path mid-session.
- Omarchy/repository wallpapers under `upstream/` are authoritative for those themes; a shared curated asset is never substituted for them.

## Rebuild

After restoring the chezmoi repository on a new installation:

```bash
theme-sync
omarchy-import --catalog
theme-wallpaper-library sync
theme-wallpaper-library audit
```

`omarchy-import --catalog` reconstructs repository-authoritative Omarchy caches while each temporary clone is available. The shared-library commands rebuild/audit the historical curated pool; the unified matcher may use vetted local assets but ignores its old theme mapping. The existing sync/fetch operations refresh matches automatically after restoring local assets. Older imported metadata/cache state self-heals lazily on first use through the discovery-versioned repository manifest, so the runtime can expose the full current recorded repository background set without a bulk catalog download.

## Exclusive Venice artwork

Venice From Above is an exclusive wallpaper owner (2026-11-28): its six original engravings are reserved for the exact canonical theme venice-from-above. It is excluded from shared light-artistic pools and alias/identity/semantic donor resolution, including alternate theme IDs for the same repository. Other light themes now use the unified color-matched index, not donor collections. All 332 compiled palettes were checked; the 11 former borrowers resolve to other donors, and all other donor assignments are unchanged. No artwork files deleted, palettes edited, or active wallpaper deliberately switched. Backup: ~/.local/state/theme/venice-exclusive.pdST8v. Actual desktop cycling not tested.

## 2026-11-30 — Exclusive artistic and identity-specific wallpaper collections

User approved extending Venice-style exclusivity to distinctive authored themes. Central ownership policy in wallpaper_policy.py protects Batman, Batou, Bauhaus, Berserk 1997, Black Mesa, Blade Rainner, Cathedral of Static, Circuit Horizon, EVA-01, Greek Noir, Luna XP, Matrix, Omatrix, Terminator, The Impossible Hotel, The Matrix, Unit EVA-001, Van Gogh, Vault, Venice From Above, Windows Dark Mode, Winslow and Xenobotany Lab No. 7. Twenty-one are currently compiled; Terminator and The Impossible Hotel are reserved if restored. Related installed Matrix/EVA variants are intentionally included. Protected owners use only their own scoped repository images; aliases of protected repositories do not borrow or donate. Shared matcher excludes both protected recipients and protected original asset hashes, including exact copies elsewhere in its eligible inventory. Index policy token invalidates stale indexes without invalidating reusable image profiles. Existing automatic maintenance remains the only rebuild workflow; no new background process, service, timer or watcher.

Validated isolated and deployed indexes against all 331 compiled themes: 21 exclusive, 12 solid-only, 298 with shared matches; 119 distinct protected hashes excluded, 2,882 shared assignments, 572 profiles, three unreadable/invalid candidates skipped. Batman 14 originals/0 shared, Van Gogh 8/0, Venice 6/0, Everforest Light 10 shared. Runtime rejects pre-policy indexes; repository alias and source/live parity tests passed. Live index rebuild 0.66s; subsequent ensure skipped unchanged work. Batman preflight passes, active palette and wallpaper unchanged (already on original Dark Knight Smoke). Physical cycling not exercised. Backup: ~/.local/state/theme/wallpaper-exclusive.ninBRi. No theme JSON or wallpaper bytes changed.

**2026-12-10 visual redundancy retirement (verified):** User explicitly selected exactly material-darker, palenight, dionysus, the-odyssey, apollo-after-dark and dream-bureaucracy for recoverable retirement. Existing exact-ID theme_engine.theme_delete mechanism applied individually, retaining original source/policy backups and moving three exact-owner upstream wallpaper directories (7 images, 2,790,365 image bytes) and two saved wallpaper selections into per-theme recovery directories. Other three themes had no local owned wallpapers or saved selections. Catalog 287 -> 281 (252 dark, 29 light); exact set difference equals six requested IDs, no new IDs exposed, cache/picker parity, retained wallpaper inventory size/mtime unchanged, previous retirement reasons preserved and managed/live policy byte parity. Active omarchy-flexoki-light unchanged. All recovery paths verified; 7 wallpaper retirement and 6 family dedupe regression tests passed; theme-dup-audit reports no remaining same-family pairs. Existing blossom_light contrast warning unchanged. Recovery receipt ~/.local/state/theme/visual-redundancy-retirement-9vwtl9f9/receipt.json. Veyl retirement job 48b926c69eb4c9d4bbc042b1141da034 and verification cc70e80351952709b53e4cd7d79af4ff exit 0. No permanent asset purge, no Sway restart, no commit or push. Physical picker invocation not exercised.
