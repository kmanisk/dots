#!/system/bin/sh
MODDIR="${0%/*}"
PHOTOS_PKG="com.google.android.apps.photos"

echo "=== Waydroid Google Photos Pixel Compat ==="
cat "$MODDIR/module.prop"
echo "--- System Properties (host/global should stay Waydroid) ---"
echo "global ro.product.model=$(getprop ro.product.model)"
echo "--- Sysconfig Features ---"
pm list features 2>/dev/null | grep -iE "NEXUS_PRELOAD|PIXEL_2016|PIXEL_PRELOAD" || true
echo "--- Photos Package ---"
dumpsys package "$PHOTOS_PKG" 2>/dev/null | grep -E "versionCode|versionName|primaryCpuAbi" | head -n 6
echo "--- Photos Runtime Maps ---"
PID=$(pidof "$PHOTOS_PKG" 2>/dev/null)
if [ -n "$PID" ]; then
  echo "Photos PID: $PID"
  grep -i "waydroid_gphotos_pixel\|memfd" /proc/"$PID"/maps 2>/dev/null | head -n 5 || true
else
  echo "Photos is not currently running"
fi
echo "--- Recent Module Logcat ---"
logcat -d -s WaydroidGPhotosPixel:V 2>/dev/null | tail -n 10 || true
