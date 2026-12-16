# Workstation quick reference

For current machine state, use [SYSTEM_CONTEXT.md](SYSTEM_CONTEXT.md) and live diagnostics. For all keyboard mappings, use [docs/system/desktop/xremap.md](desktop/xremap.md) and [docs/system/desktop/sway.md](desktop/sway.md). Do not infer runtime state from older audits.

| Chord | Action |
| --- | --- |
| Alt+Enter | Foot terminal |
| Super+Enter | System palette |
| Alt+Space | Patched Foto application launcher (via fuzzel compatibility wrapper) |
| Super+b | Brave Origin |
| Caps+e | Steam background workspace |
| Caps+w | Process picker |
| Caps+Tab | Windows start/reconnect/focus |
| Alt+Shift+w | Windows management |
| Caps+c / Super+v | Foot clipboard TUI |
| Super+? | Interactive cheatsheet |
| Caps+Space | Fullscreen clipboard only, including games |
| Caps+Enter | Save screenshot |
| Super+Shift+w | Next wallpaper |

Google Drive: `/mnt/cloud/GoogleDrive`, on-demand systemd automount, 120-second idle timeout. Commands: `gdrive status`, `gdrive up`, `gdrive down`. See [docs/system/storage/rclone.md](storage/rclone.md).

```sh
agent-context system
sway-check
system-residency-audit
```
