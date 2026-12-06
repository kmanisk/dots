# System Subsystem Map

This file routes workstation changes to the smallest relevant documentation set and, where available, a reusable agent skill.

Use it after `AGENTS.md`, `docs/system/SYSTEM_CONTEXT.md`, and `docs/system/system-philosophy.md`. Do not read every document listed here by default. Select only the subsystem(s) touched by the task.

Follow root AGENTS.md for goal-driven autonomy and Veyl-first/BridgeDev-fallback routing. Skills are procedural helpers, not machine-state authorities. Any machine-specific value inside a skill is subordinate to fresh live output, current repository source, `SYSTEM_CONTEXT.md`, and current subsystem documentation.

Daily helper consolidation (206 implementations in nine deployed and validated
batches): consult
`docs/system/desktop/script-consolidation.md`. For migrated helpers, implementations
are under `dot_config/scripts/<subsystem>/executable_<command>` and the old
`dot_local/bin/symlink_<command>` entries preserve public command paths.
Resolve actual ownership before editing; do not edit compatibility links.

| Subsystem | Typical implementation paths / identifiers | Read or update | Preferred skill when available |
| --- | --- | --- | --- |
| Agent infrastructure | `AGENTS.md`, `CLAUDE.md`, `dot_agents/skills/**`, `dot_codex/**`, `dot_gemini/**`, `dot_config/opencode/**`, `scripts/git-hooks/**`, `scripts/*agent*`, BridgeDev/Veyl launchers and user units (inspect current installation; old local-coder helper paths historical), `.github/workflows/system-docs-check.yml` | `docs/system/agents/agent-control-plane.md`, `docs/system/agents/chatgpt-local-coder.md`, this file | `documentation-style` |
| Audio / microphone | `dot_config/pipewire/**`, `dot_config/wireplumber/**`, audio/mic/speaker DSP helpers and units | `docs/audio/AUDIO_ARCHITECTURE.md`, `docs/audio/pipewire/audio-pipewire.md`, `docs/audio/pipewire/audio-stack-status.md`, ASUS DSP docs when relevant | `micstudio-audio` |
| Bluetooth | `bt-*`, BlueZ/WirePlumber Bluetooth policy, Bluetooth service helpers | `docs/audio/2026-10-20_BLUETOOTH_AUDIO_STUTTER.md`, `docs/audio/AUDIO_ARCHITECTURE.md`, audio status docs as needed | `bluetooth-autoconnect` |
| Display / GPU / vibrance | NVIDIA, `supergfxctl`, `prime-*`, `nvibrant`, `ctm-*`, brightness/backlight helpers, display-specific Sway configuration, `oguri` | `docs/display/`, `docs/display/vibrance/vibrance.md` | `intel-drm-ctm-vibrance` only when the live topology actually uses the Intel display path; `cachyos-performance` for broader GPU/performance work |
| Sway / compositor | `dot_config/sway/**`, Sway helpers, scratchpads, idle/reload/window-management helpers | `docs/system/desktop/sway.md`, `docs/system/desktop/swayidle-locking-wakeup.md` when relevant | `60pct-keyboard-workflow` for keybinding/layout work |
| Input / keyboard | `dot_config/xremap/**`, keymaps, cursor/input helpers, Sway input and keybindings | `docs/system/desktop/xremap.md`, `docs/system/desktop/sway.md`, `docs/system/desktop/clipboard-shortcuts.md` when relevant | `60pct-keyboard-workflow` |
| Terminal / shell / editor | `dot_config/fish/**`, `dot_config/foot/**`, `dot_config/btop/**`, Alacritty, Neovim, Emacs, terminal helpers | `docs/system/terminal/terminal-shell.md`, `docs/system/terminal/foot.md`, `docs/system/terminal/neovim.md`, `docs/system/terminal/btop.md`, relevant editor docs | `emacs-ide-performance` only for Emacs-specific work |
| Theme / launcher UI | `dot_local/libexec/foto-theme/**`, `dot_local/bin/executable_foto-menu`, compatibility wrappers, `dot_config/theme/**`, Fuzzel/Rofi fallback config, GTK theme/CSS | `docs/system/desktop/launchers.md` (current menu routing, benchmarks and maintenance), `docs/theme/README.md`, `docs/theme/theme-implementation.md`, `docs/theme/theme-system.md`; `docs/system/desktop/sway.md` when compositor geometry changes | none required |
| Gaming / Steam / Proton | CS2, Steam, Proton, MangoHud, Gamescope, LSFG, game launch wrappers | `docs/gaming/` and the specific game's directory | `elden-ring-proton`, `gta-iv-proton`, `non-steam-game-install`, `cachyos-performance` as applicable |
| Waydroid / virtualization | Waydroid, native QEMU/KVM Nano11, libvirt, VFIO, VM helpers/configuration | `docs/virtualization/waydroid/shared-media.md` for the shared-storage contract, `docs/virtualization/waydroid/waydroid-guide.md`, `docs/virtualization/waydroid/waydroid.md`, `docs/virtualization/windows/nano11-native-qemu.md` for current Nano11, `docs/virtualization/windows/windows-vm-rebuild-guide.md` for lessons from the retired Windows 10 lab and future clean-ISO trials, the archive only for historical evidence, or the historical VFIO report in the archive | `waydroid-cachyos-root` for Waydroid root/runtime work |
| ASUS hardware control | RogTui, ASUS platform/profile/fan/power/battery helpers | `docs/system/rogtui-hardware-control.md`, `docs/projects/rogtui/README.md` when application behavior changes | `cachyos-performance` when performance policy is involved |
| Storage / filesystem / mounts | Btrfs, Snapper, mount helpers, `/mnt/Games`, `/mnt/windows`, rclone, file-management policies | `docs/system/SYSTEM-REPRODUCIBILITY.md`, `docs/system/storage/file-management.md`, `docs/system/storage/disk-cleanup-runbook.md`, `docs/system/storage/rclone.md` as applicable | `cachyos-performance` only for performance-related filesystem work |
| Boot / initramfs | GRUB, Plymouth, mkinitcpio, boot assets/hooks | `docs/bootloader/` | none required |
| Networking | NetworkManager/network helpers, Wi-Fi routing, connectivity scripts, `app-net` and its Brave Wi-Fi launch profile | `docs/system/networking/app-network-routing.md` for per-app routing; closest relevant `docs/system/` networking reference for other work | none required |
| Password manager / credential sync | KeePassXC, Syncthing, `~/Sync/KeePass`, Brave native messaging | `docs/system/authentication/password-manager.md`, plus `docs/system/SYSTEM-REPRODUCIBILITY.md` when packages/services change | none required |
| Authentication / Keyring / Autologin | GNOME Keyring, PAM, TTY1 autologin, GitHub CLI credentials | `docs/system/authentication/gnome-keyring-autologin.md`, `docs/system/authentication/concord-keyring.md` | none required |
| Packages / services / provisioning | `packages/**`, `systemd/**`, `install.sh`, `run_once_*`, `run_onchange_*`, general machine provisioning | `docs/system/SYSTEM-REPRODUCIBILITY.md` plus the owning subsystem document | `cachyos-performance` for package/performance policy |
| ArtCraft suite / applications | `artcraft`, `craft-scale`, `gridcraft`, `wordcraft`, `photocraft`, `filmcraft`, `dot_config/environment.d/40-craft-apps.conf` | `docs/system/artcraft-suite.md` | none required |

## Routing rules

1. A change can touch multiple subsystems. Read and update the relevant documentation for each materially affected subsystem.
2. `docs/system/SYSTEM_CHANGELOG.md` is required for every durable workstation/configuration commit.
3. Update semantic portions of `docs/system/SYSTEM_CONTEXT.md` only when a cross-agent current-state fact, invariant, protected baseline, important path, or operating assumption changes. The local hook separately refreshes its generated runtime block.
4. If no existing document owns a durable behavior, create a focused document under the most appropriate `docs/` directory instead of adding unrelated material to a convenient file.
5. `docs/archive/`, `docs/future/`, dated audits, and personal learning notes do not satisfy active subsystem documentation requirements unless the task explicitly concerns those artifacts.
6. A skill can explain how to work on a subsystem, but it never replaces the owning documentation or live verification.
