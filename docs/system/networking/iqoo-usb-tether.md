# iQOO Z7 5G / Jio USB tether policy

Verified live 2026-12-08 on CachyOS, NetworkManager 1.58.1-3, kernel
7.3.8-1-cachyos. Phone USB identity: vivo I2207, vendor 2d95, USB RNDIS;
current port enp0s20f0u7 (not a permanent identifier).

## Root cause and repair

The new Wired connection 3 profile accepted the phone's advertised DNS
relay. Direct IPv4 HTTPS worked on USB, but the gateway DNS server
returned REFUSED to example.com, and the interface-specific resolved query
also returned REFUSED. Both 1.1.1.1 and 8.8.8.8 answered when sourced from
the USB IPv4 address. USB IPv6 remained limited (bound HTTPS failed);
retain IPv6 addressing and routing, but ignore the phone's IPv4/IPv6 DNS
advertisements and use the verified public IPv4 resolvers. Do not make
an unmeasured MTU change. Current USB MTU 1500.

The event-driven policy in
dot_local/share/network/executable_iqoo-tether-policy is installed as
/etc/NetworkManager/dispatcher.d/93-iqoo-tether-policy.sh (root:root 0755).
It matches the USB hardware identity, not a port or wired profile name.
It applies the DNS policy to the connected phone's profile and reapplies
only if active DNS differs; never brings the connection down/up.
On relevant NM events it checks IPv4 HTTPS bound to the USB interface.
A healthy USB path suppresses only the saved iQOO Z7 5G hotspot profile
using a temporary autoconnect override and deactivates it if connected.
It does not disable Wi-Fi or touch a different Wi-Fi profile. The
root-owned /run/iqoo-tether-hotspot.uuid records the override; failed
USB reachability or absence on a subsequent event restores the original
autoconnect-enabled state. Pre-disabled profiles stay disabled. No
new resident service, scanner, timer or polling loop.

The old unmanaged 92-dhcp-default-metric.sh was retired to
/etc/NetworkManager/92-dhcp-default-metric.sh.retired. The installed
NetworkManager.conf(5) explicitly describes +20000 as a connectivity
penalty, not merely DHCP option 121. Overriding it with a second default
route defeats fallback when an uplink is limited. Removed only the
verified duplicate proto boot Wi-Fi default; kept its matching DHCP
route. Other dispatcher hooks and source-routing policy retained.
Current IPv4 DHCP defaults: USB metric 50, independent Wi-Fi metric 600.

Super+Alt+5 (rofi-network) now labels RNDIS as USB tether and shows
when the phone hotspot is held. Repair USB tether DNS is scoped to
the connected phone, does not reconnect all Ethernet profiles, and
reports failure instead of claiming success. The menu's original
single-nmcli fast path remains; --menu-preview prints its choices
without a compositor window. While the phone hotspot is held, the
Wi-Fi toggle enables autoactivation rather than forcibly picking a
possibly suppressed profile. Other Wi-Fi remains available.

## Verification

- Direct resolved queries for example.org and example.net via USB
  succeeded after reapply. Bound IPv4 HTTPS returned HTTP 200 on both
  USB and independent Wi-Fi; two DHCP defaults remained.
- Live hotspot autoconnect changed yes -> no (temporary), independent
  Wi-Fi stayed connected, USB remained primary, aria2c PID 1044 survived.
- Shell syntax, source/live parity, repeated repair with no reapply,
  menu preview and isolated mocked policy test passed. Mock test
  covered same-hotspot-only deactivation, idempotence, failed USB
  restoration, unplug restoration, and pre-disabled profile preservation.
- Physical USB replug/different port and actual same-hotspot
  reconnection/failover were not exercised to protect the live remote
  control connection; IPv6 connectivity is not fixed. Upstream failure
  recovery is event-driven, not a continuous guarantee.

## Reproduce and rollback

Install the reviewed root-owned copy from the canonical source when
provisioning a new system (do not symlink a privileged dispatcher to a
user-writable script):

```sh
cd "$(chezmoi source-path)"
sudo install -o root -g root -m 0755 \
  dot_local/share/network/executable_iqoo-tether-policy \
  /etc/NetworkManager/dispatcher.d/93-iqoo-tether-policy.sh
```

Apply only the user helper/menu and policy copy as needed. Inspect
nmcli device status, ip -4 route, resolvectl query -i <usb-device>
example.org and rofi-network --menu-preview. Before rollback, restore
the hotspot autoconnect only if the runtime marker exists; remove the
installed hook and revert source/live menu/helper changes with the
private backup ~/.local/state/iqoo-network-xjkb3uut/. Restore the saved
DNS settings only if needed; the active profile originally used
automatic DNS and had no custom DNS. The legacy metric override is
retained for rollback, but restoring it defeats connectivity penalties.
