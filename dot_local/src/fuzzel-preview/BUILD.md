# Reproducing the Fuzzel 1.15.0 PNG-preview build

This local build changes only selected-app PNG previews. Do not overwrite the
packaged binary. The application launcher wrapper verifies the packaged
binary SHA-256 before selecting the local binary; other invocations use stock.

Source: Debian upstream repack, Fuzzel 1.15.0+ds, tllist 1.1.0.
Use the native installed fcft, cairo, resvg, libpng, Wayland and pixman libraries.
Meson and Ninja are temporary uv build tools, not installed system packages.
Manual generation is omitted; packaged manuals remain available.

From this directory, run the following in Bash to produce a candidate for
validation; do not install it until actual rendering and stock fallback
have been tested.

```bash
set -eu
patchfile="$PWD/png-preview.patch"
d=$(mktemp -d)
cd "$d"
curl -fL -o fuzzel.tar.xz https://deb.debian.org/debian/pool/main/f/fuzzel/fuzzel_1.15.0+ds.orig.tar.xz
curl -fL -o tllist.tar.gz https://deb.debian.org/debian/pool/main/t/tllist/tllist_1.1.0.orig.tar.gz
printf '%s  %s\n' 918e847cfa90f5bd117410f5444ea5dba948ed9e99620d57dbd1b1874a64c2f4 fuzzel.tar.xz 85d33ecfa67b47ddf9586fda37b74d6f09c5b630275efdda6ab9d044e5da0ac2 tllist.tar.gz | sha256sum -c -
mkdir source tllist pkgconfig
tar -xf fuzzel.tar.xz -C source --strip-components=1
tar -xf tllist.tar.gz -C tllist --strip-components=1
printf 'prefix=%s/tllist\nName: tllist\nDescription: Header-only typed linked list\nVersion: 1.1.0\nCflags: -I${prefix}\n' "$d" > pkgconfig/tllist.pc
cd source
patch -p1 < "$patchfile"
sed -i "s/subdir('doc')/# use packaged manuals/; s|find_program('python3', native: true)|find_program('/usr/bin/python3', native: true)|" meson.build
export PKG_CONFIG_PATH="$d/pkgconfig"
nice -n 15 uv run --no-project --with meson==1.10.2 --with ninja==1.13.0 -- bash -c 'meson setup "$1" --buildtype=release -Dsvg-backend=resvg -Dpng-backend=libpng -Denable-cairo=enabled -Dwerror=false && meson compile -C "$1" -j2' _ "$d/build"
strip --strip-unneeded "$d/build/fuzzel"
"$d/build/fuzzel" --version
```

Candidate path: $d/build/fuzzel. For accepted builds replace the canonical
executable and refresh stock.sha256 only after checking compatibility with the
current package. Apply the two target files and wrapper through chezmoi.
