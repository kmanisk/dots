# Discord voice over Jio USB tethering

Verified on the CachyOS/Sway workstation on 2026-11-10 (local time). This document records a working client and an unresolved browser-transport difference, not a universal fix for every Discord voice client.

## Verified working configuration

- Mobile uplink: vivo I2207 (`2d95:600a`) USB tethering on Jio mobile data, Linux driver `rndis_host`, interface `enp0s20f0u5`.
- Wi-Fi `wlan0` was disconnected for the successful test. The active route to the voice endpoint used USB gateway `10.196.96.159`.
- Official Linux Discord package: `discord 1:1.0.168-1` from `extra`; runtime updated to `~/.config/discord/app-1.0.168/`. It is an on-demand desktop application; no Discord systemd unit is enabled at boot.
- UI showed **Voice Connected** in `Gaming / LEGENDS` (not merely a channel presence indicator).
- Linux kernel UDP connection tracking showed **[ASSURED]** for `10.196.96.86:57674 -> 104.29.139.89:19301`, and `ss -uanp` showed that the native Discord process owned local port `57674`. Voice traffic traveled over the Jio USB connection.
- This matches the control result on Windows 11: the official Windows Discord desktop client successfully carried IPv4 UDP voice over the same phone's RNDIS tethering.

## Unresolved in browser-based clients

- Brave Origin and Vesktop previously stalled at `DTLS Connecting` on Jio USB. One Brave `brave://webrtc-internals` capture showed `iceConnectionState=checking`, `dtlsState=new`, and an in-progress candidate pair.
- Several tests verified that some Discord UDP packets returned to Linux, so `DTLS Connecting` is not by itself proof of a general UDP block or failed kernel routing.
- The native Discord client uses a different voice connection implementation than the browser WebRTC flow. **Working native voice does not prove the exact root cause of failed Brave/Vesktop ICE nomination.** Do not label firewall, carrier, MTU, IPv6, or a VPN as proven causes.
- The earlier WebRTC policies in Brave and Vesktop may remain configured; this test did not modify them.

## MTU and DNS preservation

The Windows RNDIS interface used IPv4 MTU 1500 with IPv6 available. On Linux, the saved NetworkManager profile `Wired connection 1` was configured for MTU 1372 and IPv6 disabled, based on older YouTube-over-Jio tuning in `docs/system/networking/JIO5G_YOUTUBE_STREAMING.md`.

For this live test only, the running Linux USB interface was temporarily raised to MTU **1500**, without changing the saved profile. Larger ICMP payloads succeeded and native Discord voice then worked. **It remains unverified whether the native client also works at MTU 1372, so do not infer that 1500 is necessary.** Avoid persisting the MTU change or removing prior YouTube fixes without a controlled comparison.

The system's public DNS configuration was left unchanged. Wi-Fi was deliberately disconnected on Linux to isolate the Jio path; do not leave competing equal-cost routes enabled for a comparative test.

## Reproduce / inspect

```sh
nmcli -t -f DEVICE,STATE,CONNECTION device status
ip -4 route get 104.29.139.89
ip -o link show enp0s20f0u5
pacman -Q discord
discord
sudo grep 'dst=104.29.' /proc/net/nf_conntrack
ss -uanp
```

A connection-tracking `[ASSURED]` entry confirms two-way UDP but not successful ICE/DTLS by itself. Confirm `Voice Connected` in the client and actual audio for end-to-end validation.

The installation was preceded by Snapper root snapshot 462; the pacman transaction created snapshots 463/464. No VPN, WARP daemon, new persistent Discord daemon, firewall rule, or kernel module was introduced.

## Next controlled comparison, only if necessary

1. Keep Jio USB and Wi-Fi disconnected from the laptop.
2. Verify native Discord voice again after a reconnect/reboot.
3. If desired, temporarily revert the live USB MTU to the saved 1372 and check voice before changing the NetworkManager profile; promptly restore 1500 if the connection fails.
4. For the still-broken browser path, capture a *fresh* active Brave Discord call in `brave://webrtc-internals`, checking ICE local/remote candidates and STUN/DTLS traffic. Do not assume the native client and browser use the same handshake.

No configuration changes were made to existing VMs, Waydroid, the audio stack, the user's browser tabs, or unrelated system services.
