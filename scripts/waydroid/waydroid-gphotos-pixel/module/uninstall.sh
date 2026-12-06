#!/system/bin/sh
# Clean rollback hook executed by Magisk on module removal.
# Official Google Photos APK, app data, Play Store DBs, and media mounts are untouched.
rm -f /data/local/tmp/waydroid_gphotos_pixel.log 2>/dev/null || true
