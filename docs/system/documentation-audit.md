# Documentation audit — 2026-12-02

Scope: all readable Markdown files scanned for local links and inventory; selected active claims checked against live packages, commands, services, Sway, mounts, MIME defaults and canonical launcher/helper sources. Dated history, external URLs, every project feature and guest/cloud state were not independently re-tested. This is not exhaustive semantic certification.

## Verified current workstation

- Custom Foto fork Stage 1.1 hash matches live/canonical binary; Fuzzel and Rofi installed fallbacks. Foot primary; clipboard TUI distinct. No compositor interaction.
- Sway 1.12, NVIDIA 620.73.04, kernel 7.3.6-3-cachyos; eDP-1 1920x1200 at 165.004 Hz scale 1.35, VRR off. Root/home Btrfs, Games and Windows NTFS3.
- Meetingly AI, native ChatGPT, Alacritty, Kitty, i3, AeroFTP, Ollama, Zathura, Nmap commands not present in checked Linux environment. Meetingly Windows status unknown. Presentation helpers retained. PdfCraft desktop PDF default.
- Aria2 user unit enabled/inactive; BridgeDev and Veyl enabled/active. Waydroid and Venus active/disabled at boot. Nano11 transient unit absent. PipeWire 1.6.12, WirePlumber 0.5.19; default analog sink and ghelper-audio source. Residency audit zero findings; failed historical user jobs observed, not cleared.

## Cleanup follow-up (2026-12-02)

- Archived retired applications and obsolete native ChatGPT/launcher experiments.
- Removed absent Alacritty and AeroFTP from provisioning manifests. No install/remove transaction.
- Restored three missing project references and replaced all 15 project symlink exports and one audio index symlink with Markdown source pointers; project-owned files untouched.
- Existing Super+Alt+G helper retains native focus when applicable and falls back to the default browser. No browser opened during validation.
- The 13 failed user units are historical chatgpt-job units, not failed desktop services. Preserve failure evidence; no reset or retry performed.
- Scope: physical shortcuts, VM boot, guest/cloud state, external project links and historical performance/feature claims remain untested. See the [initial audit](../archive/system/documentation-audit-initial-2026-12-02.md) for original findings.

## Follow-up verification

- 152 Markdown files checked; zero unresolved relative link references and zero dangling Markdown paths. Three isolated launcher branches passed (native focus, native launch, browser fallback). Source/live helper byte parity, agent bootstrap and documentation-contract checks passed. No actual browser launch, package transaction, Sway reload or service restart.
