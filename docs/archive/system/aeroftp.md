# AeroFTP on CachyOS

**Retired from current Linux installation (2026-12-02):** aeroftp-bin is absent from pacman and the aeroftp command unavailable. Historical setup/recovery documentation only. AUR manifest still lists the package; review discrepancy before provisioning. Do not reinstall merely to match this guide.

Verified installed on 2026-11-09 using the upstream-maintained AUR binary package.

## Purpose and architecture

AeroFTP is a cross-platform desktop client built with Rust, Tauri 2, React and WebKitGTK on Linux. It supports FTP/FTPS, SFTP/SCP, WebDAV, S3-compatible object storage, Google Drive, MEGA, OneDrive and other supported cloud services. It is an optional, on-demand GUI file-transfer application, not a system service.

- Source: https://github.com/axpdev-lab/aeroftp
- Linux Google Drive setup: https://docs.aeroftp.app/providers/google-drive
- Package: `aeroftp-bin` (AUR), recorded in `packages/aur-explicit.txt`
- Verified installed version: `4.2.7-1`
- GUI command: `aeroftp` (installed `/usr/bin/aeroftp`)
- CLI: `aeroftp-cli`; verified `aeroftp-cli --version` prints `aeroftp 4.2.7`
- Desktop launcher: `/usr/share/applications/AeroFTP.desktop`, Name `AeroFTP`, Exec `/usr/bin/aeroftp %U`
- Runtime: `webkit2gtk-4.1 2.54.2-1`; `gtk3`, `libsecret`, `gnome-keyring` already available
- Package manager: `paru`; install/update with `paru -S --needed aeroftp-bin` (after normal full-system update practice when necessary)

## Installation evidence and lifecycle

AUR PKGBUILD was reviewed before installation. The upstream `4.2.7` .deb passed SHA-256 and Sigstore identity verification (`Verified OK`). The AUR package removes the Debian-specific system update helper; on Arch, use `paru`/pacman instead of an in-app .deb installer. Native `.deb` packaging avoids a reported AppImage graphics problem on some Linux GPU drivers.

Existing pacman transaction hooks created Snapper root snapshots 458/459 (dependencies) and 460/461 (AeroFTP). Only required dependencies and AeroFTP were installed, without upgrades/removals. Installed command, package version, desktop entry, and icon/MIME registration were verified; no background service was enabled. The on-demand service audit reported zero outstanding lifecycle findings.

Remote Desktop Commander shells may not export `WAYLAND_DISPLAY` or `SWAYSOCK`; starting a GUI there is not a valid window test. Launch AeroFTP from Sway's application launcher or a terminal in the actual desktop session. Native graphical rendering and Google Drive sign-in remain user acceptance checks.

## Google Drive and upload integrity

AeroFTP has its **own Google Drive OAuth2 sign-in**; its credentials are separate from the Windows `rclone gdrive:` remote. Selecting Google Drive and authorizing through the browser is necessary to use that provider. Do not store OAuth tokens or secrets in chezmoi.

Provider support does not establish that a 142 GB Google Drive upload can be resumed across application restarts. Verify restart-safe behavior with a small test file before relying on it. Retain original recordings until a completed upload and remote file integrity have been checked. Do not claim cross-restart resumable transfer support without testing that exact backend.

## Read-only checks

```sh
pacman -Q aeroftp-bin webkit2gtk-4.1
aeroftp-cli --version
grep -E '^(Name|Exec|Icon|Categories)=' /usr/share/applications/AeroFTP.desktop
system-residency-audit
```
