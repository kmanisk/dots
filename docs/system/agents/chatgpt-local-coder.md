# BridgeDev & Local Coder Architecture and Setup Workflow

**Persistent execution workflow (2026-12-06):** Follow root AGENTS.md for Veyl goal_create/get/update/next/checkpoint/complete and resume existing goals rather than stopping at intermediate steps. Discover and load relevant skills and upstream MCP capabilities; if skill discovery is empty, read installed skills directly. Use BridgeDev for unavailable Veyl operations, preserving goal/job state; never bypass permission gates.

**Current connector routing (2026-12-06):** Veyl first, BridgeDev fallback. Both user units are active/enabled and read-only MCP host access was verified during this update. This is a dated receipt, not a future availability guarantee. Discover and check both paths before reporting no access; use root AGENTS.md for goal-driven routine execution, safety, permission and publication boundaries. Preserve existing gateway configuration and job state. BridgeDev retains its bup/bdown controls; older service descriptions below are historical. See [agent control plane](agent-control-plane.md).

Target machine: ASUS TUF Gaming F16 (FX608JH) · CachyOS Linux · Sway (Wayland)

Latest verified checkpoint (2026-11-15): Tailscale Funnel and the original Local Coder
remote architecture have been fully restored for **BridgeDev 2.0.0** (`github.com/kmanisk/bridge-dev`).
The workstation node identity (`onyx.tail646579.ts.net`, 100.69.114.96) is online, authenticated,
and actively funneling public HTTPS traffic to loopback port 3000. All temporary Cloudflare tunnel
artifacts were removed.

The active BridgeDev installation is a clean, reproducible portable deployment:
- Canonical launcher: `~/.local/bin/bridge-dev`
- Runtime root: `~/.local/share/bridge-dev/current` → `releases/<sha>`; `operator` retains the verified management CLI, and the physical `app` is retained for rollback
- Environment config: `~/.config/bridge-dev/.env` (mode 0600) with independent 32-byte hex tokens
- Restricted workspace: `~/BridgeDevWorkspace` (mode 0700)
- MCP port: loopback `127.0.0.1:3000` (slim profile, 52 native tools)
- Admin UI / API: loopback `127.0.0.1:3001` (authenticated only, strictly local)
- Security mode: Full System (`YOLO`) active via verified signed operator lease (`verified signed lease; until manually disabled`); root-execution enabled, and policy gate enforces audited operator host execution
- Background service: explicitly authorized persistent `systemctl --user` unit `bridge-dev.service`, enabled with linger already on; no additional controller daemon
- Remote HTTPS ingress: Tailscale Funnel (`https://onyx.tail646579.ts.net -> http://127.0.0.1:3000`), proxying only the MCP endpoint and keeping Admin UI local
- Rollback archive: `/var/backups/bridge-dev-reset-backup-20261114/backup.tar.gz` and Snapper snapshot 598

### Current verified production runtime: ba48196 / main d173ac0 (verified 2026-11-17)

GitHub main is `d173ac09f642db5bacb7c32a08421a3750e065c0` (PR #12 merged, 4/4 post-merge CI workflows green).
Production service release is `ba4819662d2772e366c5b2038f5cd0cebc7be830`.
Rollback release is `29cd31c126f0927b1a866b9262ac511af3cbc41e`.
Exact-SHA CI runs passed across policy-tests, portable-platforms, linux-distributions, and shadow-update-isolation.
Deployment cutover was completed via the rollback-protected shadow updater with Job ID `21121ea7-bcfa-441e-8b2c-f84a09030bcb`.
Pre- and post-flight acceptance checks verified all 55 tools (52 mandatory native tools + 3 approved optional REA tools)
without rejecting reviewed providers.
The user unit `bridge-dev.service` is active (PID 709157), enabled=true, and linger=yes.
Full System (YOLO) mode and persistent boot autostart prompt (`Enable persistent BridgeDev systemd service at boot? [Y/n]`)
were verified and elevated on 2026-11-17 per user authorization (`elevate to yolo press y`). Mode acknowledgment between host root controller and running MCP gateway is verified both in terminal and via
an independent MCP client calling `agent_status` (`security_mode: dangerous`, `full_machine_access: true`, `machine_roots: ["/", "/home/onyx"]`) and `run_command`
(`sudo id -u` dispatched to root controller, exit code 0, `stdout: 0`).
Authorized YOLO survives service restart and reboot recovery. Deactivation is available via `bridge-dev mode sudo --off`.
The Win+Alt+D activity monitor (`bridge-dev-monitor`) banner displays running MCP operations immediately in the header
(`MCP RUNNING: X | <tool>`) and distinguishes idle states (`NO ACTIVE MCP CALL | ChatGPT response state unavailable`).

The marketplace has 106 entries: 93 MCP packages, ten skills and three CLI tools.
Primary package metadata, repository existence, archive status, declared licenses
and versions were checked. Catalog presence is not runtime verification. It loads
lazily, pages 20 entries, starts no providers while browsing and makes no external
browser requests. Local page requests measured 8-14 ms over five samples.
ChatGPT plugin availability remains unknown unless user-declared; exact capability
coverage and explicit provider binding guide preferences. No account inventory
API or control over ChatGPT's internal routing is claimed.

REA's executable was installed separately from its existing managed skill. The
version-pinned `rea-agents@6.9.0` runtime is
`~/.local/share/bridge-dev/provider-runtimes/rea/6.9.0` (0500 directories/executables,
0400 files), with its integrity receipt beside it and private 0700 state under
`~/.local/share/bridge-dev/provider-state/rea`. The npm archive passed SHA-512
integrity and bounded extraction; no hooks or Ghidra/JADX/Hopper installation ran.
The reviewed manifest is `~/.local/share/bridge-dev/marketplace/rea-6.9.0/bridge-dev.json`.
Registration was approved disabled, tested, then separately approved with only
`search_guidance`, `read_guidance_section`, and `guided_workflows` at R permission.
The non-secret `REA_MCP_OUTPUT_SCHEMA_PROFILE=compact` setting fits the transport
limit without omitting output schemas. REA advertised 255 tools; BridgeDev accepted
190 schemas and refused 65. Those counts are distinct from the three exposed and
successfully invoked guidance tools. Other analysis requires fresh tool permissions
and possibly separately installed engines. The existing enabled skill is unchanged.

Independent local and public HTTPS SDK clients saw 55 tools on the first list and
invoked all three reviewed REA tools locally, plus a guidance call over HTTPS.
Native context/pwd worked; privileged/destructive and second-client elevation
requests were denied. Management/schema checks and live browser smoke passed all
ten sections at 1280/390 widths, with no external requests, console errors, token
reveal or browser mutation. Public `/ui/`, `/api/access` and `/api/marketplace`
returned 404. The public cold tool-list sample was 4.1 seconds including REA start.
These tests do not establish ChatGPT account acceptance.

Final existing-updater job `aeb51e09-2245-45a9-88ec-f22362b4dde3` completed SUCCESS/0.
Its receipt is under `~/.local/share/bridge-dev/service/jobs/<job>/result.json`;
logs: `bridge-dev service logs --job aeb51e09-2245-45a9-88ec-f22362b4dde3`.
An initial core deployment passed, but an additional REA preflight incorrectly
expected `/health.security_mode` instead of `/health.policy_mode`; it triggered a
verified rollback before REA changes. The corrected complete workflow passed a
disposable-copy rehearsal before the same updater was used again successfully.

Current rollback is retained release
`~/.local/share/bridge-dev/releases/0df3100bbe8b9dde52789ca2ff5726648dc79be9`, using
`bridge-dev service rollback`. Older releases/backups remain. For a downgrade,
first disable the new REA provider through its authenticated proposal/approval
flow: old runtimes may refuse its schemas. Independently installed pinned runtimes
are retained for recovery rather than deleted by provider unregistration.
Timestamped verified registry/lock backups are under
`~/.local/share/bridge-dev/marketplace/backups/`; version 1 needed no migration.

Both protected credential values, file hash/inode/mode and running values match
preflight. Funnel and unit hashes, audit prefix/inode/mode and chain integrity were
preserved; no credentials appeared in the service journal. No root lease, sudoers
change, extra permanent unit or operator/signing-key change was needed. Fresh permission-only inspection confirms a configured public approval key, root-owned
and mode 0444. Older missing-key notes below are historical; this rollout did not
exercise independently signed arbitrary shell/build approvals or inspect private
signing material. No keys were changed.

### Historical persistent runtime: 2206c6e

Runtime and GitHub main now match `2206c6eea022a829c40aabd93975a6adc3ef9419`. The final exact-SHA
policy/security, native Linux/Windows/macOS, Arch/Fedora/Debian and CI artifact
jobs are green. All eight local suites and browser regressions returned exit 0.
The additional lifecycle fixes preserve explicit `start --funnel` only after
readiness, and preserve reviewed provider tool classes, endpoint/private-network
settings and credential references on enable/disable. The actual Funnel route
was never changed.

Final detached update `a58d27f8-1598-4325-b1dc-c6527ed13740` completed SUCCESS/0, with no
production rollback. The same persistent unit is enabled/active under UID1000,
PID622578 at verification. Forced crash recovery moved PID622265 to PID622578
and NRestarts=1. Independent SDK acceptance passed 52 tools/all 31 read schemas,
STANDARD diagnostics and privileged/destructive/second-client denials. Real browser
smoke passed all nine sections at 1280/390 widths without console/CSP errors,
external requests or token-reveal calls. The independent SDK also passed through
the unchanged public HTTPS Funnel; public `/ui/` and `/api/access` return 404.
Detailed health identifies this exact commit; unauthenticated `/healthz` is minimal.

Primary rollback is the last verified service release
`~/.local/share/bridge-dev/releases/3d5fb58a13725eb14f79def8c39d1dc433f30a5c`
via `bridge-dev service rollback`. Older 64ca2b6, the physical legacy app,
pre-64ca2b6 backup and all prior archives remain. Snapshot 5 precedes the final
update at the unchanged 3d5fb58 baseline (its d9b6918-named candidate was staged
but never deployed). A separate real-runtime rehearsal proved rollback to retained
64ca2b6: old runtimes lack the service audit endpoint, so completion is appended
only while the writer is stopped, followed by a verified restart. Gateway rollback
keeps the newer operator CLI. No ledger was restored, replaced or truncated.

Both running credential hashes and the credential file's original hash/inode/mode
match preflight. Funnel hash and the original audit bytes/inode/mode/attributes
are unchanged; integrity verified 1,485 entries after final HTTPS acceptance.
Journal scanning found neither credential value. All temporary units, browsers,
fixtures and update locks are gone; job receipts/screenshots and versioned releases
are retained intentionally. No temporary elevation lease was created; sudo cache
was cleared. Actual ChatGPT account and real-reboot acceptance remain operator gates.

Final receipt: `~/.local/share/bridge-dev/service/jobs/a58d27f8-1598-4325-b1dc-c6527ed13740/result.json`.
Logs: `bridge-dev service logs --job a58d27f8-1598-4325-b1dc-c6527ed13740`. This checkpoint
supersedes the initial persistent-cutover runtime below; its service hardening,
credential loading, local admin URL and explicit authorization restrictions remain.

### Historical initial persistent cutover: 3d5fb58

The initial persistent cutover used `3d5fb58a13725eb14f79def8c39d1dc433f30a5c`.
All eight requested local suites and real-browser QA passed. Exact-SHA policy,
native Linux/Windows/macOS, Arch/Fedora/Debian and artifact CI passed. The downloaded
CI artifact passed its ZIP digest/file manifest and an alternate-port temporary
user-unit acceptance before production cutover.

The generated unit is `~/.config/systemd/user/bridge-dev.service` (0600), controlled
by the BridgeDev CLI renderer rather than duplicated in chezmoi. It is enabled and
active under UID1000; linger was already enabled. Restart is on-failure/3 seconds,
four starts per minute, stop timeout 30 seconds, KillMode=control-group,
MemoryHigh=768M, MemoryMax=1024M and TasksMax=256. NoNewPrivileges, UMask0077,
RestrictSUIDSGID, LockPersonality, RestrictNamespaces and native syscall architecture
are verified. Namespace filesystem/kernel protections are omitted because the
rootless user namespace maps root-owned diagnostic binaries to UID65534; the
independent root-owner check is preserved. This remains portable STANDARD with
Full Machine Access=false, not a kernel filesystem sandbox or root controller.

The existing protected `.env` is referenced by EnvironmentFile/DOTENV_CONFIG_PATH;
its inode, mode and hash and both running token hashes match the preflight.
Funnel's configuration hash is unchanged, as are audit inode/mode/attributes and
all original ledger bytes. Audit entries were appended and integrity verified.
The admin UI remains localhost-only at `http://127.0.0.1:3001/ui/`. Its nine plain
sections preserve import/OAuth/hooks/context functionality; credentials stay in
page memory, and revealing the MCP URL token requires an explicit confirmed action.

Detached cutover `96f7344f-735e-4d45-81f8-f667655743c6` completed SUCCESS, exit 0.
Its independent SDK passed 52 tools, all 31 read-schema cases, diagnostics,
privileged/destructive denial, second-client root denial, skills fixture and
registry inspection. The controller's live SIGKILL recovery moved PID573770 to
PID574076 with NRestarts=1; authenticated browser smoke passed every section at
1280/390 widths with no external requests, console/CSP errors or mutations.
No production rollback ran. Disposable rehearsals verified failure rollback,
transient restoration, provider-child cleanup, start-limit containment and recovery.

Receipts/log command: `bridge-dev service status --job 96f7344f-735e-4d45-81f8-f667655743c6 --json`
and `bridge-dev service logs --job 96f7344f-735e-4d45-81f8-f667655743c6`.
The transient controller was collected; only the persistent gateway remains.
Private evidence: `~/.local/state/bridge-dev-persistent/20261114T175521Z/`.
Primary rollback is `~/.local/share/bridge-dev/releases/64ca2b653dc9812f6e02cf7dbf6095e1a858b3f6`
via `bridge-dev service rollback`. The old physical app, pre-64ca2b6 backup and
prior archive remain intact; pre-change home snapshot 4 is retained. The canonical
launcher source now prefers the verified `operator` CLI across gateway rollbacks.
No credentials, signing keys, leases, sudoers or Funnel were provisioned/changed.

Use `bridge-dev service status|start|stop|restart|enable|disable|logs|update <sha-or-tag>|rollback`.
Updates verify exact-SHA CI artifacts and run in a detached, deadline-bounded
controller with an automatic rollback guard. No service command modifies Funnel.
Detailed health now requires MCP authentication; unauthenticated `/healthz` returns
only `{"ok":true}`. Browser safe settings use versioned state and do not rewrite
credentials. Generated releases and job receipts are application-managed; see
BridgeDev `docs/PERSISTENT_SERVICE.md`, `docs/DASHBOARD.md`, `docs/PERSISTENT_QA.md`.

Actual ChatGPT account acceptance and a real reboot test remain unverified.
After a convenient reboot, check `systemctl --user status bridge-dev.service`,
`systemctl --user is-enabled bridge-dev.service`, `loginctl show-user "$USER" -p Linger`,
`bridge-dev doctor` and both listener PIDs. Reconnect the connector and start a new
chat, inspect tools, then call system_context (agents/current_state), run_command
(pwd), mcp_list and skills_validate. Existing independently signed native approval
and Full System installation gates (issues #5/#4) remain unchanged.

### Historical stabilization checkpoint: verified 64ca2b6

At that earlier checkpoint the runtime source was `64ca2b653dc9812f6e02cf7dbf6095e1a858b3f6`, verified
against full artifact hashes and exact-SHA green policy, native platform and
Arch/Debian/Fedora CI. The gateway is on-demand user unit
`bridge-dev-portable-64ca2b6.service`, UID1000, NoNewPrivileges=yes, UMask0077,
KillMode=control-group and Restart=no. No permanent unit or root controller was
installed. Both loopback listeners belong to its single Node process.

Independent live SDK acceptance passed 52 tools, 31 read-schema cases, fixture
skill loading, all four safe diagnostics, privileged/destructive denial, second
client root denial and admin authentication. The same protocol also passed through
the unchanged HTTPS Funnel endpoint; `/ui/` and `/api/access` returned 404 there.
Actual ChatGPT account acceptance remains the operator's separate gate. Portable
machine context is intentionally unconfigured; managed context/session/token
isolation passed isolated real HTTP tests.

`git --version`, `node --version`, `id -u` and literal `echo` no longer require
ordinary command approval. Diagnostics use exact argv and trusted system binaries;
Node version reports the already-running runtime. General shell, wrappers, scripts
and project builds still need exact signed review: the portable account is not a
kernel filesystem sandbox. Owned processes have bounded lifetime/cleanup; systemd
user jobs retain IDs and durable final results across gateway restart. Root signed
leases remain independently confirmed. Synthetic cryptographic tests passed;
real MCP-to-root/host-namespace/lease revocation acceptance remains blocked by
independent installation and confirmation (BridgeDev issue #4).

The cutover initially rolled back before exchange because the candidate root was
0555. Cross-parent rename requires owner-write on both moved directory roots.
Exact-mode copy rehearsal reproduced EACCES, passed with 0755 roots while payload
files stayed 0444/0555, and restored the original inode. A real detached timeout
guard also restored copies. The corrected second cutover passed. Credentials,
launcher, workspace configuration, Funnel digest, archived reset backup and
original audit prefix/inode/mode were preserved. Only normal audited calls appended
to the portable ledger; no Root ledger/protection was rewritten.

Rollback app: `~/.local/share/bridge-dev-releases/pre-64ca2b6-20261114T164600Z`;
pre-change home Snapper snapshot 3. Private manifests, job receipts and both attempt
results: `~/.local/state/bridge-dev-final-qa/20261114T155450Z/`. The original portable
app had no source marker; never label that backup f909c32. Existing historical
managed paths were absent after the prior reset and remain absent; its scoped
archive is unchanged. Source runbook: BridgeDev `docs/DEPLOYMENT.md` and
`docs/FINAL_QA.md`. No providers or registry were reset; missing portable registry
is supported and migration dry-run refused it as missing, so nothing was migrated.

Historical note (superseded for this workstation by the 2026-11-16 public-key
permission check above): the native approval verifier was absent in the default
portable setup. General
shell/build commands still require signed review, but their requests cannot be
consumed until an independently provisioned public key/operator path exists.
`bridge-dev approve` handles extension proposals rather than native command
requests. BridgeDev issue #5 tracks that daily-use gate; no new production keys
were generated to bypass it. The sprint is PARTIAL, not stable-v1 acceptance.

Ordinary start no longer auto-exposes the app. Use `bridge-dev start --funnel` for
explicit exposure; existing conflicting routes are refused. Stop/restart never
reset Funnel or stop tailscaled. Rewind remains intentionally disabled by the
portable installer; isolated creation/restore tests passed when enabled. It does
not recover arbitrary shell writes.

---

## 1. Overview & Architecture

BridgeDev provides a self-hosted Model Context Protocol (MCP) development gateway connecting ChatGPT Web and local IDE/agent clients directly to isolated Linux development workspaces over Tailscale Funnel.

```text
 ChatGPT Web / Remote MCP Client
       │
       ▼ (Public HTTPS with MagicDNS / Let's Encrypt certificates)
 Tailscale Funnel Ingress (:443)
       │
       ▼ (Forwarded loopback traffic)
 BridgeDev Gateway (127.0.0.1:3000) [User: onyx, Portable Mode]
       │
       ├── Endpoints : /<MCP_TOKEN> and /mcp/<MCP_TOKEN>
       ├── Workspace : ~/BridgeDevWorkspace (mode 0700, scoped Read & Write)
       ├── Execution : Native tools, git, node, diff, shell within policy
       └── Policy    : Blocks unauthorized paths outside workspace roots

 Localhost-Only Admin UI (127.0.0.1:3001/ui)
       ├── Bound strictly to loopback (127.0.0.1)
       └── Protected by ADMIN_TOKEN and loopback address enforcement
```

Production launcher path: `~/.local/bin/bridge-dev`
Configuration file: `~/.config/bridge-dev/.env`
Application distribution: `~/.local/share/bridge-dev/app`
Scratchpad shortcut: `Win + Alt + D` (`scratch-toggle dc`, runs `bridge-dev-monitor`)

---

## 2. Machine Prerequisites

1. **System Packages:**
   - `tailscale` (provides `tailscaled` daemon and Tailscale Funnel).
   - `node` (Node.js 22+ required; live machine runs v26.13.1).
   - `npm` / `pnpm` (package managers for build and dependency isolation).
   - `jq` (JSON query tool for health and telemetry parsing).
   - Package manifests tracked under `packages/common.txt` and `packages/development.txt`.

2. **Snapper Snapshot Safety Baseline:**
   - Any system package installation must be preceded by a pre-installation snapshot:
     ```bash
     sudo snapper -c root create -d "pre-install tailscale pnpm for local-coder" -t pre
     ```
   - Package transactions automatically trigger post-installation snapshots via pacman hooks.

---

## 3. Step-by-Step Installation & Build

### Step 3.1: Clone and Pin Upstream Repository
Clone the repository into the dedicated project workspace:
```bash
git clone https://github.com/hoangcoderr/chatgpt-local-coder.git /home/onyx/Projects/chatgpt-local-coder
cd /home/onyx/Projects/chatgpt-local-coder
git checkout bc2ce5e6cb12fac20633065fb122fabbbb5c98c3
```

### Step 3.2: Install Dependencies with Frozen Lockfile
Install project dependencies using the upstream lockfile to guarantee exact reproducibility:
```bash
pnpm install --frozen-lockfile
```

### Step 3.3: TypeScript Build
Compile TypeScript source files into executable ES modules in `dist/`:
```bash
pnpm run build
```

### Step 3.4: Comprehensive Test Suite Execution
Run the full unit and integration test suites before enabling the service:
```bash
pnpm run test:all
```
This validates all 43 tests across:
- Patch application and unified diff parsing (`test-patch.mjs`).
- Tool execution, regex substitution, glob, and grep (`test-tools.mjs`).
- Checkpoint creation and rewind capabilities (`test-checkpoints.mjs`).
- Upstream configuration parsing and stdio bridges (`test-mcp-upstream.mjs`).
- OAuth client credential handling (`test-mcp-oauth.mjs`).
- Structured audit logging (`test-activity-log.mjs`).
- Project memory injection and prompt sizing (`test-project-memory.mjs`).
- Slim profile filtering (`test-tool-profile.mjs`).
- Shell session persistence (`test-shell-persist.mjs`).
- Streamable HTTP transport initialization and recovery (`test-mcp-session.mjs`).

---

## 4. Configuration & Security Model

The production server configuration resides in `/etc/local-coder-policygate/service.env` with owner-only permissions (`mode 0600`, owned by `root:root`).

### Production Configuration Parameters
```dotenv
HOST=127.0.0.1
PORT=3000
ADMIN_PORT=3001
MCP_TOKEN=<CRYPTOGRAPHICALLY_RANDOM_256_BIT_TOKEN>
ADMIN_TOKEN=<CRYPTOGRAPHICALLY_RANDOM_256_BIT_TOKEN>
POLICYGATE_POLICY_FILE=/etc/local-coder-policygate/policy.json
POLICYGATE_APPROVAL_PUBLIC_KEY=/etc/local-coder-policygate/operator-public.pem
POLICYGATE_OPERATOR_PRIVATE_KEY=/etc/local-coder-policygate/operator-private.pem
POLICYGATE_APPROVAL_DIR=/var/lib/local-coder-policygate/approvals
POLICYGATE_AUDIT_ANCHOR_FILE=/etc/local-coder-policygate/audit-anchor.json
POLICYGATE_ENV_FILE=/etc/local-coder-policygate/service.env
LOCAL_CODER_CHEZMOI_SOURCE_DIR=/srv/local-coder/context/chezmoi
MCP_UPSTREAM_CONFIG=/etc/local-coder-policygate/mcp-upstream.json
POST_EDIT_HOOKS_CONFIG=/etc/local-coder-policygate/post-edit-hooks.json
HOME=/var/lib/local-coder-policygate/home
MCP_SHELL_STATE_DIR=/var/lib/local-coder-policygate/home/.mcp-state
MCP_OAUTH_STORE=/var/lib/local-coder-policygate/home/.mcp-oauth
WORKSPACE_PATH=/srv/local-coder/workspace
CHATGPT_TOOL_PROFILE=slim
PATH=/opt/local-coder-policygate/bin:/usr/local/bin:/usr/bin:/bin
```

### Three Operational Security Modes
1. **Mode 1 — STRICT:**
   - Read-only inspection by default.
   - Sudo is strictly forbidden (`POLICYGATE_STRICT_NO_SUDO`).
   - Mutations (`W` and `X` class tools) require explicit signed operator approval.
   - Only basic diagnostic commands (`pwd`, `id`, `whoami`) execute without approval.
   - Switch via: `sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs mode strict`.

2. **Mode 2 — STANDARD (Default):**
   - Everyday ChatGPT, Codex, and development workflow profile.
   - Reads and edits inside explicitly approved project roots (`/srv/local-coder/workspace`, `/srv/local-coder/projects`) execute without approval.
   - Ordinary build, test, and diagnostic commands execute without approval.
   - Safe read-only Git tools (`git_status`, `git_diff`, `git_log`, `git_branch`) execute without approval.
   - Privileged operations (`sudo`, `pacman`, `systemctl`), destructive actions (`rm -rf /`, `mkfs`), and remote pushes require out-of-band signed operator approval.
   - Switch via: `sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs mode standard`.

3. **Mode 3 — YOLO / FULL ACCESS:**
   - High-risk full-machine mode for emergency system administration.
   - Activated only through root operator action on an interactive TTY via `sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs yolo --duration <minutes>`.
   - Generates a root-signed ed25519 lease `/var/lib/local-coder-policygate/yolo-lease.json`.
   - While the lease is active, commands bypass discretionary approval checks.
   - Privileged escalation executes through a narrow root broker `/usr/local/bin/local-coder-escalation-broker` allowlisted in `/etc/sudoers.d/local-coder-policygate` (`localcoder ALL=(root) NOPASSWD: /usr/local/bin/local-coder-escalation-broker *`).
   - Automatically reverts to STANDARD mode upon lease expiry, service restart, or explicit exit (`policygate-operator.mjs yolo --off`).
   - Does not grant `localcoder` general passwordless sudo.

### Security Invariants & Rationale
1. **Path-Based MCP Token Authentication:**
   - The MCP endpoint is routed at `/<MCP_TOKEN>` and `/mcp/<MCP_TOKEN>`.
   - Any request lacking the token returns HTTP 404 (Not Found).
   - Reuses preserved production token so existing ChatGPT connector pairings remain valid.

2. **Loopback-Only Admin GUI & API:**
   - The admin interface listens on `127.0.0.1:3001` and requires `ADMIN_TOKEN`.
   - The `localhostOnly` middleware rejects non-loopback requests with HTTP 403.
   - Tailscale Funnel is strictly restricted to port 3000; port 3001 is never forwarded.

3. **Append-Only Hash-Chained Audit Ledger:**
   - Located at `/var/log/local-coder-policygate/audit.jsonl`.
   - Owned by `root:localcoder` with mode `0660` inside a `0750` directory.
   - Protected by the Linux filesystem append-only attribute (`chattr +a`).
   - Each entry contains a SHA-256 hash linking back to the previous entry, anchored to `/etc/local-coder-policygate/audit-anchor.json`.

4. **Tested Rollback Runbook:**
   - Stopping `chatgpt-local-coder-policygate.service` and starting user service `chatgpt-local-coder.service` restores the legacy user-mode implementation in 1.1 seconds.

---

## 5. Secret Management & Age Encryption

To prevent credential leaks, connector details are kept out of project directories and user workspaces.

### Encrypted Vault Storage
- Directory: `~/.local/share/chatgpt-local-coder/` (mode `0700`, owner-only).
- Secret Identity Key: `~/.local/share/chatgpt-local-coder/key.txt` (mode `0600`).
- Encrypted Payload: `~/.local/share/chatgpt-local-coder/connector.age` (mode `0600`).

### On-Demand Decryption Utility
The `local-coder-url` helper decrypts the connector URL on-the-fly directly in the terminal without writing plaintext to disk:
```bash
# Print connector URL for clipboard / copy:
local-coder-url

# Print full connection parameters:
local-coder-url --all

# Pipe URL directly into system clipboard:
local-coder-url | wl-copy
```

---

## 6. Tailscale & Funnel Gateway Setup

Tailscale Funnel routes public HTTPS requests from the Internet through Tailscale's global edge infrastructure to the local `tailscaled` daemon, which proxies to loopback port 3000.

### Step 6.1: Tailscale Node Authentication
Start the daemon and authenticate with non-root operator delegation:
```bash
sudo systemctl start tailscaled.service
sudo tailscale up --operator=onyx
```
This prints a one-time browser login URL. Once approved, the laptop joins the user's Tailnet as an active node.

### Step 6.2: Enable Funnel in Tailnet ACL
When enabling Funnel for the first time, visit the Tailscale admin console prompt:
```text
https://login.tailscale.com/f/funnel?node=<NODE_ID>
```
Approve the Funnel capability for the device.

### Step 6.3: Activate Background Ingress
Start with explicit exposure only after inspecting existing routes:
```bash
bridge-dev start --funnel
```
Verify the active configuration:
```bash
tailscale funnel status
```
Output confirms:
```text
https://<device>.<tailnet>.ts.net (Funnel on)
|-- / proxy http://127.0.0.1:3000
```

### DNS and Hairpinning Note
On the public Internet, `https://<device>.<tailnet>.ts.net` resolves to Tailscale edge ingress IPs (e.g., Let's Encrypt HTTPS proxies). Within the local workstation, MagicDNS resolves the hostname directly to the node's WireGuard IP. Testing the public Funnel endpoint from the host itself requires routing through the public ingress IP (`curl --resolve ...`) or connecting from an external network.

---

## 7. ChatGPT Web Integration Workflow

### Retrieving Access URLs
Run the clean access command:
```bash
bridge-dev access
```

Output:
```text
BridgeDev Access

Connection URL:
https://onyx.tail646579.ts.net/mcp/[REDACTED_MCP_TOKEN]

Dashboard URL:
http://127.0.0.1:3001/ui/#token=[REDACTED_ADMIN_TOKEN]
```

### Adding the Custom MCP Server in ChatGPT Web
1. In your browser, navigate to:
   ```text
   https://chatgpt.com/plugins
   ```
   (or click **Settings → Apps → Connectors → Add custom MCP server**).

2. Enter the connection settings:
   - **Name:** `BridgeDev` (or `Local Coder`)
   - **Description:** `Access my Linux development workspace, Git repositories, and terminal.`
   - **Connection:** Select **`Server URL`**
   - **Connection URL:** Paste the `Connection URL` provided by `bridge-dev access`:
     ```text
     https://onyx.tail646579.ts.net/mcp/[REDACTED_MCP_TOKEN]
     ```
   - **Authentication:** Select **`None`** (Critical: do not leave on `OAuth`).

3. Check **`I understand and want to continue`** and click **`Create as a plugin`**.

4. Confirm the connection prompt.

### Modern Web UI Dashboard
Opening the `Dashboard URL` (`http://127.0.0.1:3001/ui/#token=<ADMIN_TOKEN>`) provides:
- Automatic credential ingestion: a private-terminal fragment fills the in-memory admin input and is immediately removed from the URL. Tokens are not persisted in localStorage; legacy storage is cleared. Authenticated connection details are served no-store, separately from health data.
- ChatGPT Web Integration Hero Card: prominently features the active Connection URL, one-click copy button with instant "Copied!" visual feedback, and quick connection tags (Public HTTPS Funnel, Port 3000, Auth: None).
- Live Gateway Metrics Panel: 6 modern stat cards displaying Gateway Status, Active Sessions, Tool Profile (`slim`), Workspace Root, Project Memory, and Security Mode.
- Tabbed management for active upstream MCP servers, activity audit logs, and project memory contexts.

### Permission Configuration
In **Settings → Apps → Connectors → BridgeDev**, configure permissions:
- Set to **"Ask before major changes"** or **"Ask before changes"**.
- Do not click "Always allow" on individual tool popups during chat sessions, as this can trigger a known ChatGPT UI bug that prematurely aborts long SSE streaming connections.

---

## 8. Historical managed lifecycle (inactive after the portable reset)

These legacy helpers and unit definitions are historical evidence, not the current
installation procedure. Do not run their reset/stop commands: they can disturb
unrelated routes or tailnet traffic. Current lifecycle is described above.

In strict adherence to the workstation's daemonless residency policy, development servers do not run persistent background daemons at boot. Both `chatgpt-local-coder.service` and `tailscaled.service` remain disabled at boot and are orchestrated on-demand.

### Operational CLI Tools
All commands are located in `~/.local/bin/` and tracked in chezmoi:

- **`local-coder-switch`:**
  - One-command switcher between secured Policy Gateway and legacy Local Coder:
    - `local-coder-switch new`: Stops legacy user service, starts Policy Gateway system service, verifies HTTP 200 health on port 3000, and automatically rolls back if health verification fails.
    - `local-coder-switch legacy`: Stops Policy Gateway system service, restores legacy user service, verifies health, and rolls back if health verification fails.
    - `local-coder-switch status`: Displays active version, main PID, execution UID, active security mode, local port, public endpoint, and health status.

- **`policygate-operator`:**
  - Dedicated operator security mode, lease, and approval CLI:
    - `policygate-operator mode strict`: Enforces read-only profile; mutations require signed approvals; sudo blocked.
    - `policygate-operator mode standard`: Sets default development mode with scoped workspace mutations and signed sudo approvals.
    - `policygate-operator yolo --duration <minutes>`: Prompts interactive confirmation and issues a cryptographically signed Ed25519 temporary lease for full machine administration.
    - `policygate-operator yolo --off`: Deactivates YOLO lease immediately and returns to standard mode.
    - `policygate-operator status`: Reports current security mode and lease status.

- **`policygate-project`:**
  - Scoped workspace mapper for host projects under UID 947 with `ProtectHome=yes`:
    - `policygate-project map <project>`: Configures POSIX ACLs (`u:localcoder:rwx`, `u:onyx:rwx`, and default ACLs) on host directory and bind-mounts it into `/srv/local-coder/projects/<project>`.
    - `policygate-project unmap <project>`: Unmounts and cleans up mount directory.
    - `policygate-project list`: Lists all active project mappings.

- **`local-coder-start`:**
  - Validates ports 3000 and 3001 are free of conflicting processes.
  - Starts `tailscaled.service` (if not running).
  - Verifies Tailscale authentication state.
  - Starts user service `chatgpt-local-coder.service`.
  - Polls `http://127.0.0.1:3000/health` until 200 OK.
  - Ensures Tailscale Funnel is forwarding port 3000.
  - Invokes `local-coder-status`.

- **`local-coder-status`:**
  - Reports systemd service status, main PID, and memory footprint.
  - Probes local health endpoint and reports tool profile and active sessions.
  - Reports Tailscale core connection status and current Funnel mapping.
  - Displays recent service journal lines.

- **`local-coder-stop`:**
  - Resets Tailscale Funnel forwarding (`tailscale funnel reset`).
  - Stops `chatgpt-local-coder.service`.
  - Stops `tailscaled.service` to eliminate idle memory and wakeup overhead.
  - Confirms ports 3000 and 3001 are fully released.

- **`local-coder`:**
  - Unified CLI dispatcher supporting: `start`, `status`, `stop`, `restart`, `logs`.

### Systemd Production Policy Gateway Service Definition
File: `/etc/systemd/system/chatgpt-local-coder-policygate.service`
```ini
[Unit]
Description=ChatGPT Local Coder Policy Gateway (Production)
After=network.target

[Service]
Type=simple
User=localcoder
Group=localcoder
UMask=0077
EnvironmentFile=/etc/local-coder-policygate/service.env
WorkingDirectory=/srv/local-coder/workspace

# Read-only snapshot of canonical chezmoi docs and application releases
ReadOnlyPaths=/opt/bridge-dev
ReadOnlyPaths=/opt/local-coder-policygate
BindReadOnlyPaths=/home/onyx/.local/share/chezmoi:/srv/local-coder/context/chezmoi

# Writable sandbox paths
BindPaths=/srv/local-coder/workspace
BindPaths=/srv/local-coder/projects
BindPaths=/var/lib/local-coder-policygate
BindPaths=/var/log/local-coder-policygate

# OS Sandboxing
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
NoNewPrivileges=no
ProtectKernelTunables=yes
ProtectControlGroups=yes
RestrictRealtime=yes
MemoryDenyWriteExecute=no

ExecStartPre=/usr/bin/node /opt/bridge-dev/scripts/production-preflight.mjs
ExecStart=/usr/bin/node /opt/bridge-dev/dist/index.js
Restart=on-failure
RestartSec=3s

[Install]
WantedBy=multi-user.target
```

### Sway Desktop Scratchpad Integration
The workstation's global keyboard shortcut **`Win + Alt + D`** (`$mod+Mod1+d`) is configured in `dot_config/sway/config.d/40-keybindings.conf` and `dot_local/bin/executable_scratch-toggle` to toggle the live BridgeDev Activity Monitor:
- Spawns `bridge-dev-monitor` in a floating centered terminal (`1500x950`) with tuned font (`size=15` pt via `SCRATCH_DC_FONT_SIZE`).
- Renders high-contrast ANSI color-coded service telemetry, current security mode indicator, active sessions, and Tailscale Funnel mapping.
- Live SSE stream (`/api/activity/stream`) and audit log tracking with interactive keyboard navigation: `Tab` (switch tabs: Activity Stream, Running Jobs, Gateway Health), `j/k` (navigate), `Enter` (expand parameters and details), `/` (search/filter), `l` (view job log), `r` (refresh), `q` (quit).
- Automatically pauses SSE streaming and polling when hidden in the Sway scratchpad, resuming instantly when toggled visible.
- Preserves gaming guard (blocks on workspace 4 or focused games) and automatically redacts tokens and sensitive credentials.
- Pressing `Win + Alt + D` slides the scratchpad down; pressing it again dismisses it.

---

## Verified project-source cleanup (2026-11-20)

- The canonical BridgeDev source checkout remains `~/Projects/bridge-dev/` on **local branch `main`** at `b21616a`. Five other local branch refs were removed after creating and verifying a Git bundle. The nine already-modified tracked files and untracked `SECURITY.md` remain intact and uncommitted on `main`.
- Five separate, clean BridgeDev test clones (`bridge-dev-final-qa`, `bridge-dev-integration-fixes`, `bridge-dev-marketplace`, `bridge-dev-service-ui`, `bridge-dev-yolo-controller`) were moved to the user's recoverable Trash after their commits were verified reachable from the canonical `main`. The separate historical `bridge-dev-rust` repository was relocated, not deleted.
- The canonical former Local Coder checkout remains at `~/Projects/chatgpt-local-coder/`. Its linked `chatgpt-local-coder-dev`, `chatgpt-local-coder-policy-sprint`, and dirty `chatgpt-local-coder-policygate` worktrees were moved with `git worktree move` into the private cleanup archive. The independent `chatgpt-local-coder-backup-pre-promotion` clone was also archived. All tracked changes, ignored files and untracked files were retained; `dots-policygate-*` worktrees were not touched.
- Recovery manifest, full branch bundle, working-file backup and archive directories are at `~/.local/state/projects-cleanup-20261120-192301/`. These relocations clean `~/Projects` but do not reclaim archive/Trash disk usage. No deployed BridgeDev binary, service, connector token, Tailscale route or live workspace was changed. The enabled user `bridge-dev.service` remained active and local TCP ports 3000/3001 remained listening.

## 9. Historical managed troubleshooting (not the active portable runbook)

### Operational Commands
```bash
# 1. Check live status and active security mode
local-coder-status

# 2. Inspect active audit ledger
sudo tail -f /var/log/local-coder-policygate/audit.jsonl

# 3. Switch security mode
sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs mode strict
sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs mode standard

# 4. Activate temporary YOLO mode (30 minutes)
sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs yolo --duration 30

# 5. Deactivate YOLO mode immediately
sudo /usr/bin/node /opt/local-coder-policygate/scripts/policygate-operator.mjs yolo --off

# 6. Verify audit chain integrity
sudo node --input-type=module -e '
import { verifyAuditFile } from "/opt/local-coder-policygate/dist/lib/hash-audit.js";
console.log(verifyAuditFile("/var/log/local-coder-policygate/audit.jsonl"));
'

# 7. Instant Rollback to Legacy User Service (< 2 seconds)
sudo systemctl stop chatgpt-local-coder-policygate.service
systemctl --user start chatgpt-local-coder.service
```

# 3. Verify unauthenticated requests are rejected with 404
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:3000/
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:3000/mcp

# 4. Stream audit logs of ChatGPT tool calls
tail -f /home/onyx/Projects/chatgpt-local-coder/.mcp-audit.log

# 5. Verify system residency policy compliance
system-residency-audit
```

### Common Issues & Solutions

1. **ChatGPT displays "Could not connect to server" during setup:**
   - Verify `local-coder-status` shows Funnel is active.
   - Verify the URL contains the exact path token `/mcp/<TOKEN>`.
   - Ensure `Authentication` is set to `None` in the ChatGPT dialog.

2. **Admin UI displays `{"ok":false,"error":"Invalid admin token"}`:**
   - Verify `ADMIN_TOKEN=` is left empty in `/home/onyx/Projects/chatgpt-local-coder/.env`. Setting an admin token forces HTTP Bearer headers which standard web browsers cannot send during regular navigation.

3. **ChatGPT tool calls time out:**
   - Open the live monitor (`Win + Alt + D`) to check if a synchronous command is exceeding `SHELL_TIMEOUT=120`. For long jobs, instruct ChatGPT to use `start_process` instead of `run_command`.

### Active-workload resource sample (2026-11-30 03:03 IST)

User-requested live PSS sample during concurrent development work, uptime about 2h16m. Gateway PID 1020: 238.69 MiB PSS, 231.69 MiB USS, 46.72 MiB SwapPSS. REA 6.9.0 Node provider: 253.65 MiB PSS. Gateway total including transient sudo/systemd-run helpers: 497.31 MiB PSS. Root-controller transient workers (including measurement itself): 42.16 MiB PSS. Activity monitor Python/client/shell: 17.63 MiB PSS. Total attributable sample: 557.10 MiB PSS, 46.72 MiB SwapPSS; excludes shared Foot server and independently scoped development jobs. Three-second sampled CPU delta: 3.93% of one logical CPU, with newly appeared tasks not counted in the delta. Gateway cgroup MemoryCurrent 559280128 bytes (533.37 MiB), MemoryPeak 812244992 bytes (774.62 MiB); cgroup accounting differs from PSS. System available RAM 8.4 GiB. Not an idle baseline or memory-leak diagnosis. No services, providers, jobs or configuration changed for this measurement.
