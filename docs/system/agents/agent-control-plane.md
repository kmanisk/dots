# Cross-Agent System Control Plane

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

