# Jio 5G Tethering & YouTube Video Streaming Resolution

## 1. Problem Description
When browsing or watching YouTube on Chromium/Brave over **Jio 5G USB tethering**, video playback repeatedly freezes/buffers (e.g. stalled buffer bar at 1080p/4K), even though generic network speed tests show high speeds (100–300+ Mbps).

---

## 2. Root Cause Analysis
1. **QUIC / HTTP/3 over UDP Port 443:**
   - By default, Chromium-based browsers (Brave, Chrome) attempt to stream YouTube from Google Global Cache (GGC) nodes via **QUIC (HTTP/3 over UDP port 443)**.
   - Jio 5G cellular uplink uses GTP-U encapsulation with a path MTU ceiling of **1372 bytes**.
   - Intermediate cellular middleboxes and CGNAT on Jio routinely drop, rate-limit, or fragment high-throughput UDP traffic.
   - Because QUIC operates over UDP without standard kernel TCP PMTU recovery, dropped UDP video fragments cause the YouTube HTML5 player to stall in an infinite buffer cycle.

2. **TCP vs UDP on Jio 5G:**
   - Over standard **TCP (HTTP/2)**, the Linux kernel's Path MTU Probing (`net.ipv4.tcp_mtu_probing = 1`), UFW TCP MSS clamping (`-j TCPMSS --clamp-mss-to-pmtu`), and BBR congestion control dynamically negotiate and pace packet sizes to fit within the 1372-byte bearer.
   - Over **UDP (QUIC)**, no kernel MSS clamping exists, making video streams fragile to carrier-side UDP packet drops.

---

## 3. Verified Resolution
Disable QUIC in browser flags to force Chromium/Brave to stream video exclusively over **HTTP/2 (TCP)**.

### Implementation:
Added `--disable-quic` to both browser flag files:
- `~/.config/brave-flags.conf`
- `~/.config/brave-origin-flags.conf`

```text
--ignore-gpu-blocklist
--enable-gpu-rasterization
--enable-zero-copy
--use-gl=angle
--use-angle=gl
--enable-features=VaapiVideoDecodeLinuxGL,VaapiVideoDecoder,CanvasOopRasterization,SmoothScrolling
--disable-features=VulkanVideoDecoder,Vulkan
--password-store=basic
--disable-quic
--test-type
```

### Verification & Outcome:
- Brave automatically switches to HTTP/2 over TCP for `*.googlevideo.com` and Jio GGC edge nodes.
- YouTube video chunks stream at full line speed (100–300+ Mbps) without buffer freezes.
- Managed and version-controlled via chezmoi.


## 2026-12-08 current tether policy

See [iQOO USB tether policy](iqoo-usb-tether.md) for the verified port-independent DNS repair and hotspot suppression. The older tuning is historical; do not automatically apply its MTU or IPv6 changes to new profiles.

## 2026-12-09 Brave startup warning

Removed the unsupported MiddleClickAutoscroll Blink command-line feature from both managed Brave flag files and deployed copies. Brave Origin 1:1.100.62-1 reads brave-origin-flags.conf in its package launcher. This removes the source of the repeated unsupported-flag warning on new browser launches; middle-click autoscroll is no longer requested through this flag. Other graphics, networking and password-store flags were preserved. Existing browser/PWA processes retain their previous arguments until a complete browser restart. The active session was deliberately not interrupted; graphical warning disappearance remains to be verified on relaunch.

**2026-12-12 Brave middle-click autoscroll startup (deployed):** Brave Origin 1:1.101.63-1 contains native MiddleClickAutoscroll and Linux middle-click-autoscroll flag; matching v1.101.63 Brave source maps the old middle-button-autoscroll flag to macOS only. Merged MiddleClickAutoscroll into the existing single --enable-features list in managed/live brave-origin-flags.conf and brave-flags.conf; preserved all other flags, Super+B launcher and GPU settings. Obsolete --enable-blink-features switch remains absent. Source/live parity, package launcher flag-file routing and git diff --check passed; residency audit zero findings. Isolated headless brave://version test timed out after 20s (job 640c61ca82e3baefb8f01bf743d601d7); actual GUI autoscroll and warning absence not verified. Active browser left running to protect tabs/PWAs; full exit and Super+B required to apply startup features. Recovery ~/.local/state/brave-autoscroll-ozx5dreg/receipt.json. Deploy job 8557c10877c79e4fdb8c5bc1a331b8e2 exit0. Veyl goal storage full, local receipt used. Supersedes earlier autoscroll-disabled configuration; no new service, package or commit/push.

**2026-12-12 Brave profile/cache relocation (deployed):** All existing BraveSoftware config trees (Brave-Origin including all profile directories, Brave-Browser legacy Default symlink, Brave-AppNet-WiFi, Brave-Origin-headless) and caches moved to /mnt/Games/Other/Browsers/Brave/{profile,cache}. Original ~/.config/BraveSoftware and ~/.cache/BraveSoftware replaced with absolute symlinks, preserving existing application paths, PWA launchers, network policy and theme integration. No browser process running during copy/cutover; no case-fold collisions/special files, one legacy root-owned symlink copied as user-owned with unchanged target. Full rsync content checksum comparisons of both trees passed twice, compressed original Linux metadata rollback archive verified by zstd test and tar comparison (rollback/original-profile-cache.tar.zst, 2.0 GiB). Live managed launcher --no-startup-window opened relocated default profile (43 file descriptors), no --no-sandbox; test-owned background browser then stopped without touching other browsers. Initial shutdown check failed because Brave rewrote argv into one string; corrected identity/visible-window check succeeded. After checking exact symlink targets, distinct filesystem, successful comparisons/archive and root-visible open handles, retired only verified pre-cutover source duplicates. Root available increased 2333130752 bytes (2.17 GiB) from 12603101184 to 14936231936; df shows 12 to 14 GiB free, 91% used. Profile 2.3 GiB, cache 1.3 GiB on Games; actual reclaimed bytes smaller than logical footprint, no snapshot removal. Existing root-owned /opt/brave-origin-bin executable (~451 MiB) and Pacman ownership retained deliberately; redirecting package-managed binaries to user-writable NTFS weakens integrity. Default browser brave-origin.desktop, Super+B, launch flags, package version unchanged. Games must be mounted to use Brave; private directory mode 0700 on Linux, shared NTFS accessible from Windows and not encrypted. Full GUI session/password/PWA functionality not individually exercised. Copy job 654a225b78f9f806c48fb4552b72f700, cutover 1f6c0c891f302f5e8e0b1823877abfff, live 6022c50f1d0c3ebb285aa1b363f3a551, retire 4b5c35a4908b76def22759d8e6c035bd all exit0; receipt and evidence at install-record/. Rollback: close Brave, confirm Games mount, move exact symlinks aside, restore archived .config/BraveSoftware and .cache/BraveSoftware under HOME with original metadata (use appropriate ownership restoration for legacy root symlink); preserve current relocated state before reverting. No package changes, new service, reboot or commit/push; Veyl goal storage full, local receipt.
