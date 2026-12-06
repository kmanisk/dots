# Workstation documentation

Canonical documentation for the CachyOS/Sway workstation. Start with current state, then read only the owning subsystem. Historical measurements are not current configuration.

## Start here

- [Agent contract](../AGENTS.md) — authority, safety and change protocol.
- [Current system context](system/SYSTEM_CONTEXT.md) — verified machine snapshot and durable invariants.
- [Subsystem map](system/SUBSYSTEM_MAP.md) — route tasks to the owning source and documentation.
- [System philosophy](system/system-philosophy.md) — minimal, reliable, responsive operation.
- [Quick reference](system/reference.md) — essential shortcuts and commands.
- [System changelog](system/SYSTEM_CHANGELOG.md) — material change history.
- [Reproducibility](system/SYSTEM-REPRODUCIBILITY.md) — installation and recovery.

## Active subsystem guides

[Current documentation audit](system/documentation-audit.md): verified runtime facts, historical boundaries and unresolved drift.

| Area | Entry points |
| --- | --- |
| Desktop and input | [Foto launchers](system/desktop/launchers.md), [Sway](system/desktop/sway.md), [xremap](system/desktop/xremap.md), [clipboard](system/desktop/clipboard-shortcuts.md), [locking](system/desktop/swayidle-locking-wakeup.md) |
| Display and GPU | [GPU switching](display/gpu/gpu-switcher.md), [dGPU mode](display/gpu/dgpu-mode.md), [Wayland](display/wayland.md), [brightness](display/brightness-backlight.md), [NVIDIA vibrance](display/vibrance/nvidia-vibrance.md) |
| Theme and artwork | [Theme engine](theme/README.md), [implementation](theme/theme-implementation.md), [wallpaper library](theme/wallpaper-library.md) |
| Terminal and editors | [Shell](system/terminal/terminal-shell.md), [Foot](system/terminal/foot.md), [Neovim](system/terminal/neovim.md), [btop](system/terminal/btop.md) |
| Audio | [Architecture](audio/AUDIO_ARCHITECTURE.md), [PipeWire](audio/pipewire/audio-pipewire.md), [DSP manifest](audio/asus-speaker/ASUS_SPEAKER_DSP_MANIFEST.md), [parity measurements](audio/asus-speaker/ASUS_SPEAKER_DSP_PARITY_REPORT.md), [OBS](audio/obs-recording.md) |
| Gaming | [Gaming hub](gaming/README.md), [non-Steam launcher](gaming/nonsteam/nonsteam-run.md), [CS2](gaming/cs2/README.md), [Elden Ring](gaming/elden-ring/README.md), [GTA IV](gaming/gta-iv/README.md) |
| Storage | [File management](system/storage/file-management.md), [Google Drive](system/storage/rclone.md), [cleanup](system/storage/disk-cleanup-runbook.md), [media library](system/storage/media-library.md) |
| Networking | [Per-app routing](system/networking/app-network-routing.md), [Discord/Jio](system/networking/discord-jio-voice.md) |
| Virtualization | [Nano11](virtualization/windows/nano11-native-qemu.md), [Waydroid](virtualization/waydroid/waydroid-guide.md), [shared media](virtualization/waydroid/shared-media.md), [clean VM rebuild lessons](virtualization/windows/windows-vm-rebuild-guide.md) |
| Hardware and boot | [ROG controls](system/rogtui-hardware-control.md), [bootloader](bootloader/README.md) |
| Agents and services | [Control plane](system/agents/agent-control-plane.md), [BridgeDev](system/agents/chatgpt-local-coder.md), [service residency](system/service-residency-policy.md) |
| Credentials | [Keyring/autologin](system/authentication/gnome-keyring-autologin.md), [password manager](system/authentication/password-manager.md) |

## Directory organization

Related guides live in named subsystem subfolders (for example `system/desktop/`, `audio/pipewire/` and `virtualization/waydroid/`). Keep the core bootstrap, philosophy, quick reference, reproducibility and changelog paths stable under `system/`. Leave singleton topics and already coherent folders in place; update references and documentation routing when moving guides.

- system/, display/, audio/, theme/, gaming/, virtualization/, bootloader/: subsystem owners.
- [Projects](projects/README.md): project references, separate from workstation runtime state.
- personal/: general learning and personal reference, not machine configuration.
- [Future plans](future/system-improvements.md), [performance experiments](future/performance-audit-plan.md), [controller prototype](future/controller-poc-app.md): proposals, not accepted runtime state.
- doesntwork/: known unsupported experiments.
- [Archive](archive/README.md): superseded configurations, historical audits and retired experiments. Never execute old commands merely because they are documented.

The repository is the single source of truth. Use live diagnostics when an exact runtime value matters.
