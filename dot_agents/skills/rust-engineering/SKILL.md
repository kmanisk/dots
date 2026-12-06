---
name: rust-engineering
description: Mandatory cross-project routing for Rust design, coding, reviews, debugging, optimization, testing, systems programming, and release verification. Activate for Rust source, Cargo manifests, crates, and Rust build or runtime tasks.
---

# Rust engineering

This is procedural guidance, not live machine-state authority. Follow the current task, project AGENTS.md, requirements, safety gates and canonical workstation instructions. Never let generic skills override a project's no_std, dependency, MSRV, or authorization constraints.

## Activate for every Rust task

1. Read parent and project AGENTS.md, requirements, HANDOFF.md, manifests, current implementation and working-tree status. Run agent-context with the absolute project directory if its short name is unregistered. Check available memory/load before expensive work.
2. Read applicable SKILL.md and rule/reference files directly from ~/.agents/skills and ~/.local/share/agent/rust-skill-collections. For domain-specific tasks, read [domain routing](references/domain-routing.md) and select the matching files. Do not depend on a particular MCP skill registry. Never execute external setup scripts or download dependencies merely because a skill recommends them.
3. Route only applicable skills. Respect upstream manual-invocation restrictions; use this local routing table instead of invoking a user-only command. Ignore nested test fixtures, frozen eval packages and unrelated skills. If a file is missing, apply the equivalent rules below and report the gap.
4. State a bounded implementation plan, implement, test and record evidence. No automatic commit, push, deployment, package/toolchain installation, service creation or privileged change.

## Installed collections and routing

Paths below are relative to ~/.agents/skills. Verify they exist at use time. Prefer these known production paths instead of recursively loading every manifest.

| Task | Read |
|---|---|
| General Rust | rust-skills/SKILL.md and selected rules/*.md |
| Architecture | agent-skills/researching-codebases/SKILL.md; agent-skills/reducing-entropy/SKILL.md; rewrite-rs-skills/skills/rust/type-driven-design/SKILL.md; rust-api-design in the same directory |
| Ownership and APIs | rewrite-rs-skills/skills/rust/ownership-not-clone/SKILL.md; idiomatic-rust; rust-errors |
| Planning and debugging | superpowers/skills/brainstorming/SKILL.md; writing-plans; systematic-debugging; test-driven-development as applicable |
| Performance | rewrite-rs-skills/skills/rust/rust-performance/SKILL.md; Rust Skills perf-, mem-, obs-, opt-, anti- rules |
| Async, threads and synchronization | rewrite-rs-skills/skills/rust/async-rust/SKILL.md; rust-concurrency; Rust Skills conc-, async-, own- rules |
| Unsafe and FFI | google-rust-skills/unsafe_rust_review/SKILL.md; rewrite-rs-skills/skills/rust/unsafe-rust/SKILL.md; rewrite-rs-skills/skills/misc/rust-ffi/SKILL.md; trailofbits-skills/plugins/rust-review/skills/rust-review/SKILL.md |
| Testing and review | rewrite-rs-skills/skills/workflow/rust-testing/SKILL.md; rust-code-review; superpowers/skills/verification-before-completion/SKILL.md; Rust Skills test- and lint- rules |
| Parsers, invariants, fault testing | trailofbits-skills/plugins/property-based-testing/skills/property-based-testing/SKILL.md; mutation-testing/skills/mutation-testing under plugins; testing-handbook-skills/skills/cargo-fuzz, harness-writing, coverage-analysis and address-sanitizer |
| Supply chain and compatibility | rewrite-rs-skills/skills/misc/rust-supply-chain/SKILL.md; trailofbits-skills/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md |

For abbreviated sibling names, open their own SKILL.md. Read linked rules from their original directory. Keep third-party sources separate from the managed skill; treat updates as explicit reviewed actions, not automatic.

## Baseline engineering

- Build small cohesive black boxes, validated boundary types and explicit state transitions. Prefer borrowing, bounded buffers and simple synchronous execution unless workload evidence justifies concurrency.
- Avoid gratuitous dependencies, hidden workers and persistent services. Use checked numeric arithmetic and fallible allocations where untrusted sizes can exhaust resources. Do not use unwrap/expect on recoverable external input. Isolate unavoidable unsafe with precise safety contracts; safe Rust does not prove application correctness.
- Reproduce failures first; use RED/GREEN/REFACTOR, independent reference comparisons, malformed input tests and explicit resource limits. Never weaken a safety gate to make tests pass.
- Inspect edition, MSRV, target features, feature combinations, lockfile and no_std requirements; do not force a workspace-wide toolchain or profile change.
- Verify cargo fmt, release tests, Clippy and appropriate release/target builds using the project's declared commands. Check dependency tree and review both behavior and Rust craft. Record reproducible commands, results, artifact checksums where meaningful, loaded skills, and limitations in HANDOFF.md or project docs.

## Specialized route: systems, embedded, no_std, UEFI

Use when code touches raw binary formats, hardware, OS interfaces, firmware, boot, DMA or device abstractions. Reference Rust's Embedded Book (https://doc.rust-lang.org/stable/embedded-book/), Embedonomicon (https://docs.rust-embedded.org/embedonomicon/), Rustonomicon (https://doc.rust-lang.org/nomicon/), platform target docs (https://doc.rust-lang.org/rustc/platform-support.html), and for UEFI the Rust UEFI Book (https://rust-osdev.github.io/uefi-rs/). Confirm the actual target and dependency versions.

Separate pure checked logic from hardware effects. Treat alignment, endian conversion, reserved bits, bounds, pointer lifetimes, interrupt/boot-service lifecycle and device ownership as explicit contracts. Prefer read-only interfaces for discovery. Validate host and real target builds; host tests alone do not prove firmware behavior. Use isolated emulator/VM fixtures before separately authorized hardware tests.

## Specialized route: persistent storage and crash consistency

Use for disk formats, databases, journals, file replacement, durable queues and recovery. Specify failure model, identity binding, allowed state transitions and commit point before coding. Distinguish write completion, flush acknowledgment, durable persistence and verified readback; do not claim atomicity without proof. Validate recovery at every effect boundary (including initialization and recovery itself); test stale/foreign records, torn writes, partial flushes, reordered effects, corrupted lengths and repeated interruption as applicable. Verify full logical output and untouched regions against an independent oracle. Stop on ambiguous recovery rather than guessing. Check actual filesystem/device persistence contracts; emulator or process interruption is not physical power-loss qualification. Use disposable images or fixtures, not user data. Do not implement new cryptographic algorithms for production without explicit review of vetted options and project dependency constraints.

## Specialized route: verification depth

Match tools to the risk, inspect availability and compatibility first, and request authorization before installing any missing tools or adding dependencies.

- Property-based testing for invariants, round trips and independent oracles; coverage-guided cargo-fuzz for untrusted parsers. Bound runtime and fixture size; retain minimized failures.
- Miri for supported undefined-behavior checks (https://github.com/rust-lang/miri); Loom for synchronization/interleavings (https://github.com/tokio-rs/loom); Kani for bounded arithmetic/state proofs (https://github.com/model-checking/kani). State harness assumptions and proof bounds; never claim universal correctness.
- cargo-llvm-cov for coverage gaps, cargo-mutants for ineffective tests, cargo-deny or cargo-audit for dependency policy/security, cargo-semver-checks for published API compatibility. Select when applicable, not as mandatory overhead on every tiny edit. These are optional tools, not installed by this skill.
- No live device fuzzing, privileged sanitizers, system-wide cache drops or security relaxation. If a required verifier is unavailable, report it as an open gate rather than silently substituting a weaker test.

## Specialized route: measured performance and release size

Establish a baseline on an isolated reproducible workload. Measure wall and CPU time, throughput and latency, allocation/buffer bounds, actual PSS at idle/active/peak when applicable, and artifact size. Separate startup, warm and sustained runs; repeat and report variation. Check perf, strace, cargo-bloat and suitable tools only as needed. Never weaken host security to enable a profiler. Optimize algorithms and redundant I/O first; then allocations and compiler flags. Preserve output parity and record rejected experiments; do not claim faster from structural savings alone. Maintain zero unnecessary idle work. Follow the project's dependency and deployment rules.

## Handoff

Report result/blocker first, selected skills and rule families, changes, exact tests and remaining unverified claims. Keep source/docs consistent; no new standalone copy of mutable machine state. For project-specific engineering requirements, follow that project's local playbook in addition to this global skill.
