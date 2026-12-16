# Veyl 1.5.2 local deployment, 2026-12-14

Veyl runs the locally accepted build from `bc12495863b9c25ea259d1d943e04c4294142704`.
Both installed executables, four aliases and the service matched SHA-256
`e9b41bef4673ae61d63fd3366519f555c835053d4a55e412312e9e27231b4dd1`.
Local and ChatGPT OAuth MCP calls and audit verification passed. Policy,
unit and native-sudo drop-in bytes were preserved. No public release.
Keep rollback `~/.veyl-update-backups/201162c24cfee4e20ba4c0e229b3ba0c`.
See `~/.local/share/veyl-development/artifacts/bc12495863b9c25ea259d1d943e04c4294142704/QUALIFICATION.md`.

The Brave Origin user registration resolves through the existing BraveSoftware
link. Check with `veyl goal browser doctor brave-origin`. The installed popup
connected to the registered native wrapper in a disposable Brave profile.
For the one-time transition disable the old path-derived copy and use
Load unpacked on `~/.local/share/veyl-companion/1.5.2` in the everyday profile.
Expect `oihgnfgheninjbacheehgldlgpocfeih`. Confirmation belongs to the operator.
Installation grants no fresh-chat access and starts no conversation.

# Veyl 1.5.1 — automatic goal retention, 2026-12-13

Veyl 1.5.1 previously ran from commit `0c53a45ec87d72c151536f842a773720a775ac43`.
The transactional update preserved the policy and native-sudo override.
Both managed executables, all aliases and the service process matched
`fb1b03109e480f6ab34af788a6932482ce80b1aba737a47a6dafe28a9ff5e2e6`.
Local and ChatGPT OAuth MCP calls succeeded. Audit continuity verified.

The active registry holds up to 128 goals. Creation, handoff import and
terminal transitions archive eligible history under the existing lock.
Keep eight recent terminal records when space permits. Use `veyl goal cleanup`
for manual reclamation and `veyl goal get ID` for archived history. Do not
create a tracking goal for cleanup. The first cleanup archived 102 goals,
kept all 18 nonterminal goals and eight completed goals, and verified every
record and journal. The repeat archived zero. Archive files accumulate under
`~/.local/state/veyl/.clients.json.goals/`. Back up the entire directory.

Both previous binaries are in
`~/.veyl-update-backups/81b68920606c5ae4e759594cd6452f86`.
Private recovery material is under
`~/.local/share/veyl-development/candidates/retention-151-final-hVfUOI/evidence/`.
Use `rollback-150` as the local bundle and `preflight/previous/goals.json`
as the matching pre-archive registry. Quiesce jobs and reconcile subsequent
work first. Preserve the current registry and archives before any rollback.
Version 1.5.0 cannot resolve archived request IDs. Restore the matched
registry with the gateway stopped before admitting work on the old version.
Restore the service override and verify the policy, OAuth and audit anchor.
See `~/.local/share/veyl-development/artifacts/0c53a45ec87d72c151536f842a773720a775ac43/QUALIFICATION.md`.
The 1.5.1 ZIP in Downloads passed isolated Brave testing. Everyday profile
activation remains a manual operator action.

# Veyl 1.5.0 — local activation, 2026-12-13

The transactional updater installed commit `29df6e32849e01c156a1b953a2134ce8566d824d`.
Both user binaries, the compatibility aliases and the running gateway matched
SHA-256 `5b4883f11903a629b6a8be5995570c3298f8b6771a293a60d8c9dabec12a6624`.
The existing native-sudo override was restored byte-for-byte after updating
the standard unit. Policy and skill hashes matched. The audit anchor verified,
the public metadata endpoint returned 200 and anonymous MCP returned 401.
The first remote check failed to connect. Subsequent authenticated reads and
system information succeeded without re-pairing. The everyday profile awaits
manual companion loading. BridgeDev remained active.

Both prior RC1 executables in
`~/.veyl-update-backups/daef03c5968476eb98a7fd71f8ab4601` verified against
`0847c586f2ae5ddf1b3e8547ded638a3c9bb8de47d5a5fa35211d31a0e4c0c1b`.
The separate rollback bundle is under
`~/.local/share/veyl-development/candidates/release-1.5.0-AKeWlj/evidence/rollback-rc1`.
Quiesce jobs before rollback. Review the exact service overrides and use the
transactional updater with the rollback bundle. Restore the reviewed override
and verify service identity, audit continuity and OAuth after restart.
The local non-Steam skill matches its canonical 6,664-byte source through MCP.
The previous document is preserved in `~/.local/share/veyl-development/skill-rollback-7i4mffi2`.

# Veyl 1.4.4 — production activation, 2026-12-09

The 2026-12-10 development checkpoint uses a separate Brave profile and
loopback gateway. It verified live model choice capture and a paused native
model/effort pin without changing production or the existing OAuth grants.
Use `Alt+Shift+V` in the designated test profile to open the companion.
The follow-on signed-in test verified an exact paused reload with both turns
retained. The project report is
`~/.local/share/veyl-development/candidates/autonomous-goals-shell-controls-20261210.8wF1JE/source/AUTONOMY_CODEX_CHECKPOINT.md`.

Release: https://github.com/kmanisk/veyl/releases/tag/v1.4.4
Commit: 8d1f137d65d7e04967e325cadfe348cc74bfaaed
Release Binary SHA-256: 7656b38ca0b52d6cd6dcc546843b56ba63023a74e17335bb5349ff776c09167e
Hooks Binary SHA-256: ce61db8c14d1a076a4b08c0e60f85c3f439651a8bd3d277ce7074ea754bc6d71
Tarball `veyl-1.4.4-linux-x86_64.tar.gz` SHA-256: eaa32c3a40272cc561e6dc26282114e2427c5d63640a62e96b7ef6a09acde974
GitHub publication: 2026-12-09T08:51:06Z. All four release assets verified.

`veyl.service` (PID `370689`, `NRestarts=0`) runs Veyl `1.4.4`: session capacity raised from `128` to `4096` with a single background expiry timer, lazy reclamation on pressure, 1s bounded worker queue across `64` workers with post-wait ownership/liveness checks, and fixed-label `MCP_UNAVAILABLE reason=...` diagnostics. Verified: Clippy (strict default and `test-hooks`), `242` Cargo tests, V7 (`8/8`), `mcp_session_capacity.py` (`2/2`), `oauth_session_load.py` (`1/1`), `oauth_production_failures_repro.py` (`7/7`), `oauth_connectivity_recovery.py` (`3/3`), `5`-test independent capacity/worker/OAuth suite (including `4,096`-session RSS `17.4 MiB`, churn `p95` `3.68 ms`, worker saturation `503` + queued `DELETE -> 404`, audit `503`, and `512`-session OAuth revocation isolation), live `256`-session concurrent MCP + native/upstream tools, and `https://veyl.tail646579.ts.net` Funnel (`200`/`204`/`403`/`401`). Historical locked matrix on candidate `05237748...` matched `1.4.3` (`18/34`, `0` pin diffs).

---

# Veyl 1.4.3 — production activation, 2026-12-09

Release: https://github.com/kmanisk/veyl/releases/tag/v1.4.3
Commit: 40e5486ffe911cf069c4584c1447e97a3ffdb8b3
Binary SHA-256: 09d9ee333293628f131239baf573bc3f6f90d78febb891e7e810b5e87cd8e5e0
GitHub publication: 2026-12-09T06:57:37Z. All four asset digests/sizes verified.
User authorized exact candidate promotion conditional on independent checks.

AGY reported 242 Rust tests, Clippy, and targeted integration regressions PASS.
BridgeDev independently verified the clean 480-file source seal, three artifact
hashes, archive binary, absence of test hooks from release, all 38 locked pins,
and 9/9 selected connectivity regressions (7 hooks, 2 release).
Historical locked matrix remains 18/34 green; the same 16 suites fail as
1.4.2, no newly failing suites. No independent full build or full matrix rerun.
Simulated >4.2h soak passed; not a real multi-hour wall-clock production soak.
Physical sleep and external IPv6 remain unverified. Dedicated tmpfs Funnel
fixture was skipped; historical failure baselines remain documented.

BridgeDev Node.js runtime recovered from the libsimdjson ABI mismatch by
AGY's prior replacement with extra/nodejs 26.14.0-2, linked to libsimdjson.so.39.
BridgeDev root command path independently verified; no further host package
changes or BridgeDev policy changes made during deployment.

Activation receipt controller job aefd0c92-62dc-457a-b19f-8c4810c1bb2d:
189 idle job leases; PID 221321 -> 285939; NRestarts=0. All four installed
and running executable hashes match. Two OAuth families and three registrations
preserved. audit_retain_history=false and existing unit/aliases preserved.
Old audit prefix verified at sequence 100284, 35688780 bytes, 9 segments.
Authenticated ChatGPT system_info YOLO persistent PASS; native command canary
4dec48389c53bb2a99a89f1efe365c54 exit 0. Audit sequence and bytes unchanged
by ordinary canary. Actual public Funnel trusted-origin preflight 204,
untrusted-origin preflight 403. Local and GitHub deployment verified.

Remaining limitation: individual ChatGPT sessions/refresh behavior and
long-term live connectivity cannot yet be declared permanently fixed.
No guarantees of external platform uptime or replay bypass. Crates.io deferred.
Rollback: candidate evidence/local-rollback and activation-before.anchor.
Evidence: ~/.local/share/veyl-development/candidates/mcp-connectivity-recovery-v2-20261209/evidence/

---

# Veyl 1.4.2 — activated and published, 2026-12-09

Production `veyl.service` runs `veyl 1.4.2` (`PID 221321`, `NRestarts=0`,
ELF SHA-256 `31db7d852d15551f1f5a0f1d9550ec98989976a97efae0122ab3bc264bb372fc`,
release commit `43b48404cc008b6ac5463af57808c32d51431f8b`, GitHub tag `v1.4.2`),
matching `~/.local/bin/veyl`, `~/.cargo/bin/veyl`, and
`/usr/local/libexec/veyl-host-approval`. Preserves `clients.json`
(`audit_retain_history=false`), `native-sudo.conf`, symlinks, `2` active
ChatGPT YOLO OAuth families, and `188` prior job leases. Audit verified at
sequence `100280` (`5d398324e5c688e6e2faa378e5f8936baf04103f3360994e08a03600bcd03bd7`);
`1.4.1` rollback backups live in `/home/onyx/.local/share/veyl-development/candidates/mcp-connectivity-recovery-20261209/evidence/local-rollback`.
Added unredeemed refresh idempotency (15s), worker-dispatch family re-checks,
`CLOCK_BOOTTIME` suspend reconciliation, `DELETE /mcp` (`204`), stale-sid
`initialize` replacement, multi-hop IPv4/IPv6 Funnel `X-Forwarded-For`, 250ms
policy lock retry, and `64` worker concurrency. Crates.io deferred.

---

# Veyl 1.4.1 — activated and published, 2026-12-09

Result: PASS for local deployment and GitHub release. Exact commit e4cde01d66a7fca4bcbe0ba5319db3d43d61c1f7.
Release https://github.com/kmanisk/veyl/releases/tag/v1.4.1, published
2026-12-09T03:27:25Z. All four uploaded asset digests/sizes checked;
remote main and v1.4.1 tag equal the commit.
Binary SHA-256 f152a9e365f3d8fb51c29e686ebfb80e97fb07dd6a89e5344c560b9f38bae29b.
478-file source manifest SHA-256 34cee4b46546f0aebd1db6dd3287cd7575c015ebc31796a456900ba3e381536e.
Full evidence /home/onyx/.local/share/veyl-development/candidates/session-audit-default-20261209/evidence/v141.

Session-only ordinary MCP activity is now default and explicitly selected in
local clients.json (audit_retain_history=false). Existing grants, service
unit, aliases and historical audit records preserved. Security/admin
transitions, signed job receipts/output, TimeShift and diagnostic logs
remain durable; unresolved staged files keep bounded recovery proofs only.
Protocol idle timeout 30 minutes; no DELETE support change. No historical
record deletion requested/performed. Crates.io deferred as previously
requested. Version chosen as next patch release; added recovery retirement
for absent exact stages before promotion.

Qualification: final exact-source Rust 239/239, warning-denied Clippy
PASS. Versioned release suite 69/69 across 17 targeted suites (initial
dynamic_jobs 5/6 because monitor path used wrong argv0; rerun 6/6 using
alias, process mxfk8qyr-p8om3x). Includes 11/11 pinned historical chain
compatibility cases under opt-in, not unmodified 13/13 default-mode pass.
Hooks: global authorization 35/35, stage recovery 3/3, historical mutation
8/8. Unchanged V7 locked permission suite 8/8 (corrected initial fixture
path typo), no skips. AGY static review PASS and incremental review PASS,
not independent execution. Previous 327-case entire matrix not rerun;
targeted qualification scope disclosed. No new dependencies or services.

Local activation receipt: BridgeDev job 9c9f9a05-af83-468c-b98d-a2b322f0acd9,
exit 0, 188 idle job leases, old PID 1060 -> 66518, NRestarts=0.
Installed binaries and running executable match release 4/4. Two prior OAuth
families preserved at stopped transaction, all three public relay metadata
HTTP 200, local listeners 7331/7332. Actual authenticated system_info:
YOLO persistent connection; native job 9bf51e6b09891b8f053c6579c628fdc5
exit 0. Audit verified before and after authenticated canary at identical
sequence 100276, bytes 35686184, 9 segments, chain hash
7c221834ef832abfca0b8a9f11e5f0c48af37c44979c5a7c47aa719f7eac0784.
Original chain anchor preserved. Rollback binary/config backups remain in
/home/onyx/.local/share/veyl-development/candidates/session-audit-default-20261209/evidence/v141/local-rollback; never restore stale OAuth state or truncate audit.
Do not downgrade with unresolved v3 recovery proofs. Existing unrelated
local documentation modifications preserved.

---

# Cross-Agent System Control Plane

## Veyl 1.4.0 — retained audit history deployed (2026-12-08)

Release commit `5ee23e5d21c76d9987ff16f971437eb100f0c701`, GitHub
stable v1.4.0 published with four verified asset digests. Local binary
transaction and separate stopped retention opt-in succeeded; all four
installed/running executable hashes match
`9cc3dbe787cfa5abea61f954aca85a9b259c479b6b604d02520e447c43955ebf`.
Only audit_retain_history=true added to policy; previous 256 MiB
setting retained, two OAuth families and registry preserved, 188
job leases idle before activation. Original audit anchor and pre-upgrade
anchor verified. PID 56496 active, NRestarts=0; public metadata 200
and anonymous MCP 401; all three public IPv4 relays returned 200.
Transient post-restart connector errors recovered without further
service changes. Authenticated YOLO and supervised execution job
`19caa1c59d0104906d6af4651f23835c` passed, audit sequence 97224 verified.
Four protected v1.3.4 rollback binaries and old policy retained.
Exact 1.4.0 qualification: 474 Rust, 327 integration (69 suites),
13 locked audit tests, both Clippy profiles, 15 pins, representative
896291-record 270 MiB chain, migration, low-space denial and packaged
retention tests passed. AGY static review, not separate full test replay.
No new dependency scan or forced power loss. Retained-history mode removes
the fixed lifetime byte quota, but requires real free disk/inodes and
retains a 4096-segment ceiling. No deletion, off-disk archival or watcher.
Crates.io explicitly deferred; matching crate retained. Linux maintenance.
Artifacts and receipts: `~/.local/share/veyl-development/artifacts/5ee23e5d21c76d9987ff16f971437eb100f0c701/`.
Full evidence and protected rollback: `~/.local/share/veyl-development/candidates/audit-retained-history-20261208/evidence/v140/`.
Operator requested normal poweroff after successful checks.

## Veyl audit capacity recovery (2026-12-08)

On 2026-12-08, authenticated MCP failed with the service and Funnel
still listening. All three public IPv4 relays returned OAuth metadata 200
and anonymous MCP 401. Audit sequence 94222 occupied 33,554,128 of
33,554,432 bytes (304 free); its final admission intent could not be
completed. Veyl correctly failed closed. Host IPv6 connectivity also
failed independently, but was not the established MCP outage cause.

An initial capacity-only config edit followed by restart exposed a second
defect: storage settings participate in the durable OAuth policy binding.
Startup rejected that changed binding. Restored the original policy
byte-for-byte. Built an isolated, one-shot stopped-state recovery utility
that verifies the exact old policy digest and uses the existing audited
OAuth policy-rebind transaction while preserving grant families.
The disposable fixture exhausted a 32 KiB ledger, rejected live edits,
wrong digest and non-increasing capacity, grew the ledger, and restarted
the original released binary; both access and refresh paths and the
prior audit anchor passed (BridgeDev process mxet8kcu-ipoeay, exit 0).
Initial fixture failure was a missing optional key in its assertion,
not a runtime failure; corrected fixture passed.

Production capacity increased to the supported finite 256 MiB maximum
through the audited transaction; only max_audit_dir_bytes changed.
Both OAuth registrations/families, access/refresh hashes, scopes and
modes matched before restarting. Original audit anchor 94222 and new
records through 94277 verified; 188 prior job leases checked idle,
both historical uncertain receipts retained. PID reuse from an older
boot was verified as an unrelated kernel worker and left untouched.
The original v1.3.4 release remains installed (all four hashes match
daccd1d06c804a33f807dfe678f3c78aee2fbcfdf7d1bab5399159566408b1a2);
PID 35498 active, NRestarts=0. Actual ChatGPT system_info and supervised
exec job f49ea8f30b7c36edee0a124a74230720 succeeded, public metadata 200
and anonymous MCP 401. No credentials or audit history reset, no
permission grants changed, no production binary replacement or release.

Recovery evidence and private pre-change backups:
`~/.local/share/veyl-development/candidates/audit-capacity-recovery-20261208.tzuhafge/`.
Utility digest f7cfb17e2de42518b2b9aad773c45147c1b6c917dcdc7e1a710d0f1216790f33;
guarded build mxet4m5u-hvmyd3 exit 0. Utility source remains isolated;
not a fully qualified production release. Temporary existing build cache
bind restored; no permanent service added. Audit capacity remains finite:
monitor audit status against the configured limit, plan an explicitly
reviewed anchored archival/continuation design before reaching 75%
(192 MiB), and never truncate or delete the live ledger to clear the cap.
No new independent AGY review or full release qualification claimed.

## Veyl 1.3.4 Linux maintenance release

Veyl 1.3.4 deployed and published (2026-12-08). Release source
`6c969fb86ca40e21d90cd1dd2640c126e5592dff`; production PID 41374,
NRestarts=0, both user binaries, root helper and live executable match
SHA-256 `daccd1d06c804a33f807dfe678f3c78aee2fbcfdf7d1bab5399159566408b1a2`.
Fresh qualification: 470 Rust tests, 327 integration cases in 69 suites,
50 focused maintenance cases, 4 packaged activity cases, both Clippy
profiles, 15 locked pins and 475 source hashes passed. Existing OAuth,
policy, unit, aliases and receipts retained; 188 job leases checked
idle before transactional upgrade. Live authenticated MCP, public OAuth
metadata HTTP 200, anonymous MCP HTTP 401 and audit sequence 88173
verified. GitHub v1.3.4 and crates.io veyl 1.3.4 downloads match staged
artifacts. All four protected v1.3.3 rollback copies verified.
The documented temporary NTFS build-cache bind was restored on demand.
Linux remains in maintenance. Windows, Termux and unrelated configuration
are unchanged. Evidence:
`~/.local/share/veyl-development/artifacts/6c969fb86ca40e21d90cd1dd2640c126e5592dff/`.

## Veyl 1.3.3 managed Tailnet boot recovery

On 2026-12-08, Veyl upgraded to v1.3.3 from commit
`7f52d31853897c8384cc361e480f3065b2e6ea77`. The two installed binaries,
root helper and running PID 77224 matched SHA-256
`8d8e5455ca552270da5ae9ec0d5375326744166ea10d1a51046f7a6bab69fbef`.
The service was enabled with zero restarts after activation. The fix
correlates Tailscale's saved active preference key with the separate
Serve profile ID and retains systemd error-priority startup diagnostics.

An isolated systemd service recovered from gateway and managed-daemon
SIGKILL with a stale socket and delayed readiness. AGY accepted the
exact release. The live ChatGPT app refreshed its existing OAuth family.
Authenticated MCP, anonymous MCP denial, public OAuth metadata,
TUI and audit verification passed. The separate host Funnel, BridgeDev,
existing OAuth families, grants, goals, job receipts and credentials
were preserved. A physical reboot remains untested for this release.

Use `journalctl --user -u veyl.service -p err -b` to inspect a failed
startup. The signed audit, deployment receipts and previous v1.3.2
executables are under
`~/.local/share/veyl-development/artifacts/7f52d31853897c8384cc361e480f3065b2e6ea77/`.
Follow `ROLLBACK.md` in that directory for recovery with the existing
policy and identity. [GitHub release](https://github.com/kmanisk/veyl/releases/tag/v1.3.3) ·
[crates.io release](https://crates.io/crates/veyl/1.3.3)

## Veyl managed Tailnet boot recovery — 2026-12-08

**2026-12-08 Veyl boot outage and recovery (03:24 IST):** After the 02:48 boot, v1.3.2 refused its own persisted foreground Funnel route and hit systemd start limits. BridgeDev captured `Managed identity contains persisted Serve routes; retire them before adoption`; Tailscale 1.106.4 encodes the active preference key as Base64 `profile-5da0`, while the Serve key suffix is `5da0`. Under the exclusive identity lease, after confirming no live daemon/socket, retired only the verified stale owned route value with a private byte-exact backup; all other state bytes and the policy were preserved. Original v1.3.2 is active (PID 10256, NRestarts=0), admin listener 303, public OAuth metadata 200, anonymous MCP 401, authenticated MCP and audit valid, both OAuth families retained. Host Funnel untouched; temporary diagnostic unit override removed. Restored only the existing documented temporary build-cache bind mount under its shared lock; no persistent storage configuration change. Isolated parser fix and real-format crash test under `~/.local/share/veyl-development/candidates/managed-tailnet-boot-recovery-20261208/` (evidence/BOOT_RECOVERY.json). Published binary remains unchanged; recurrence after an unclean shutdown remains possible pending qualification and explicit promotion. No plugin refresh required.

## Veyl v1.3.2 live production control plane (2026-12-08)

Production `veyl.service` runs `veyl 1.3.2` (`PID 439199`, `NRestarts=0`, ELF SHA-256 `9440de89d77f7742f235da81686885b187cd18c96881957d6c2db7ecfe8e547c` built from canonical `~/Projects/veyl` commit `01b090e9284388e493db59b7e21fd3825f5d3797`), matching `/home/onyx/.local/bin/veyl`, `/home/onyx/.cargo/bin/veyl`, `/usr/local/libexec/veyl-host-approval`, GitHub release `v1.3.2`, and crates.io `veyl 1.3.2`. Preserves `~/.config/systemd/user/veyl.service.d/native-sudo.conf`, `14` skills, `3` upstreams, `4` static clients, `2` active ChatGPT OAuth families, and `187` prior job receipts (`2` historical uncertain receipts preserved). Rollback to `v1.3.1` (`2afbd3ea...`) is retained at `~/.local/share/veyl-development/artifacts/release-1.3.2/local-rollback/`.

## Veyl project bootstrap and skill catalog (2026-12-07)

The canonical project registry now includes veyl at ~/Projects/veyl.
Use agent-context veyl from any directory; agent-check veyl runs
git diff --check and the offline, locked, serial Cargo release check
through tests/guarded_cargo.py. Canonical template and live rendering
verified. If the temporary shared target bind is absent after reboot,
follow the existing SYSTEM-REPRODUCIBILITY.md restoration procedure; if
the operator has removed registry caches, use cargo fetch --locked
--target x86_64-unknown-linux-gnu under the shared development lock with
adequate free space before the next guarded build. Do not bypass the
15 GiB cutoff or enable automatic network fetches in guarded builds.

Veyl 1.2.0's operator catalog now contains 13 reviewed managed skill
manifests and one reference index covering seven additional installed
home directories. The catalog is an explicit snapshot; its strict
metadata parser required shorter/adapted headers on four manifests.
Original Markdown bodies and managed source documents are unchanged.
Rust domain routes and auxiliary references remain at their canonical
paths. Do not recursively import third-party collections or grant
Standard clients access implicitly. Native YOLO catalog discovery and
reads verified through ChatGPT; no client-policy changes. Review any
future source drift using the import manifest and existing operator CLI
rather than writing the protected catalog directly. Evidence and
pre-change registry backups: ~/.local/share/veyl-development/artifacts/local-discovery-20261207/.
Eight focused reliability/skill checks and guarded agent-check passed.
The older empty-catalog observations below are historical. Two older
uncertain receipts remain safe, unreplayed and retained; historical
intermittent connector error remains unattributed. No permanent service,
network change, or additional boot dependency.

**Veyl development archive relocation, 2026-12-06.** The owner approved
moving the 1.43 GiB retired evidence archive under the 1.0.0 artifact
directory to the approved NTFS volume. Its original path resolves to
`/mnt/Games/Development/BuildCache/veyl-private-evidence.rjT0a2w4/retired-development-evidence.tar.zst`.
The SHA-256 remained
`18676430a563cb1d1188d56fd4b001ca27553976232dd9d749ed4b9a82b19faa`.
The destination directory and file are mode 0700 and 0600. BridgeDev
confirmed an unrelated UID could not traverse the destination. Btrfs free
space rose from 14.26 GiB to 15.52 GiB and guarded Cargo resumed. No worktree,
rollback bundle, storage guard, or service configuration was moved or changed.

**Veyl 1.1.0 live core reliability check, 2026-12-06.** Veyl and BridgeDev are
active. Veyl's installed user and Cargo binaries, root helper and running
executable match the owner-approved SHA-256
`645d5ad0219fe33f0b8e314dba29585354abe6a881accd85f3d5b0e04a556329`.
The existing ChatGPT OAuth connection returned a native YOLO task result
and the same receipt on replay. BridgeDev independently verified the installed
hashes. Rollback for this installation is retained in
`~/.local/share/veyl-development/artifacts/core-reliability-20261206/local-rollback/`.
The isolated transport-correlation follow-up is documented in
`~/Projects/veyl/docs/development/CORE_RELIABILITY_20261206.md`.
The original intermittent connector error remains unattributed.

**2026-12-06 persistent goal and tool routing:** Root AGENTS.md requires durable Veyl goals for actionable tasks, with acceptance criteria, roadmap, revisioned progress, checkpoints, job receipts, resumption and evidence-gated completion. Goals track state; they do not independently execute work. Veyl MCP discovery verified node-utils, rea and rust-anything; both skill-list APIs returned empty, so direct installed skill reads are required when discovery is incomplete. BridgeDev fallback preserves task state. The ChatGPT system/coding/global instruction templates now point at the canonical policy. Verified eight managed targets, fresh-shell alias retirement, rendered service reconciliation syntax, documentation contract and zero lifecycle findings. Goal 2a902de21b03a5df341f14cbe73caf0b was created and advanced to revision 2; subsequent Veyl access failed. Implementation continued via BridgeDev, with final evidence saved privately in ~/.local/state/agent-goals.FuYU3f/goal-checkpoint.json; Veyl access recovered; the original goal was reconciled, all three acceptance criteria evidenced, checkpoint saved at revision 4 and completion verified at revision 5. The same service PID 1054 remained active with zero restarts. Audit sequence 51187 records a run_command failure after successful OAuth/worker admission at 19:07:25 IST, without a job-start receipt for that call; the later generic connector errors remain unattributed. No Veyl source, permissions or services changed.

**Current execution policy (2026-12-06):** Root AGENTS.md defines goal-driven autonomy and Veyl-first/BridgeDev-fallback routing. Complete requested routine local work through activation, verification and documentation without separate approvals or manual commands. Check both connectors before declaring a blocker; inspect existing job receipts before retrying through another connector. Preserve high-risk, permission and remote-publication gates. Older service disposition notes below are historical.

**Veyl native boot-clock correction — locally deployed:** 2026-12-06: Operator approved local deployment of clock-readiness candidate (version remains 1.1.0). Installed user/Cargo binaries, aliases, root helper and running executable all match SHA-256 `e1a75bb648ab50fd94182ec5b25f4a919442fc767f3bb883806e3ed8b785ba91`. Removed temporary clock-ready.conf from active service; retained it with previous verified binaries in `~/.local/share/veyl-development/artifacts/clock-startup-20261206/local-rollback/`. Existing native-sudo drop-in and clients.json unchanged. BridgeDev deployment receipt `7065e714-5c02-44c5-b0a1-776cd84f61d4`; initial tunnel probes timed out during restart, then OAuth metadata returned HTTP 200, unauthenticated MCP 401, and existing live Veyl connector reported YOLO, 81 tools and sudo UID 0 (job `2011b85be32cf87a16e6cf7adfa15ad0`). Native clock readiness now runs in the gateway startup path. Physical reboot and candidate performance equivalence remain untested. Local source updated, not committed or published; GitHub remains unchanged. Windows worktree preserved.

**2026-12-06 Veyl boot recovery and development cleanup (locally deployed):** After reboot Veyl v1.1.0 was active and its dedicated Tailscale node online, but public OAuth/MCP returned HTTP 503. Runtime startup wall time was about 5.5 hours ahead of the corrected clock; OAuth durable checked_clock rejects deviations above 2000 ms. Restart after NTP synchronization restored metadata HTTP 200 and MCP authentication. Added app-owned user service drop-in `~/.config/systemd/user/veyl.service.d/clock-ready.conf` with bounded 300-second startup-only wait for `/run/systemd/timesync/synchronized` and TimeoutStartSec=330s. This host uses enabled systemd-timesyncd; no new daemon or change to RTC policy, OAuth state, grants, network routes, or native-sudo.conf. systemd-analyze verification and service restart passed; live existing MCP sudo returned UID 0. Physical reboot with the new guard has not yet been observed; offline boot waits for synchronization, and subsequent large clock steps still fail closed. The service is app-owned, not chezmoi-managed; future updater review must preserve the local drop-ins (existing updater rejects overridden units). Removed 18 historical registered worktrees after private compressed source archive verification and five stale home-root veyl-ws fixtures; only canonical main and windows-native-01 remain registered. Kept active upstream workspace veyl-test, migration state .veyl-login, accepted rollback binaries, locked acceptance lab/pins, and qualification receipts. Archived source and manifest: `~/.local/share/veyl-development/artifacts/retired-worktrees-9qlfh5bu/`. No commit or push.

**2026-12-04 — Veyl primary, BridgeDev standby:** Published Veyl 1.0.0 is the primary MCP gateway. Owner requested stopping only `bridge-dev.service`; verified inactive/dead (PID 0), with Veyl still active (PID 1102). Fish autoload functions `bup` and `bdown` run `systemctl --user start bridge-dev.service` and `systemctl --user stop bridge-dev.service` respectively. Existing BridgeDev boot enablement, installation, credentials, permissions, client registrations and tunnel configuration are retained. Thus BridgeDev can start again on reboot; the stopped gateway is temporarily unreachable, not disconnected or uninstalled. The two managed Fish functions passed syntax, fresh-shell autoload and exact source/live content and mode checks; `bdown` succeeded on the actual service. No Veyl restart, new daemon, broad chezmoi apply or shell reload. `bup` was not used to restart the stopped service.

**Historical service inventory (2026-12-03; superseded by the standby transition above).** BridgeDev and Veyl are enabled and active. Veyl 0.9.6 was installed by its native transactional updater. Both managed binaries, compatibility aliases, the running ELF, existing OAuth and the audit chain were verified. The rollback bundle is `~/.veyl-update-backups/4ec39c63f7f9d86b8c89ce2dad742d4c/`. The released ELF SHA-256 is `65d60216a63408208e77affeb8011bf4cc1648eea7ac357e9b33a0a5637df202` from source `debc3e397c2e73bc9f26cbf6dcaa22951e686a1d`. BridgeDev remains the recovery backend. Phase 5 is COMPLETE — LOCKED (owner accepted): the refreshed original ChatGPT connector passed exact JSON UTF-8 reads and both guarded edit forms. The separate closure receipt is sealed under `~/.local/share/veyl-development/artifacts/debc3e397c2e73bc9f26cbf6dcaa22951e686a1d/0becdff837fd6bd551c90de6b3f072621054b63420c398351ec2ce8a3ec80426/`. No service or permission change. Full BridgeDev and CoS parity remain separate goals. See the [Veyl release](https://github.com/kmanisk/veyl/releases/tag/v0.9.6).

This repository and the live-machine agent helpers form one shared control plane for ChatGPT, Codex, OpenCode, Claude Code, Antigravity/AGY, and other coding agents.

The goal is to let different agents work on the same workstation without relying on private chat history or each agent maintaining its own copy of system facts.

## Architecture

### Durable repository knowledge

- `AGENTS.md` — shared agent behavior, safety, validation, and documentation-update contract.
- `CLAUDE.md` — Claude-specific bootstrap pointer to the shared contract.
- `docs/system/SYSTEM_CONTEXT.md` — canonical current-system context and source-precedence rules.
- `docs/system/SUBSYSTEM_MAP.md` — implementation-path to owning-document/skill routing table.
- `docs/system/SYSTEM_CHANGELOG.md` — concise material change history for cross-agent handoff.
- `docs/system/system-philosophy.md` — stable design philosophy and system priorities.
- `dot_agents/skills/*/SKILL.md` — canonical reusable procedural skill library managed by chezmoi.
- `docs/` — detailed subsystem documentation.
- chezmoi-managed source files — actual configuration source of truth.

### Live runtime overlay

- `agent-context <project>` — preferred conversation/session bootstrap.
- `agent-refresh` — regenerates current runtime state.
- `agent-check <project>` — runs registered validation for a project.
- `~/.local/share/agent/environment.json` — generated runtime evidence; never treat it as permanent configuration or commit it.
- `~/.local/share/agent/projects.json` — project registry used by the helper scripts.
- Veyl is the primary remote-control path; BridgeDev is the immediate fallback (existing `bup`/`bdown` controls retained). Check both actual connectors before declaring a machine-access blocker. See [Local Coder / BridgeDev](chatgpt-local-coder.md). The old Desktop Commander unit was not found on 2026-11-27; its former workflow is archived.
- Local Coder Policy Gateway runs as the dedicated system unit `chatgpt-local-coder-policygate.service` (User: `localcoder`, UID 947), providing a secured 35-tool MCP bridge for ChatGPT Web and Codex over Tailscale Funnel. It enforces three operational security modes (STRICT, STANDARD, YOLO) and records to an append-only hash-chained audit ledger (`/var/log/local-coder-policygate/audit.jsonl`). Detailed documentation lives at `docs/system/agents/chatgpt-local-coder.md`.

### Task-local continuity

- `<repo>/HANDOFF.md` may hold temporary/current task state for a specific software project.
- Git remains the implementation history and change source of truth.

## Bootstrap sequence

An agent working on the workstation should:

1. Read the repository `AGENTS.md`.
2. Read `docs/system/SYSTEM_CONTEXT.md` and `docs/system/system-philosophy.md`.
3. Read `docs/system/SUBSYSTEM_MAP.md` to route the task to the smallest relevant documentation set and optional skill.
4. If a matching skill is available, use it only as a procedure/checklist; current source and live evidence remain authoritative.
5. Discover and verify Veyl first, then BridgeDev if needed; run `agent-context system` or the relevant project context through the working connection.
6. Read only the detailed documentation for the subsystem being changed.
7. Inspect the actual current source/configuration before editing.

Fresh runtime evidence overrides stale documentation. Current repository source overrides old prose documentation when the two disagree.

## Commands

### `agent-context <project>`

Primary bootstrap command for a new agent session. It should combine current runtime information with shared repository rules and project context.

Examples:

```sh
agent-context system
agent-context ytui
agent-context watchparty
agent-context tele-sixel
```

### `agent-refresh`

Regenerates `~/.local/share/agent/environment.json` from the live machine. It is a runtime snapshot, not a durable knowledge file.

### `agent-check <project>`

Runs the standard validation sequence registered for that project and stops at the first failure.

## Event-driven Git/document synchronization

The workstation uses two deterministic enforcement layers rather than an AI writer running in the background:

1. **Local pre-commit:** `scripts/git-hooks/pre-commit` runs `scripts/check-system-docs.sh --cached`, performs any safe subsystem-specific validation (currently Sway/UI), refreshes the measured live block in `SYSTEM_CONTEXT.md`, and stages only that generated context file.
2. **GitHub Actions:** `.github/workflows/system-docs-check.yml` runs the same `scripts/check-system-docs.sh` against the pushed/PR diff. This catches Codex cloud, GitHub API, or other remote changes that never execute the laptop's Git hook.

`check-system-docs.sh` requires `SYSTEM_CHANGELOG.md` plus active semantic documentation matching the subsystem(s) touched. `docs/archive/`, `docs/future/`, `docs/personal/`, dated audits, `SYSTEM_CONTEXT.md`, and the changelog itself do not count as owning semantic documentation.

### Shared agent instructions and skills

The detailed workstation contract lives only in the repository. The global instruction files for the three primary agents are intentionally tiny chezmoi-managed routing pointers:

- `~/.codex/AGENTS.md` <- `dot_codex/AGENTS.md`
- `~/.gemini/AGENTS.md` <- `dot_gemini/AGENTS.md`
- `~/.config/opencode/AGENTS.md` <- `dot_config/opencode/AGENTS.md`

They tell an agent started outside the chezmoi directory to read the repository `AGENTS.md` before Linux-system work; they do not copy mutable hardware/runtime state.

The canonical custom skill source is `dot_agents/skills/`. `sync-agent-skills` exposes each valid skill as a symlink in:

- `~/.codex/skills/`
- `~/.gemini/config/skills/`
- `~/.config/opencode/skills/`

`run_after_90-sync-agent-skills.sh` re-runs this synchronization after every `chezmoi apply`. It preserves built-in/non-symlink agent skills and removes only stale symlinks previously managed from this repository. Every shared skill carries an authority warning: it is procedural knowledge, not a current-state source.

#### Cross-project Rust engineering (2026-12-02)

The canonical `dot_agents/skills/rust-engineering/SKILL.md` is mandatory for Rust work, routed by `~/Projects/AGENTS.md` and the Codex/OpenCode/Gemini global instructions. The live `~/.agents/skills/rust-engineering/` copy and Codex, OpenCode, Gemini, and Claude skill symlinks were verified. This is filesystem-based routing; agents with file access can load the same skill without depending on an MCP skill registry. Actual activation in every client was not tested.

Six baseline repositories are under `~/.agents/skills/`. Twelve additional shallow user-owned repositories are under `~/.local/share/agent/rust-skill-collections/`, with 56 verified explicit domain routes and exact commit IDs in `dot_agents/skills/rust-engineering/references/domain-routing.md`. The domain router covers CLI/TUI, GPUI, egui, Iced, Slint, Tauri, Dioxus, WASM, Bevy, graphics, networking, storage, embedded, Linux and high-criticality verification. GTK4/Relm4, Leptos, Yew and specialized multimedia use version-matched primary documentation as fallback. Upstream manifests and examples are reference material, not automatically trusted executable instructions. No blanket import, setup scripts, packages, toolchains, background jobs, or automatic updates. The new catalog is about 95 MiB. Existing user-managed upstream checkouts remain separate from chezmoi; reproduce from the pinned source URLs when needed. Do not recursively add these checkouts to the dotfiles repository.

Deployment was limited to the new skill copy, four new symlinks, and the single verified Rust routing line in the three existing global instruction files; source/live parity was verified without a broad or targeted `chezmoi apply`. To roll back, remove only the new router's links/copy and its Rust-specific instruction lines, retaining upstream repositories unless the user requests their removal. Future source changes should follow the normal targeted deployment contract.

The 2026-11-01 skill refresh originally treated BlueZ native HID reconnect as sufficient for the Katana keyboard, but fresh 2026-11-02 live testing superseded that assumption: BlueZ's retry window can expire after extended keyboard sleep, so the dedicated reconnect service was restored and subsequently migrated from Python/GLib to native C `sd-bus`/`sd-event`. `bluetooth-autoconnect` now points agents to that current owner instead of preserving the temporary BlueZ-only assumption. The same refresh also removed an Intel-only rendering invariant from `waydroid-cachyos-root`; that skill routes agents to the live `waydroid.cfg`, current `waydroid-nvidia-bin` mode, and `docs/virtualization/waydroid/waydroid-guide.md` before making GPU/runtime claims. These are examples of the rule above: skills carry procedure, while live state and owning docs carry current truth.

### Codex Veyl MCP registration

Codex uses the canonical `veyl` registration from its app-owned
`~/.codex/config.toml`. On 2026-11-27, `bridge_dev_v2`, `veyl_broad_test`
and `veyl_test` were removed. The private pre-edit backup is
`~/.codex/config.toml.before-veyl-mcp-cleanup-20261127T142719Z`.
A fresh Codex app-server listed 14 tools from the production Veyl connection
and 263 from REA, with all three obsolete registrations absent. The separate
BridgeDev ChatGPT fallback continues to be managed separately.

### REA MCP integration

REA is registered as a Codex MCP server in the app-owned `~/.codex/config.toml`. That file is intentionally not chezmoi-managed because Codex and its desktop app rewrite runtime, UI, and marketplace state there. The durable registration block is:

```toml
[mcp_servers.rea]
command = "/home/onyx/.local/bin/rea"
args = [ "mcp" ]
startup_timeout_sec = 30
tool_timeout_sec = 450
```

Codex reads MCP registrations at session start, so restart Codex after changing the block. Verified on 2026-11-10 with `rea-agents` 6.8.0: `codex mcp get rea` reports enabled stdio, `rea doctor --client codex --json` reports `healthy: true` for `registration:codex`, and a direct stdio `initialize` returns `serverInfo` name `rea` version `6.8.0`.

Prefer editing the explicit block over `rea setup --client codex --yes`. Setup also replaces the shared skill at `~/.agents/skills/reverse-engineer-anything`, which is chezmoi-managed from `dot_agents/skills/reverse-engineer-anything`, and that would create source/live drift. If setup is used, restore the managed skill copy afterward. The canonical skill is currently version 42 while `rea-agents` 6.8.0 bundles version 49; the installed skill remains usable for core workflows but lacks newer AgentEnv guidance. Update the repository skill source before accepting a setup-provided replacement.

Native analysis engines are optional and currently absent: no Ghidra, Hopper, IDA, JADX, or Kuna installation is configured. Static JavaScript, package/archive inventory, browser, and runtime-observation workflows still work; native decompilation reports `provider_unavailable` until an engine is deliberately installed and its path is exported in this block.

For a safe one-command publish after selecting the intended files:

```sh
git add <specific-files>
dots-publish "commit message"
```

`dots-publish` commits only the existing staged set plus any context file staged by the pre-commit hook, then pushes the current branch. It never stages the entire dirty working tree automatically.

The local emergency `SYSTEM_DOCS_EXEMPT=1` bypass does not affect GitHub CI. AI agents must not use it unless the user explicitly authorizes the bypass.

## Knowledge update rule

After every verified durable workstation/configuration change made by an AI agent, the shared knowledge layer must be updated in the same task instead of keeping the result only in chat/session state:

1. Update the correct chezmoi/config/source implementation.
2. Validate the changed subsystem.
3. Update at least one relevant detailed subsystem Markdown document under `docs/`.
4. Update semantic portions of `docs/system/SYSTEM_CONTEXT.md` if cross-agent assumptions/current state changed; local commits also refresh its generated live snapshot automatically.
5. Append a concise verified entry to `docs/system/SYSTEM_CHANGELOG.md`.
6. Correct or clearly mark older conflicting documentation as stale when encountered.
7. Do not report completion until implementation, validation, and documentation agree.

Never write an unverified intended state into the canonical current context.

## Scope rules

Use the narrowest durable scope:

1. Cross-agent workstation behavior: root `AGENTS.md`.
2. Current workstation facts and important assumptions: `docs/system/SYSTEM_CONTEXT.md`.
3. Detailed subsystem architecture: relevant document under `docs/`.
4. Material cross-agent history: `docs/system/SYSTEM_CHANGELOG.md`.
5. Temporary software-project task state: that project's `HANDOFF.md`.
6. Generated live state: `~/.local/share/agent/environment.json` only; do not commit.

Do not maintain separate duplicated hardware/version tables for individual agents.

## Remote safety

Remote actions remain distinct from local edits. Do not commit, push, force-push, update/open a pull request, merge, publish, or deploy unless the user explicitly requests that remote action.
**Physical reboot verification (2026-12-03).** The host booted at 18:16:15
IST and Veyl 0.9.5 entered active state at 18:16:21, PID 1027. The existing
OAuth connector returned service status after boot with zero restarts.
The Veyl build cache bind mount requires on-demand restoration after boot.
See [storage reproducibility](../SYSTEM-REPRODUCIBILITY.md#restore-the-veyl-build-cache-after-boot).

