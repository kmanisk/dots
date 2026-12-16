**2026-12-10 Nano11 backup retirement (verified):** At owner request permanently removed only the independent November 5 full backup and December 6 Veyl Stage 2 full checkpoint. Under existing Nano11 launcher lock verified stopped VM, no QEMU processes, no open backup file handles, independent QCOW2 images without backing files, exact paths and no symlinks/hard-linked files. Removed 36,105,986,048 bytes (33.63 GiB); measured identical increase in free space on /mnt/Games. Current storage file inventory and QCOW2 metadata unchanged, internal pre-debloat-20261125 snapshot and associated firmware/TPM metadata checkpoint preserved, Veyl phase4 inventory unchanged. Full independent recovery copies no longer exist; internal snapshot is not an equivalent full backup. Historical checkpoint metadata/checksums retained locally, not guest disk contents. Receipt ~/.local/state/nano11-backup-retirement-wynk7e2v/receipt.json; job b3f14bf72dc78a73a2e2424e01335ab4 exit 0. VM remains stopped; no boot test performed, no GPU or service changes.

# Nano11 Veyl development SSH and recovery runbook

Last verified: 2026-12-06. This describes the isolated Veyl Windows test setup, not a general-purpose remote administration service. See [native QEMU ownership and recovery](nano11-native-qemu.md). The project implementation and evidence live in the existing Windows candidate, not in this documentation repository.

## Verified current arrangement

- Nano11 native QEMU/KVM guest remains running; no shutdown, live snapshot, GPU rebind, RAM change or virtual disk manipulation was performed for this checkpoint.
- Host QEMU runtime-only forward: 127.0.0.1:2222 -> 10.0.2.15:22. The QEMU user network gateway/source is 10.0.2.2.
- OpenSSH Preview 10.4.0.0, service sshd Manual. Listener is restricted to 10.0.2.15:22, IPv4. Both installer and dedicated SSH firewall rules restrict remote address to 10.0.2.2. No LAN or public host listener.
- Dedicated local Users account veyltest; actual authenticated Windows token is non-administrator. Its profile is C:\Users\veyltest. Initial CreateProfile failed; normal SSH login subsequently initialized the profile.
- Only veyltest is allowed by sshd_config; password authentication disabled, publickey required, forwarding and PTY denied. Key source restricted to 10.0.2.2. Key is held in C:\ProgramData\ssh\veyltest_authorized_keys with administrator/SYSTEM control and test-user read access. A standard-user command/SFTP session remains available; this is not a forced SFTP-only account.
- Original bootstrap admin public key was removed from the active administrators_authorized_keys file. Authentication with the previous admin key was verified denied. Existing protected backup copies retained for operator-approved recovery.
- Linux host identity pin and dedicated test key are outside the worktree in ~/.local/share/veyl-development/candidates/windows-native-01/guest-ssh (directory 0700, private key 0600). No key material or passwords belong in Git.
- Evidence: existing Windows candidate docs/development/WINDOWS_SCOPED_01_VERIFICATION.md and native receipts. The Windows release is experimental and not installed as a service.

## Resume after a VM shutdown

Only perform when Windows development is requested. Do not restart a running guest.

1. Start the guest through the existing Nano11 launcher if needed. Verify its live virtual NIC address in Windows. If it differs from 10.0.2.15, stop and review the listener binding and approved firewall rules; do not broaden them.
2. From the Windows graphical console, elevated PowerShell:

```powershell
Start-Service sshd
Get-Service sshd
Get-NetTCPConnection -LocalPort 22 -State Listen
```

3. On Linux, inspect the running QEMU monitor and local listeners. Verify the correct Nano11 process owns the documented monitor socket (/run/user/1000/nano11-qemu/monitor.sock in this session). In its HMP monitor, inspect first, and only add the missing mapping:

```text
info usernet
hostfwd_add hostnet0 tcp:127.0.0.1:2222-:22
info usernet
```

Do not use a different VM's monitor, remove existing RDP mappings, or add the forward twice. Confirm with `ss -lnt 'sport = :2222'` that only 127.0.0.1:2222 is bound.

4. Verify pinned access and the non-admin token with the existing harness:

```bash
d="$HOME/.local/share/veyl-development/candidates/windows-native-01"
ssh -F "$d/guest-ssh/standard_config" nano11-standard whoami
cd "$d/source"
python3 -B tests/windows_native_acceptance.py \
  --ssh-config "$d/guest-ssh/standard_config" \
  --alias nano11-standard --preflight-only
```

Stop on host-key mismatch, admin membership, unexpected profile, or a network error. Never use StrictHostKeyChecking=no to repair identity mismatches.

## Safe stage recovery checkpoint (prepared, not executed)

The running VM uses a QCOW2 disk on NTFS3 and an assigned Intel VF. Live memory snapshots are not qualified with this device configuration. Copying the active QCOW2, UEFI variables and TPM independently does not establish a consistent recovery point. No current stage snapshot exists yet.

Obtain separate operator authorization for a clean guest shutdown and checkpoint creation. Preserve running applications and save guest work first. Follow the existing Nano11 runbook's graceful stop procedure; do not use forced poweroff. Verify QEMU/swtpm are stopped, their storage files have no live users, and the storage paths are correct. Inspect available space; on 2026-12-06 the disk image was approximately 20 GiB and Games had approximately 203 GiB available, but recheck.

For a stopped guest, make a fresh, private, uniquely named checkpoint directory on the approved storage volume. Preserve the complete current storage set together (QCOW2, ROM, UEFI vars, TPM and supporting metadata such as MAC). Run read-only `qemu-img check -q -f qcow2` on the stopped source and copied QCOW2, compare every regular file byte-for-byte, record hashes and a manifest, and inspect the copied metadata. Use the existing guarded Nano11 workflow and record the exact storage path and tool results. Do not overwrite the November 5 independent backup or any earlier checkpoint. A backup on the same disk is not off-device disaster recovery. Do not start the copy with the same PCI VF while the original is active.

Do not restore automatically after tests. Stop the guest and obtain separate authorization before replacing the active disk, firmware or TPM state. Restore all mutually consistent components together, keeping the prior state available for rollback. Until a verified recovery point exists, limit testing to disposable standard-user read-only fixtures; do not execute destructive, privilege, system or crash-recovery tests.

## End the development session

The temporary host forward is not a permanent configuration. To close access without stopping the VM, use the correct HMP monitor:

```text
info usernet
hostfwd_remove hostnet0 tcp:127.0.0.1:2222
info usernet
```

Verify 2222 is no longer listening, preserve 3389. If SSH is no longer needed, run `Stop-Service sshd` in the guest's elevated graphical console and verify it remains Manual. Do not remove other authorized keys or firewall rules. The operator may separately authorize disabling veyltest and removing its dedicated authorization/private key after work ends. Do not delete its test evidence or profile automatically.

If configuration rollback is specifically authorized, the guest console has protected original backups under C:\ProgramData\ssh:
- sshd_config.veyltest-before (pre-test-account configuration)
- sshd_config.veyltest-pre-restrict (before final listener/user restriction)
- administrators_authorized_keys.veyltest-bootstrap-backup (original bootstrap key; currently inactive)

Do not restore admin access merely because standard SSH failed. Prefer correcting the scoped configuration from the graphical console. For explicit rollback, first inspect/backup current settings, validate the selected configuration with the installed OpenSSH sshd.exe -t -f, then restore only the approved files and firewall values. Restart only sshd and verify the intended access. Keep the firewall enabled and host forwarding loopback-only. No unattended restart, persistent SSH multiplexing, extra daemon or public ingress was introduced.


## Historical Stage 2 recovery checkpoint (2026-12-06; retired 2026-12-10)

Operator authorized a graceful shutdown and consistent stopped storage backup,
with GPU passthrough preserved. Veyl durable job
`00d8a10e47f429d8e2ae3611dbe88144` exit 0, goal
`9e971475d5174ec625c45eabdc650f70`. Existing launcher lock and ACPI stop;
no forced poweroff. Verified source and copy QCOW2 using `qemu-img check -q -f qcow2`,
all nine storage files byte-hash/size matched (disk, OVMF ROM/vars, TPM and
metadata). Checkpoint:
`/mnt/Games/VirtualMachines/dockur-nano11/checkpoints/veyl-stage2-20261206T102501Z/`;
SHA256SUMS and checkpoint.json in that directory, final receipt
`~/.local/share/veyl-development/candidates/windows-native-01/vm-recovery-20261206T102501Z.json`.
Full same-volume copy, not live memory snapshot or off-device disaster recovery.
Old backups untouched. No restore attempted.

Restarted the original via unchanged Nano11 launcher; QEMU PID 40721 -> 110861,
byte-identical launch argv, 5 GiB/12 vCPU, Intel PF i915, Intel VF vfio-pci,
NVIDIA nvidia. Actual Looking Glass BGRA 1920x1200 frame, LGMP input/clipboard
and SPICE audio negotiated. Host focus restored to its prior window after
brief guest-console operations; physical input/audio not independently tested.
Temporary 127.0.0.1:2222 -> 10.0.2.15:22 forward restored; first SSH banner
timed out because sshd is Manual. Started existing sshd through Windows
Run dialog with elevated PowerShell (normal OS elevation; no policy change),
then pinned SSH preflight succeeded as non-admin veyltest. No admin key restored,
no new daemon, no firewall or startup-type change. Existing SSH resume/teardown
instructions remain valid. The consistent checkpoint qualifies this disposable
lifecycle testing stage only; take a fresh approved checkpoint for later
destructive stages. Do not automatically restore over newer guest work.
