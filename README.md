# dots

Declarative x86_64 Arch/CachyOS Sway workstation configuration, maintained with chezmoi.

## Fresh installation

Start from a working, fully updated Arch/CachyOS installation with a non-root desktop user, networking and the correct kernel/GPU drivers. Do not run this as root.

```sh
sudo pacman -Syu --needed git chezmoi base-devel
DOTS_MACHINE=generic-linux chezmoi init --apply https://github.com/kmanisk/dots.git
```

Choose the profile with `DOTS_MACHINE` before the first init:

- `generic-linux`: Sway, desktop tools and development.
- `generic-gaming`: the above plus gaming (enable multilib first).
- `asus-tuf-f16`: the matching ASUS FX608JH on CachyOS, including NVIDIA and laptop-specific configuration. To explicitly opt into the additional login, KVMFR and Btrfs setup, also set `DOTS_HARDWARE_SETUP=1`. Review the hardware procedure first.

The bootstrap prompts for Git identity, sudo when required and AUR build review. It does not need the age identity for the current unencrypted source. The private age key, if required by future encrypted files, must be provisioned separately. Existing chezmoi configuration is not silently replaced by `install.sh`.

Alternatively inspect and run `./install.sh --profile generic-linux --apply` from a reviewed checkout.

## Reconcile and inspect

```sh
chezmoi apply --dry-run
chezmoi apply
bash "$(chezmoi source-path)/scripts/dots-doctor.sh"
```

Package manifests are additive, not a deletion policy. Hooks run before/after managed files; system services are enabled for later startup rather than restarted during provisioning. User-app releases are checksum pinned. Existing differing user binaries are preserved and reported.

See [the provisioning guide](docs/system/SYSTEM-REPRODUCIBILITY.md) for prerequisites, recovery boundaries, package classifications and validation. A live fresh OS boot and complete hardware parity are separate acceptance tests; this is not NixOS or an immutable OS image.

## Tests

```sh
python3 scripts/test-provisioning.py
```

Optionally pass `--release-cache DIR` with the pinned release archives to exercise the user-app installer. Tests use temporary homes and exclude privileged/system provisioning scripts.
