# Minimal ASUS GPU Mode Switcher

~/.local/bin/gpu-switch is a small on-demand front-end to the installed
ASUS `asusctl` deferred firmware queue. `supergfxctl -g` remains a
**read-only diagnostic**, never the mode setter: installed `supergfxctl 5.2.7`
still contains a reference to the obsolete
`/sys/devices/platform/asus-nb-wmi/gpu_mux_mode` path. The live kernel
exposes `/sys/class/firmware-attributes/asus-armoury/attributes/*` instead.

Direct CLI commands **queue** changed firmware attributes, then require a
manual reboot. The interactive menu queues them, verifies readback and ASUS
shutdown handler readiness, records an on-disk request receipt, and calls
`systemctl reboot`. It never kills Sway, stops QEMU, detaches PCI devices,
or runs in the background. The existing `gpu` shortcut to `gpu-mode` is
untouched. **A successful queued request is not proof of an applied switch.**

**Deployed phase 08 source consolidation:** the legacy `gpu-mode` wrapper
delegates status, plans and mode requests to `gpu-switch`, eliminating the
obsolete setter. The old standalone `gpu-mode reboot` command refuses an
unguarded reboot. Use the guarded menu or normal power controls after
checking pending state. Both command paths remain stable; the actual
firmware transaction is unchanged. Live status, plan and legacy reboot
refusal passed. No firmware mutation or reboot tested.
See [script consolidation](../../system/desktop/script-consolidation.md).

## Commands

    gpu-switch          # keyboard list, defaults to menu
    gpu-switch menu     # same keyboard list
    gpu-switch status
    gpu-switch plan dgpu
    gpu-switch dgpu
    gpu-switch hybrid
    gpu-switch igpu

In the interactive fzf menu, use **J/K**, **Tab/Shift-Tab**, or the arrow
keys to move. **Enter** requests the selected mode and a reboot, **Esc**
cancels. Save all work before pressing Enter. Menu navigation does not
modify firmware.

`gpu-switch` now performs these checks in order:

1. Reject active QEMU, Intel SR-IOV VFs, or any `vfio-pci`-bound device.
2. Require active `asusd.service` and `asus-shutdown.service`, and a
   shutdown-handler stop timeout of at least 45 seconds.
3. Read both actual firmware attributes and their ASUS D-Bus
   `QueuedGpuValue` values. Refuse conflicting queued changes.
4. **Skip writes for attributes already at the target**; ASUS firmware may
   reject redundant no-op writes and abort the shutdown queue. Queue only
   actual changes through `asusctl armoury set`, then verify each pending
   value through D-Bus.
5. On interactive-menu selection only, record the requested mode and current
   boot ID in `~/.local/state/gpu-switch/last-request`, then request a
   reboot. This is a receipt, not a guarantee of firmware success.

Direct CLI commands (`gpu-switch dgpu|hybrid|igpu`) queue the target after
confirmation but **do not reboot**. An explicit `--yes` permits intentional
noninteractive staging only; safety checks remain active. At the next boot,
run `gpu-switch status`. The script compares actual MUX firmware, the
connected display GPU, manager mode, and any receipt from an earlier boot,
**explicitly reporting `FAILED GPU SWITCH`** if the hardware remained
in the wrong mode. It does not silently claim success.

Because ASUS applies queued attributes during shutdown, changing them
can still fail due to a device/firmware error; pending readback plus
post-reboot verification are both necessary.

## What each GPU mode actually does

**Hybrid does not run Sway on NVIDIA on this machine.** The Sway launcher
(`~/.local/bin/sway-run`) deliberately pins its Wayland compositor to Intel
when the mode is Hybrid or Integrated. Hybrid keeps NVIDIA available for
explicit PRIME render offloading; it is not the same as using NVIDIA to drive
the internal panel.

| Feature | dGPU / AsusMuxDgpu | Hybrid | iGPU / Integrated / Eco |
| --- | --- | --- | --- |
| `gpu_mux_mode` / `dgpu_disable` | `0 / 0` | `1 / 0` | `1 / 1` |
| Sway compositor | **NVIDIA** | Intel | Intel |
| Internal display scanout | **NVIDIA** | Intel | Intel |
| Gaming on NVIDIA | **Direct, normal host GPU** | **PRIME offload, per-app** | **Unavailable (dGPU disabled)** |
| Other NVIDIA GPU applications | Available directly | Available with suitable offload configuration | Unavailable |
| Intel iGPU on host | Available separately | Drives host display | Drives host display |
| Intel SR-IOV VF for QEMU | Possible* | Possible* | Possible* |
| Potential to assign whole NVIDIA dGPU to a guest | No while host/Sway uses it | Possible only after a separate safe VFIO handoff; then host cannot use it for games | No, NVIDIA disabled in firmware |

* Intel VFIO requires the separate virtual function and guest-specific binding;
the table indicates a possible architecture, not automatic VF creation or a
guarantee that a particular Windows VM will work.

### Rendering and games in Hybrid

Hybrid uses **Intel for the Wayland desktop and scanout**, while selected games
can be rendered by NVIDIA and their frames presented through the Intel display.
NVIDIA use is **not guaranteed automatically for every game**; the application
needs an appropriate PRIME/offload launch configuration. On this machine,
`prime-run` is the standard offload wrapper (for example,
`prime-run <game-command>`), and the relevant game launcher may already
provide its own offload setting. Verify the game's actual renderer rather than
assuming that Hybrid forces it onto NVIDIA.

Using NVIDIA for gaming and assigning that **same NVIDIA GPU** exclusively
to a VFIO guest are mutually exclusive while the device is bound to the guest.
Do not attempt a dGPU passthrough while Sway is driving that dGPU.

### Recommended setup: NVIDIA for Linux, Intel VF for Windows QEMU

For **Sway and games running directly on the RTX 5050 while a Windows VM
uses the Intel graphics SR-IOV VF**, choose **dGPU / AsusMuxDgpu**:

```text
NVIDIA RTX 5050 (host GPU)
  -> Sway compositor + 1920x1200/165 Hz internal display
  -> Native games / Proton on NVIDIA

Intel UHD physical function (PF), PCI 0000:00:02.0
  -> Remains bound to host i915
  -> Creates separate SR-IOV virtual function (VF) if configured
       Intel VF, PCI 0000:00:02.1
         -> vfio-pci
         -> QEMU/KVM Windows guest
```

**Do not pass through the entire Intel PF** in this arrangement. Your
established Intel virtualization path keeps `00:02.0` on `i915` and
assigns only the isolated `00:02.1` virtual function to `vfio-pci`.

Changing GPU modes **does not create the Intel VF**. It needs the patched
i915 SR-IOV driver, supported firmware/kernel state, proper IOMMU isolation,
VF creation/binding, and the VM's explicit opt-in VFIO launcher. Historical
Atlas evidence verified this PF/VF split, including Windows Intel driver
rendering, but Looking Glass stability problems remain separately documented
in `docs/archive/virtualization/atlas-21h2-baseline.md`. A successful GPU switch
must not be mistaken for VM passthrough acceptance.

For a quick choice:

- **dGPU:** NVIDIA runs Sway and games; Intel may supply a separate VF to QEMU
- **Hybrid:** Intel runs Sway; NVIDIA can render selected host games via PRIME,
  or be prepared for a *separate* dGPU VFIO handoff
- **Eco:** Intel runs Sway and games; NVIDIA is firmware-disabled for battery life

### Check actual state, not just the manager label

The live display owner is determined from a **connected** DRM eDP connector
and its parent card PCI vendor, not from `supergfxctl -g` alone. The tool
also reports ASUS firmware attributes and Intel SR-IOV VF count. Switching
modes in Windows can leave `supergfxctl` and Linux's saved configuration
out of sync with the firmware, so compare **physical display scanout,
hardware MUX and manager mode** before diagnosing any conflict.

### Verified hardware states (2026-11-21)

**Earlier, before the Linux GPU switch/reboot:** The internal
`card1-eDP-1` panel was driven by Intel (`0x8086`),
`gpu_mux_mode=1`, `dgpu_disable=1`, while `supergfxctl -g` reported
`Hybrid` and `/etc/supergfxd.conf` contained `AsusMuxDgpu`. The
hardware was effectively **Eco/iGPU-only**, not functional Hybrid.

**Latest live verification, after the earlier attempted dGPU switch and
reboot:** Kernel `7.3.5-2-cachyos`, `supergfxctl -g=Hybrid`,
`gpu_mux_mode=1`, `dgpu_disable=0`, connected `card2-eDP-2` with
parent DRM-card vendor `0x8086` (**Intel drives Sway**). The Intel PF
`0000:00:02.0` remains on `i915`, `sriov_numvfs=0`, and VF
`0000:00:02.1` does not exist. NVIDIA is powered on but is **not**
driving the internal display. The earlier switch **failed**: despite
`/etc/supergfxd.conf` containing `"mode": "AsusMuxDgpu"`, firmware
stayed Hybrid; the earlier `gpu-switch` erroneously treated the saved
configuration as sufficient proof to reboot.

Live investigation found `asus-shutdown.service` had a custom
`TimeoutStopSec=5` override; previous shutdown recorded
`asus-shutdown.service`, `asusd.service`, and `supergfxd.service`
timeouts. ASUS's deferred firmware procedure can need longer than five
seconds. The root-owned drop-in
`/etc/systemd/system/asus-shutdown.service.d/override.conf` has therefore
been restored to `TimeoutStopSec=45s`, matching its packaged default,
without restarting the running services. Its canonical reviewed copy is
`scripts/systemd/asus-shutdown-override.conf`; the previous local drop-in
was backed up as
`/etc/systemd/system/asus-shutdown.service.d/override.conf.pre-gpu-switch-20261121`.
The exact failing firmware write from the earlier boot was **not** logged.

ASUS upstream documents both deferred shutdown application and a failure
mode in which a redundant `dgpu_disable=0` write aborts other queued
changes (issue #318, fixed upstream). Accordingly the revised switcher
does not send no-op writes. A fresh **real** dGPU transition has not yet been
requested after this repair. Actual gaming offload and a new VFIO VM
acceptance run were not tested.

These are snapshots, not permanent connector names or guarantees about a
future boot. Use `gpu-switch status` to check the running hardware.

### Virtualization safety

The switcher refuses to stage a GPU change when any QEMU system process,
Intel SR-IOV VF, or device bound to vfio-pci is present. A stopped VM or a
guest whose VF was not cleanly released must be examined before switching.
The switcher does not create/rebind VFs or alter guest disks.

- Intel SR-IOV passthrough assigns only VF `00:02.1` to `vfio-pci`;
  PF `00:02.0` stays on host `i915`. The GPU switcher does not create,
  bind, or hand off the VF.
- To keep **Intel driving the Linux desktop** while retaining the NVIDIA
  dGPU for host offload or a separate, exclusive dGPU passthrough arrangement,
  use **Hybrid**, not Eco. The RTX cannot serve a VFIO guest and the host's
  NVIDIA games simultaneously.
- For the user's preferred **NVIDIA/Sway + Intel VFIO** setup, use
  **dGPU mode**, retaining the Intel PF on the host and passing through
  only its distinct SR-IOV VF. Historical tests support the PF/VF layout
  but do not certify currently running VM stability.

The switcher stages only the ASUS attributes that need to change, in a safe
order (enable dGPU before routing to it; route to Intel before disabling the
dGPU), **through asusd's deferred queue only**, not legacy supergfxctl mode
setting. If any command or queue readback fails, it refuses the reboot; a
partially queued request requires manual inspection. It does not automatically
rollback queued attributes, force a device handoff or reboot on an error.

## Verification performed

- Static Bash syntax and script source/live parity passed.
- Read-only status and all three plan modes reported correct values.
- Initial mock tests covered mode ordering, VM refusal, and interactive
  cancellation without hardware changes.
- The revised ASUS-queue implementation passed **eight isolated regression
  cases**: changed-attribute-only dGPU request; interactive menu queue,
  receipt and mocked reboot; Eco request; same-mode no-op; inadequate
  5-second shutdown timeout refusal; inactive handler refusal; conflicting
  pending value refusal; failed queued readback refusal; and reporting a
  mismatched post-reboot receipt.
- Effective `asus-shutdown.service` timeout was verified at 45s, the
  service remained active, and `systemd-analyze verify` succeeded.
  Bash syntax, source/live parity, and read-only planning passed.

The existing live **Hybrid** boot is verified. **Successful dGPU switching
after the repair remains untested** until the next user-initiated
`gpu-switch` selection and subsequent reboot. No real mode request or reboot
was made during the script repair.

## Related documentation

- `docs/system/desktop/sway.md` — Sway GPU selection, display setup, launcher policy
- `docs/display/vibrance/nvidia-vibrance.md` — native NVIDIA vibrance and automatic
  driver-version-matched rebuild after package upgrades
- `docs/archive/virtualization/atlas-21h2-baseline.md` — Intel PF/VF Windows guest
  verification and Looking Glass limitations
- `docs/archive/virtualization/windows-vfio-setup.md` — separate historical
  whole-NVIDIA-device VFIO design; **not** the Intel SR-IOV VF setup above