# SSH, QEMU/KVM and Cross-Platform Development — A Real-World Case Study

A networking and operating-systems learning guide based on the Windows Veyl development session of 2026-12-06. The objective was to compile a Rust program on CachyOS, transfer it into the running Nano11 Windows VM, and test its native Windows behavior without installing a separate development environment in the guest.

This is a historical engineering example, not an automatic deployment script. Addresses, versions, device assignments and service states must be rechecked before reuse. The live subsystem guide owns the current VM configuration.

---

## 1. The complete mental model

```text
 ChatGPT web application
          |
          | Authorized MCP tool call
          v
 BridgeDev on CachyOS (existing machine-access connector)
          |
          | Linux process: ssh / scp / Python test harness
          v
 Linux TCP socket 127.0.0.1:2222
          |
          | QEMU user-mode networking: host port forwarding
          v
 Virtual Ethernet network (10.0.2.0/24)
          |
          | 10.0.2.2 (virtual gateway) -> 10.0.2.15:22
          v
 Windows firewall -> OpenSSH server (sshd)
          |
          | Host authentication, client key authentication,
          | encrypted SSH session and remote process creation
          v
 Windows user onyx -> native Windows program (veyl.exe)
          |
          | JSON-RPC over stdin/stdout
          v
 MCP read-only tools -> Windows filesystem APIs

 Separate graphical path:
 Windows Intel virtual GPU -> Looking Glass shared memory
     -> Linux Looking Glass client -> Sway desktop
```

The important observation: although the host and guest share one physical computer, they are separate operating systems with separate kernels, process tables, memory mappings, users, network stacks and filesystems. Connecting the browser to ChatGPT inside Windows does not itself grant Windows machine access. The authorized Linux connector plus SSH gave us that access.

Three different mechanisms are involved:

- Virtualization creates another machine and operating system.
- Networking makes the guest reachable from the host.
- SSH authenticates and provides an encrypted channel for command execution and file transfer.

## 2. Virtual machines, hypervisors and hardware acceleration

### Host versus guest

The host is CachyOS running the Linux kernel. The guest is Nano11 (a modified Windows 11 installation), which reported Windows NT build 10.0.26200.5074 during the test. The guest boots its own Windows kernel; this is not Wine, WSL, a Linux container, or Windows API emulation.

A container ordinarily shares the host kernel while isolating processes, mounts, networks and other resources with kernel mechanisms. A VM instead presents virtual hardware to an independent guest kernel. That is why a Windows PE executable can run normally in this VM even though Linux is the physical host.

### QEMU and KVM are complementary

A hypervisor controls the execution of guest machines. On this laptop:

- **KVM (Kernel-based Virtual Machine)** is the Linux kernel virtualization subsystem. Through the CPU's hardware virtualization extensions (Intel VT-x here), it lets guest CPU instructions execute natively where possible. Guest operations requiring intervention can cause a VM exit to the hypervisor.
- **QEMU** is the userspace virtual machine monitor and device model. It allocates guest memory, creates virtual CPUs, models virtual hardware and manages devices, boot firmware, networking and the VM lifecycle. With KVM acceleration, QEMU does not have to interpret every guest CPU instruction.
- **Type 1 versus Type 2:** A conventional Type 1 hypervisor runs at the hardware virtualization layer; a conventional Type 2 hypervisor runs as an application on an existing OS. KVM is commonly classified as Type 1 because the Linux kernel itself implements the hypervisor using hardware virtualization. QEMU is a hosted userspace process cooperating with KVM. Calling the complete stack simply a Type 2 emulator misses this distinction. Without KVM, QEMU can use software CPU emulation (TCG), which is a different execution path.

The actual QEMU command line was inspected rather than inferred from the desktop appearance:

```text
-machine type=q35,...,accel=kvm
-enable-kvm
-cpu host,kvm=on,...
-smp 12,sockets=1,dies=1,cores=6,threads=2
-m 5G
```

Here q35 is the virtual chipset/machine model. Host CPU exposure allows the guest to use many host CPU features. The 12 vCPUs are scheduled on the host; they are not automatically 12 exclusive physical CPU cores. The 5 GiB setting describes guest RAM, not the complete memory cost of QEMU and its helpers.

### Memory virtualization and privilege

Guest virtual addresses are translated by the guest OS into guest physical addresses. Hardware-assisted second-stage translation (Intel EPT) maps those guest physical addresses to host physical memory. The host retains control over the guest's allocated memory and CPU scheduling. A Windows administrator is privileged inside the guest, not automatically Linux root.

The IOMMU (Intel VT-d on this platform) separately controls DMA mappings for assigned devices. It matters because a PCI device can access memory without executing normal CPU load/store instructions.

### VirtIO, PCI passthrough and SR-IOV

Pure device emulation presents conventional hardware interfaces, while VirtIO presents virtualization-aware devices whose guest drivers cooperate with the hypervisor. The active VM has VirtIO networking and SCSI controllers, and VirtIO random-number support.

PCI passthrough is different from emulation: an assigned PCI function is exposed to the guest via VFIO, with IOMMU isolation. This system uses Intel GPU SR-IOV (Single Root I/O Virtualization):

- The Physical Function (PF) remains managed by the Linux Intel graphics driver.
- A Virtual Function (VF), PCI address 0000:00:02.1 during this session, is assigned through vfio-pci.
- Windows uses the Intel VF for graphics acceleration.
- The NVIDIA GPU remains with Linux/Sway.

This is not full passthrough of the physical Intel GPU, and it is not a second independently installed GPU. The VF shares hardware resources with the PF and other possible VFs.

### Firmware, disk and graphics

The VM uses OVMF (UEFI firmware), persistent UEFI variables, swtpm (a software TPM) and a QCOW2 virtual disk. QCOW2 presents guest block storage backed by a host file and can allocate data on demand. Windows sees a virtual disk, not the complete host NVMe disk.

Looking Glass uses a shared-memory device (ivshmem), backed here by a 64 MiB KVMFR memory region. A guest display component supplies frames and the Linux client reads them. This avoids transmitting the desktop as ordinary RDP video traffic through the SSH connection. Input and other integration channels are separate from the SSH command channel.

The fallback virtio-vga display and existing RDP access were left intact. No graphics binding, VM disk, snapshot, firmware, TPM state or guest RAM configuration was changed to establish SSH.

## 3. IP addresses, sockets and the virtual network

### Addresses and ports

An IP address identifies a network endpoint within a routing context; a TCP port identifies a transport endpoint on that host. A socket is the OS object through which a process communicates. TCP distinguishes established connections using their local and remote IP addresses and ports.

- 127.0.0.1 is IPv4 loopback. Traffic to this address stays inside that particular OS network stack.
- 0.0.0.0 used as a listener address means all available local IPv4 interfaces, not a real destination for a client.
- :: is the corresponding IPv6 wildcard address.
- 10.0.2.0/24 is the private IPv4 subnet conventionally used by QEMU's user-mode network here. /24 indicates a 24-bit network prefix.
- 10.0.2.15 was the destination guest address displayed by QEMU's forwarding table.
- 10.0.2.2 is the conventional virtual gateway/host-facing address for this network.

Linux localhost and Windows localhost are different. A Linux command connecting to 127.0.0.1:22 cannot reach the Windows SSH server unless some forwarding mechanism provides that path.

### QEMU user-mode networking (SLIRP)

QEMU was launched with a VirtIO NIC connected to this backend:

```text
-netdev user,id=hostnet0,ipv4=on,ipv6=off,
  hostfwd=tcp:127.0.0.1:3389-:3389,
  hostfwd=udp:127.0.0.1:3389-:3389
```

User-mode networking provides a software virtual network, typically with DHCP, gateway/DNS services and outbound translation through host sockets. It does not require putting the guest directly on the physical LAN or creating a separate Linux Ethernet bridge. Unlike a bridged guest NIC, an inbound connection from the LAN is not automatically delivered to the guest.

NAT (Network Address Translation) changes network endpoint mappings; port forwarding creates a particular inbound mapping. QEMU's userspace implementation handles connections through its networking stack and host sockets, rather than necessarily using Linux kernel DNAT rules. Do not assume that every forwarding mechanism is implemented with iptables or nftables.

### What we actually forwarded

```text
Before:
  Linux 127.0.0.1:3389 -> Windows 10.0.2.15:3389 (RDP, TCP and UDP)

Added:
  Linux 127.0.0.1:2222 -> Windows 10.0.2.15:22   (SSH, TCP)
```

The host port can differ from the guest port. Port 2222 was chosen to avoid occupying the host's conventional SSH port 22. Nothing was bound to a public or LAN address.

We used the existing QEMU Human Monitor Protocol (HMP) on the local Unix-domain socket /run/user/1000/nano11-qemu/monitor.sock. The monitor is a control-plane interface for the VM, not a Windows SSH socket. It can inspect and change VM devices and state, so access to it is sensitive.

The relevant monitor commands were:

```text
info usernet
hostfwd_add hostnet0 tcp:127.0.0.1:2222-:22
info usernet
```

The second inspection showed TCP[HOST_FORWARD] from 127.0.0.1:2222 to 10.0.2.15:22. Linux's ss command independently confirmed the actual loopback listener. The existing RDP mappings were preserved.

This is QEMU host port forwarding, not SSH local forwarding (ssh -L), reverse forwarding (ssh -R), or SOCKS forwarding (ssh -D). Those SSH features create channels inside an already established SSH connection; we needed a route before an SSH connection could exist.

The HMP mapping was runtime-only: it is absent from the original QEMU launch arguments and disappears when that VM process exits. It did not require restarting the guest.

## 4. TCP and the application-layer handshake

TCP supplies an ordered, reliable byte stream between endpoints while a connection remains usable. It uses a three-way handshake (SYN, SYN-ACK, ACK), sequence numbers, acknowledgments, retransmission, flow control and congestion control. It cannot guarantee successful delivery after a connection has permanently failed.

SSH is an application-layer protocol running over TCP. A successful TCP connection does not prove that SSH is healthy or authenticated.

```text
Transport:       TCP connection established
Application:     SSH identification strings (version/banner)
Cryptography:    Algorithm negotiation + key exchange
Server identity: Host key signature verified against trusted public key
User identity:   Client proves possession of its private key
Session:         Encrypted remote command / file transfer channels
```

A single established SSH connection can carry multiple logical channels. SSH encryption and integrity protection are established by its own protocol, not by HTTPS/TLS. SSH and TLS both solve secure-communication problems but are distinct protocols.

When QEMU accepted our Linux TCP connection but the SSH banner never arrived, the failure was beyond the initial local TCP connection. The forwarding listener could accept the host connection even if the guest path was blocked. That distinction guided the investigation.

## 5. SSH authentication: two separate trust relationships

SSH means Secure Shell. OpenSSH supplies the client (ssh), server (sshd), key utility (ssh-keygen), file-transfer tools (scp/sftp) and related components.

### Client authentication

A dedicated Ed25519 key pair was generated on Linux for this test. The private key remained in the host's restricted candidate directory, with mode 0600. Its public half was authorized on Windows. The client proves possession of the private key by signing authentication data; the private key is not sent to Windows.

Ed25519 is a public-key digital-signature algorithm. It is used for identity and signatures here; SSH separately negotiates key exchange and symmetric encryption for the session.

On Windows, the default OpenSSH configuration has special handling for administrator accounts through the shared file:

```text
C:\ProgramData\ssh\administrators_authorized_keys
```

We added the dedicated public key there and restricted its ACL to Administrators and SYSTEM. An ACL (Access Control List) describes allowed identities and rights. It is not identical to Linux's owner/group/other mode-bit model.

Important limitation: this administrator key file is shared by administrator accounts under the default matching rule. It is not intrinsically scoped to only the onyx account. The actual login was onyx; the credential has potentially broad guest administrator authority. A dedicated non-administrator account with narrowly scoped access would be preferable for a permanent least-privilege test runner. The Linux test key was generated without a passphrase for automated testing, so protecting the private key file matters. No private key or password is included in this note.

### Server authentication and host key pinning

The Windows SSH server has its own unrelated host key pair. The operator read its public host key from the trusted Windows console:

```powershell
Get-Content "$env:ProgramData\ssh\ssh_host_ed25519_key.pub"
```

We put the verified public key into a dedicated Linux known_hosts file associated with [127.0.0.1]:2222. This pins server identity. In the handshake, the client checks a signature made by the server's host private key against that trusted public key.

Without this verification, a malicious replacement server could impersonate the intended VM. Accepting an arbitrary key from ssh-keyscan alone would not establish trust: it would only record the key presented over the network.

The actual client used strict settings equivalent to:

```bash
d="$HOME/.local/share/veyl-development/candidates/windows-native-01/guest-ssh"
ssh -F /dev/null \
  -o BatchMode=yes \
  -o ConnectTimeout=8 \
  -o StrictHostKeyChecking=yes \
  -o HostKeyAlgorithms=ssh-ed25519 \
  -o UserKnownHostsFile="$d/known_hosts" \
  -o IdentitiesOnly=yes \
  -i "$d/id_ed25519" \
  -p 2222 onyx@127.0.0.1 'whoami & hostname & ver'
```

BatchMode disables interactive password prompts. IdentitiesOnly restricts offered client identities, and the dedicated known_hosts file prevents modifying global host-key trust. The successful response identified the Windows user, guest hostname and OS version.

Public-key authentication was verified; this does not establish that password authentication was disabled globally on the guest.

## 6. Firewalls, privileges and diagnosing each layer

### Installation and elevation

First, the operator attempted the Windows optional-feature route:

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
```

The first error said elevation was required. Windows UAC (User Account Control) distinguishes an ordinary process token from an elevated administrative token, even when the signed-in user belongs to Administrators. Opening PowerShell as administrator solved that first issue.

The elevated command then failed with a missing-service error. This is consistent with the stripped Windows servicing environment in Nano11, but the particular removed service was not independently identified. We did not repair Windows Update or restore unrelated components.

Instead the operator installed Microsoft's standalone OpenSSH Preview 10.4.0.0 MSI through WinGet:

```powershell
winget install --id Microsoft.OpenSSH.Preview -e --source winget
Set-Service sshd -StartupType Manual
Start-Service sshd
Get-Service sshd
```

The Windows Service Control Manager manages services such as sshd. Manual startup means it is not configured for normal automatic boot startup, though Windows can start a manual service when requested by an authorized caller. The installer hash was checked by WinGet.

### Firewall policy versus a listening service

The Windows firewall controls permitted traffic according to rules including direction, protocol, local/remote address, ports and profile. Opening a firewall port does not create a server process. Conversely, a server can be listening on a port while the firewall prevents remote clients reaching it.

The diagnostic sequence in the guest was:

```powershell
Get-NetTCPConnection -LocalPort 22 -State Listen
Test-NetConnection 127.0.0.1 -Port 22
Get-Service MpsSvc
```

Results:

- sshd was running.
- TCP port 22 was listening on IPv4 and IPv6 wildcard addresses.
- Guest loopback connection succeeded.
- Windows Defender Firewall service (MpsSvc) was running.
- Linux SSH still timed out during banner exchange.

The operator added a narrowly addressed inbound rule:

```powershell
New-NetFirewallRule -Name 'Veyl-Nano11-SSH' -DisplayName 'Veyl Nano11 SSH' -Direction Inbound -Protocol TCP -LocalPort 22 -RemoteAddress 10.0.2.2 -Action Allow
```

The next pinned SSH attempt succeeded. This is strong evidence that permitting the guest-side network path resolved the observed problem. We did not capture packets or independently prove the previous firewall drop, so do not claim an exact filter or packet-level cause. The rule is limited by source address and destination TCP port but existing other guest firewall rules were not comprehensively audited. The host forward is loopback-only, not an authentication boundary against other local Linux processes.

We did not turn off the firewall or expose a new public SSH listener.

### Troubleshooting decision tree

```text
VM running?
  no  -> inspect VM lifecycle; do not force restart
  yes -> is Linux 127.0.0.1:2222 listening?
          no  -> inspect QEMU usernet/forwarding
          yes -> is Windows sshd listening on TCP 22?
                  no  -> inspect guest service/configuration
                  yes -> can guest loopback reach TCP 22?
                          no  -> troubleshoot local listener
                          yes -> can host receive SSH banner?
                                  no  -> check virtual path/firewall
                                  yes -> host key matches?
                                          no  -> stop; verify identity
                                          yes -> client key accepted?
                                                  no  -> check account,
                                                         key ACL/config
                                                  yes -> run bounded test
```

Distinguish connection refused (often no listener or explicit reject), TCP timeout (no successful connection), banner timeout (TCP path opened but SSH identification did not complete), host-key mismatch (server identity failure), and permission denied (user authentication failure). These are different stages; changing a password cannot fix a missing listener.

## 7. Operating-system process and service boundaries

The VM is managed through the transient systemd system unit nano11-qemu.service. systemd coordinates service lifetime, resource accounting and process grouping. Linux cgroups group tasks and apply resource controls such as memory limits; namespaces isolate views of resources such as process IDs, mounts and networking. These mechanisms are distinct from VM hardware virtualization.

Root initiated the transient VM unit, but QEMU itself runs as the ordinary Linux user. It is not necessary to run the entire guest management process as root merely to use KVM. Access to devices such as /dev/kvm and VFIO is separately controlled.

Useful read-only inspection commands from the host:

```bash
systemctl show nano11-qemu.service -p ActiveState -p MainPID
ss -lnt
ps -eo pid,ppid,user,comm
```

The main service PID can be a launcher process rather than the QEMU process. Inspecting /proc/<verified-qemu-pid>/cmdline gives the actual launch arguments (NUL-separated). Do not assume a historical PID is still valid.

Inside Windows, sshd authenticates the user and creates a process using that account's Windows access token. SSH runs in a noninteractive context; it need not share the GUI session shown by Looking Glass. Windows security identifiers (SIDs), tokens, ACLs, privileges, integrity levels and UAC are different from Linux UIDs, capabilities and sudo.

Our guest login had administrator authority, but Veyl's first Windows adapter exposed only four read-only MCP operations. The account's OS authority and application-level advertised authority are separate. Restricting advertised tools is not equivalent to OS-enforced sandboxing.

## 8. Cross-compilation: build on one OS, execute on another

A compiler's host describes where the compiler runs. Its target describes the ABI, instruction set and binary format of the program it produces.

Both machines in this case use x86-64 CPUs, but the operating systems have different executable formats, calling conventions, runtime libraries and system APIs. A Linux ELF cannot simply be renamed to .exe and run natively on Windows.

- Build host: Linux x86-64 (Rust 1.98.1 toolchain for this candidate).
- Target: x86_64-pc-windows-gnu.
- Cross-linker: x86_64-w64-mingw32-gcc (MinGW GCC 16.2.0).
- Output: PE32+ x86-64 Windows console executable, approximately 3.5 MiB.

Rust conditional compilation selects platform-specific implementations with cfg(target_os = "windows") or cfg(target_os = "linux"). Windows-only filesystem behavior must use appropriate Windows APIs and cannot rely on Linux namespace, procfs, signal or syscall semantics.

The guarded build was performed on Linux from the existing Windows candidate worktree:

```bash
export PATH="$HOME/.rustup/toolchains/stable-x86_64-unknown-linux-gnu/bin:$PATH"
export CARGO_TARGET_X86_64_PC_WINDOWS_GNU_LINKER=/usr/bin/x86_64-w64-mingw32-gcc

python3 -B tests/guarded_cargo.py build --release \
  --target x86_64-pc-windows-gnu --bin veyl
```

The guard serializes use of the shared Cargo cache and enforces storage limits. A cargo check only checks compilation/type validity; a successful full build also verifies linkage. Neither demonstrates that a Windows process can execute successfully. Actual guest execution was therefore required.

PE imports were inspected with MinGW objdump. The binary imported Windows system/runtime DLLs; we did not have to install Rust or Visual Studio inside Windows.

## 9. File transfer, hashes and native MCP acceptance

### SCP and SFTP

SCP transfers files through SSH. Modern OpenSSH scp normally uses the SFTP protocol over the encrypted connection, despite retaining the historical scp command name. SFTP is not ordinary FTP and does not require a separate FTP server.

The tested executable was transferred to:

```text
C:\Users\onyx\veyl-native-01-test\veyl.exe
```

The Linux candidate artifact was veyl-windows-native-01.exe. It was not installed system-wide or registered as a Windows service.

### Cryptographic hashing versus encryption

SHA-256 maps file bytes to a 256-bit digest. It is a one-way hash, not an encryption algorithm. We computed the Linux artifact digest and compared it to the Windows file's digest using Get-FileHash -Algorithm SHA256. Matching digests gave strong evidence that the transferred file matched the intended binary. A hash does not independently establish publisher identity or prove a program is safe.

The Windows executable then returned veyl 1.1.0 from its native --version command. This proved that the Windows loader could load it and execute that entry point.

### MCP over stdio

MCP (Model Context Protocol) describes how clients discover and call server capabilities. JSON-RPC is the request/response encoding in this adapter. Standard input and output are process I/O streams, not a network listener.

The test harness started:

```text
veyl.exe windows-local --native-read
```

It sent newline-delimited JSON-RPC requests into stdin and parsed responses from stdout. SSH transported those byte streams to and from the remote Windows process. We did not need a separate HTTP server, public MCP endpoint, OAuth registration or browser connection on Windows to exercise the protocol.

The MCP handshake is separate from the SSH handshake: initialize negotiates the protocol and capabilities, notifications/initialized completes setup, tools/list discovers tools and tools/call requests an operation. Requests carry IDs so responses can be correlated; notifications have no request ID and expect no response.

The exact tool inventory was platform_info, read_file, list_directory and file_info. All 23 native acceptance checks passed, covering initialization, tool inventory, byte-exact UTF-8 and CRLF text, metadata, directory listing, size limits, invalid UTF-8, unsupported arguments, denied write/command operations and continued ping after errors.

The test ran actual Windows filesystem operations. Windows path rules differ substantially from POSIX paths: drive-relative paths (C:file), UNC network paths, NT device names, alternate data streams (file:stream) and reparse points (including junctions) can change the meaning of a path. The adapter rejected those tested cases. Its ancestor checks are best effort and are not an atomic handle-relative containment boundary. Race conditions and mapped drives remain limitations; passing these tests does not establish Windows Standard-mode isolation.

## 10. What this exercise teaches

The real engineering process was a sequence of independently verified boundaries:

1. Build a working executable for the target ABI.
2. Confirm the VM and its virtual network exist.
3. Install and start the correct guest service with appropriate privileges.
4. Establish only the required host port forwarding.
5. Verify guest listening sockets and local TCP connectivity.
6. Fix a narrowly scoped inbound access problem without disabling security.
7. Authenticate both ends using separate public-key identities.
8. Transfer the exact binary and verify its contents.
9. Execute it on the actual target OS.
10. Verify both supported operations and denied operations.

For future sessions, the guest SSH service is manual and the forwarding is temporary. After VM shutdown, inspect and restore them only when needed. The dedicated private key and pinned host key are retained outside the source tree in the candidate's guest-ssh directory. When development access is no longer required, explicitly stop sshd, remove the dedicated authorization/rule and remove the QEMU forwarding. Do not delete unrelated authorized keys or firewall rules.

The forward can be removed from the correct running QEMU monitor with the corresponding HMP command:

```text
hostfwd_remove hostnet0 tcp:127.0.0.1:2222
```

This is reference information, not a command run during the documentation task. The live guest and its test fixtures are preserved.

### Further reading and local evidence

- [Real-world networking and troubleshooting](real-world-networking.md)
- [Linux filesystem hierarchy and Btrfs](linux-filesystem-btrfs.md)
- [Nano11 native QEMU architecture](../virtualization/windows/nano11-native-qemu.md)
- [System philosophy](../system/system-philosophy.md)
- [Agent control plane](../system/agents/agent-control-plane.md)
- Veyl candidate checkpoint: ~/.local/share/veyl-development/candidates/windows-native-01/source/docs/development/WINDOWS_NATIVE_01.md
- Test receipt: ~/.local/share/veyl-development/candidates/windows-native-01/native-acceptance-result.json

The dated checkpoint and observed tool outputs support the implementation-specific facts in this guide. Hypervisor classifications, TCP/SSH mechanisms, memory translation and compiler terminology are general explanatory background. Do not treat the snapshot as an inventory of current machine configuration.
