#!/system/bin/sh
MODDIR="${0%/*}"
PHOTOS_PKG="com.google.android.apps.photos"

# Ensure Photos is never in MagiskHide or DenyList on Waydroid,
# because Magisk Delta's namespace unmount path causes attach timeouts in LXC.
if command -v magisk >/dev/null 2>&1; then
  if magisk --magiskhide status >/dev/null 2>&1; then
    if magisk --magiskhide ls 2>/dev/null | grep -q "$PHOTOS_PKG"; then
      magisk --magiskhide rm "$PHOTOS_PKG" >/dev/null 2>&1 || true
    fi
  fi
  if magisk --denylist status >/dev/null 2>&1; then
    if magisk --denylist ls 2>/dev/null | grep -q "$PHOTOS_PKG"; then
      magisk --denylist rm "$PHOTOS_PKG" >/dev/null 2>&1 || true
    fi
  fi
fi
