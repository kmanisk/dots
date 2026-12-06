# System Clipboard & Screenshot Cheatsheet

**2026-12-03 screenshot buffer policy (deployed):** Caps+Space captures to clipboard and directly adds one temporary queue image by default; Caps+Enter preserves its existing permanent save plus clipboard behavior but never queues. Ordinary clipboard PNGs, saved region captures and Win+Alt+S clipboard-only region capture never enter the queue. Successful fullscreen captures are silent; capture failures still notify. Caps+Shift+Space / Win+Alt+A retain an optional queue toggle with ON/OFF notification, default enabled. Win+Alt+V picker, batch paste and stitch remain; Win+Alt+X and picker clear now remove both the temporary queue and undo archive, silently, without touching permanent screenshots or cliphist. Consolidated screenshot-buffer-maintain serializes queue insertion and batch operations, prunes images aged 30 minutes on access, retains at most ten stored images across queue and archive (active queue prioritized), and schedules an on-demand transient systemd user timer. The timer checks after 30 minutes and rechecks once per minute only if unexpired images remain; stops when empty. No resident worker or enabled timer. Timer scheduling is best-effort; on-access pruning still works if scheduling fails. Eight scripts and one compatibility symlink deployed, ten isolated behavior checks passed, actual isolated transient timer creation/cancellation verified; three old temporary archive images cleared. No live screenshot or clipboard injection, no keymap changes/reload, no service restarts. Physical keypress and full 30-minute expiry not observed. Rollback copies: ~/.local/state/screenshot-buffer-policy-j5df_njy/.

**2026-12-03 system-wide Foto latency audit (deployed and verified):** Audited 16 normal launcher entrypoints using an isolated compositor and corrected child-trace instrumentation for Python wrappers; screenshot preparation separately tested on 33 disposable files. Most static menus already render quickly (roughly 13–25 ms in the initial three-run samples); no unnecessary renderer rebuild or service. Accepted changes: Alt+Space moves the old global fuzzel process scan into the explicit same-UID legacy fallback only; native Foto retains its own scoped toggle and workspace-4 guard. Theme picker caches compiled preview details by path/device/inode/size/mtime/ctime; live index/order/current palette remain fresh. All 330 preview rows match, four cache invalidation cases passed, metadata median 26.43 -> 4.585 ms; warm paired first-buffer medians 126.565 -> 89.1 ms (eight pairs, variable, cold build ~23 ms). Network menu skips unused IP and signal details, reuses active route metric and retains full action/diagnostic queries; displayed state parity, median 26.905 -> 16.005 ms. Screenshot row preparation uses one stat per file, shell time formatting and no redundant queue count; 33 exact rows match, 217.96 -> 36.87 ms. System palette uses a static shell argument table, no eval; all 26 actions matched in direct and simulated dispatch, 55 checks; --list median 30.31 -> 2.53 ms. Prior tested DSP pair included in activation. Process picker memoization improved grouping but regressed paired full launch (114.455 -> 131.63 ms), rejected; existing protection unchanged. Clipboard database read remains required (17.55 ms median), bookmarks/web search/power/games/Windows/mic/cheatsheet/wallpaper/emoji left unchanged where no verified bottleneck justified a rewrite. Initial theme stderr-buffered timing discarded, no physical-session latency claim. Eight scoped implementation targets deployed and hash-verified; Alt+Space registered via live Sway IPC and persisted by a one-line edit, with unrelated blackout binding drift intentionally preserved. Sway validation zero failures/warnings; all 330 live preview rows and 26 palette actions match. Audio service PIDs unchanged. No reload, audio restart, new dependencies or daemon. Physical shortcut acceptance remains untested. Activation and recovery evidence: ~/.local/state/foto-menu-audit-alkx0l4w/activate.py and accepted-manifest.json.

**2026-12-03 personalized emoji order (deployed):** Promoted the 21 recent Unicode emojis shown in the user keyboard screenshot, retaining face with tears of joy as the first entry, rolling on the floor laughing second, and skull, skull and crossbones and fire among the leading five. The resulting 23-entry priority prefix is followed by all remaining entries in their previous relative order. Verified all 3972 exact catalog rows and unique output sequences preserved, size unchanged at 616225 bytes, source/live parity and empty scoped status. Emoji Kitchen sticker combinations are not Unicode sequences. No launcher, shortcut, service, or search algorithm changes. Backup: .local/state/emoji-recent-nc9zflf9.

**2026-12-03 emoji catalog optimization (deployed):** Curated 56 common reactions first (face with tears of joy, rolling on the floor laughing, skull, skull and crossbones, fire, red heart, etc.), followed by every remaining original Unicode entry. Removed repeated case-insensitive whitespace-delimited search tokens: 821433 -> 616225 bytes. All 3972 display labels, exact output sequences and search token sets preserved; fuzzy ranking may change with token positions. Four-run headless startup wall-time medians 14.52 -> 11.04 ms (empty), 19.20 -> 18.04 ms (laugh), 22.91 -> 18.62 ms (woman technologist), 29.48 -> 26.18 ms (India). Three-sample idle PSS median 8083 -> 7879 KiB. Native isolated first/default and second selection, skull, fire, India, keycap and keyword searches verified. Existing medium skin tone fuzzy ranking selects medium-light first in both old and new catalogs; medium is the second result. No new dependency, binary rebuild, service or reload; all entries remain available and rendering still uses existing visible-row painting. Rollback and benchmark samples: ~/.local/state/emoji-perf-tvt9hg_d/.

**2026-12-03 emoji picker and DSP menu latency (deployed):** New on-demand `emoji-picker` uses the existing Foto selector with a static local 3972-row catalog (Unicode emoji-test 18.0: 3963 fully-qualified sequences and nine components, English CLDR release-49 annotations). Display, search and output fields are separate; selection copies only the exact Unicode sequence through wl-copy. Fuzzel is the fallback. Super+Alt+E is registered in the running default Sway mode via IPC and persists in `41-emoji-picker.conf`; existing workspace/media bindings and unrelated blackout-binding drift preserved. Also available in palette and cheatsheet. No network at runtime, no new daemon; newest glyph rendering depends on font coverage. Ten scoped targets applied and verified; scoped chezmoi status empty. Speaker menu uses a single graph parse and combined route/status query (seven-sample median 304.2 -> 75.1 ms, 75.3% lower; excludes UI mapping). Existing five-field summary remains compatible; selected actions revalidate route/profile/preference. Speaker-only routing and tuning unchanged. 33 earlier isolated/read-only checks, native headless Foto search/selection, and end-to-end isolated clipboard copy passed; initial headless Enter timeout resolved by registering a virtual keyboard before launching and typing after mapping. Sway validation zero warnings/failures, zero residency findings, no reload or audio restart. Physical keypress on real desktop remains for user verification. Backups and logs: ~/.local/state/emoji-dsp-SLfwXf/.

**Current renderer distinction (2026-12-02):** Super+V and Caps+C still use the dedicated Foot clipboard-picker TUI. Super+Shift+V and screenshot-buffer selection use Foto-backed selector entrypoints. Legacy rofi-* names do not imply the Rofi renderer.

Target machine: CachyOS Linux · Sway (Wayland) · Katana S K1 60% Keyboard (xremap)

---

## 1. Quick Reference Table

| Shortcut | Layer / Scope | Action | Description |
| :--- | :--- | :--- | :--- |
| **`Win + V`** | Sway (Global) | Open Clipboard Menu | Floating centered terminal picker with full prompt preview & search |
| **`Caps + c`** | xremap (Katana 60%) | Open Clipboard Menu | Quick one-hand access to the floating clipboard picker |
| **`Caps + .`** | xremap (Katana 60%) | Paste Clipboard | Standard `Ctrl+V` paste |
| **`Caps + Space`** | xremap (Universal) | Capture Screenshot | Fullscreen clipboard plus bounded temporary queue, silently; no permanent save |
| **`Caps + Enter`** | xremap (Universal) | Fullscreen Save to Device | Fullscreen save to Games media screenshot directory + clipboard; never queued, silent on success |
| **`Caps + Shift + Space`** | xremap (Universal) | Toggle Buffer Mode | Toggles Caps+Space queue only with ON/OFF notification; enabled by default |
| **`Caps + v`** | xremap (Katana 60%) | View Clipboard Image | Opens the current clipboard image in imv |
| **`Win + Alt + L`** | Sway (Global) | Screen Black Toggle | Instantly toggles display backlight off/on; keeps agent, rain audio, and downloads running |
| **`Win + Alt + D`** | Sway (Global) | BridgeDev Monitor | Toggles floating agent monitor streaming live ChatGPT tool calls |
| **`Win + Ctrl + I`** | Sway (Global) | Toggle Keep-Awake | Toggles Keep-Awake / Clamshell mode (bypasses screen lock and lid sleep) |
| **`Win + S` / `Win + Ctrl + S`** | Sway (Global) | Save Region + Clipboard | Saves selected region to `/mnt/Games/Other/Media/Screenshots` and copies image to clipboard; clipboard-only when Games is unavailable |
| **`Win + Alt + S`** | Sway (Global) | Snip Region to Clipboard | Interactive region select with slurp; does not queue or permanently save |
| **`Win + Alt + V`** | Sway (Global) | Screenshot Buffer Picker | Opens interactive selection modal to pick and paste specific buffered screenshots |
| **`Win + Alt + Shift + V`** | Sway (Global) | Stitched Paste | Merges all buffered screenshots vertically into one composite and pastes |
| **`Win + Alt + X`** | Sway (Global) | Clear Buffer | Silently deletes temporary queue and undo archive |
| **`Win + Alt + A`** | Sway (Global) | Toggle Auto-Buffer | Toggles Caps+Space queue only with ON/OFF notification |
| **`L` (`Shift+L`)** | MPV (Window) | Loop Current Video | Toggles infinite single-file loop for overnight audio/rain playback |
| **`Ctrl + L`** | MPV (Window) | Loop Playlist | Toggles infinite playlist loop across all queued media items |
| **`Win + ?`** | Sway (Global) | Cheatsheet Menu | Opens interactive Foto cheatsheet (fallback available) |

---

## 2. Multi-Screenshot AI Workflow

When feeding multiple screenshots of a website or UI to an AI prompt (ChatGPT, Claude, Gemini in Brave):

1. **Normal Fullscreen Capture:**
   - **Caps+Space** copies fullscreen to the clipboard and adds one temporary image to the queue by default, silently.
   - **Caps+Enter** saves to the existing Games media screenshot directory (Gaming subdirectory on gaming workspaces) and copies to clipboard, silently on success; never queues.
   - Only Caps+Space queues. Caps+Shift+Space can optionally disable/re-enable it with an ON/OFF notification.
   - Ten temporary stored images maximum, including undo archive; entries expire after 30 minutes on access or through the on-demand timer. Win+Alt+X clears both queue and archive.

2. **Choose and Paste into Prompt:**
   - Switch to your AI chat prompt (ChatGPT, Claude, Gemini in Brave).
   - Press **`Win + Alt + V`** to open the explicit screenshot-buffer picker.
   - The centered 1760x1040 Screenshot Buffer Picker opens instantly.
   - Navigate through screenshots using **Up / Down** arrow keys with live high-res preview on the right.
   - Tap **`Space`** on the screenshots you want to send.
   - Press **`Enter`**: Only the chosen screenshots are sequentially pasted into the active prompt!
   - Press **`Alt + Enter`**: Merges and pastes the chosen screenshots as one stitched image.
   - Press **`Ctrl + A`**: Select all queued screenshots.
   - Press **`Ctrl + D`**: Remove the highlighted screenshot from queue.
   - Pasted screenshots enter the bounded temporary undo archive; the same expiry and total limit apply.

3. **Normal Text Paste:**
   - **`Caps + .`** always performs a normal `Ctrl+V` paste; it no longer opens or depends on the screenshot buffer.

---

## 3. Centered Floating Clipboard Manager

- **Launch:** Press **`Win + V`** or **`Caps + c`**.
- **Appearance:** 1760x1040 centered floating window, 14pt VictorMono Nerd Font, 14x14 padding.
- **Controls inside the picker:**
  - `Enter`: Pastes selected entry directly into the previous active window (Windows Win+V behavior).
  - `Alt + Enter` or `Ctrl + Y`: Copies to clipboard only without auto-pasting.
  - `Ctrl + F`: Activates deep full-text search across multi-thousand-line prompt bodies in BoltDB.
  - `Ctrl + R`: Reloads normal clipboard history.
  - `Ctrl + D`: Deletes the highlighted entry from history.
  - `Ctrl + X`: Wipes full history.
  - `Esc`: Closes the picker.
  - `Shift + Up / Down` or `PgUp / PgDn`: Scrolls the prompt preview pane.

---

## 4. Sleep & Background Audio Mode

When playing rain audio or white noise for sleeping (e.g. 10 hours) while keeping background agents active:

- **Toggle:** Press **`Win + Alt + L`** (or run `screen-black`).
- **Lid-Closed Sleep Protection:**
  - Pressing **`Win + Alt + L`** turns display panel power (DPMS) completely off instantly.
  - Pauses `swayidle` so auto-locking and idle triggers do not awaken the display.
  - Takes a systemd low-level block lock (`--what=idle:sleep:handle-lid-switch`) preventing suspend even when the physical laptop lid is shut.
  - Audio (PipeWire/WirePlumber), media players (Brave/MPV), and Antigravity agents continue running at 100% capacity with the lid shut.
- **Wakeup:** Press **`Win + Alt + L`** again to restore display power, unpause `swayidle`, and resume normal session state.

---

## 5. Media & MPV Looping Shortcuts

**Deployed phase 06 clipboard maintenance correction:** the old weekly
rebuild could change entry IDs even with identical entry counts, verified
with a disposable database. The installed helper no longer replaces
the live database; existing 500-item retention and 30-day pin expiry remain.
Store input is bounded to 10 MiB plus one byte and the PNG signature is
checked exactly. The deployed store and prune commands passed disposable
database tests. No real clipboard data was used in the tests. See
[script consolidation](script-consolidation.md).

When playing rain videos, ambiance, or music overnight:

- **`L` (`Shift + L`):** Toggle infinite looping of the **current file** (`cycle-values loop-file "inf" "no"`). Displays on-screen notification (`File loop: inf` / `File loop: no`).
- **`Ctrl + L`:** Toggle infinite looping of the **entire playlist** (`cycle-values loop-playlist "inf" "no"`).
- **`Win + -` / `Win + _`:** Show/hide MPV floating scratchpad window.
- **`Win + Alt + L`:** Turn screen completely black while audio continues looping uninterrupted.
