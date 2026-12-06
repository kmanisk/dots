# Daily script consolidation

**2026-12-03 screenshot buffer policy (deployed):** Caps+Space captures to clipboard and directly adds one temporary queue image by default; Caps+Enter preserves its existing permanent save plus clipboard behavior but never queues. Ordinary clipboard PNGs, saved region captures and Win+Alt+S clipboard-only region capture never enter the queue. Successful fullscreen captures are silent; capture failures still notify. Caps+Shift+Space / Win+Alt+A retain an optional queue toggle with ON/OFF notification, default enabled. Win+Alt+V picker, batch paste and stitch remain; Win+Alt+X and picker clear now remove both the temporary queue and undo archive, silently, without touching permanent screenshots or cliphist. Consolidated screenshot-buffer-maintain serializes queue insertion and batch operations, prunes images aged 30 minutes on access, retains at most ten stored images across queue and archive (active queue prioritized), and schedules an on-demand transient systemd user timer. The timer checks after 30 minutes and rechecks once per minute only if unexpired images remain; stops when empty. No resident worker or enabled timer. Timer scheduling is best-effort; on-access pruning still works if scheduling fails. Eight scripts and one compatibility symlink deployed, ten isolated behavior checks passed, actual isolated transient timer creation/cancellation verified; three old temporary archive images cleared. No live screenshot or clipboard injection, no keymap changes/reload, no service restarts. Physical keypress and full 30-minute expiry not observed. Rollback copies: ~/.local/state/screenshot-buffer-policy-j5df_njy/.

**2026-12-03 Sway configuration organization (deployed and reloaded):** Stable top-level `30-window-rules.conf` and `40-keybindings.conf` are now ordered include indexes. Nine window-rule fragments in `config.d/window-rules/` cover layout, utilities, Waydroid, dialogs, file manager, browser/media, Steam, games, scratchpads. Eleven shortcut fragments in `config.d/keybindings/` cover launchers, system utilities, display/lighting, audio/media, capture, power/session, windows, workspaces, scratchpads, presentation/reload and emoji. The former standalone 41-emoji-picker fragment is included once at the end of the shortcut index. All 501 ordered non-comment directives and 248 bindsym/bindswitch entries match the canonical pre-split configuration; the already-pending blackout binding (--locked --no-repeat) is now deployed. The top-level glob retains existing generated theme/scale/chrome paths and load order. Session snapshots remain untouched. Isolated graphics test moved to `~/.config/sway/testing/graphics-test.conf`; its consolidated launcher path was adjusted and --check passed. Legacy unused ICC generator and three profiles plus relative symlink archived locally under `~/.config/scripts/archive/unmanaged/sway-icc/` with separate manifest; no active vibrance path modified. Initial scoped apply encountered missing destination parent directories and partially applied three indexes; inspected actual state, created the required parents and completed validated deployment before reloading. All 25 implementation targets hash-verified; no managed Sway drift; sway-safe-reload succeeded; zero warnings/failures; seven original windows retained, Sway and VM PIDs unchanged, 1920x1200@165.004 Hz scale 1.35 unchanged. No new service, Foto/ROGTUI change, or physical shortcut injection. Recovery and evidence: ~/.local/state/sway-organize-8vj0a5qe/.

Status (2026-12-02): nine batches deployed with verified source/live parity.
All 206 implementations and compatibility symlinks are installed.
Physical and graphical acceptance remains distinct from deployment verification.
The previous Q20i reconnect fix was accepted separately and is preserved.

## Layout and scope

Implementations: `dot_config/scripts/<subsystem>/executable_<command>`.
Rendered target: `~/.config/scripts/<subsystem>/<command>`.
Public entrypoint: `~/.local/bin/<command>`, managed as a relative symlink
`../../.config/scripts/<subsystem>/<command>` in
`dot_local/bin/symlink_<command>`.

This preserves PATH, existing Sway/xremap bindings, desktop entries and
inter-script calls. Edit the canonical implementation rather than the alias.
Repository-internal provisioning/tests, application libraries and
configuration-owned hooks are different from standalone user commands;
do not indiscriminately relocate them.

| Phase | Scope | Implementations | Status |
| --- | --- | ---: | --- |
| 01 | Daily desktop, capture, clipboard, Bluetooth and launchers | 45 | Deployed |
| 02 | Extended desktop, terminal, recording, launcher and diagnostics helpers | 27 | Deployed |
| 03 | Appearance, gaming, development and general utilities | 47 | Deployed |
| 04 | Audio, display, power and service-control utilities | 21 | Deployed |
| 05 | Sleep, lid, brightness recovery and manual blackout | 6 | Deployed |
| 06 | Clipboard maintenance, session and active daemon helpers | 11 | Deployed |
| 07 | Packages, development, themes and self-referencing utilities | 21 | Deployed |
| 08 | GPU, network, Bluetooth, storage and virtualization frontends | 16 | Deployed |
| 09 | Agent helpers, login frontend, vault-sync and updater | 12 | Deployed |
| Total | | 206 | Verified live files |

Thirty-nine implementations differ from the corresponding pre-migration live bytes.
All remaining relocated implementations are byte-identical to their live
counterparts before deployment. The initial 243 standalone managed shell/Python commands and
36 additional config/library/repository scripts passed syntax checks
(192 shell, 87 Python); one theme template was excluded. Syntax is not
behavioral coverage.

## Behavior changes (installed; isolated tests)

Phase 01: headset-profile refusal when unavailable, OCR failure handling,
region/fullscreen screenshot error handling and unique temporary paths,
clipboard menu cancellation/fallback, workspace IPC validation and
bookmark argument parsing. Nineteen isolated cases passed.

Phase 02: Brave recognizes lowercase AsusMuxDgpu and propagates child
exit status; Foot URL opener recognizes mailto and passes a safe Neovim
file operand after --; Katana connection helper verifies Connected: yes
before reporting success. Five distinct mocked cases passed.

Phase 04: Aria2 service wrapper propagates failures and checks active
state; UI-scale serializes mutations, tolerates malformed saved scale,
and persists only after a successful Sway IPC reply. Eight mock cases passed.
No audio routing policy, power profile, GPU mode, system service, screen scale,
Bluetooth device or actual playback changed during these tests.

The documentation guard now routes relocated implementation paths through
their original subsystem patterns. The Sway pre-commit validator recognizes
relocated UI-scale/sync/reload paths and their aliases. No commit/push was made.

Phase 05: six newer source versions already contained blackout synchronization
that was absent from the installed versions. Preserved those changes, hardened
backlight selection and recovery, serialized the new resume callback, checked
all three inhibitor scopes and block mode, and verified Keep-Awake service
transitions before reporting success. Preserve the NVIDIA 5% idle-dimming
floor and do not brighten an already darker panel. The exact raw backlight
value is retained until successful restoration; legacy percentage markers
remain supported. Twenty-three distinct isolated cases passed, including
the retested cleanup of a newly created unverified inhibitor. The missing
build-cursor-sizes command was not reinstalled. No physical sleep, display
power, brightness or idle process change was attempted.

Phase 06: reproduced entry-ID renumbering during clipboard database rebuild
using the installed cliphist binary and a disposable database. Removed the
automatic rebuild and swap; engine retention and existing 30-day pin expiry
remain. The store helper bounds its temporary payload to 10 MiB plus one byte
and checks the full PNG signature. Session saves serialize through a lock,
validate snapshot entries before replacement, and defer the Steam marker
update until a valid save. Restore rejects malformed entries and workspace
identifiers and retains clean-shell restoration. The game daemon handles
truncated IPC frames and discovers a unique same-user socket; status bar
uses a private temporary FIFO directory. Existing monitor regression and
Sway validator source paths were updated. Sixteen isolated behavior cases
and the existing BridgeDev monitor regression passed. No live clipboard
content, saved session, process or unit was deliberately modified.

Phase 07: package removal and orphan pickers reject invalid selections and
discard partial output on cancellation or error. dotsync push delegates to
the staged-only publisher; pull uses the configured upstream and fast-forward
only. agent-context uses HOME instead of a hardcoded username. theme-rm
validates exact IDs, requires explicit force in non-interactive deletion, and
delegates to the existing recoverable theme-deletion transaction. idle-bench
is non-disruptive by default; closing apps requires --close-apps or --full-idle.
It rejects invalid durations, passes detached viewer paths as arguments and
no longer presents an unmeasured Windows comparison as a benchmark. killgame
recognizes both legacy and relocated game-launcher paths to preserve EXIT
traps. Its disposable-process regression and 19 isolated behavior cases
passed. No package transaction, actual theme deletion, Git publication or
real application termination was attempted.

Phase 08: the legacy gpu-mode command now delegates to the existing guarded
gpu-switch implementation instead of using the obsolete supergfxctl setter.
The standalone legacy reboot command refuses an unguarded reboot; normal
power controls or the guarded GPU menu remain available. Bluetooth profile
selection requires a unique card, an available profile and verified readback;
it preserves the existing default microphone. app-net handles fragmented
SOCKS handshake replies, recognizes relocated proxy paths, closes inherited
launch-lock descriptors in children and preserves browser exit status.
The SOCKS server bounds handshake reads, rejects malformed requests and
handles remote-close errors. btrfs-stats refuses missing dependencies rather
than automatically installing packages. win-focus-toggle validates Sway IPC
replies and numeric container IDs. Twenty-one isolated cases passed; no actual
firmware transition, VM launch, mount, package installation or Bluetooth
profile change was performed. All ten path-only migrations, including the
guarded gpu-switch implementation, remain byte-identical to installed commands.
The protected Nano11 launcher and Waydroid media/lifecycle implementations
remain at their original source paths.

Phase 09: Desktop Commander start/restart/stop verifies the resulting unit
state. KeePassXC sync uses a per-user runtime lock, bounded lock acquisition
and bounded HTTP requests, closing the lock descriptor afterwards.
uall rejects unexpected arguments (including --dry-run) before invoking
package operations and handles --help without a transaction. Eight distinct
mocked cases passed, including sync ownership and HTTP timeout assertions.
Eight MCP entrypoints and launch-desktop were relocated without changing
implementation bytes. No actual vault access, service restart, package
operation or graphical login was attempted.

## Deployment and recovery

Each phase has source and live backups, manifest.json (old/new source,
alias, source SHA-256 and pre-deployment live SHA-256) and exact
apply-targets.txt. Before deployment all 206 original checksums were verified.
The live ~/.config/scripts directory now contains 206 executable files
in 18 subsystem directories. Each alias resolves to its matching file;
all target hashes, ownership, executable permissions and syntax checks passed.
Scoped chezmoi status for the 412 file/link paths is empty.

Deployment was explicitly authorized by the user on 2026-12-02. The first
attempt stopped because parent directories were absent, before replacing any
commands. After confirming the unchanged originals, created only the new
directories. Each phase then used a manifest-checked dry run and separate
target-file and alias apply operations with scripts excluded. Noninteractive
force was scoped to checksum-verified originals; no broad apply was run.
Each phase's backup directory contains deployment.log. All nine passed.

Post-deployment: 23 CLI/smoke cases and eight independent MCP initialize/tools
list handshakes passed. Sway config validation, live scale 1.35, actual GPU
status, read-only GPU plan, verified Keep-Awake inhibitor, inactive blackout,
network/storage/VM/Aria2 status, safe CLI refusal paths, and disposable real
cliphist store/prune were checked. The real clipboard database and vault were
not used. All 11 original migrated helper process IDs were preserved; BridgeDev,
Veyl, Aria2, Keep-Awake and the ASUS shutdown handler retained their prior
state. Nano11 and Waydroid remained inactive. Zero lifecycle findings.
See the phase 09 backup directory's live-smoke.log.

The following historical target lists are retained for reference and recovery.
For future application, ensure all target parents exist, review the current
diff and only apply an intended scope. These batches are already deployed.

```sh
xargs -d '\n' -a ~/.local/state/daily-script-consolidation-s0pcfv8k/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phases-02-03-c48du8kn/02-desktop/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phases-02-03-c48du8kn/03-utilities/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-04-9slyi2r1/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-05-uvvlbct4/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-06-kdjp4_0o/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-07-_5sf36gu/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-08-gxpgxoxu/apply-targets.txt chezmoi apply
xargs -d '\n' -a ~/.local/state/daily-script-phase-09-xg8uj8gu/apply-targets.txt chezmoi apply
```

Phase 01's manifest was narrowed to 90 individual paths; the old recursive
directory target would have included later phases. Apply all six phase 05
helpers as a coordinated set while the display is on and manual blackout is
inactive. The existing swayidle process retains its old callback arguments
until a deliberate profile reinitialization or next session start; do not
claim new resume synchronization is active just because files were applied.
Phase 06 does not require a daemon restart for newly invoked command paths.
Already-running Python and shell daemons keep their loaded code until their
next normal launch. Do not restart them merely to migrate the paths.
The unsafe old cliphist-prune has been replaced. The new maintenance helper
does not shrink the database.
Use chezmoi diff with the same target lists to review first. After applying,
verify each alias resolves to the correct executable and compare the source
and live target hashes. No compositor reload is required for unchanged
entrypoint paths. Roll back only affected paths using the saved manifest and
backup copies. Do not overwrite concurrent source/live edits blindly.
Physical keybindings, capture, audio profile switching, GPU switching,
sleep/wake, VM launch and full session restore were not exercised. Running
swayidle still has its original callbacks; new callbacks require a later
deliberate profile initialization or a new session. No reload or restart
was performed. The changelog records verified deployment only.

## Remaining work

Final bin/Fish follow-up (2026-12-02): all 32 Fish files in the validated
scope are deployed (31 initial targets plus hudtest.fish). All 83 managed
Fish files match live, with no scoped drift. Fixed a stale universal PATH
entry introduced by an earlier test and made startup PATH changes process
local. The four unmanaged local ELF copies brightnessctl, wl-copy, wl-paste
and xsel were byte-identical to installed package-owned executables.
Replaced them with absolute /usr/bin compatibility links after preserving
the originals; all four version probes passed. Other custom binaries
remain. Unified Fish/Sway hudtest with a private lock and PID/start-time
record; Linux pidfd signaling targets only the owned preview, not arbitrary
vkcube processes. Six isolated preview cases passed, including unrelated
process preservation; no actual graphical preview was launched.
Final inventory: 329 immediate bin entries, 234 symlinks (216 resolve
within the script directory), 33 local regular ELF files; 196 distinct
shell and 68 Python command targets passed syntax validation. Four other
interpreter targets and one packaged Python application were inventoried,
not behavior-tested. Readelf NEEDED names for local ELFs were present
in ldconfig cache; this is not proof of full runtime compatibility.
No dangling links, archive hash drift or residency findings. The sole
managed-bin discrepancy is the intentionally uninstalled build-cursor-sizes.
Recovery and deployment log: ~/.local/state/fish-bin-final-a7_1ino8/.
Initial deployment manifests are historical snapshots; later authorized
source changes, including hudtest, supersede their original hashes.

Local bin follow-up (2026-12-02): inspected 330 immediate ~/.local/bin
entries (231 symlinks, 37 ELF files, 59 shebang files, two C sources and
one directory). Of the links, 216 resolved under ~/.config/scripts at
audit time; the expanded inventory is separate from the original 206
deployment manifests. The only dangling link, tmog (removed TaskManagerOG),
was moved to the recovery directory, not redirected to another application.
No executable permission change was made to the two C sources or the
inactive non-executable ws4-key-guard. Twenty-eight local command names
also exist on the system PATH; intentional custom binaries and overrides
were preserved, not assumed redundant. The unmanaged nv shorthand now
supports read-only status/help, validates one percentage argument in
0..100, normalizes leading zeroes and propagates backend exit status.
Eleven mocked cases and live read-only status passed; no hardware value
was changed. Its archive reference checksum was updated. Original nv,
archive manifest and retired tmog link are saved in
~/.local/state/local-bin-audit-5c8s3abq/. No chezmoi apply was performed;
the Fish candidate was unaffected by that earlier audit and has since
been deployed in the final follow-up above.

Local archive (2026-12-02): the requested ~/.config/scripts/archive/ now
contains all 69 retained/unmanaged inventory entries: 36 references to
retained live commands, one reference to the uninstalled cursor-builder
source, 23 references to unmanaged installed commands, and nine actual
historical backup files moved out of ~/.local/bin. All 69 hashes and link
destinations were verified; no detected configuration or process reference
to the nine backups existed before relocation. Archive root mode is 0700.
The manifest.json records original paths, archive paths and checksums;
backup file permissions are preserved. The archive is local-only and
excluded by .chezmoiignore, not a replacement for canonical sources or a
new PATH directory. Active and private command implementations remain in
place; reference entries do not signify retirement. No protected service
or package ownership was changed.

Fish follow-up (2026-12-02): the original 29-file source candidate was
expanded and deployed as described above. See
[terminal and shell reference](../terminal/terminal-shell.md).

37 standalone managed commands remain in dot_local/bin. The earlier seven
discrepancies were six older installed versions and one missing live
build-cursor-sizes command. The six were consolidated in phase 05; the
missing builder remains in its original source location, uninstalled.

Separate live acceptance is needed for the phase 06 active daemons and
startup/session helpers. Remaining source migrations include the self-importing
legacy Dusky audio implementation; privileged GPU, boot, storage and virtualization operations;
private helpers; and retired/compatibility commands. Inactive or legacy
scripts are not assumed to be daily-use merely because they are installed.
Do not move protected VM/Waydroid entrypoints without subsystem-specific
checks. Do not move Python libraries or hooks away from their import or
configuration discovery paths.

The weekly cliphist-prune timer is present. Phase 06 confirmed ID changes in
its former rebuild algorithm, not actual loss of the user's clipboard data.
The source replacement leaves the database in place; offline compaction,
if ever needed, requires separately reviewed exclusive maintenance.

Phase 09 classified the retained commands into these review groups.
These are not deletion recommendations or proof that a command is unused:

- Protected virtualization/lifecycle: atlas-lab, atlas-monitor, nano11,
  waydroid-driver-ensure, waydroid-launcher, waydroid-media-bind,
  waydroid-media-permissions, waydroid-stop, waydroid-subsurface-ensure,
  waydroid-windows-share, win10lab-vnc-input.
- Privileged, disruptive or recovery commands: btrfs-enospc-rescue, dgpu-power,
  fix-boot-hang, grub-theme-manager, ntfs-fix, setup-tether-dns,
  switch-desktop, ventoygui, keyring-set-blank-password.
- Active infrastructure or private wrappers: bridge-dev, dc-remote-safe,
  github-mcp-wrapper, toggle-dc.
- Gaming/benchmarking and legacy audio: cs2-launch, fps-ab, bench-terminals,
  dusky-audio-studio, dusky_audio_studio.py.
- Older/compatibility helpers: bt-auto-trust, bt-autoconnect, sway-idle-guard,
  meet-start.sh, meet-stop.sh, meet-toggle.sh, polybar-ws-hide,
  build-cursor-sizes (uninstalled).

Phase 09 inventory: all 243 managed implementations (183 shell, 60 Python)
passed syntax validation, including the 37 retained commands. All 206
manifest scopes, source/live hashes and aliases verified with no drift.
Before the archive move, the unmanaged live executable inventory contained 32 shebang files:
20 shell scripts, 11 Python scripts and one packaged Python ZIP application
(yt-dlp); all 31 ordinary scripts passed syntax checks. Nine backups now
reside in the local archive; the other 23 installed tools remain at their
original locations and are referenced there. Unmanaged usage/provenance and protected live behavior require
separate review before further consolidation.

At the end of phase 09 and after live deployment the residency audit reported zero lifecycle findings.
Nano11 and Waydroid container services were inactive; the latter remained
disabled. The existing keyboard reconnect service and ASUS shutdown handler
were active. The GPU remained NVIDIA-direct with zero Intel VFs. No service
state was changed during migration verification.
