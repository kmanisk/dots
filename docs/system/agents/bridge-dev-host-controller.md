# BridgeDev operator controller checkpoint

Verified 2026-11-14. This records the published candidate and the live deployment
separately. Preserve unrelated workstation work and existing BridgeDev data.

## Current portable deployment and independent root gate

Runtime source `64ca2b653dc9812f6e02cf7dbf6095e1a858b3f6` is installed in
`~/.local/share/bridge-dev/app`. The on-demand user unit
`bridge-dev-portable-64ca2b6.service` is STANDARD, UID1000, NoNewPrivileges=yes,
UMask0077 and Restart=no. The old managed system unit is not loaded; its paths and
Root controller are absent following the prior reset. The existing reset archive
was preserved. Do not use older sections as current host-state authority.

Local and HTTPS Funnel SDK acceptance passed 52 tools, safe commands, registry,
privilege denial and admin isolation; all 31 exposed read schemas passed locally.
Source CI passed security, native Windows/macOS/Linux and Linux distributions.
No real Full System lease was issued. Noninteractive root installer/lease calls
were rejected before writes. Positive MCP-to-UID0/host-namespace acceptance needs
independent root-terminal installation and confirmation; BridgeDev issue #4 tracks
that gate. Mock/synthetic lease tests are not Root acceptance. Actual ChatGPT
account acceptance remains unverified.

Portable native shell/build approvals also lack a configured verifier/operator
path (issue #5). The limited scoped workflow is verified; daily-use/stable-v1
acceptance remains PARTIAL. No signing material was generated to bypass this.

Original portable app rollback:
`~/.local/share/bridge-dev-releases/pre-64ca2b6-20261114T164600Z`; home snapshot 3.
The first attempted cutover safely rolled back on staging-root permissions; the
corrected exact-mode rehearsal and second cutover passed. Receipts and manifests:
`~/.local/state/bridge-dev-final-qa/20261114T155450Z/`. See the current owning
`chatgpt-local-coder.md` and published BridgeDev `docs/FINAL_QA.md`.

## Historical managed deployment: verified success before the portable reset (2026-11-14)

Published and deployed commit: `3d4f8a80c158f3734c8767864a93bc2bbcc02758`.
`chatgpt-local-coder-policygate.service` is active/running PID **203752**, User/Group
localcoder (947), UMask0077, ProtectHome=yes, ProtectSystem=strict, PrivateTmp=yes,
with the original unit, environment and remaining sandbox properties unchanged.
The gateway remains STANDARD/fullMachineAccess=false. No YOLO lease or host-root
helper was installed. The root operator used its separately authorized sudo access.

All eight requested local suites passed. Exact-SHA security, native Linux/Windows/
macOS and Debian/Fedora/Arch CI passed. The full installed artifact manifest and
root ownership/modes were verified against the sealed published build. Staged
portable, managed-session/mock lifecycle, output-schema and acceptance fixtures
passed before cutover. Root sandbox rehearsal additionally verified real 0600
files/0700 parents are rejected and readable fixtures pass with the actual service
UID, UMask and sandbox properties.

Detached job: `bridge-dev-cutover-3d4f8a8-20261114t082451z.service`; pre-snapshot 585.
The versioned harness preflighted 30 fixture files through the old service mount
namespace, kept the skill dormant during startup, then activated and rechecked it
through the new service namespace. Independent live acceptance passed: health and
authentication, 52 tools, before-context denial, context then pwd, privilege and
destructive denial, second-client/stateless isolation, all **31** exposed read
schema cases including fixture load_skill and skills_validate, registry and Admin
UI authentication. The empty registry/process inventory yields the documented
schema-valid provider/process-not-found cases; no provider was added to production.
Real ChatGPT connector/account acceptance was not tested.

Migration dry-run: `[]` (already v1); no migration was applied. Verified registry
backup: `/var/lib/bridge-dev-cutover/3d4f8a8-20261114T082451Z/registry-original.bin`.
The physical f909c32 rollback release is retained at
`/opt/bridge-dev-releases/f909c32-pre-cutover-20261114T082451Z`. Atomic exchange and
rollback were rehearsed on directory copies; live rollback was not needed.

Protected environment/policy/mode/anchor and signing-key metadata were unchanged;
Funnel status digest and the complete `/opt/local-coder-policygate` tree matched.
Audit integrity, original prefix/inode/permissions and append-only protection
passed (543 entries before, 687 after acceptance). The ledger was only appended by
the gateway's normal audited calls; it was never restored or rewritten.

Fixtures, transient controller/guard/rehearsal units, archives, job lock and private
controller copies were removed. The root-private result/state/manifest/logs and
registry backup remain under `/var/lib/bridge-dev-cutover/3d4f8a8-20261114T082451Z/`.
Readable receipt: `~/.local/state/bridge-dev-acceptance-fix/20261114T081750Z/deployment-result.json`.
The source runbook is `docs/DEPLOYMENT.md`; harness docs are
`scripts/deploy-acceptance/README.md`. Earlier checkpoint sections below are historical.

## Versioned harness rehearsal (2026-11-14, before publication)

The replacement acceptance logic lives in BridgeDev scripts/deploy-acceptance/;
its README and docs/DEPLOYMENT.md define the operator entry and rollback contract.
The builder explicitly sets new parents to 0755, fixture directories to 0555 and
content to 0444. Root namespace preflight checks real access at the unit UID/GID,
including parent traversal/readability, before any fixture tool call. A dormant
SKILL.md.pending is activated after startup so temporary skills are absent from
cached startup instructions. Cleanup removes only plan-owned unique directories.

A disposable gateway under the actual localcoder UID/GID 947 and UMask=0077, with
copied ProtectHome=yes, ProtectSystem=strict, PrivateTmp=yes and bind settings,
passed negative root-0600/parent-0700 tests, clear permission-error checks, positive
preflight, operator CLI lifecycle and all 31 exposed read-schema cases. Its state,
credentials and audit were synthetic. It was stopped and removed. Receipt:
/var/lib/bridge-dev-cutover/acceptance-rehearsal-dormant-20261114.json.
Production is still f909c32, PID 153188; this rehearsal is not deployment evidence.

## Latest schema-fix deployment: rolled back (2026-11-14)

Published source `e0fb19e91a7b975a9bbf5dee2df2c35977db2c30` fixes MCP
`skills_validate` by wrapping entries in object-valued `data.results`; CLI JSON
keeps its prior array format. Provider output schemas now retain open/closed,
empty, dictionary and nullable-union contracts and fail closed on malformed
outputs. All eight requested suites passed, including a real HTTP SDK-client
regression covering all 73 native registrations and 13 provider fixtures.
Exact-SHA policy, native Linux/Windows/macOS and Debian/Fedora/Arch CI passed.
No dependencies or policy/session core changes were introduced.

The direct-sudo deployment used detached job
`bridge-dev-cutover-e0fb19e-20261114t073348z.service`, verified artifacts, staged
isolated portable/session/schema fixtures, Snapper pre-snapshot **584**, a verified
private registry backup, and an independent rollback timer. Migration dry-run was
`[]` because the registry was already v1; no migration was applied.

Live acceptance stopped at `load_skill`: the controller's UMask=0077 made its
root-created disposable skill parents 0700 and SKILL.md 0600, so localcoder could
not discover the fixture. This was reproduced on a disposable copy and corrected
permissions made it discoverable. No retry occurred. Automatic rollback restored
f909c32; independent baseline health/authentication, 52 tools, context then pwd,
privilege/destruction denial, second-client isolation, registry, admin and CLI
read checks passed. The known old skills_validate schema error remains on f909c32.
Real ChatGPT account acceptance was not tested.

Current production remains `/opt/bridge-dev`, **f909c32**, active/running PID
**153188**, localcoder, ProtectHome=yes, ProtectSystem=strict. Original environment,
policy, mode, signing-key metadata, audit anchor, sandbox settings, registry,
Funnel digest and the complete `/opt/local-coder-policygate` tree were verified
unchanged. Audit chain verification passed, original prefix/inode/permissions and
append-only protection were retained (386 entries before, 511 after rollback).

All cutover/rollback units, controller code, archives, workspace fixtures and the
job lock were removed; no root helper or lease was installed. The candidate is
retained at `/opt/bridge-dev-releases/e0fb19e91a7b975a9bbf5dee2df2c35977db2c30`.
Root receipt, state, staged-fixture log, failure diagnosis and registry backup:
`/var/lib/bridge-dev-cutover/e0fb19e-20261114T073348Z/`. Readable receipt:
`~/.local/state/bridge-dev-schema-fix/20261114T072644Z/deployment-result.json`.
Earlier bootstrap artifacts below are historical, not an active authorization.

## Deployment attempt stopped before cutover (2026-11-14)

The operator authorized direct passwordless sudo for this deployment, superseding
the pending lease-bootstrap procedure for this attempt. Frozen installation, build
and the isolated full suite passed, and all three exact-6edcc6e CI runs were
rechecked green. A baseline independent MCP client then found `skills_validate`
returns an array despite its shared output schema requiring a record at `data`
(MCP -32602). The same source mismatch exists in 6edcc6e. Per the stop-on-failure
rule, no release was staged under /opt, no controller or lease was installed, no
snapshot or migration ran, and production was not restarted. It remains f909c32,
PID 1071, active as localcoder with ProtectHome=yes and ProtectSystem=strict. Audit
integrity and append-only protection passed; live credentials still match the
unchanged service environment. The unused payload was removed. Failure receipt:
`~/.local/state/bridge-dev-deploy/6edcc6e-20261114T070809Z/result.json`.

## Live deployment

- `/opt/bridge-dev/DEPLOYED_COMMIT`: `3d4f8a80c158f3734c8767864a93bc2bbcc02758`.
- Service active/running PID 203752 at verification, restricted localcoder, original sandbox.
- Loopback health healthy/managed, fullMachineAccess=false; 52 slim tools.
- No host controller helper or operator lease installed. The detached deployment
  controller completed and was removed; it is separate from that optional helper.
- Credentials, Funnel, signing keys, mapped user data and the append-only ledger
  were preserved. f909c32 and older rollback releases/registry backups are retained.

## Published source and verification

Deployed source: [3d4f8a8](https://github.com/kmanisk/bridge-dev/commit/3d4f8a80c158f3734c8767864a93bc2bbcc02758), branch main.
The historical archive/go-prototype branch is preserved.

All eight requested local commands passed after reboot: build, test, test:policy,
test:portable, test:cli, test:extensions, test:integration and test:all. The optional
authenticated Admin UI browser test also passed after correcting its app-readiness
wait. Fixture ports are reserved together to prevent duplicate ephemeral ports.

- [Policy and security CI](https://github.com/kmanisk/bridge-dev/actions/runs/43575358026): passed, including real HTTP session/capability and controller fixtures.
- [Native Linux, Windows, macOS and source fixtures](https://github.com/kmanisk/bridge-dev/actions/runs/43575357884): passed.
- [Debian, Fedora and Arch containers](https://github.com/kmanisk/bridge-dev/actions/runs/43575357919): passed.

The candidate provides explicit five-minute context capabilities for stateless
clients, bound to the authenticated credential, context digest and issuing
session lifetime. It keeps tokenless clients isolated. The optional Linux root
controller uses host systemd transient units, exact signed STANDARD requests or
an independently activated YOLO lease, persistent receipts and a rollback guard.
The legacy sudo broker, gateway permissions and root authorizer share the same
root-owned activation/mode record. A copied lease cannot restore either layer;
legacy mode files cannot downgrade STRICT. Host-scoped signatures prevent older
gateways from accepting those leases after rollback. No npm dependencies were added.

## Historical bootstrap and evidence boundaries

The reviewed bootstrap and compiled release are prepared under
`~/.local/state/bridge-dev-operator/6edcc6e-20261114T062741Z/`. RUN-ONCE.txt contains
the exact checksum-verified initial root command. It installs the fixed helper,
backs up and replaces the legacy broker with a compatibility adapter, validates
the sudoers entry, and asks the independent operator to activate a 60-minute lease.
It does not restart the gateway. All earlier bootstrap commands, including ee40580/cb45c9b artifacts, were
withdrawn. Use only this reviewed candidate and its current RUN-ONCE.txt.

The historical bootstrap was not executed. Optional host-root-helper execution
and real ChatGPT account acceptance remain unverified; the separately authorized
direct-sudo cutover and independent production acceptance are verified above. The
tests use temporary credentials, keys, workspaces, ports and unprivileged copy
transactions. They do not prove a live root deployment. After verified cutover,
update this document, the owning service document and SYSTEM_CONTEXT.md with the
actual release, receipts, rollback location and acceptance results.

Unrestricted root can alter local enforcement or read local signing keys. Lease
revocation controls new controller submissions and tracked jobs; it cannot undo
arbitrary root changes or guarantee that another root process cannot mint a lease.
See the candidate's docs/HOST_CONTROLLER.md for the exact boundary.
