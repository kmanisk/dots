# Native WireGuard VPN

Use the installed kernel WireGuard implementation and the existing NetworkManager daemon, controlled with nmcli. Prefer Proton Free's account-generated WireGuard configuration for an on-demand public VPN; Tailscale is an existing separate overlay, not replaced by this setup.

## Current status

**2026-12-10 native WireGuard VPN tooling (installed):** Installed only wireguard-tools 1.0.20260223-1.1 (278.64 KiB), via signed existing CachyOS package inventory without refreshing databases or upgrading unrelated packages; snap-pac root pre/post 864/865. Added wireguard-tools to packages/linux-core.txt. Existing NetworkManager 1.58.1-3 supports native WireGuard; offline nmcli profile generation and real WireGuard interface creation/query/removal in an isolated network namespace passed (327f81c20ffbe2b7f59888f3e24924f2). No provider account profile found in Downloads, no live tunnel configured or activated, no wg-quick unit enabled. Existing USB metric 50, Wi-Fi metric 600, Tailscale and active NetworkManager profiles unchanged. Proton Free requires the user's own account-generated .conf; private keys must stay out of repository, agent logs and chat. Before activation verify coexistence with existing source-routing rules, Tailscale and remote control gateways, DNS and IPv6 leakage, handshake and rollback; manual WireGuard does not automatically supply provider app kill-switch or server selection. See docs/system/networking/wireguard-vpn.md. Install job c730b1812ba4708863bf4ddb1bef4704 exit 0, verification ec3960f73e04cc620d2ce08f6d935eee exit 0. No new resident service, unrelated restart, commit or push.

## Provider profile and operating contract

1. Sign in locally at https://account.protonvpn.com/ and download a Linux WireGuard configuration under Downloads → WireGuard configuration. Official instructions: https://protonvpn.com/support/wireguard-configurations and https://protonvpn.com/support/wireguard-linux.
2. Store the downloaded file locally with mode 0600 and a short interface-compatible filename (e.g. proton.conf). It contains private key material; never commit it, print its contents, or send it to an agent. An agent may inspect nonsecret profile metadata and perform a scoped import when requested.
3. Use NetworkManager's native WireGuard import, not simultaneous wg-quick and NetworkManager management. Before importing or activating a full-tunnel profile, check existing NetworkManager routes, app-net policy, USB tethering, Tailscale and remote management connectivity. Import may initiate connection depending on manager/profile defaults: perform first activation only with a rollback plan and local access. Explicitly disable profile autoconnect unless the owner requests it. Never replace existing interfaces or DNS policy indiscriminately.
4. After validated import, use nmcli connection up id PROFILE / nmcli connection down id PROFILE, and wg show (without printing secrets) to check handshakes. Validate IPv4/IPv6 routing and DNS leaks and recovery on disconnection. A configured profile is not proof of a working provider handshake. Manual mode has no automatic kill switch or dynamic server selection.

**2026-12-10 Proton US-FREE#148 profile (configured, isolated connectivity verified):** Downloaded profile imported as native NetworkManager connection `proton`, interface `proton`, UUID 3df63b75-de64-4009-b99a-9a941d664498; autoconnect disabled. Original local download and root-owned /etc/NetworkManager/system-connections/proton.nmconnection mode 0600; private key and peer settings match, no credentials recorded in repository or logs. Both IPv4/IPv6 default routes and Proton DNS configured with priority -50. Offline nmcli import unsupported; generated inactive keyfile locally instead. First attempt failed due to invalid Path.open opener argument before writing, second failed nonroot connection load and removed only newly created file, corrected with root load. Isolated real WireGuard test at MTU 1380 established handshake but HTTPS failed (38d4ce4464b677cefaffeef61440af33); second test at MTU 1280 passed direct IPv4/IPv6 Proton DNS queries and IPv4/IPv6 Cloudflare HTTPS HTTP 200 with handshake (2fe9bb17f7df80e14243cb883fb61729). Profile set to 1280; verify job 8d15967842fa1b32f4f2113971e1bb3e exit 0. Temporary interfaces/namespaces cleaned up. Existing tether/Wi-Fi defaults, Tailscale and active profiles unchanged; residency audit zero findings. Host connection deliberately inactive: global activation, actual host DNS/IPv6 leakage, per-app source routing, Tailscale/gateway reachability and disconnect recovery not validated; explicit source-bound routing may bypass VPN. No automatic kill switch, new service or Foto integration. Activate from local terminal when desired with nmcli connection up proton; disconnect with nmcli connection down proton. No commit/push.

The original installation entry above describes the pre-import state.

## Terminal controls

```sh
nmcli connection up proton
nmcli connection down proton
nmcli -f NAME,TYPE,DEVICE connection show --active
sudo wg show proton
```

Use local terminal for the first host activation. If route/DNS connectivity breaks, disconnect the profile locally. Do not claim every application is protected until the existing source-routing and DNS policies are validated. The configured US server is fixed; changing servers requires another Proton configuration.
