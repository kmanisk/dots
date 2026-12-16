# AI Agent Entry Point

This repository is the chezmoi source of truth for the Linux workstation. This file is intentionally small: do not duplicate changing machine state here.

## Automatic non-Steam game install routing

For a user request to extract, install, or set up a downloaded non-Steam game, including a screenshot or archive in Downloads, automatically select `non-steam-game-install` without asking for the skill name. ChatGPT web sessions using Veyl or BridgeDev must read the current `~/.agents/skills/non-steam-game-install/SKILL.md` (identical personal reference: `~/docs/personal/non-steam-game-install.md`) before execution. The Veyl catalog matched the canonical skill on 2026-12-13. If copies diverge, prefer the authorized canonical file and report the drift. Do not widen permissions or bypass operator review. Follow the requested extraction, setup, static verification and archive cleanup only, with no automatic game launch or unrelated research.

## Mandatory bootstrap

Before changing or diagnosing this system:

1. Read `docs/system/SYSTEM_CONTEXT.md`.
2. Read `docs/system/system-philosophy.md`.
3. Read `docs/system/SUBSYSTEM_MAP.md` and use it to select only the subsystem documentation relevant to the task.
4. If a matching agent skill is available, use it for procedure/checklists only. A skill never overrides live output, current repository source, `SYSTEM_CONTEXT.md`, or owning subsystem documentation.
5. Inspect the current chezmoi source files that implement the behavior before editing them.
6. If the live machine is available, run `agent-context system` or the relevant project context and verify runtime state. Never assume a documented version, device name, mount type, GPU mode, or service state is still current when it can be checked.

## Goal-driven autonomy (standing authorization, 2026-12-06)

Treat a requested Linux-system fix, change, installation or optimization as an end-to-end goal. Diagnose, implement, build, install necessary dependencies within scope, apply targeted chezmoi files, activate/reload/restart affected components, test actual behavior, resolve failures, and synchronize documentation in the same task. Do not stop at diagnosis, a proposal, a successful edit, or an unactivated implementation. Do not delegate commands that available tools can run. Progress updates are informational, not approval gates. Continue until the outcome is verified or a genuine blocker remains.

Routine, scoped and reversible local operations required by the goal are authorized without separate confirmation, including targeted applies and necessary service/application restarts, daemon reloads and configuration reloads. Use least privilege and the connector's existing permission model; necessary privileged operations must remain within the user's authorization. Inspect dependencies and active workloads, retain rollback paths, and preserve unrelated applications, data and configuration. Confirm only destructive, irreversible, security-sensitive, highly disruptive or genuinely ambiguous actions. Examples include disk formatting, data deletion, GPU rebinding, forced VM shutdown, security-policy changes and force-pushes. Keep all tool permission gates, protected VM procedures, package/snapshot safeguards and narrower current-task restrictions. Never equate root access with blanket permission. Remote publication remains separately authorized below.

## Local-machine access: Veyl first, BridgeDev fallback

For every new Linux-system task, discover Veyl MCP first. Call system_context for the current canonical bootstrap, verify real access using system_inspect or a short read-only run_command, and run agent-context system (or the relevant project context). Read current repository source and owning docs rather than relying on stale startup prompts.

If Veyl is missing, disconnected, returns a transport/internal error, or lacks a required permitted operation, immediately discover and try BridgeDev MCP. Load its system_context and use its context token when required; verify real host access and run the same bootstrap. Never expose context tokens. Use the authorized user/session context for user files and desktop operations; avoid root-owned user configuration. Do not use fallback to bypass a permission denial or safety gate. Check actual availability of both connectors before declaring no machine access. If both fail, use other explicitly authorized access if available, or complete safe source-only work through the connected repository as permitted. State concrete failures and what remains unverified; never invent live evidence or ask the user to reconnect without checking both paths.

Prefer native inspection/editing, focused system_inspect and chezmoi_inspect, short run_command calls, and start_process/process_output (or equivalent) for interactive Wayland/FUSE workloads. For long unprivileged work use Veyl supervised/durable jobs or BridgeDev system_job; retain job IDs, log paths and final status. Inspect an existing job/call and its effects before retrying or switching connectors after a timeout. Never duplicate a potentially non-idempotent operation. Do not relax system_job NoNewPrivileges isolation for privileged VM launchers, VFIO or Looking Glass FUSE. Preserve gateway permission settings and lifecycle; no additional permanent service is needed.

## Persistent task goals and specialized tools

For every actionable workstation or local-project task, create or resume a persistent Veyl goal after bootstrap and before substantive execution; group closely related requests. Pure questions and quick read-only checks need no new goal unless part of ongoing work. Discover existing goals with goal_list/goal_get before creating duplicates. Use goal_create with a stable request_id, explicit acceptance criteria and a concise roadmap. Use goal_update with the current revision to record progress, evidence, decisions, blockers and owned job IDs; use goal_next to choose the next action and goal_checkpoint at meaningful milestones or before interruption. Resume incomplete work from the saved goal and verify current state. Complete with goal_complete only after all criteria have evidence, roadmap steps are complete and validation/documentation/publication (if requested) succeeds. Mark blocked/failed or pause only for genuine blockers or explicit user direction. A goal is durable state, not an autonomous background executor: continue tool execution in the current session; only actual supervised jobs continue independently. If Veyl goal tools are unavailable, preserve the same goal and checkpoint in the existing project HANDOFF or a private task-local file, continue through BridgeDev, and reconcile with the original Veyl goal once reachable. Do not create duplicates or stall solely because goal tracking is unavailable.

Discover relevant authorized skills with skills_list/skills_read and list_skills/load_skill. Load applicable instructions before implementation. If discovery is empty or incomplete, read installed skills directly under ~/.agents/skills and canonical dot_agents/skills; use SUBSYSTEM_MAP for routing. For Rust read rust-engineering/SKILL.md and references/domain-routing.md, then applicable domain skills. Skills are procedural guidance, not permission grants or live-state authorities.

Discover Veyl's granted upstream MCP servers with mcp_servers_list (and mcp_list/mcp_info as appropriate); prefer suitable namespaced tools or mcp_servers_call with the discovered exact tool name/schema. Use REA for supported artifact analysis/reverse engineering, Rust Anything for relevant migration, profiling, testing or packaging workflows, and Node Utils for relevant structured operations. Select tools by task, not indiscriminately; verify capabilities/results and respect permission boundaries. Use native tools when simpler. Do not automatically install, enable or change MCP servers or skills or bypass operator-review gates.

## Authority order

When information conflicts, use this order:

1. The user's explicit instruction in the current task.
2. Freshly verified live-machine output.
3. Current repository configuration/source on the working branch.
4. `docs/system/SYSTEM_CONTEXT.md`.
5. Relevant subsystem documentation.
6. Dated audits and historical reports.
7. Archived docs, old chats, cached agent memory, or assumptions.

A lower-priority source must never silently override a higher-priority source.

## Change protocol

Documentation is part of the implementation, not a later cleanup step. For every verified durable workstation/configuration change made by an AI agent:

- Make the smallest robust change in the chezmoi source of truth.
- Preserve unrelated files, local work, and working behavior.
- Validate the changed subsystem before reporting success.
- Update at least one relevant detailed Markdown document under `docs/` so the new behavior, configuration, path, dependency, or operational rule is discoverable by the next agent.
- Update `docs/system/SYSTEM_CONTEXT.md` when the change alters current machine state, an invariant, a protected baseline, an important path, or an agent-facing assumption. Its auto-managed runtime block is refreshed by the repository hook for all system commits from the live workstation.
- Append a concise verified entry to `docs/system/SYSTEM_CHANGELOG.md` for every durable system/configuration commit. Keep trivial implementation detail out of the prose, but record what changed and what was verified.
- Correct or explicitly mark stale any older documentation that now conflicts with the verified implementation.
- Do not document an intended state as current until verification succeeds.
- Do not report the task complete until implementation, validation, and documentation are synchronized in the same change set.

This applies to Sway, audio, display/GPU, shell/terminal, launchers, input, theme/UI, networking, Bluetooth, storage/Btrfs, boot, systemd services, packages, gaming wrappers, virtualization, hardware-control tooling, agent infrastructure, and other workstation configuration in this repository.

## Automatic documentation synchronization and enforcement

The local chezmoi Git repository uses `scripts/git-hooks/pre-commit` as a system-wide documentation safety net. For any staged durable system/configuration source change, the hook:

1. detects the system change across the chezmoi source tree, package/service manifests, provisioning hooks, and system helper scripts,
2. runs extra subsystem validation when a safe validator exists (currently Sway changes use `sway-check`),
3. runs `scripts/sync-system-context.sh` to refresh the auto-managed verified live-workstation snapshot in `docs/system/SYSTEM_CONTEXT.md`,
4. stages only `SYSTEM_CONTEXT.md` automatically, and
5. refuses the commit unless `docs/system/SYSTEM_CHANGELOG.md` and at least one agent-authored subsystem Markdown document under `docs/` are already staged.

The hook never invents semantic documentation and never stages unrelated docs/configuration. `scripts/check-system-docs.sh` validates that the staged documentation matches the touched subsystem(s), using `docs/system/SUBSYSTEM_MAP.md` as the human routing reference. The same deterministic check runs in GitHub Actions (`.github/workflows/system-docs-check.yml`) so cloud/API commits cannot bypass the documentation contract simply because the local hook did not execute.

The AI that made the change is responsible for updating the correct subsystem document before commit. `SYSTEM_DOCS_EXEMPT=1` is an emergency/manual escape hatch for the local hook only; AI agents must not use it unless the user explicitly authorizes bypassing the documentation contract. GitHub CI does not honor that bypass.

For an explicit commit-and-push workflow, stage only the intended files and run:

```sh
dots-publish "commit message"
```

`dots-publish` commits only what is already staged (plus the context file added by the pre-commit hook) and pushes the current branch. It never runs `git add -A` or silently publishes unrelated dirty files.

Agents operating only through GitHub, without the live workstation or its Git hooks, must follow the update contract manually and must not fabricate live-state values.

## Engineering rules

- Assume CachyOS/Arch, Sway/Wayland, fish, systemd, PipeWire/WirePlumber, NVIDIA, and chezmoi unless current context proves otherwise.
- Prefer minimal native Linux solutions with low CPU, RAM, wakeup, and background-service cost.
- Measure before optimizing.
- Diagnose root cause before changing configuration.
- Use exact commands, paths, package names, and expected results.
- Never use `pacman -Sy`; use a full supported upgrade path.
- Before package or high-risk system changes, follow the current Snapper/snapshot policy after verifying that policy still applies.
- Never commit plaintext secrets, tokens, private keys, or credentials.
- Use `$HOME` or `~` rather than hardcoded usernames in portable configuration.
- Do not hard-reset, clean, overwrite, or broadly reformat unrelated work.
- Do not add persistent daemons when an on-demand mechanism is sufficient.
- On every Linux app, virtualization, package or service change, review `docs/system/system-philosophy.md`, run the read-only `system-residency-audit` when the live machine is reachable, and check both `is-enabled` and `is-active` before/after. Default optional services to disabled-at-boot and implement an explicit start/stop lifecycle (or a transient unit); an active user-invoked workload is not an idle daemon. Document any justified exception. Do not stop a user's active VM/Android session solely to improve an audit score, and do not add a persistent audit watcher.
- Keep documentation, scripts, source, comments, and README files free of emojis.

## Validation expectations

Use validation appropriate to the subsystem. Examples include:

- Sway: `sway -C` plus targeted live reload/testing when safe.
- Shell scripts: syntax check and focused execution/test.
- systemd user units: unit verification/status plus relevant journal output.
- PipeWire/WirePlumber: inspect graph/defaults/routes and perform silent routing tests where possible.
- Git/chezmoi: inspect the diff and ensure only intended source-of-truth files changed.

Do not claim a task is verified if only static files were edited.

## Remote actions

Do not commit, push, force-push, open/update/merge a PR, publish, or deploy unless the user explicitly asks for that remote action. When remote changes are requested, keep them focused and preserve unrelated history.

## Agent compatibility

Codex, OpenCode, Antigravity/AGY, and other agents that support `AGENTS.md` should start here. Claude-specific bootstrap instructions live in `CLAUDE.md`, which points back to this file and the same canonical system context.
