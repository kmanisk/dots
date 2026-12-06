#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${1:-${HOME}/.local/state/waydroid/waydroid-gphotos-pixel}"
STAGE_DIR="$(mktemp -d)"
trap 'rm -rf "$STAGE_DIR"' EXIT

ZIP_NAME="waydroid-gphotos-pixel.zip"
ZIP_PATH="${OUT_DIR}/${ZIP_NAME}"

for tool in clang clang++ ld.lld llvm-strip readelf python3; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    echo "ERROR: Missing required build tool: $tool" >&2
    exit 1
  fi
done

RESOURCE_INC="$(clang -print-resource-dir)/include"
if [ ! -d "$RESOURCE_INC" ]; then
  echo "ERROR: Clang resource include directory not found: $RESOURCE_INC" >&2
  exit 1
fi

mkdir -p "$OUT_DIR" "$STAGE_DIR/stubs" "$STAGE_DIR/module"
cp -a "$SCRIPT_DIR/module/." "$STAGE_DIR/module/"
mkdir -p "$STAGE_DIR/module/zygisk"

build_arch() {
  local target="$1"
  local abi="$2"
  local stub_dir="$STAGE_DIR/stubs/$abi"
  mkdir -p "$stub_dir"

  # Build minimal Android Bionic linker stubs with exact SONAME and symbol versions
  clang -target "$target" -nostdinc -isystem "$RESOURCE_INC" \
    -fPIC -shared -fuse-ld=lld \
    -Wl,-soname,libc.so \
    -Wl,--version-script="$SCRIPT_DIR/stubs/libc.map" \
    -nostdlib -o "$stub_dir/libc.so" \
    "$SCRIPT_DIR/stubs/libc_stub.c"

  clang -target "$target" -nostdinc -isystem "$RESOURCE_INC" \
    -fPIC -shared -fuse-ld=lld \
    -Wl,-soname,liblog.so \
    -nostdlib -o "$stub_dir/liblog.so" \
    "$SCRIPT_DIR/stubs/liblog_stub.c"

  local out_so="$STAGE_DIR/module/zygisk/${abi}.so"

  clang++ -target "$target" \
    -std=c++20 -O2 -fPIC \
    -nostdinc -nostdinc++ \
    -isystem "$RESOURCE_INC" \
    -I"$SCRIPT_DIR/include" \
    -fno-exceptions -fno-rtti \
    -fno-stack-protector \
    -fno-use-cxa-atexit \
    -fno-threadsafe-statics \
    -fvisibility=hidden -fvisibility-inlines-hidden \
    -Wall -Wextra -Werror \
    -shared -fuse-ld=lld -nostdlib \
    -Wl,-z,now -Wl,-z,relro -Wl,--gc-sections \
    -Wl,-soname,libwaydroid_gphotos_pixel.so \
    -Wl,--version-script="$SCRIPT_DIR/stubs/module.map" \
    -L"$stub_dir" -lc -llog \
    -o "$out_so" \
    "$SCRIPT_DIR/src/main.cpp"

  llvm-strip --strip-unneeded "$out_so"
}

build_arch "x86_64-linux-android33" "x86_64"
build_arch "i686-linux-android33" "x86"

chmod 0755 "$STAGE_DIR/module/META-INF/com/google/android/update-binary" \
           "$STAGE_DIR/module/customize.sh" \
           "$STAGE_DIR/module/post-fs-data.sh" \
           "$STAGE_DIR/module/action.sh" \
           "$STAGE_DIR/module/uninstall.sh"
chmod 0644 "$STAGE_DIR/module/META-INF/com/google/android/updater-script" \
           "$STAGE_DIR/module/module.prop" \
           "$STAGE_DIR/module/pixel.prop" \
           "$STAGE_DIR/module/system/etc/sysconfig/pixel_2016_exclusive.xml" \
           "$STAGE_DIR/module/zygisk/x86_64.so" \
           "$STAGE_DIR/module/zygisk/x86.so"

python3 - "$STAGE_DIR/module" "$ZIP_PATH" <<'PY'
import os
import sys
import zipfile

src_dir = os.path.abspath(sys.argv[1])
zip_path = os.path.abspath(sys.argv[2])
tmp_zip = zip_path + ".tmp"

entries = []
for root, dirs, files in os.walk(src_dir):
    dirs.sort()
    files.sort()
    for f in files:
        full = os.path.join(root, f)
        rel = os.path.relpath(full, src_dir).replace(os.sep, "/")
        entries.append((full, rel))

with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for full, rel in entries:
        st = os.stat(full)
        zi = zipfile.ZipInfo(rel, date_time=(2026, 12, 5, 0, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = (st.st_mode & 0xFFFF) << 16
        with open(full, "rb") as fp:
            zf.writestr(zi, fp.read())

os.replace(tmp_zip, zip_path)
print(f"Built reproducible ZIP: {zip_path} ({os.path.getsize(zip_path)} bytes)")
PY

sha256sum "$ZIP_PATH" | tee "${ZIP_PATH}.sha256"
