# Declarative package sets

The package hook is `run_onchange_before_00-reconcile-packages.sh.tmpl`. It hashes the selected manifests and the reconciliation implementation. Package installation precedes home deployment.

- common, linux-core, sway, audio, development: portable baseline.
- gaming: selected by the gaming profiles (multilib prerequisite).
- asus, nvidia, cachyos: matching FX608JH / CachyOS only.
- aur-explicit: desktop packages available from configured repositories or reviewed AUR.
- aur-asus: hardware/gaming-specific mixed repository/AUR packages.
- user-apps.toml: checksum-pinned user-local releases.
- live-explicit-reference.tsv: historical inventory, not an installation list.

The reconciler checks dependency satisfaction with pacman -T, distinguishes repository packages from explicitly allowed AUR candidates and fails before installing if a required official package is unavailable. No package removal, partial database refresh or kernel selection. On plain Arch an absent AUR helper requires an interactive review of paru's PKGBUILD.

Changes to manifests trigger the hook on the next full apply. An unchanged manifest with manually removed packages can be audited using scripts/dots-doctor.sh and repaired by rendering the package hook explicitly as documented in SYSTEM-REPRODUCIBILITY.md.
