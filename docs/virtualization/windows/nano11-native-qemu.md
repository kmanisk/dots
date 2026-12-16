**2026-12-10 Nano11 backup retirement (verified):** At owner request permanently removed only the independent November 5 full backup and December 6 Veyl Stage 2 full checkpoint. Under existing Nano11 launcher lock verified stopped VM, no QEMU processes, no open backup file handles, independent QCOW2 images without backing files, exact paths and no symlinks/hard-linked files. Removed 36,105,986,048 bytes (33.63 GiB); measured identical increase in free space on /mnt/Games. Current storage file inventory and QCOW2 metadata unchanged, internal pre-debloat-20261125 snapshot and associated firmware/TPM metadata checkpoint preserved, Veyl phase4 inventory unchanged. Full independent recovery copies no longer exist; internal snapshot is not an equivalent full backup. Historical checkpoint metadata/checksums retained locally, not guest disk contents. Receipt ~/.local/state/nano11-backup-retirement-wynk7e2v/receipt.json; job b3f14bf72dc78a73a2e2424e01335ab4 exit 0. VM remains stopped; no boot test performed, no GPU or service changes.

# Nano11 native QEMU/KVM, Intel SR-IOV and Looking Glass

**Current implementation:** 2026-11-10 (X-Lite retired; Nano11 sole backend; original native migration 2026-11-05). **Source of truth:** this chezmoi repository, primarily `dot_local/bin/executable_nano11`. Read `AGENTS.md`, `docs/system/SYSTEM_CONTEXT.md`, `docs/system/system-philosophy.md`, and the virtualization entry in `docs/system/SUBSYSTEM_MAP.md` before modifying the workstation. For the historical Dockur-based implementation and its signed Intel driver/IDD repair, see [dockur-windows.md](../../archive/virtualization/dockur-windows.md) and the archived sections of [nano11-recovery-runbook.md](../../archive/virtualization/nano11-recovery-runbook.md).

## RAM allocation (2026-11-29)

User requested only guest RAM reduction from 6 GiB to 5 GiB. VM was stopped at inspection. Changed only QEMU `-m 6G` to `-m 5G` in canonical and live `nano11`; 12 vCPUs and all other settings unchanged. Targeted apply, bash syntax and source/live parity passed; VM not started. Earlier 6 GiB observations are historical.

## Kernel 7.3.6 SR-IOV compatibility repair (2026-11-25, runtime verified)

Post-reboot verification at 21:54 IST: running 7.3.6-1-cachyos, i915 PF bound, max_vfs=1, enable_guc=3, KVMFR and NVIDIA loaded. Existing native nano11 start created Intel VF 00:02.1 and bound it to vfio-pci; QEMU PID 5008 started (root job 0f971dce-486c-4210-918e-e6406cc9dc34 exit 0). Sway-launched Looking Glass B7-829 received actual 1920x1200 BGRA IDD frames from Windows 11 Pro build 26200, with DMA buffer, LGMP input and clipboard. WS5 fullscreen. Host Intel PF/NVIDIA bindings and VM 6 GiB/12 vCPUs unchanged; no CPU quota. Build and initial boot/graphics test passed; physical input and sustained workload not tested. No additional package or configuration changes. VM left running for user testing.


Kernel update to 7.3.6-1-cachyos failed i915-sriov-dkms/2026.10.28 (exit 10) in xe_wait_user_fence.c because drm_timeout_abs_to_jiffies moved from drm_utils.h to drm_timeout.h. The new header and exported symbol were verified in the installed headers and Module.symvers. Minimal conditional include, preserving the existing driver source and older-header compatibility. Upstream DRM relocation: https://git.zx2c4.com/linux-rng/commit/include/drm?id=ae72b9c39d280e02b1c9e6c91f1f7dd23b550a85 .

Version-scoped DKMS override installed at /etc/dkms/i915-sriov-dkms-2026.10.28.conf, patch at /etc/dkms/i915-sriov-dkms/patches/drm-timeout-header.patch. Reproducible copies under scripts/patches/i915-sriov-dkms/2026.10.28/; no automatic install hook. Apply only to this source version, remove/review override when switching package versions. Unprivileged clean build job 21abc7d3085647e4 exit 0 for all four modules. Root Snapper snapshot 701 before installation. Root job 6a86acfe-5f3d-4dff-aa70-8a77bf4e64a4 built/signed/installed all four but was interrupted at depmod; inspected actual installation, then separate job 3ffd7438-dbd3-4f5b-8c4b-c4827a0391b7 exit 0 completed depmod, module resolution/vermagic verification and mkinitcpio. i915, xe, intel_sriov_compat, kvmgt, kvmfr and nvidia all resolve to updates/dkms for 7.3.6-1-cachyos, and old 7.3.5-2 i915/kvmfr/nvidia hashes unchanged. No GPU rebind, reboot or VM disk changes. At installation time the new kernel was not running; the subsequent reboot and VF/LGMP tests passed as recorded above. The previous kernel/header packages remain cached for fallback.

## Native runtime reverified and Nano10 retired (2026-11-25)

Live executable /usr/bin/qemu-system-x86_64 in /system.slice/nano11-qemu.service with KVM, 6 GiB and 12 vCPUs; Docker/containerd/Podman services and sockets inactive, no container processes. The user explicitly requires unchanged CPU and RAM allocation. Subsequent Nano10 LTSC lab removed after clean shutdown, its test chord removed; Nano11 and November 5 backup preserved. Fresh guest tuning must start with a consistent stopped QCOW2, ROM/vars and TPM checkpoint. Clean ACPI shutdown succeeded; offline QCOW2 checks passed before and after internal snapshot pre-debloat-20261125. Matching ROM/vars/TPM and metadata copied, byte-compared and SHA256-verified in `/mnt/Games/VirtualMachines/dockur-nano11/checkpoints/pre-debloat-20261125/`; independent November 5 backup untouched. Reboot with unchanged 6 GiB/12 vCPU and temporary existing 150% comparison quota produced native 1920x1200 B7-829 frames. Guard 7ec27be5687647df paused the guest at 14:32:25 when host available memory reached 1325 MiB; read-only guest service inventory was not completed, and no debloat was applied. Recheck resource pressure and monitor status before any resume or tuning.

## Additional Search and appearance tuning (2026-11-25, pending acceptance)

Post-restart verification at 15:22: graceful ACPI shutdown and native QEMU startup succeeded (process mwvy2e7k-rclps5 exit 0, new QEMU PID 514029). B7-829 native 1920x1200 frames and fullscreen WS5 restored, Run dialog visible. Console tasklist confirmed SearchHost.exe absent after reboot and taskbar Search hidden. Task Manager showed 31% guest memory in use in one snapshot, not a controlled idle test. CrossDeviceResume returned (23.4 MB), and window corners remain rounded: the experimental DWM setting did not achieve the requested appearance. No binary patch, additional utility, or allocation changes. Do not mark corner tuning accepted.


Applied Microsoft Search ADMX policy `HKLM\SOFTWARE\Policies\Microsoft\Windows\Windows Search\DisableSearch=1` (fully disables Search UI including Start typing and Win+S), and `HKLM\SOFTWARE\Policies\Microsoft\Windows\System\EnableCdp=0` to disable cross-device experiences. HKCU SearchboxTaskbarMode=0 retained. SearchHost and CrossDeviceResume stopped in the guest user session. RDP audit immediately before/after measured guest available memory 2806 -> 3021 MiB (215 MiB increase, not controlled idle); SearchHost 251.9 MiB and CrossDeviceResume 69.9 MiB working sets before, neither in top 25 after. Console tasklist confirmed no SearchHost.exe running; taskbar Search absent and Run visible on native Looking Glass. No shell binaries or packages deleted. Per-user experimental `HKCU\Software\Microsoft\Windows\DWM\UseWindowFrameStagingBuffer=0` written for square outer window corners; undocumented workaround, visual corners still rounded in current login, sign-out/reboot validation pending. No DWM patch or resident helper. Stage2 script and reports in shared/nano11-tuning, original registry values in guest C:\ProgramData\Nano11\tuning-20261125\stage2-before.json and host reports/stage2-before.json. No sign-out or reboot forced; 6 GiB, 12 vCPUs, no CPU quota and pre-debloat checkpoint unchanged.

## Guest tuning and console display recovery (2026-11-25, pending acceptance)

After the earlier guard pause, resumed QEMU with unchanged 6 GiB/12 vCPUs and cleared the temporary CPU quota. Replacement bounded monitor d6551ec5035f4b03 uses sustained memory PSI/swap pressure or sustained heat, not a single low available-memory threshold. No permanent monitor or host service added.

Guest audit via loopback RDP and redirected shared directory completed. The initial guest audit measured 5.93 GiB usable, 2.99 GiB available and 138 processes in an RDP session, not a controlled idle baseline. User-authorized reversible tuning applied by elevated Tune-Optional.ps1: WSearch, SysMain, CDPSvc stopped and Disabled (verified both in RDP report and console Get-Service); DisableSearchBoxSuggestions=1, BingSearchEnabled=0, AppCaptureEnabled=0, GameDVR_Enabled=0, OneDriveSetup startup entry removed. No AppX/system package removal. SearchHost retained as a shell component. SearchboxTaskbarMode=0 verified by console registry query; taskbar still showed the box before Explorer refresh. Recovery checkpoint pre-debloat-20261125 remains intact. Script and before/after reports are in dockur-nano11/shared/nano11-tuning; before.json also saved at C:\ProgramData\Nano11\tuning-20261125. No controlled post-tuning RAM or CPU saving established.

During earlier troubleshooting the VirtIO recovery surface showed Run/Settings while IDD showed a different desktop. After disconnecting RDP and returning to the console, Windows Display Settings reported Show only on 2; WinForms Screen.AllScreens returned exactly DISPLAY2, Primary=True, logical 1280x800, and LGMP actual frame 1920x1200. Run and Settings visible on Looking Glass, recovery framebuffer black. No adapter removed or host scaling changed; console-only topology restored by session recovery, not a new persistent topology enforcement mechanism. Cold boot persistence and physical input acceptance still outstanding. Preserve recovery adapter and IDD configuration.

## Recovery and sole Windows backend (verified 2026-11-25)

The live `dockur-nano11/` directory was already missing before the user-requested Windows 10 retirement. Restored the November 5 backup into a new `storage/` directory at the original path, keeping the independent backup untouched. Job `790d9f8ca4ad4353` exited 0: all nine storage files compared byte-for-byte and both stopped QCOW2 copies passed `qemu-img check -q`. The recovery is the November 5 guest state, not later data from the absent original disk; `shared/` is recreated empty and original installation media is absent. Both remaining Windows 10 lab directories were removed; Atlas/X-Lite were already absent. Only the recovered Nano11 and its separate backup remain.

Live native launch succeeded with QEMU PID 352083, 6 GiB/12 vCPUs, transient `nano11-qemu.service`, Intel VF on vfio-pci, physical Intel PF on i915 and NVIDIA on nvidia. Looking Glass B7-829 received actual BGRA 1920x1200 video from Windows 11 Pro build 26200, LGMP input/clipboard and SPICE audio negotiation. The existing xremap, Sway and helper source/live files matched; xremap validation and headless Sway validation passed. Direct invocation of the Caps+Tab helper passed workspace 5 -> 2 -> 5 with fullscreen client focused. HMP `info mice` confirmed only the selected relative QEMU PS/2 Mouse. Existing capture-on-focus, release-keys-on-focus-loss and Right Ctrl escape settings remain unchanged. Physical Caps+Tab, actual mouse movement/clicks and sustained performance still require user acceptance. No new permanent service, host GPU rebind or Sway reload. Nano11 was left running for user testing.

## Current Windows controls (2026-11-25)

Caps+Tab starts Nano11 if stopped, reconnects a missing display, or toggles between Windows WS5 and previous Linux workspace; Alt+Shift+W opens the five-action management menu. Removed redundant Windows shortcuts Caps+Esc, Alt+W, Alt+Ctrl+Tab, Super+Alt+W, Super+Ctrl+5. Fish win and Right Ctrl capture are unchanged. Helper uses existing Nano11 launch through Sway IPC. Six isolated branch tests passed and live WS5 → WS2 → WS5 passed with QEMU PID unchanged. Actual stopped guest launch via new chord and physical key acceptance pending; no shutdown or restart performed.

## Historical Windows integration after retiring X-Lite (2026-11-10; shortcut details superseded)

Nano11 is the **sole installed and supported Windows desktop** behind Fish `win`, `rofi-windows`, `windows-backend`, workspace 5 and the **Caps+Tab / Alt+W** shared focus toggle. Caps+Esc opens/starts the guest; both toggles require it already running. The user explicitly removed the repeatedly freezing Windows 10 X-Lite VM and its dedicated QCOW2/ISO/TPM/EFI state on 2026-11-10 after preserving lessons in `docs/virtualization/windows/windows-vm-rebuild-guide.md`. Nano11 disks, its independent backup, Intel VF/NVIDIA host routing, native Looking Glass, QEMU start/stop and RDP fallback were not changed.

The version-neutral menu still shows Open, FPS/UPS guidance, Stop, Restart and Force Stop. Fish `win start|stop|status|logs|menu|here|reconnect|restart|rdp|force-stop` invokes Nano11; `win select 11` remains supported. `win 10` and selecting backend 10 fail explicitly rather than recreating the retired guest. The compatibility `windows-backend` helper returns selection 11 and reports active 11 or none. The common Sway keyboard shortcuts, xremap bindings and Right Ctrl capture behavior are preserved. Source/live checks and Sway reload verify the wiring without booting either VM.

## Looking Glass cursor alignment repair (2026-11-10, verified live hardware change)

The current Nano11 QEMU had **two mouse devices**: QEMU PS/2 Mouse (relative) plus a QEMU USB Tablet (absolute) on XHCI. Looking Glass B7 explicitly documents that virtual tablets interfere with guest-relative cursor capture and click positioning. Live QEMU monitor `info mice` initially showed the USB tablet selected, and `qom-list /machine/peripheral-anon` identified **`device[0] (child<usb-tablet>)`**, separate from the boot disk, TPM and graphics devices.

After confirming the exact QOM path and that the relative PS/2 mouse remained available, the tablet was removed from the **running VM** using HMP `device_del /machine/peripheral-anon/device[0]`. Subsequent `info mice` showed **only `* Mouse #2: QEMU PS/2 Mouse`**, `info usb` showed no tablet, and `info status` remained `running`. The guest QEMU PID 39649, 6 GiB RAM and 1920×1200 Looking Glass LGMP session were preserved; **no VM restart, Windows registry/device-manager edit or guest disk operation** was performed.

The chezmoi/live `nano11` launcher now omits `-device usb-tablet` but retains the XHCI controller for future USB devices and unchanged Looking Glass `input:rawMouse=no` and capture settings. Future boots will provide the relative PS/2 pointer without adding an absolute tablet. The device-state fix is **verified at the QEMU level**; human mouse movement/click alignment acceptance is still pending. Rollback, if actually needed, is to restore the original `-device usb-tablet` argument on a *future* clean VM start; do not reintroduce it to a running guest without reason.

## Nano11 6 GiB reboot acceptance and graceful shutdown timeout (2026-11-10)

The user's `win restart` waited for Windows ACPI shutdown beyond the original 120-second limit. QEMU eventually stopped, but the restart command did not relaunch it. After checking the existing unit, process and disk ownership, Nano11 was started once without forced poweroff. **Live QEMU PID 39649 advertises `-m 6G`**, with the unchanged 12-vCPU topology. Looking Glass received a real 1920x1200 BGRA frame and enabled LGMP input and clipboard. The exact cause of slow Windows shutdown is unverified.

Future `win restart` / `win stop` requests now allow **180 seconds instead of 120** for the same ACPI request, print progress every 30 seconds, and recheck guest exit at the timeout boundary. No-force-poweroff and lock safeguards are unchanged. The new timeout path has passed static validation, but **has not yet been retested with a subsequent guest shutdown**.

## Goal and why it changed

On-demand Windows desktop with the laptop's Intel virtual GPU and native Looking Glass, with **no Dockur container, Podman networking, Docker service, libvirt daemon or unattended container startup**. QEMU is a real KVM VM in a transient systemd **system** unit running as the unprivileged login user. The unit exists only while the guest runs. Sway and NVIDIA RTX 5050 remain on Linux. Do not detach the NVIDIA GPU.

Historical Dockur startup ran `vulkaninfo` on the Intel PF and produced confirmed i915 GPU hangs/context resets. The direct QEMU path uses **non-GL `virtio-vga` only for a fallback display**, avoids Vulkan discovery entirely, and uses Intel SR-IOV for Windows graphics acceleration. Native KVM/QEMU was already doing the virtualization inside Dockur; this migration removes the wrapper and helpers, not KVM itself. After the successful native recovery/Looking Glass tests, the obsolete Dockur container, its 708 MB image, the unused Alpine image, Podman and its orphaned dependency packages, and Podman's lingering rootless pause process/storage were all removed. No Docker/Podman runtime is installed or active.

## Current architecture

```text
ASUS TUF F16, CachyOS, Sway, NVIDIA AsusMuxDgpu
  NVIDIA RTX 5050 0000:01:00.0 -> Linux/Sway 1920x1200 165 Hz
  Intel PF 0000:00:02.0 -> host i915-sriov-dkms (no physical passthrough)
    VF 0000:00:02.1 -> vfio-pci, isolated IOMMU group (was 24 on 2026-11-05)
      |
      +-- ephemeral systemd-run nano11-qemu.service (User=login user)
          |-- qemu-system-x86_64 11.1.3 / KVM / q35 / 12 vCPU / 5 GiB (next launch)
          |-- original secure OVMF .rom + .vars + swtpm TPM2 state
          |-- existing VirtIO-SCSI qcow2, network NIC with stable MAC
          |-- non-GL virtio-vga recovery display (no Intel Vulkan probe)
          |-- Intel VF via vfio-pci,host=0000:00:02.1,rombar=0
          |-- 64 MiB /dev/kvmfr0 ivshmem-plain (Looking Glass LGMP)
          |-- localhost RDP 127.0.0.1:3389 (QEMU user-mode TCP/UDP forwarding)
          |-- SPICE unix:$XDG_RUNTIME_DIR/nano11-spice/spice.sock
          |-- SPICE audio; LGMP keyboard/mouse/clipboard
          +-- swtpm (runs only for VM lifetime)

Windows Nano11, installed Intel driver 32.0.101.7092, matching LG IDD B7-829
  Looking Glass IDD -> hardware Intel D3D -> KVMFR -> Linux LG client on Sway
```

The QEMU unit is launched using `sudo -n systemd-run --unit=nano11-qemu --collect --no-block` but with `User=$(id -un)`, `Group=$(id -gn)`, `SupplementaryGroups=video`, `LimitMEMLOCK=infinity`. Root initiates the transient unit; QEMU, TPM and user data remain owned by the ordinary user. This was necessary because Remote Desktop Commander's `desktop-commander.service` cgroup has `memory.max=1610612736` (1.5 GiB): a directly spawned QEMU inherited that cgroup and was twice killed by the kernel OOM killer. **Do not start QEMU inside that helper's cgroup.**

The transient unit is collected after exit; it is not enabled at boot. The launcher uses `flock` to serialize start/stop, verifies disk ownership and the actual QEMU process instead of trusting only a PID file, and asks Windows to shut down via an ACPI monitor event. A timeout does **not** forcibly kill Windows.

## Data and original Windows state

VM root is intentionally still at `/mnt/Games/VirtualMachines/dockur-nano11/`. **The folder name is historical, not a runtime Dockur dependency.** Renaming it adds risk and gains no disk space or CPU efficiency.

- `storage/data.qcow2`: original installed Windows 11 Pro/Nano11, 64 GiB virtual, ~14.4 GiB occupied when migrated, NTFS3-hosted.
- `storage/windows_secure.rom`: **existing OVMF firmware**, not replaced by host package firmware.
- `storage/windows_secure.vars`: **existing UEFI NVRAM**; must not regenerate.
- `storage/windows_secure.tpm`: **existing TPM2 state**; must not initialize anew.
- `storage/windows.mac`: original VirtIO NIC MAC `02:14:C5:52:40:35`, retained.
- `media/nano11-25h2.iso`: existing custom installation media; not required during normal direct QEMU boot.
- `shared/`: guest setup files/audit evidence. QEMU's direct launch does not expose Dockur's old SMB share; when required, use RDP's `/drive:shared` or add an explicitly reviewed sharing device. On 2026-11-05 the unused 900 MiB `intel-driver.img` and duplicate 745 MiB `gfx.exe` were deleted after confirming they were not attached to native QEMU. The original Intel 32.0.101.7092 driver installer is retained as `shared/gfx_win_101.7092.exe` (780,899,944 bytes, SHA256 `9643cc60a899ceadf65df2ec80c17cdb69daeb41cdb2c9ccde0d214a79f968f8`). The shared directory shrank from ~2.4 GiB to ~803 MiB; other audit evidence was retained.
- **Historical pre-migration snapshot copy (removed 2026-12-10):** `/mnt/Games/VirtualMachines/nano11-backup-20261105/` includes the QCOW2, OVMF, TPM, and metadata; at backup time QCOW2 SHA-256 matched source: `c93597842cc5ae60071a3ec433099e0d02195f2afa854bab32223b7b887b1385`. This is a separate copy **on the same physical Games partition**, not an off-machine disaster backup. Never run QEMU on both copies simultaneously with the same PCI VF.

The original Dockur launcher (including container creation arguments) is archived at:
`~/.local/state/nano11-direct-qemu-20261105/launcher-chezmoi-before`.
The original live launcher is `launcher-installed-before`; previous Podman/QEMU parameters and a Docker entrypoint copy are in the same directory. These local files are **not** a substitute for repository source or a disk backup.

## Commands and shortcuts

```sh
nano11 status             # QEMU PID and local endpoints, no start
nano11 start              # prepare Intel SR-IOV VF; start transient QEMU if needed
nano11 workspace          # start/reuse and present Looking Glass on Sway workspace 5
nano11 launch             # first actual LGMP frame required; RDP fallback
nano11 glass              # explicit Looking Glass diagnostic
nano11 rdp                # loopback RDP recovery (FreeRDP)
nano11 open               # alias for RDP recovery; NOT a Dockur web page
nano11 here               # move existing Windows surface to focused workspace
nano11 logs               # tail native ~/.local/state/nano11/qemu.log
nano11 stop               # ACPI Windows shutdown; no unconditional SIGKILL
nano11 restart            # graceful stop, then start
```

Caps+Tab starts, reconnects or toggles Nano11; Alt+Shift+W opens its five-action management menu. These are the only Windows keyboard shortcuts.

- `dot_local/bin/executable_nano11` -> `~/.local/bin/nano11`
- `dot_local/bin/executable_rofi-windows` -> `~/.local/bin/rofi-windows`
- `dot_config/fish/functions/nano11.fish` -> `~/.config/fish/functions/nano11.fish`
- `dot_local/share/applications/nano11.desktop` -> user desktop entry
- existing Sway rules and keybindings in `dot_config/sway/config.d/`
- `run_onchange_linux-35-setup-looking-glass-kvmfr.sh.tmpl` (KVMFR module and udev)
- `dot_local/share/nano11/Configure-Guest.ps1` for Windows guest IDD

The generic `looking-glass` client and system-wide `looking-glass` Arch build are not automatically interchangeable with the **matched** `~/.local/bin/looking-glass-client-idd` client. Do not upgrade one side independently.

## Verified acceptance, 2026-11-05

1. Original Dockur VM was cold-started just long enough to capture its **actual** `qemu-system-x86_64` argument array, then shut down via guest ACPI. Before migration its localhost RDP handshake worked.
2. Stopped disk backup completed; SHA-256 of both QCOW2 copies matched. `qemu-img check -q -f qcow2` reported no corruption after the native run.
3. Native QEMU 11.1.3, minimal SPICE/virtio modules, OVMF and `swtpm` installed from distro repositories. Missing Arch package `qemu-hw-display-virtio-gpu` made `virtio-vga` crash: diskless `-S` test reproduced SIGSEGV; adding the core module made the same test survive until deliberate timeout. No hardware defect was inferred.
4. Direct native QEMU successfully booted Windows and answered RDP's TPKT/X.224 handshake on **127.0.0.1:3389**. TCP port **8006 no longer exists**. SPICE socket is active; Podman had no running containers.
5. A 2026-11-05 non-capturing, non-fullscreen Looking Glass smoke test received **actual** `main_frameThread | Format: FRAME_TYPE_BGRA 1920x1200` video, plus `Using Input: LGMP`, `Using Clipboard: LGMP` and `Using Audio: SPICE`. Audio/device/clipboard channels negotiated, but guest typing, bidirectional transfer and audible playback were **not** retested in this migration. Prior audit documented those in the Dockur baseline.
6. Repeated `nano11 start` reused the existing PID; a `nano11 stop` shut Windows down cleanly in ~5 seconds; systemd transient unit disappeared and original disk was released. An additional launch from the installed launcher was verified, with no Podman runtime.
7. No post-native-start Intel PF `vulkaninfo` GPU hang appeared in the checked journal period. This does not establish long-term i915 stability or 165 UPS performance.
8. After **fully uninstalling Podman**, its 10 dependencies, the unused QEMU EGL/GL plugin packages, and clearing rootless Podman metadata, `nano11 stop` shut Windows down cleanly, and a fresh `nano11 start` booted it as native QEMU PID 122683. Guest RDP X.224 answered, actual `FRAME_TYPE_BGRA 1920x1200` Looking Glass video arrived, and input/clipboard LGMP plus SPICE audio connected. Native QEMU remained running with its VF on `vfio-pci`. No Docker container or pause process was required.

Historical validated guest driver/IDD details still live in [dockur-windows.md](../../archive/virtualization/dockur-windows.md), but its Podman container instructions are **obsolete for current operations**.

## Fault recovery (inspect, do not blindly rebuild)

```sh
nano11 status
sudo systemctl status nano11-qemu.service --no-pager
sudo journalctl -u nano11-qemu.service --no-pager -n 100
tail -100 ~/.local/state/nano11/qemu.log
stat /mnt/Games/VirtualMachines/dockur-nano11/storage/data.qcow2
lspci -nnk -s 00:02.0 -s 00:02.1
ls -l /dev/kvm /dev/kvmfr0 /dev/vfio/vfio
ls -l "$XDG_RUNTIME_DIR"/nano11-spice/spice.sock
ss -lntp | grep 3389
```

- If `nano11 start` reports Intel VF missing: verify `/sys/bus/pci/devices/0000:00:02.0/sriov_numvfs`, patch/module compatibility, vfio driver binding, and the entire VF IOMMU group. Never bind the Intel PF or NVIDIA host GPU to vfio.
- If `nano11 start` reports missing KVMFR: check the managed hook and the actual **64 MiB** allocation before restarting; **32 MiB breaks the 1920x1200 IDD mode**.
- If the VM is running but no LGMP frame arrives: try `nano11 rdp`, check Windows Intel driver error Code 0, IDD monitor/session/indirect-copy settings, and the matching B7-829 client/IDD. The launcher falls back only after its first-frame readiness window.
- If QEMU fails initializing `virtio-vga`: verify both `qemu-hw-display-virtio-vga` and `qemu-hw-display-virtio-gpu`; a missing core plugin caused SIGSEGV in this exact migration. Check `coredumpctl` before modifying other devices.
- If QEMU disappears early with cgroup OOM logs: do not launch it from `desktop-commander.service`; the native launcher uses a transient systemd system unit. Diagnose host memory exhaustion separately.
- If the RDP port fails: check QEMU user-mode `hostfwd` (TCP and UDP 3389 bound to **127.0.0.1 only**), guest RDP service, and Windows firewall. No Dockur `passt` or web forwarding exists.
- If Windows reports BitLocker/TPM recovery: verify the **original** matching `.rom`, `.vars` and `.tpm` state. Do not create new Windows machine identity or clear TPM.
- Never expose unauthenticated/blank-password guest RDP to a public or LAN IP.

## Rollback and destructive operations

Before changing the VM state, use `nano11 stop`; verify no process holds `data.qcow2`. To revert a **configuration** change, restore the saved source launcher then restore its live copy, but note that the old launcher needs Podman and its Dockur image reinstalled. Restoring the old source alone after Podman removal will not start Windows. The direct launcher is the current supported baseline.

If Windows state is corrupt, restore `data.qcow2`, `windows_secure.rom`, `windows_secure.vars`, `windows_secure.tpm` **together** from a consistent stopped backup. The November 5 full backup was removed on 2026-12-10 and is unavailable for routine cleanup. Always verify a complete backup and check `qemu-img check` when the image is stopped.

No automatic boot service, NVIDIA handoff, libvirt network, Docker daemon, or background Podman process is installed solely for Nano11. The obsolete Podman container and images were removed **after** native VM boot/Looking Glass validation. All bind-mounted `storage/`, `media/`, and necessary `shared/` files were preserved. The historical Dockur root directory name remains to avoid unnecessary filesystem churn.

## Current limitations

- Native recovery is RDP-based; Dockur's browser/noVNC UI is gone. A separate lightweight QEMU VNC socket could be added if RDP and Windows both fail, but it has not been implemented.
- Disk is on NTFS3 mounted at `/mnt/Games`; preserve `cache=none,aio=native` unless verified otherwise.
- This migration does not modify Windows services, apps, telemetry, or power tuning, and does not independently measure sustained guest 165 UPS, input latency, or audible audio quality.
- `qemu-system-x86_64` is running as a regular user under a systemd transient **system** unit, rather than a root VM process or a persistent systemd service. Restart verification after a full host reboot remains outstanding.

**Launcher label:** The existing `nano11.desktop` entry is displayed as **Windows** in Alt+Space, not Windows (Nano11). Only its Name field changed; desktop ID, icon, Exec, menu logic and VM configuration are unchanged.

**Alt+Space Windows actions (2026-11-30):** Added separate visible desktop entries `nano11-start.desktop` (Start Windows, `nano11 launch`) and `nano11-stop.desktop` (Stop Windows, `nano11 stop`). They use the existing guarded launcher and graceful shutdown, respectively. The main Windows entry, its icon, Fuzzel UI and existing Windows control submenu are unchanged. Desktop-file validation, Gio discovery and source/live parity passed. No VM action executed for validation.

**Veyl Windows development access (2026-12-06):** See [Nano11 Veyl SSH and recovery runbook](nano11-veyl-ssh-runbook.md) for the verified standard-user SSH configuration, temporary loopback forward, teardown, and offline checkpoint preparation. No VM restart or live snapshot was performed.


**Veyl Stage 2 stopped recovery (2026-12-06):** Clean ACPI shutdown, complete nine-file QCOW2/UEFI/TPM checkpoint and source/copy image checks passed. Original VM restarted with identical launch arguments and unchanged i915/vfio-pci/nvidia bindings; actual 1920x1200 Looking Glass frames restored. Restricted non-admin SSH resumed by starting existing Manual sshd and restoring temporary loopback mapping. See [Veyl SSH/recovery runbook](nano11-veyl-ssh-runbook.md) for exact checkpoint, hashes and job evidence. No launcher, GPU or startup configuration changes.
