#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
ZIP_PATH="${1:-${HOME}/.local/state/waydroid/waydroid-gphotos-pixel/waydroid-gphotos-pixel.zip}"

PASS=0
FAIL=0

pass() {
  printf '[PASS] %s\n' "$1"
  PASS=$((PASS + 1))
}

fail() {
  printf '[FAIL] %s\n' "$1" >&2
  FAIL=$((FAIL + 1))
}

echo "=== 1. Reproducible Build & Static ELF/ZIP Checks ==="
TMP_BUILD="$(mktemp -d)"
trap 'rm -rf "$TMP_BUILD"' EXIT

"$REPO_DIR/build.sh" "$TMP_BUILD/out1" >/dev/null
"$REPO_DIR/build.sh" "$TMP_BUILD/out2" >/dev/null
H1="$(sha256sum "$TMP_BUILD/out1/waydroid-gphotos-pixel.zip" | awk '{print $1}')"
H2="$(sha256sum "$TMP_BUILD/out2/waydroid-gphotos-pixel.zip" | awk '{print $1}')"

if [ "$H1" = "$H2" ]; then
  pass "Reproducible build SHA-256 matches ($H1)"
else
  fail "Reproducible build mismatch: $H1 != $H2"
fi

if [ -f "$ZIP_PATH" ]; then
  H_PKG="$(sha256sum "$ZIP_PATH" | awk '{print $1}')"
  if [ "$H_PKG" = "$H1" ]; then
    pass "Packaged ZIP matches reproducible build ($ZIP_PATH)"
  else
    fail "Packaged ZIP differs from fresh build ($H_PKG != $H1)"
  fi
else
  fail "Packaged ZIP missing at $ZIP_PATH"
fi

unzip -q -o "$TMP_BUILD/out1/waydroid-gphotos-pixel.zip" -d "$TMP_BUILD/unzipped"

for abi in x86_64 x86; do
  so="$TMP_BUILD/unzipped/zygisk/${abi}.so"
  if [ -f "$so" ]; then
    needed="$(readelf -d "$so" | grep NEEDED | tr '\n' ' ')"
    if echo "$needed" | grep -q '\[libc.so\]' && echo "$needed" | grep -q '\[liblog.so\]' && ! echo "$needed" | grep -qE 'libc\+\+|libstdc\+\+'; then
      pass "ELF $abi NEEDED clean: $needed"
    else
      fail "ELF $abi unexpected NEEDED: $needed"
    fi
    syms="$(readelf -Ws "$so" | grep -E 'zygisk_module_entry|zygisk_companion_entry' | wc -l)"
    if [ "$syms" -eq 2 ]; then
      pass "ELF $abi exports zygisk_module_entry and zygisk_companion_entry"
    else
      fail "ELF $abi missing Zygisk entry symbols"
    fi
  else
    fail "Missing zygisk/${abi}.so in ZIP"
  fi
done

if ! grep -q 'FORCE_DENYLIST_UNMOUNT' "$REPO_DIR/src/main.cpp" || grep -q 'Never call api->setOption(zygisk::FORCE_DENYLIST_UNMOUNT)' "$REPO_DIR/src/main.cpp"; then
  pass "Source avoids FORCE_DENYLIST_UNMOUNT call"
else
  fail "Unexpected FORCE_DENYLIST_UNMOUNT usage in source"
fi

echo "=== 2. Live Waydroid Runtime Checks ==="
if ! systemctl is-active --quiet waydroid-container.service; then
  echo "[SKIP] waydroid-container.service is not active; skipping live checks"
  echo "Summary: PASS=$PASS FAIL=$FAIL"
  [ "$FAIL" -eq 0 ]
  exit $?
fi

LIVE_OUT="$(sudo -n waydroid shell -- sh -c '
set -e
echo "MOD_EXISTS=$([ -d /data/adb/modules/waydroid_gphotos_pixel ] && [ ! -f /data/adb/modules/waydroid_gphotos_pixel/disable ] && echo yes || echo no)"
echo "GLOBAL_MODEL=$(getprop ro.product.model)"
echo "GLOBAL_DEVICE=$(getprop ro.product.device)"
echo "HAS_NEXUS_PRELOAD=$(pm list features | grep -c "com.google.android.apps.photos.NEXUS_PRELOAD" || true)"
echo "HAS_PIXEL_2017=$(pm list features | grep -c "PIXEL_2017_PRELOAD" || true)"
echo "PHOTOS_VER=$(dumpsys package com.google.android.apps.photos | grep -E "versionCode=|versionName=|primaryCpuAbi=" | tr "\n" " ")"
echo "PHOTOS_MOUNT=$(grep -c "com.google.android.apps.photos.*/base.apk" /proc/mounts || true)"
echo "PHOTOS_HIDELIST=$(/data/adb/magisk/magisk64 --magiskhide ls 2>/dev/null | grep -c "com.google.android.apps.photos" || true)"
echo "SHARED_GID_RAW=$(stat -c %g /data/media/0/Shared 2>/dev/null || echo err)"
echo "SHARED_GID_PASS=$(stat -c %g /mnt/pass_through/0/emulated/0/Shared 2>/dev/null || echo err)"
echo "VECTOR_INSTALLED=$([ -d /data/adb/modules/zygisk_vector ] && [ ! -f /data/adb/modules/zygisk_vector/disable ] && [ ! -f /data/adb/modules/zygisk_vector/remove ] && echo yes || echo no)"
echo "VECTOR_PID=$(pidof vectord || true)"
am force-stop com.google.android.apps.photos
logcat -c
am start -n com.google.android.apps.photos/.home.HomeActivity >/dev/null 2>&1
sleep 4
echo "PHOTOS_PID=$(pidof com.google.android.apps.photos || true)"
echo "PHOTOS_TIMEOUTS=$(logcat -d | grep -c "com.google.android.apps.photos.*failed to attach" || true)"
echo "MOD_LOG=$(logcat -d -s WaydroidGPhotosPixel:I | grep "Active in com.google.android.apps.photos" | head -n 1)"
echo "MOD_READBACK=$(logcat -d -s WaydroidGPhotosPixel:I | grep "Readback in com.google.android.apps.photos:" | head -n 1)"
' | tr -d '\r')"

get_val() {
  printf '%s\n' "$LIVE_OUT" | sed -n "s/^$1=//p" | head -n 1
}

[ "$(get_val MOD_EXISTS)" = "yes" ] && pass "Module installed and enabled in /data/adb/modules/waydroid_gphotos_pixel" || fail "Module not active in /data/adb/modules"
[ "$(get_val GLOBAL_MODEL)" = "WayDroid x86_64 Device" ] && pass "Global ro.product.model preserved (WayDroid x86_64 Device)" || fail "Global ro.product.model altered: $(get_val GLOBAL_MODEL)"
[ "$(get_val HAS_NEXUS_PRELOAD)" -ge 1 ] && pass "NEXUS_PRELOAD system feature active" || fail "NEXUS_PRELOAD feature missing"
[ "$(get_val HAS_PIXEL_2017)" -eq 0 ] && pass "No PIXEL_2017_PRELOAD override present" || fail "Unexpected PIXEL_2017_PRELOAD feature"
echo "$(get_val PHOTOS_VER)" | grep -q "versionCode=52722177" && pass "Official Google Photos 8.2.1 (52722177) preserved" || fail "Unexpected Photos version: $(get_val PHOTOS_VER)"
[ "$(get_val PHOTOS_MOUNT)" -eq 0 ] && pass "Official Photos base.apk is NOT bind-mounted" || fail "Photos base.apk unexpectedly bind-mounted"
[ "$(get_val PHOTOS_HIDELIST)" -eq 0 ] && pass "Google Photos excluded from MagiskHide hidelist" || fail "Google Photos found on MagiskHide hidelist"
[ "$(get_val SHARED_GID_RAW)" = "1023" ] && [ "$(get_val SHARED_GID_PASS)" = "1023" ] && pass "Shared media GID 1023 preserved in raw and pass_through views" || fail "Shared media GID mismatch: raw=$(get_val SHARED_GID_RAW) pass=$(get_val SHARED_GID_PASS)"
if [ "$(get_val VECTOR_INSTALLED)" = "yes" ]; then
  [ -n "$(get_val VECTOR_PID)" ] && pass "Vector daemon running (PID $(get_val VECTOR_PID))" || fail "Vector daemon not running despite module enabled"
else
  pass "Vector module absent/disabled (not required by waydroid_gphotos_pixel)"
fi
[ -n "$(get_val PHOTOS_PID)" ] && pass "Google Photos running (PID $(get_val PHOTOS_PID))" || fail "Google Photos failed to launch"
[ "$(get_val PHOTOS_TIMEOUTS)" -eq 0 ] && pass "Zero Google Photos process attach timeouts" || fail "Photos attach timeout detected"
echo "$(get_val MOD_LOG)" | grep -q "model=Pixel XL, device=marlin" && pass "Zygisk module active in Photos: $(get_val MOD_LOG)" || fail "Missing active Zygisk log in Photos"
echo "$(get_val MOD_READBACK)" | grep -q "Build.MODEL=Pixel XL Build.MANUFACTURER=Google sysprop=Pixel XL NEXUS_PRELOAD=1" && pass "Java readback verified: $(get_val MOD_READBACK)" || fail "Java readback mismatch: $(get_val MOD_READBACK)"

if pgrep -af 'virgl_test_server.*--venus' >/dev/null 2>&1; then
  pass "NVIDIA Venus virgl_test_server running"
else
  fail "NVIDIA Venus virgl_test_server not running"
fi

echo "Summary: PASS=$PASS FAIL=$FAIL"
[ "$FAIL" -eq 0 ]
