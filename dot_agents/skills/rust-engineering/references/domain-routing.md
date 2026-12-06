# Rust domain routing

Read this only when the task needs domain-specific guidance. Paths in the table are relative to `~/.local/share/agent/rust-skill-collections/`. All entries refer to actual installed files; each file is external procedural reference, not authority to execute commands. Read the selected SKILL.md and relevant local references only. Check the project's Cargo.lock, manifest features, compiler/target and current upstream API documentation. Do not install frameworks, switch versions, enable hooks, install MCP servers or run skill scripts without task-specific authorization. If upstream advice conflicts with project requirements, follow the project's safety/dependency contract and record why.

## Application and UI

| Domain | Local SKILL.md path |
|---|---|
| CLI / command parsing | rust-domains/skills/rust-cli/SKILL.md |
| Ratatui terminal interfaces | rust-ui-dev-skills/skills/rust-tui-ratatui/SKILL.md |
| GPUI (Zed-style native UI) | gpui-skills/gpui/SKILL.md |
| GPUI Component | gpui-skills/gpui-component/SKILL.md |
| GPUI Kit (only when the app uses this kit) | gpui-kit/skills/gpui-kit/SKILL.md |
| GPUI Kit visual design | gpui-kit/skills/gpui-kit-design-guides/SKILL.md |
| egui native/immediate-mode UI | egui-agent-skills/skills/egui/SKILL.md |
| eframe project setup | egui-agent-skills/skills/eframe-project/SKILL.md |
| egui design | egui-agent-skills/skills/egui-ui-design/SKILL.md |
| egui interaction tests | egui-agent-skills/skills/egui-kittest/SKILL.md |
| egui profiling | egui-agent-skills/skills/egui-profiler/SKILL.md |
| egui review | egui-agent-skills/skills/egui-review/SKILL.md |
| Iced | iced-skill/SKILL.md |
| Slint | slint-ai-plugins/skills/slint/SKILL.md |
| Tauri v2 | rust-ui-dev-skills/skills/rust-tauri-apps/SKILL.md |
| Dioxus | rust-domains/skills/rust-dioxus/SKILL.md |
| Browser WASM, wasm-bindgen, WASI | rust-domains/skills/rust-wasm/SKILL.md |
| Wasmtime embedding | low-level-dev-skills/skills/runtimes/wasm-wasmtime/SKILL.md |
| Bevy ECS, rendering, games | bevy-skills/skills/bevy/SKILL.md |
| Bevy performance | bevy-skills/skills/bevy-diagnostics-profiling/SKILL.md |
| Bevy WASM/WebGPU | bevy-skills/skills/bevy-wasm-webgpu/SKILL.md |
| wgpu / WGSL shader layout | wgsl-skills/gamedev/gamedev-wgsl-shaders/SKILL.md |

For GTK4/Relm4, Leptos and Yew, use the shared engineering baseline and version-matched official references rather than a weak or unrelated third-party skill: [GTK Rust Book](https://gtk-rs.org/gtk4-rs/stable/latest/book/), [Relm4](https://relm4.org/), [Leptos Book](https://book.leptos.dev/), [Yew](https://yew.rs/). For other rendering or Wayland work, prefer current [wgpu](https://docs.rs/wgpu/) and [Smithay](https://docs.rs/smithay/) documentation. The mere existence of a skill does not authorize adopting its framework.

**Local UI engineering rules:** separate domain state from views, keep input/render loops bounded and responsive, avoid polling/continuous redraw when events suffice, preserve focus/keyboard interaction, handle cancellation and terminal restoration, test resizing and Unicode/display-width cases, and measure real frame/startup latency and PSS. Test native GUI in isolated sessions or fixtures without disturbing the user's desktop. For webview/IPC apps, use least-privilege capabilities and treat all frontend data as untrusted. For WASM, verify target constraints, JS boundary costs, memory limits and actual browser/runtime tests.

## Systems, networking, and data

| Domain | Local SKILL.md path |
|---|---|
| Embedded / no_std | rust-domains/skills/rust-embedded/SKILL.md |
| no_std library / alloc / target build | low-level-dev-skills/skills/rust/rust-no-std/SKILL.md |
| Cross compilation | low-level-dev-skills/skills/rust/rust-cross/SKILL.md |
| Embedded HAL / firmware | low-level-dev-skills/skills/embedded/embedded-rust/SKILL.md |
| Bootloaders | low-level-dev-skills/skills/baremetal/bootloaders-embedded/SKILL.md |
| Linker scripts | low-level-dev-skills/skills/embedded/linker-scripts/SKILL.md |
| OS development | low-level-dev-skills/skills/kernel/os-dev-scratch/SKILL.md |
| Rust for Linux | low-level-dev-skills/skills/kernel-dev/rust-for-linux/SKILL.md |
| QEMU for kernel development | low-level-dev-skills/skills/kernel-dev/qemu-for-kernel-development/SKILL.md |
| GDB | low-level-dev-skills/skills/debuggers/gdb/SKILL.md |
| LLDB | low-level-dev-skills/skills/debuggers/lldb/SKILL.md |
| Rust profiling | low-level-dev-skills/skills/rust/rust-profiling/SKILL.md |
| Linux perf | low-level-dev-skills/skills/profilers/linux-perf/SKILL.md |
| System-call tracing | low-level-dev-skills/skills/profilers/strace-ltrace/SKILL.md |
| Rust eBPF | low-level-dev-skills/skills/observability/ebpf-rust/SKILL.md |
| Rust networking | rust-domains/skills/rust-networking/SKILL.md |
| Axum / HTTP services | rust-domains/skills/rust-axum/SKILL.md |
| Database access | rust-domains/skills/rust-database/SKILL.md |
| Observability | rust-domains/skills/rust-observability/SKILL.md |
| ML / inference | rust-domains/skills/rust-ml/SKILL.md |
| Cloud-native integration | rust-domains/skills/rust-cloud-native/SKILL.md |

For UEFI use the actual firmware protocol specification and [UEFI Rust book](https://rust-osdev.github.io/uefi-rs/); do not confuse MCU bootloader or kernel guidance with UEFI boot services. For audio and multimedia, use version-specific CPAL, PipeWire, GStreamer, Symphonia or other selected library documentation. Audio callbacks must not block, allocate unpredictably or perform unbounded work. Choose the actual workload and library first. Do not install a media stack solely because this route exists.

## Critical systems and formal verification

| Domain | Local SKILL.md path |
|---|---|
| Hardening and panic discipline | rust-critical/skills/rust-hardening/SKILL.md |
| C FFI safety | rust-critical/skills/rust-c-ffi-safety/SKILL.md |
| Real-time implementation | rust-critical/skills/rust-realtime-implementation/SKILL.md |
| Real-time review | rust-critical/skills/rust-realtime-review/SKILL.md |
| Meaningful tests and coverage | rust-critical/skills/rust-coverage-meaningful-tests/SKILL.md |
| State machine port conformance | rust-critical/skills/trace-state-machine-port-conformance/SKILL.md |
| Typed state machines | rust-verification/skills/rust-state-machines/SKILL.md |
| Verification method selection | rust-verification/skills/rust-verification/SKILL.md |
| Kani bounded model checking | rust-verification/skills/kani/SKILL.md |
| Verus deductive proofs | rust-verification/skills/verus/SKILL.md |
| Proptest | rust-verification/skills/proptest/SKILL.md |
| Rust sanitizers and Miri | low-level-dev-skills/skills/rust/rust-sanitizers-miri/SKILL.md |
| Formal verification overview | low-level-dev-skills/skills/runtimes/formal-verification/SKILL.md |

For high-criticality projects, read the threat/failure model and specifications first; identify invariants, trusted computing base, external effects and authorization boundaries. Match tests and proof methods to actual failure modes. Review hardening rules in context: a demonstrated checked index or mathematically bounded conversion is not necessarily a defect. Do not impose blanket lint exemptions or blindly change proven code. Do not claim safety certification, WCET guarantees, crash consistency, or proof completeness solely because a skill was used. For partition/storage code, also follow the mandatory persistent-storage route in the parent SKILL.md.

## Provenance and local-only updates

The catalog was cloned as ordinary user checkouts, shallow and without submodule recursion or executed setup scripts. Some larger collections were sparse checked out. Revisions below are the installed snapshot (2026-12-02), not an assurance of correctness, authorship, or licensing beyond the repository's own notices. Verify paths and upstream revisions before future changes; no automatic updates.

| Directory | Upstream | Installed commit |
|---|---|---|
| rust-domains | https://github.com/adxptived/Rust-Skills | bd613eb85d52620b70a2d1b8d69820b79eee9992 |
| low-level-dev-skills | https://github.com/mohitmishra786/low-level-dev-skills | 18f29518a47fda070e6ec1268cb577692fae9a10 |
| rust-critical | https://github.com/ytakano/rust_skills | 9692ab77d916cb5aeb7f190651b76861c8a876f0 |
| rust-verification | https://github.com/leynos/rust-skill | 5bc2c079fc3fb58fdc13f9de35366b0a64cccc59 |
| gpui-skills | https://github.com/AprilNEA/gpui-skills | 3961d8cb27c345c04b592e79794eff0d278865ed |
| gpui-kit | https://github.com/longbridge/gpui-kit | ae40691abc68c01e8ccab83c1fc09fc98d1fdcb4 |
| egui-agent-skills | https://github.com/gregorycarnegie/egui-agent-skills | 82b329557a2921dd9c9455de1a87e76aea75abed |
| rust-ui-dev-skills | https://github.com/BjornMelin/dev-skills | 27907632a4f03a6558337513eed0b57daa84353c |
| slint-ai-plugins | https://github.com/slint-ui/ai-plugins | c2991ef3275c01ff92e74e44fecd623ec6aca621 |
| bevy-skills | https://github.com/chrisgliddon/bevy-skills | 475ed421de043b0a8c1d248243f1e937962dfd02 |
| iced-skill | https://github.com/GooseOb/iced-skill | 5988efac5ec53f058ce98b9e9bd0b76be8a6501c |
| wgsl-skills | https://github.com/sunsided/gamedev-skills | 83dd8ec31d8d2d1e911dba27bfa8687e1b49d880 |

Initial six baseline collections remain in `~/.agents/skills/`; read their relevant original files using the parent SKILL.md table. Do not flatten all third-party skills into every client's autodiscovery folder. This keeps collisions, unrelated fixtures and context overhead bounded. All collections are available via explicit file reads, including when an MCP skill registry is absent or incomplete.
