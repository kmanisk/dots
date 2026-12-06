# Documentation audit — 2026-12-02

Scope: all readable Markdown files scanned for local links and inventory; selected active claims checked against live packages, commands, services, Sway, mounts, MIME defaults and canonical launcher/helper sources. Dated history, external URLs, every project feature and guest/cloud state were not independently re-tested. This is not exhaustive semantic certification.

## Verified current workstation

- Custom Foto fork Stage 1.1 hash matches live/canonical binary; Fuzzel and Rofi installed fallbacks. Foot primary; clipboard TUI distinct. No compositor interaction.
- Sway 1.12, NVIDIA 620.73.04, kernel 7.3.6-3-cachyos; eDP-1 1920x1200 at 165.004 Hz scale 1.35, VRR off. Root/home Btrfs, Games and Windows NTFS3.
- Meetingly AI, native ChatGPT, Alacritty, Kitty, i3, AeroFTP, Ollama, Zathura, Nmap commands not present in checked Linux environment. Meetingly Windows status unknown. Presentation helpers retained. PdfCraft desktop PDF default.
- Aria2 user unit enabled/inactive; BridgeDev and Veyl enabled/active. Waydroid and Venus active/disabled at boot. Nano11 transient unit absent. PipeWire 1.6.12, WirePlumber 0.5.19; default analog sink and ghelper-audio source. Residency audit zero findings; failed historical user jobs observed, not cleared.

## Remaining drift and scope limits

- Alacritty and AeroFTP remain in provisioning manifests although absent live. No manifest/package changes in this documentation pass.
- chatgpt-focus still invokes missing chatgpt on cold launch; no replacement binding chosen. Actual browser extensions, VM boot, GPU switches, physical keyboard actions, Android root, backup completion and older performance results not retested.
- Project source exports may be dangling symlinks; archived, future and personal materials remain historical rather than current deployment claims. External links not checked.

## File inventory

Readable Markdown files before this report: 144. Dangling/unreadable Markdown paths: 3. Local link findings: 48.

- archive: 17
- audio: 8
- bootloader: 3
- display: 8
- doesntwork: 1
- future: 6
- gaming: 26
- personal: 4
- projects: 25
- root: 1
- system: 33
- theme: 5
- todo: 1
- virtualization: 6

### Dangling Markdown paths

- docs/projects/fetchit/source-README.md
- docs/projects/tele/source-sixel-README.md
- docs/projects/tele/source-streaming-README.md

### Unresolved local links (review; do not invent targets)

- docs/projects/fetchit/README.md -> ./source-README.md
- docs/projects/micstudio/source-README.md -> LICENSE
- docs/projects/micstudio/source-README.md -> assets/tui-preview.png
- docs/projects/micstudio/source-README.md -> LICENSE
- docs/projects/rogtui/source-README.md -> assets/demo.gif
- docs/projects/rogtui/source-README.md -> assets/demo.mp4
- docs/projects/rogtui/source-README.md -> assets/screenshot_dashboard.png
- docs/projects/rogtui/source-README.md -> assets/screenshot_fan.png
- docs/projects/rogtui/source-README.md -> assets/screenshot_power.png
- docs/projects/rogtui/source-README.md -> assets/screenshot_rgb.png
- docs/projects/rogtui/source-README.md -> docs/rogtui-hardware-control.md
- docs/projects/rogtui/source-README.md -> docs/asusctl-architecture-and-effects.md
- docs/projects/rogtui/source-README.md -> docs/parity.md
- docs/projects/rogtui/source-README.md -> LICENSE-APACHE
- docs/projects/rogtui/source-README.md -> LICENSE-MIT
- docs/projects/sentinel/source-README.md -> LICENSE
- docs/projects/tele/README.md -> ./source-sixel-README.md
- docs/projects/tele/README.md -> ./source-streaming-README.md
- docs/projects/tele/pr-318-sixel.md -> ../archive/audits/workstation-audit-2026-10-23.md
- docs/projects/watchparty/source-README.md -> ARCHITECTURE.md
- docs/projects/watchparty/source-README.md -> ARCHITECTURE.md
- docs/projects/watchparty/source-README.md -> docs/screenshots/home-1366.png
- docs/projects/ytui/source-README.md -> assets/screenshots/search.png
- docs/projects/ytui/source-README.md -> assets/screenshots/search.png
- docs/projects/ytui/source-README.md -> assets/screenshots/navigation.png
- docs/projects/ytui/source-README.md -> docs/credentials.md
- docs/projects/ytui/source-README.md -> docs/members.md
- docs/projects/ytui/source-README.md -> docs/text-rendering.md
- docs/projects/ytui/source-README.md -> docs/commands.md
- docs/projects/ytui/source-README.md -> docs/keys.md
- docs/projects/ytui/source-README.md -> docs/playback-network.md
- docs/projects/ytui/source-README.md -> docs/configuration.md
- docs/projects/ytui/source-README.md -> docs/architecture.md
- docs/projects/ytui/source-README.md -> docs/commands.md
- docs/projects/ytui/source-README.md -> docs/keys.md
- docs/projects/ytui/source-README.md -> docs/credentials.md
- docs/projects/ytui/source-README.md -> docs/mpv-tuning.md
- docs/projects/ytui/source-README.md -> docs/playback-network.md
- docs/projects/ytui/source-README.md -> docs/text-rendering.md
- docs/projects/ytui/source-README.md -> docs/performance.md
- docs/projects/ytui/source-README.md -> docs/smarttube-parity.md
- docs/projects/ytui/source-README.md -> docs/delivery-validation.md
- docs/projects/ytui/source-README.md -> docs/ui-polish-review.md
- docs/projects/ytui/source-README.md -> docs/qa.md
- docs/projects/ytui/source-README.md -> docs/configuration.md
- docs/projects/ytui/source-README.md -> docs/icons.md
- docs/projects/ytui/source-README.md -> docs/qa.md
- docs/projects/ytui/source-README.md -> LICENSE
