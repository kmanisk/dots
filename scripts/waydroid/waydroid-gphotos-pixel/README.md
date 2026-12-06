# Waydroid Google Photos Pixel Compatibility Module

Reproducible, Waydroid-specific Magisk Zygisk module (`waydroid_gphotos_pixel`) providing native `x86_64` and `x86` Pixel XL (`marlin`) spoofing for official Google Photos (`com.google.android.apps.photos`).

## Why a Waydroid-Specific Module Is Needed

1. **Magisk Delta `hidelist` / `FORCE_DENYLIST_UNMOUNT` attach timeouts**: On Waydroid's LXC container with Magisk Delta `v27.2-Waydroid`, processes that trigger Magisk's namespace unmount path (`hidelist` or `api->setOption(zygisk::FORCE_DENYLIST_UNMOUNT)`, used by Rev4N1 v4) fail to attach to `ActivityManager` (`start timeout`) and leave `[magiskd] <defunct>` zombies. This module omits `FORCE_DENYLIST_UNMOUNT` and guards `com.google.android.apps.photos` out of `magiskhide` / `denylist`.
2. **Native `x86_64` ABI**: Modules like Rev4N1 v5 and LimitlessPhotos lack `zygisk/x86_64.so`, while official Play Store Google Photos on Waydroid runs natively as `x86_64`.
3. **Android 13 `minSdk=32` compatibility**: Spoofs Pixel XL `Build` and `SystemProperties` values inside `com.google.android.apps.photos` (and its subprocesses) while preserving `Build.VERSION.SDK_INT` (`33`) and `Build.VERSION.RELEASE` (`13`).
4. **Preservation contract**: Never replaces `Photos.apk`, never modifies Play Store Finsky SQLite triggers, never clears app data, never alters global `ro.product.*` properties, and preserves Waydroid's ID-mapped media shares and NVIDIA Venus rendering.

## Building Reproducibly

```sh
./build.sh
```

Outputs a deterministic ZIP archive and `.sha256` checksum under `~/.local/state/waydroid/waydroid-gphotos-pixel/waydroid-gphotos-pixel.zip`.

## Runtime Verification

```sh
./tests/verify_module.sh
```

## Rollback

Disable without uninstalling:

```sh
sudo waydroid shell touch /data/adb/modules/waydroid_gphotos_pixel/disable
waydroid-restart
```

Or remove completely via Kitsune Mask -> Modules -> Remove, or:

```sh
sudo waydroid shell touch /data/adb/modules/waydroid_gphotos_pixel/remove
waydroid-restart
```
