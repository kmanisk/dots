# Interactive Control Latency — Reverted Smoothing Experiment

> Historical evidence, archived 2026-11-27. Do not use as current configuration or execute old recovery commands without re-verification.

**Current verified state: 2026-11-10.** Per the user's preference, all four controls use **immediate** changes. The earlier coalesced `smooth-control` proof of concept (230 ms vibrance / 160 ms volume / 190 ms brightness / 280 ms night light) was fully rolled back after live testing. Its user-scoped worker is no longer part of the launch paths. This document preserves the result of that experiment, not an active smoothing configuration.

## Active controls

| Control | Chords / script | Current method |
| --- | --- | --- |
| NVIDIA digital vibrance | Caps+X / Caps+Z -> `nvibrant-ctl up/down` | Immediate 5% changes via the exact-loaded-driver `nvibrant-current` NVKMS helper. Direct xremap executable launch, integer math and an `flock` to serialize rapid changes; notification is nonblocking |
| Output volume | Same Caps/Fn volume keys -> `volume-notify` | Original immediate 5% native `wpctl` calls with sink repair and original OSD; mute remains instant |
| Backlight/subzero brightness | Same Fn/Caps/gesture keys -> `change-brightness` | Original immediate `brightnessctl` and below-zero `wl-gammarelay` Brightness paths, including native limits/OSD suppression |
| Night-light color temperature | Same Sway shortcuts -> `toggle-nightlight`, `adjust-nightlight` | Original immediate `wl-gammarelay` Temperature writes. Existing enabled/off preference and X11 Redshift fallback preserved |

## Validation and performance

- `volume-notify`, `change-brightness`, `toggle-nightlight`, and `adjust-nightlight` match their pre-smoothing source/live versions and Git HEAD byte-for-byte; prior scripts are retained in `~/.local/state/smooth-controls-backup-20261110/`.
- NVIDIA 620.70.06 driver-specific native backend is retained rather than reverting to the incompatible 615-era packaged blob. `nvibrant-ctl` remains locally managed in chezmoi and applies a single verified NVKMS write for each command. Live series `up`, `down`, `up`, `up`, `down`, `down` returned to raw **716** (85%), with each command taking **12.6–17.5 ms**, median **13.2 ms**. The previous ramp required approximately 230 ms by design. Hardware readback of the resulting vibrance is unavailable, but the NVKMS helper checks connected-display ioctl success.
- Earlier live experiments confirmed the available transitions and restored each original level: PipeWire 100% -> 95% -> 100%; gamma brightness 1.0 -> 0.95 -> 1.0; hardware brightness 0% -> 5% -> 0%; night-light 4500 K -> 4600 K -> 4500 K. These are historical **smoothing-experiment tests**, not evidence that a ramp remains enabled.
- No new services, permanent background workers, shell wrappers or compositor animations. The loaded NVIDIA version must match the native helper; after a driver update, rebuild with `nvibrant-build-local` if necessary.

## Read-only checks

```bash
nvibrant-ctl inspect
cat ~/.config/nvibrant
brightnessctl -m
wpctl get-volume @DEFAULT_AUDIO_SINK@
busctl --user get-property rs.wl-gammarelay / rs.wl.gammarelay Temperature
xremap --validate-config ~/.config/xremap/config.yml
```

This experiment was closed because the interpolated controls felt less responsive. Do not re-enable the smoothing helper without a separate explicit request.
