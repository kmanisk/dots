SKIPUNZIP=0

OLD_MOD="/data/adb/modules/waydroid_gphotos_pixel"
PHOTOS_PKG="com.google.android.apps.photos"

ui_print "- Installing Waydroid Google Photos Pixel Compat"

SDK=$(getprop ro.build.version.sdk)
ABI=$(getprop ro.product.cpu.abi)
ABILIST=$(getprop ro.product.cpu.abilist)
ui_print "- Android SDK: ${SDK:-unknown}, Primary ABI: ${ABI:-unknown}"
ui_print "- ABI List: ${ABILIST:-unknown}"

if [ -n "$SDK" ] && [ "$SDK" -lt 28 ]; then
  ui_print "! Warning: Expected Android 9+ (SDK 28+), detected SDK $SDK"
fi

if [ ! -f "$MODPATH/zygisk/x86_64.so" ] && [ ! -f "$MODPATH/zygisk/x86.so" ]; then
  abort "! Missing native Zygisk x86_64/x86 libraries in archive"
fi

if [ -f "$OLD_MOD/custom.pixel.prop" ]; then
  ui_print "- Preserving existing custom.pixel.prop"
  cp -af "$OLD_MOD/custom.pixel.prop" "$MODPATH/custom.pixel.prop"
fi

for CONFLICT in gphotos-unlimited unlimitedphotos LimitlessPhotos better-google-photos; do
  if [ -d "/data/adb/modules/$CONFLICT" ] && [ ! -f "/data/adb/modules/$CONFLICT/disable" ]; then
    ui_print "! Warning: Conflicting module detected: $CONFLICT"
    ui_print "  Disable or remove it to avoid duplicate spoofing or timeouts."
  fi
done

if command -v magisk >/dev/null 2>&1; then
  if magisk --magiskhide status >/dev/null 2>&1; then
    if magisk --magiskhide ls 2>/dev/null | grep -q "$PHOTOS_PKG"; then
      ui_print "- Removing $PHOTOS_PKG from MagiskHide hidelist (prevents Waydroid attach timeout)"
      magisk --magiskhide rm "$PHOTOS_PKG" >/dev/null 2>&1 || true
    fi
  fi
  if magisk --denylist status >/dev/null 2>&1; then
    if magisk --denylist ls 2>/dev/null | grep -q "$PHOTOS_PKG"; then
      ui_print "- Removing $PHOTOS_PKG from Magisk DenyList (prevents Waydroid attach timeout)"
      magisk --denylist rm "$PHOTOS_PKG" >/dev/null 2>&1 || true
    fi
  fi
fi

set_perm_recursive "$MODPATH" 0 0 0755 0644
set_perm "$MODPATH/post-fs-data.sh" 0 0 0755
set_perm "$MODPATH/action.sh" 0 0 0755
set_perm "$MODPATH/uninstall.sh" 0 0 0755

ui_print "- Official Google Photos APK, app data, media mounts, and Venus config preserved"
ui_print "- Restart Waydroid (waydroid-restart) to activate Zygisk spoofing"
