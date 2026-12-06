---
name: 60pct-keyboard-workflow
description: Ergonomic standards, multi-tier layer architecture, and keybinding invariants for 60% keyboards on i3wm, xremap, and Zed.
version: 1.0.0
---

## Authority and freshness

This skill is procedural guidance, not a current machine-state authority. Before using any machine-specific path, device name, GPU mode, desktop/session, filesystem, version, or service-state claim below, read `~/.local/share/chezmoi/AGENTS.md`, `~/.local/share/chezmoi/docs/system/SYSTEM_CONTEXT.md`, `~/.local/share/chezmoi/docs/system/SUBSYSTEM_MAP.md`, the owning subsystem documentation, and current repo source; verify live state when available. Higher-authority evidence overrides this skill. Treat dated verification blocks as historical evidence unless re-verified.

# 60% keyboard workflow

Read current xremap and Sway documentation before editing bindings. Do not duplicate mutable keymaps in this skill.

- Preserve home-row navigation, two-hand balance, and the 60% keyboard-first workflow.
- Preserve application exclusions and intentional modifier passthrough. Use exact matching for external launches and destructive actions; prioritize specific scroll chords over general navigation.
- Preserve Right Ctrl for guest capture release. Consult actual modmap for other right modifiers.
- Check conflicts across xremap, Sway binding modes and application keymaps. Remove redundant normalized chord aliases.
- Validate YAML with xremap --validate-config and Sway with sway-check. Test only safe actions. Watched xremap YAML does not need a second grabbing process or a service restart. A necessary, validated routine compositor reload within a requested fix is authorized by root AGENTS.md; preserve unrelated workloads and confirm high-risk or highly disruptive actions.

Current references: docs/system/desktop/xremap.md, docs/system/desktop/sway.md, docs/system/desktop/clipboard-shortcuts.md.

## Configuration sources & Sync Paths

- Sway (Wayland): `~/.config/sway/config` and modular directory `~/.config/sway/config.d/` (chezmoi: `~/.local/share/chezmoi/dot_config/sway/`)
  - Keybindings: `~/.config/sway/config.d/40-keybindings.conf`
  - Gaming mode: `~/.config/sway/config.d/50-gaming-mode.conf`
  - Window rules: `~/.config/sway/config.d/30-window-rules.conf`
- Fish shell: `~/.config/fish/config.fish`, `~/.config/fish/conf.d/`, and `~/.config/fish/functions/` (chezmoi: `~/.local/share/chezmoi/dot_config/fish/`)
- xremap: `~/.config/xremap/config.yml` (chezmoi: `~/.local/share/chezmoi/dot_config/xremap/config.yml`)
- Zed: `~/.config/zed/keymap.json` (chezmoi: `~/.local/share/chezmoi/dot_config/zed/keymap.json`)
