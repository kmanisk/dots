# Isolated Atlas 21H2 Baseline VM

> Historical evidence, archived 2026-11-27. Do not use as current configuration or execute old recovery commands without re-verification.

**RETIRED / HISTORICAL (2026-11-25):** Atlas and its A/B clone directories are absent from the live Games mount. The user retired all Windows 10 VMs; do not recreate or launch Atlas as part of normal Windows operation. The following measurements and commands are historical evidence only.

Status: 2026-11-12. This separate Windows 10 Pro 21H2 experiment passed its VGA-only, VFIO-only and post-Intel-driver 60-minute idle tests, and an explicit Intel D3D11 GPU render/readback check. Looking Glass B7-829 IDD briefly produced 1920x1080 and 1920x1200 video frames, but a later client run lost the frame source with guest D3D12 error 0x887A0005 and approximately five host CPU cores in use. Atlas was safely paused then shut down normally; Looking Glass stability is **NOT accepted**. The unofficial modified ISO remains offline, unsupported, separate from Nano11 and unsuitable for exposure to network or host shares.

## Verified installation source and boundaries

- Source: `~/Downloads/Atlas_v0.5.2_21H2.iso`, 1,686,241,280 bytes, UDF volume `Atlas`, stamped 2022-08-15. Its `sources/install.esd` has **one image**: Windows 10 Pro, x86-64, version **10.0.19044.1889** (21H2). Metadata preserved at `/mnt/Games/VirtualMachines/atlas-21h2-baseline/inspection/wiminfo.txt`, ISO SHA-256 at `source-iso.sha256`.
- Dedicated storage: `/mnt/Games/VirtualMachines/atlas-21h2-baseline/storage/system.qcow2`, new 64 GiB virtual QCOW2; no backing file, no references to Nano11. Independent OVMF variables `storage/OVMF_VARS.fd`. System disk is the **only writable guest disk**.
- Initial **VGA-only baseline** topology: KVM/q35 with OVMF, **6 vCPUs / 4 GiB RAM**, SATA AHCI boot disk and installer CD-ROM, vanilla VGA through loopback-only VNC `127.0.0.1:5908`, relative/PS2 input, no guest NIC, VFIO, KVMFR, Looking Glass, TPM, shares or guest agents. The later opt-in `start-vfio` and `start-lg` modes add only their explicitly selected experimental devices. No VM autostart service.
- A separate **read-only** FAT12 floppy `inspection/answer-floppy-v2.img` holds an unattended Windows setup file. It is **only for a new blank test VM**: target Disk 0, EFI 100 MiB + MSR 16 MiB + primary Windows partition. **Never attach it to any existing VM or physical Windows disk.** Source ISO's unattended configuration contained an empty ProductKey and initially blocked setup. The corrected external answer file supplies Microsoft's generic Windows 10 Pro **installation-only** key; it does not activate Windows or provide a license.
- The answer file creates a temporary local administrative `AtlasTest` account with **no password** to avoid blocking offline OOBE, for this disconnected test only. Set a strong password before enabling any networking. Do not add a bridged NIC or host folder to this unverified image.

## Commands and lifecycle

The managed launcher is `~/.local/bin/atlas-lab` (chezmoi: `dot_local/bin/executable_atlas-lab`).

```sh
atlas-lab status                 # read-only current QEMU state
atlas-lab viewer                 # optional local TigerVNC window, 127.0.0.1:5908
atlas-lab monitor 'info status'  # HMP status
atlas-lab start                  # only when Nano11 is stopped
atlas-lab stop                   # bounded ACPI request; no force poweroff
atlas-lab pause                  # thermal emergency: pause vCPUs, preserve RAM/disk
atlas-lab resume                 # resume a verified paused guest
```

`start` uses a **transient systemd system unit** (`atlas-21h2-qemu.service`) running as the regular user rather than inheriting Desktop Commander's memory-limited cgroup. It checks Nano11 is stopped, checks its own disk isn't in use and reserves only loopback VNC port 5908. No system service is enabled at boot. The dedicated user-monitor unit is also transient; it is not a new resident daemon.

When Windows Setup shows **“Press any key to boot from CD or DVD”**, send a return key promptly using `atlas-lab monitor 'sendkey ret'` (or use the VNC viewer). Once Windows is installed, **do not press that key during subsequent guest restarts** or the installer will start again. Let the UEFI firmware boot the new Windows disk instead.

### Installation evidence

The first boot got stuck at the UEFI CD key prompt and was recovered with QEMU monitor boot keys. Windows Setup then rejected the ISO's empty product key; an external answer-floppy v2 supplied a generic installation key. After retrying only the **blank experimental VM**, a live QEMU screenshot showed Windows Setup **Installing Windows / Copying Windows files (0%)**, and the blank disk had grown from 196 KiB to 93 MiB. This was initial setup-phase evidence only; subsequent verified desktop, clean-shutdown and idle tests are detailed below. Activation remains unverified.

## Verified desktop and transition to idle monitoring (2026-11-10)

After Windows Setup wrote approximately 5 GiB, Windows OOBE completed offline, with region US and US keyboard and no secondary layout; the temporary `AtlasTest` account successfully entered the desktop. Atlas's first-login commands and a further boot transition finished, and a later screenshot showed the Atlas logo desktop and taskbar without command windows. This is a **confirmed desktop boot**, not validation of all Windows features or security.

The setup-phase watchdog recorded **32 samples** over 8 minutes, with a maximum measured QEMU load of **2.78 host CPU cores** and maximum package temperature **83°C**, and **no safety-trigger events**. At the last recorded sample it showed 0.812 cores and 65°C. These measurements include installation/first-login workload and are **not an idle benchmark**.

A new tracked one-off user systemd unit `atlas21h2-idle-20261110.service` starts a 60-minute idle monitor after an additional settling interval. The status and time-stamped CPU/thermal JSONL results are under `monitor/latest-idle.status.json`. **Do not declare an idle pass until this job completes with a full time window and no safety pause.** No GPU passthrough, guest networking, Looking Glass or other VM changes have been made.

## Installation safety monitoring and idle tests

Managed monitor: `~/.local/bin/atlas-monitor` (source `dot_local/bin/executable_atlas-monitor`). Its `install` mode samples QEMU host CPU-core consumption, package temperature and RSS at 15-second intervals for up to 90 minutes, writing JSONL and a rolling summary to `monitor/`. It pauses only **the verified experiment's QEMU** if CPU use >=5.5 logical cores, or package temperature >=95°C, for two successive samples. It never stops Nano11, resets the guest or changes the disk.

The **idle test must not be declared passed while the installer or OOBE is still running**. After the Windows desktop is visibly reached, perform a new 60-minute interval, without interacting with the guest:

```sh
systemd-run --user --unit=atlas21h2-idle-YYYYMMDD --collect --no-block \
  /home/onyx/.local/bin/atlas-monitor idle 3600
```

The `idle` monitor has stricter sustained-CPU threshold (>=3 host cores for two samples) and the same 95°C thermal pause. Inspect `monitor/latest-idle.status.json` and its per-sample JSONL. Check host QEMU core usage against Windows Task Manager CPU, responsiveness, and any Windows event-log issues. The OS should complete a **60-minute stable idle test**, a clean ACPI shutdown, and a second cold boot before adding other devices. The exact HMP `info status`, QEMU PID, thermal peaks and complete time window must be recorded.

Only after a successful basic VM test should Intel SR-IOV VFIO, Looking Glass IDD, or GPU drivers be explored, **one at a time**, based on `docs/virtualization/windows/windows-vm-rebuild-guide.md`. Do not promote this image to `win`/Alt+W or replace Nano11 without explicit user direction.

## Baseline acceptance and Intel VFIO A/B experiment (2026-11-11)

The VGA-only 60-minute idle run completed 240 samples with mean 0.155 host cores, maximum 0.33 host cores, peak CPU package 82 C and no safety pause. A bounded ACPI shutdown succeeded (atlas21h2-acpi-check-20261111.service, exit 0). Offline qemu-img check found no errors. The recovery snapshot atlas-clean-20261111 was created while stopped and is paired with snapshots/atlas-clean-20261111-OVMF_VARS.fd. A cold boot to the real Windows desktop succeeded with new QEMU PID 215870, followed by a second successful clean ACPI stop.

The Intel VFIO stage uses explicit opt-in atlas-lab start-vfio. Intel host PF 0000:00:02.0 remains on i915; independent VF 0000:00:02.1 is already vfio-pci in exclusive IOMMU group 24. The launcher verifies the host assignment and does not rebind any GPU. Windows booted with VF assignment in QEMU PID 217454, and the VNC desktop was visible. The ordinary atlas-lab start path remains VGA-only.

The standalone VFIO-only 60-minute monitor `atlas21h2-vfio-idle-20261111.service` completed 240 samples on PID 217454 with average 0.182 host cores, peak 0.27 cores, peak package temperature 89 C, `time_window_complete`, and no safety pauses (exit 0). The monitor's original sample record is `monitor/atlas-idle-20261111-010827.jsonl`; `latest-idle.status.json` now tracks the newer post-driver test. VFIO-only stability was proven *before* Intel driver installation. No Looking Glass, guest NIC or host shares were added. Nano11 was not modified. Restoring the pre-driver recovery snapshot requires separate authorization and coordination with its matching OVMF variables.

## Offline Intel graphics driver and post-driver cold boot (2026-11-11)

- With Intel VFIO attached, Windows Device Manager initially showed `Microsoft Basic Display Adapter` and a yellow-warning `Video Controller`. QEMU identified the assigned PCI function as `8086:a78b`. Intel PF `0000:00:02.0` stayed on host `i915`; the separate VF `0000:00:02.1` stayed on `vfio-pci`; NVIDIA/Sway was unaffected.
- The pre-existing Intel `gfx_win_101.7092.exe` package was read from the Nano11 shared tools directory **without modifying Nano11**. A read-only optical ISO under `tools/intel-101.7092.iso` replaced only Atlas's removable `winiso` CD media through QEMU HMP. Intel's GUI installer exited with code 10, complaining of missing digital signatures for bundled software extras. No signature enforcement was disabled.
- The same installer archive contains `Graphics/iigd_dch.inf` matching `PCI\VEN_8086&DEV_A78B`, referencing `CatalogFile=igdlh.cat`. Its `Graphics` subtree was repackaged as a read-only ISO `tools/intel-101.7092-inf.iso`, SHA-256 recorded alongside it. Windows executed `pnputil /add-driver D:\graphics\iigd_dch.inf /install`, reporting one driver package added and installed for the Intel VF. No extra writable disk, network or shared directory was introduced.
- Device Manager then showed **Intel(R) UHD Graphics** with `This device is working properly`; its Driver tab showed Intel 32.0.101.7092, dated 2026-09-03, signed by Microsoft Windows Hardware Compatibility Publisher. DxDiag's **Render** tab reported a render-only Intel GPU, WDDM 2.7, Direct3D DDI 12, feature levels up to 12_1, Direct3D/DirectDraw/AGP acceleration enabled, and `No problems found`. The regular VGA adapter still owns the VNC desktop. A *real* 3D workload/frame rendering test is not yet complete.
- Windows responded to a single normal ACPI shutdown after the installation. With QEMU stopped and no disk writer, offline `qemu-img check -q` on `storage/system.qcow2` exited **0**. The original `atlas-clean-20261111` recovery snapshot and paired OVMF variables were preserved; this is a **pre-driver** checkpoint, not a snapshot of the new state.
- A subsequent `atlas-lab start-vfio` cold boot succeeded on QEMU PID **289373**. A new DxDiag Render-tab check confirmed Intel 32.0.101.7092, WDDM 2.7, Direct3D acceleration enabled, and no reported problems after reboot. The ordinary launcher remains unchanged and still defaults to VGA-only; the temporary HMP optical swap does not persist across VM starts.
- **PASSED:** The separate Intel post-driver 60-minute idle run `atlas21h2-postdriver-idle-20261111.service` completed 240/240 samples with `time_window_complete`, mean 0.186 QEMU host CPU cores, peak 0.25 cores, peak CPU package 82 C, zero safety pauses, monitor exit 0. Sample file `monitor/atlas-idle-20261111-025652.jsonl`. An explicit signed-Intel-D3D11 probe subsequently executed 30 GPU render-target clears and successful readback RGBA `(64,128,191,255)` using PCI `8086:A78B`. Both successes **predate** the Looking Glass IDD regression.

## Looking Glass B7-829 IDD experiment and failure (2026-11-12)

- After a clean pre-IDD guest shutdown, `qemu-img check -q` passed and the dedicated partial QCOW2 checkpoint `atlas-intel-d3d11-clean-20261111` plus matching SHA256-verified OVMF vars backup were created. The earlier `atlas-clean-20261111` recovery checkpoint remains. **Neither checkpoint has been restored**; recovery requires separate user authorization and matching EFI vars.
- After the next Linux boot, Intel SR-IOV had reverted to zero VFs. The existing single VF `0000:00:02.1` was recreated and bound on demand to `vfio-pci` in isolated group 24, leaving physical Intel PF `0000:00:02.0` on host `i915` and NVIDIA/Sway untouched. Opt-in `atlas-lab start-lg` uses 64 MiB `/dev/kvmfr0` and `ivshmem-plain` with the 4 GiB/6-vCPU disconnected Windows VM. No guest networking, SPICE, host shares or legacy Windows Looking Glass Host service were added.
- Read-only offline examination of the **stopped** guest QCOW2 via temporary `qemu-nbd --read-only`/NTFS3 `ro` confirmed HostFission-signed Looking Glass IDD B7-829 installed, including helper and input driver. Guest IDD logs showed monitor creation, Direct3D11 feature level `0xb100`, D3D12 frame capture and console-session helper initialization. The temporary NBD and mount were disconnected afterward.
- Initial bounded Looking Glass client smoke test received real BGRA **1920x1080** video (`logs/atlas-lg-smoke-20261112.log`). Windows executed the read-only-media script `configure-60hz.ps1`, exporting old IDD settings to `C:\ProgramData\AtlasLab\idd-before-20261112-121548.reg`, then configuring `DefaultRefresh=60`, `Modes=1920x1200@60*`, `ExclusiveMonitor=1`, `ForceFullDirectCopy=0` and `ForceIndirectCopy=1`. Following ACPI shutdown and cold boot, a second bounded Linux-client test received **1920x1200 BGRA** video with LGMP input/clipboard (`logs/atlas-lg-smoke-60hz-20261112.log`). Despite the 60 Hz request, an IDD log recorded client frame-timing ownership at **165.004 Hz**; the *actual* delivered frame rate was not independently verified.
- **REGRESSION:** A third bounded client invocation logged `The transport source is not available`, with **no first frame** (`logs/atlas-glass-launcher-smoke-20261112.log`). QEMU consumption reached approximately **4.995 host logical CPU cores** compared with a mean 0.186 cores in the clean post-Intel-driver baseline. The stopped guest IDD log at `C:\ProgramData\Looking Glass (IDD)\looking-glass-idd.txt` records an error on **2026-11-12 06:53:39 UTC**: D3D12 Copy-queue `0x887A0005` (`DXGI_ERROR_DEVICE_REMOVED`, GPU instance suspended), failed frame submission and swap-chain reconstruction. No corresponding host i915/NVIDIA kernel fault appeared in the checked interval. The root cause, including any contribution from 165.004 Hz scheduling, is **unproven**.
- The verified Atlas QEMU PID **50168** (disk and IVSHMEM ownership checked) was immediately paused through HMP. Instantaneous CPU dropped to **0.04 host cores**. A single tracked bounded ACPI shutdown job `atlas21h2-lg-regression-shutdown-20261112.service` resumed only Atlas and confirmed clean shutdown (exit **0**) in about two seconds (`logs/atlas-lg-regression-shutdown-20261112.log` and `.exit` record). No forced reset, disk restore, Nano11 modification, host Intel PF rebinding or NVIDIA handoff occurred. The stopped QCOW2 passed `qemu-img check -q`, both snapshots remained intact, and `system-residency-audit` reported zero findings.
- **Current hold:** Looking Glass is not stability-accepted. Atlas is stopped, with Nano11 remaining the regular Windows backend. The experimental `atlas-lab glass` wrapper was removed from chezmoi source after its failed smoke run; source/live launcher still match. Avoid blindly repeating failed tests, enabling guest networking, installing legacy LG Host service or promoting Atlas. Future work requires a concrete DXGI device-removal hypothesis, bounded monitor and sustained 30-60 minute LGMP-source test.
## Independent IDD and Atlas timer A/B clone (verified 2026-11-13)

The original Atlas and Nano11 VMs were not modified. A separate standalone clone was created at `/mnt/Games/VirtualMachines/atlas-21h2-ab-20261113/`, with independent 64 GiB QCOW2, OVMF variables, runtime `atlas-21h2-ab`, transient unit `atlas-21h2-ab-qemu.service`, clone-only launcher `tools/atlas-ab`, VNC `127.0.0.1:5909`, and clone-scoped `tools/atlas-ab-watchdog.py`. It uses the same isolated Intel VF and 64 MiB KVMFR only on demand, with no guest networking or autostart. The host Intel PF stayed on `i915`, VF on `vfio-pci` and NVIDIA with Sway.

**Windows device identity was established first:** `Looking Glass Indirect Display Device`, class Display, `ROOT\DISPLAY\0000` (not the separate `Looking Glass` HIDClass device `ROOT\HIDCLASS\0000`). The clone-only exact PnP disable was confirmed in `inspection/ab-idd-exact-disable-20261113-005344.txt`, and its disabled status was confirmed across a cold boot in `inspection/ab-idd-coldboot-status-20261113-005827.txt`. Both reports are under the clone directory.

| Clone configuration (no Linux LG viewer) | QEMU host-core mean after first 90 s | Test-window peak CPU | Peak CPU package | Guard / disk |
| --- | ---: | ---: | ---: | --- |
| IDD enabled; Atlas `useplatformtick=Yes`, `disabledynamictick=Yes` | **1.173** | 2.867 cores (startup) | 75 C | 180 s pass, clean ACPI and QCOW2 |
| IDD disabled live, same BCD flags (stable post-toggle) | **0.221** | 3.096 cores (pre-toggle startup) | 81 C | 180 s pass, clean ACPI and QCOW2 |
| IDD disabled after cold boot, same BCD flags | **0.217** | 2.958 cores (startup) | 74 C | 180 s pass, clean ACPI and QCOW2 |
| IDD enabled, only `useplatformtick` removed, `disabledynamictick=Yes` | **1.090** | 3.190 cores (startup) | 77 C | 180 s pass, clean ACPI and QCOW2 |
| IDD enabled, only `disabledynamictick` removed, `useplatformtick=Yes` | **1.147** | 3.000 cores (startup) | 83 C | 180 s pass, clean ACPI and QCOW2 |

**Conclusion:** Enabling the Windows Looking Glass IDD is the reproducible trigger for excessive guest idle CPU usage. Disabling just `ROOT\DISPLAY\0000` restored near the historical pre-IDD 0.186-core idle behavior **without altering the two Atlas BCD timer flags**. Removing either flag individually while leaving IDD enabled did not resolve the overhead. This does not yet identify the specific IDD scheduling, D3D12 or Intel-VF driver mechanism, nor prove sustained stable Looking Glass video capture. `ForceIndirectCopy=0` was separately rejected after a ~5-core spike. Do not apply timer or driver changes to the original Atlas as a speculative fix.

Clone-only rollback points (internal QCOW2 snapshots) are `ab-idd-on-prechange-20261113`, `ab-idd-off-coldboot-20261113`, `ab-tick-off-20261113`, and `ab-dyn-off-20261113`, each with its corresponding SHA256-checked OVMF variables under `snapshots/`. The clone was left **stopped at the earlier verified IDD-disabled checkpoint** for a low-idle fallback; the original Atlas was stopped with its prior snapshots intact. Clone test logs and complete A/B report: `inspection/atlas-ab-findings-20261113.md` under the clone directory. No changes to regular `win`/Nano11, Sway, xremap, host GPU binding, permanent services, host package state, commits or pushes.

**Next gate:** Diagnose IDD's background frame/present scheduling or Intel VF/D3D12 behavior using the existing saved guest IDD logs and scoped guest DPC/ISR plus authorized KVM-exit tracing; otherwise A/B a supported guest/IDD version on another clone. The low-CPU IDD-disabled clone can use QEMU VGA/VNC, **not** Looking Glass. Do not promote it as a working Looking Glass solution.
## Continuation preflight (2026-11-13; runtime work blocked by connector authorization)

Local Coder freshly verified original Atlas, Nano11 and the independent clone stopped; clone watchdog PF/VF/NVIDIA preflight passed, stopped clone QCOW2 integrity passed, and IDD-on/IDD-off OVMF checkpoint checksums passed. No confirmed A/B experiments were repeated and no VM state changed. Privileged clone launch/read-only extraction and optional scoped tracing approval was requested before proceeding, as required by the current task. Host profiling executables perf/kvm_stat/trace-cmd/bpftrace are absent; no packages were installed. The user subsequently explicitly approved sudo, but Local Coder rejected the minimal privileged probe before execution with SECURITY_PRIVILEGED_COMMAND_REQUIRED (managed mode requires an authorization token). Its connected schema lacks auth_token and no token-grant tool is exposed despite agent_status reporting open access. This connector mismatch now blocks runtime work. No connector security policy was changed or bypassed.

Installed client embeds B7-829-cdba29f2; selected matching upstream source and its hash manifest were retained under the clone's inspection directory. Historical guest evidence records **1919x1173@60**, so the requested **1920x1200@60** remains a live verification gate. Client timing-owner rate 165.004 Hz matches the fresh host output but is not measured guest capture cadence. Source review does not establish a CPU culprit or a supported capture-rate cap; no registry/timer/driver workaround was applied.

The requested stock LTSC ISO exists and freshly matches both supplied SHA256/MD5 values. SHA256 also matches the independent HeiDoc Microsoft-media catalog; authenticated original Microsoft hash metadata was not retrieved. No stock VM was created. Full evidence, provenance limits and pending runtime steps: clone `inspection/atlas-idd-continuation-preflight-20261113.md`. Clone remains stopped at the IDD-disabled fallback; **no low-CPU Looking Glass fix accepted**.

## Recovery and verification

- Pause with `atlas-lab pause` if CPU/thermal spikes recur, preserving guest state. Do not force reset a Windows installation in progress unless confirmed unrecoverable.
- VM logs: `/mnt/Games/VirtualMachines/atlas-21h2-baseline/logs/qemu.log` and `sudo journalctl -u atlas-21h2-qemu.service`.
- Safety-monitor status: `/mnt/Games/VirtualMachines/atlas-21h2-baseline/monitor/latest-install.status.json`.
- The **user's existing Nano11 disk, backup, setup and xremap shortcuts are unaffected**.
- The guest is intentionally **offline and isolated**. A no-password test admin account is not appropriate for a network-connected machine.
- On clean guest shutdown (not while running), run `qemu-img check -q /mnt/Games/VirtualMachines/atlas-21h2-baseline/storage/system.qcow2` and record its exit status before treating disk integrity as verified.
