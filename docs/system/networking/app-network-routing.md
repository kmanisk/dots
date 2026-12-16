# Application network routing: Brave Wi-Fi mode

## Scope and safety

The current default internet route remains USB tether / wired, with Wi-Fi as
NetworkManager fallback. Active AGY/aria2c processes and their TCP sockets are
never restarted or re-routed by this implementation.

The initial policy is **Brave = Wi-Fi**. This is a SOCKS5 **TCP URL-traffic**
solution, not a kernel network namespace. It deliberately avoids modifying
NetworkManager, the default route, nftables/iptables, IP forwarding, or
NetworkManager dispatcher hooks while a critical aria2c download is running.
It is not a general transparent network sandbox for arbitrary programs.

## Owned files

- `~/.config/app-net/policies.conf` (chezmoi: `dot_config/app-net/policies.conf`):
  `brave=wifi` or `brave=default`
- `~/.local/bin/app-net` (chezmoi: `dot_config/scripts/network/executable_app-net`):
  on-demand launcher and Wi-Fi-proxy supervisor
- `~/.local/bin/app-net-wifi-socks` (chezmoi:
  `dot_config/scripts/network/executable_app-net-wifi-socks`): Python 3 standard-library
  SOCKS5 relay
- `~/.local/share/applications/brave-origin.desktop` (chezmoi:
  `dot_local/share/applications/brave-origin.desktop`): default browser entry
- `~/.config/sway/config.d/40-keybindings.conf`: Super+B runs `app-net brave`

No permanent daemon is installed. The proxy listens only on
`127.0.0.1:45115` while the Wi-Fi Brave session is launched, with a lightweight
supervisor to clean it up when the separate-profile browser exits. The state
directory is `$XDG_RUNTIME_DIR/app-net`. The preexisting default Brave process
is not killed or moved and may continue using the tether until closed.

## Runtime behavior

Phase 08 deployed changes bound SOCKS handshake reads, reject malformed
requests, preserve browser exit status and prevent child processes from
inheriting the launch-lock descriptor. Existing live network policy, routing
and processes remain unchanged. Tests used mocks and loopback fixtures,
and the live status command passed; actual external proxy traffic was not tested.

Brave Wi-Fi mode uses a **separate browser user-data directory**
`~/.config/BraveSoftware/Brave-AppNet-WiFi`, to prevent a running browser using
the default profile from silently accepting launches intended for the proxy.
The separate profile initially has independent tabs, sessions, cookies,
extensions and logins. No default-profile data is copied or deleted.

The Chromium command uses a single SOCKS5 proxy (no DIRECT fallback),
`MAP * ~NOTFOUND` host-resolution rules, disabled QUIC, and
`disable_non_proxied_udp` WebRTC handling. The relay resolves A records via
`resolvectl query -i wlan0` and explicitly binds IPv4 upstream TCP sockets to
the current `wlan0` source address. A disconnected Wi-Fi interface prevents
new proxied TCP connections; it does not cause the relay to select tether.
Reconnecting Wi-Fi allows future connections without changing default routing.
This is currently IPv4-only.

**Limit:** SOCKS5 controls proxied browser URL traffic, not every possible
outbound browser process, plugin, localhost endpoint or system service. Chrome
may have network components outside this URL proxy. This implementation must
not be represented as a strict kernel-wide fail-closed firewall or as routing
all apps automatically. A future fully transparent per-app isolation design
requires separate acceptance of namespace/firewall changes after the critical
download completes.

## Commands

```sh
app-net status
app-net brave https://www.youtube.com/
app-net set brave default  # next launch uses NetworkManager primary route
app-net set brave wifi     # next launch uses the Wi-Fi SOCKS5 profile
```

Super+B and the default Brave desktop entry use the configured launcher.
`rofi-network` (Super+Alt+5) remains the **global network priority** manager
and is intentionally unchanged; it must not be confused with per-app routing.
Already-running default Brave is never changed retroactively. If another app
needs per-app routing, validate its proxy support or implement separate network
isolation; adding a line to the policy file is not sufficient today.
The `app-net set brave` command updates the managed chezmoi policy source as
well as the live copy, preserving other policy lines and subsequent
`chezmoi apply` behavior.

## Verification / rollback

- Run `app-net status`; verify the default route still uses tether.
- `app-net brave --version` must exit and leave `wifi-proxy=stopped`.
- Test SOCKS5 with `curl --proxy socks5h://127.0.0.1:<test-port>` against
  a separately started test instance, observing `wlan0` source binding.
- Ensure `ps -C aria2c` retains its PID and `ss -tnp` shows tether source
  addresses; never stop or restart the downloader.
- `app-net set brave default` is a reversible policy-only switch. For the
  entire prior browser launch behavior, restore
  `~/.local/state/app-net/brave-origin.desktop.pre-wifi` to the user desktop
  entry and restore Super+B to `brave-origin` in the managed Sway config.
  The Sway binding can be changed live through its IPC without a compositor
  reload. Do not remove an in-use Wi-Fi profile.

## Validation status (2026-11-15)

Read-only baseline confirmed Wi-Fi `wlan0` and tether `enp0s20f0u5` active,
with source routing for each. A temporary proxy on test port 45116 served an
HTTPS request (HTTP 200) bound to Wi-Fi source `192.168.1.118`. Python AST,
Bash syntax, desktop file, and the on-demand `app-net brave --version` proxy
lifecycle passed. The preexisting aria2c PID 129807 and tether-sourced TCP
sockets remained active and the default route remained on tether. A full
graphical YouTube browsing and browser-process leak audit are **not yet**
verified. A bounded headless Brave page-load test timed out in the remote
execution context (portal D-Bus errors), and did not return page content;
its proxy and browser test processes were cleaned up afterward. The cause
is not conclusively isolated. Do not claim that all browser traffic is
proven Wi-Fi-only or that the complete browser path passed.

2026-12-08: [iQOO USB tether policy](iqoo-usb-tether.md) repairs phone DNS and temporarily suppresses only the same-phone hotspot. Independent Wi-Fi and per-app routing are preserved. The legacy route-metric override was retired so NetworkManager connectivity penalties are respected.
