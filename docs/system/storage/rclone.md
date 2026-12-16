# Rclone Cloud Storage Architecture & Google Drive Mount Reference

Comprehensive specification and operational guide for the on-demand, zero-idle-RAM Google Drive integration on CachyOS.

---

## 1. Architectural Overview & Philosophy

In accordance with system resource discipline (anti-bloat and zero unnecessary background daemons), cloud storage integration is configured strictly for **on-demand access**:

* **Zero Idle RAM Overhead:** No continuous background sync daemons or idle `rclone` processes consume memory. After the idle unmount completes, there is no resident rclone mount process; accesses to the automount path can wake it again.
* **Kernel-Level Automount:** Handled natively via systemd kernel automounting (`x-systemd.automount`).
* **Automatic Idle Eviction:** Mounts automatically disconnect and terminate their background process after 2 minutes (120 seconds) of inactivity (`x-systemd.idle-timeout=120`).
* **Btrfs Cache Protection:** The local VFS read/write cache directory is flagged with `chattr +C` (no-CoW) to eliminate filesystem fragmentation on Btrfs.
* **Fast Path Traversal:** Root folder ID caching in `rclone.conf` prevents redundant directory traversal calls to the Google Drive API.

---

## 2. Mount Point & Filesystem Configuration

### Mount Parameters (`/etc/fstab`)

The mount is defined in `/etc/fstab` with strict user mapping and timeouts:

```fstab
gdrive: /mnt/cloud/GoogleDrive rclone rw,noauto,nofail,_netdev,x-systemd.automount,x-systemd.idle-timeout=120,allow_other,uid=1000,gid=1000,args2env,config=/home/onyx/.config/rclone/rclone.conf,cache_dir=/home/onyx/.cache/rclone,vfs_cache_mode=full,vfs_cache_max_size=5G,dir_cache_time=12h,poll_interval=0 0 0
```

### Key Options Explained

| Parameter | Purpose |
| :--- | :--- |
| `noauto,nofail` | Prevents boot hangs if offline; boot proceeds without waiting for network. |
| `_netdev` | Flags filesystem as requiring active network connectivity. |
| `x-systemd.automount` | Creates an on-demand virtual trigger on `/mnt/cloud/GoogleDrive`. Accessing the directory invokes the mount and may wait for Google Drive network requests. |
| `x-systemd.idle-timeout=120` | Unmounts the filesystem and terminates the rclone process after 2 minutes of idle time. |
| `allow_other,uid=1000,gid=1000` | Ensures user ownership and standard file access permissions across graphical and CLI applications. |
| `vfs_cache_mode=full` | Supports random-access reads and writes, local file caching, and streaming. |
| `vfs_cache_max_size=5G` | Targets a 5 GB VFS cache limit; open files and pending writes can temporarily exceed it. |
| `dir_cache_time=12h` | Caches directory entries in the running mount for up to 12 hours; the cache is lost on unmount. Polling is disabled. |

### Permissions Configuration (`/etc/fuse.conf`)

To allow regular user ownership mapping with `allow_other`, `/etc/fuse.conf` requires:

```conf
user_allow_other
```

---

## 3. Storage Hierarchy & Remote Organization

The Google Drive remote (`gdrive:`) is structured strictly into 5 top-level categories. No loose files or unsorted folders reside in the remote root directory.

```
/mnt/cloud/GoogleDrive/ (gdrive:)
├── 1_Documents/
│   ├── Academics/                 # Practicals, course projects, research presentations
│   ├── Books to Read/             # Literature and reference epubs/documents
│   ├── Career/Resume/             # Resumes, CVs, and SheetsResume templates
│   ├── Identity/                  # Aadhar cards, certificates, transit receipts
│   ├── Notes_and_Configs/         # Documentation, guides, and text notes
│   └── Work/                      # Professional work archives
│
├── 2_Media/
│   ├── Camera_and_Photos/         # Phone captures, WhatsApp image archives
│   ├── Recorded Lectures/         # University semester lecture recordings
│   └── Screen_Recordings_OK/      # Video recordings and captures
│
├── 3_Gaming/
│   ├── BF1/                       # Battlefield 1 assets and configs
│   ├── BLOODBORNE/                # Bloodborne assets and archives
│   ├── CS 1.6/                    # Counter-Strike 1.6 portable configurations
│   ├── CSGO CONFIG BACKUP/        # Legacy CS:GO configs and autoexecs
│   ├── DS3/                       # Dark Souls III tools and references
│   ├── Mods/                      # General gaming mods
│   ├── Mods Folder IMP/           # Priority game mods archive
│   ├── MSI_and_RTSS_Profiles/     # Afterburner and RivaTuner telemetry profiles
│   ├── Old_PC_Game_Saves/         # Preserved historical game saves
│   ├── PUBG/                      # PUBG backup files
│   └── Steam_User_875656642/      # Steam user configuration and cloud data
│
├── 4_Backups/
│   ├── Backup/                    # Generic backup bundles
│   ├── Custom_OS_ISOs/            # Lightweight OS installation images
│   ├── Daily Drivers/             # Essential tools, scripts, and Goldberg emulator saves
│   ├── Everything/                # Preserved documents and cert archives
│   ├── Firefox Backup/            # Browser profile backups
│   ├── Linux/                     # Linux testing recordings and archives
│   ├── Loose_Files/               # Archived miscellaneous root files
│   ├── Misc_Archive_NNNNNNAANNA/  # Legacy MSI and compressed document archives
│   ├── OLD/                       # Historical data snapshots
│   ├── PC/                        # PC utilities and AutoHotkey scripts
│   ├── PC BACKUP/                 # Portable installers and app tools
│   ├── Ryzen5/                    # Hardware invoices and system profiles
│   ├── Safe_Contacts/             # Exported contacts (.vcf)
│   └── SmartTubeBackup/           # SmartTube configuration backups
│
└── 5_Inbox_Temp/
    └── Temp/                      # Consolidated staging directory for transfers
```

---

## 4. Helper Script Reference (`~/.local/bin/gdrive`)

A dedicated CLI script provides instant status inspection and manual control:

```bash
gdrive status    # Check if currently active (in use) or idle (unmounted, 0 MB RAM)
gdrive up        # Manually wake / trigger the mount
gdrive down      # Normal unmount after closing files and finishing transfers
gdrive path      # Print the mount location
```

### Implementation and access

The helper is managed by chezmoi at `dot_config/scripts/storage/executable_gdrive`. It resolves systemd mount unit names from `/mnt/cloud/GoogleDrive` with systemd-escape. Status is read-only and does not access the cloud. The up action checks the automount, bounds directory access to 30 seconds, and verifies the mount is active. Down is an explicit normal systemd stop, not a forced/lazy unmount: close cloud files and finish transfers first. The automount remains armed. `gdrive path` prints the current mount path.

Open in Thunar via Ctrl+L and enter `/mnt/cloud/GoogleDrive`. Do not create a compatibility symlink under the home directory: recursive metadata traversal could trigger the remote mount.

### Current relocation (2026-12-09)

**2026-12-09 Google Drive relocation (deployed):** Moved the existing systemd rclone automount to /mnt/cloud/GoogleDrive, outside home. The intermediate cloud directory prevents ordinary top-level /mnt listings from directly statting the automount. No home compatibility symlink. Old mount was inactive, no rclone process, zero VFS metadata files; stopped old automount, changed only its fstab target, armed the new automount, removed empty old directory, and deployed the updated gdrive helper. Read-only cold access succeeded in 1.507 s, top-level /mnt listing in 10 ms without activating rclone. Verified fuse.rclone at the new location, no cloud mount under home, zero VFS write metadata, generated automount and unchanged 120-second idle timeout. Existing cache, credentials, local disk mounts and cloud data preserved. Backup: /var/backups/gdrive-mnt-relocation.Q52WoVcG/. No force unmount, new daemon or publication.

Recursive scans of /mnt/cloud or /mnt itself can still trigger the automount. Use filesystem-bound scans (ncdu -x /home/onyx or du -x), and explicitly exclude /mnt/cloud for recursive scans of /mnt. The local VFS cache remains in ~/.cache/rclone; it is local disk usage, not a traversal of the remote drive. The old November relocation below is historical and superseded. For rollback, close cloud files and finish uploads, allow normal unmount, stop the new automount, recreate the old empty directory, restore the saved fstab and helper files, reload systemd and start the old automount. Never force unmount a busy mount.

### Historical relocation (2026-11-27; superseded 2026-12-09)

User authorized moving the systemd automount outside /mnt to isolate network metadata requests from local disk browsing. Before migration, the old mount was inactive, the automount waiting, rclone absent and cache metadata empty. Changed only the Google Drive fstab mountpoint, stopped the idle old automount, reloaded systemd, armed the new automount and removed the empty old directory with rmdir. Local NTFS mounts, cloud contents, cache and credential file were preserved. A cold read-only directory listing at the new path succeeded in 1.288 s; /mnt listing with cold cloud stayed at 3.58 ms without mounting it, and warm-cloud /mnt listings took 3.21–5.11 ms. Previous cloud statfs measured 469 ms. Idle timeout remains 120 seconds. Helper up/status/path tested. No new persistent sync service. Automatic idle unmount verified live: mount entered active state at 21:17:27 IST and inactive state at 21:20:08 IST on 2026-11-27, with the automount still waiting, timeout 120 seconds, and no rclone process.

Backup: `/var/backups/gdrive-relocation.28J1gw/` (original fstab and helper); user helper backup `~/.local/state/gdrive-before-relocation-20261127`. For rollback, first finish all transfers, ensure the new mount is idle/unmounted, stop the new automount, recreate the empty /mnt/gdrive directory, restore the saved fstab, reload systemd, start mnt-gdrive.automount, and reconcile the helper and documentation. Never force unmount a busy mount.

---

## 5. Security & Secret Handling

* **Credentials Location:** `~/.config/rclone/rclone.conf`.
* **Credential ownership:** As verified on 2026-11-27, the file is mode 0600 root:onyx and the root-run systemd mount works. Ordinary user-level rclone CLI may be unable to read it. This pre-existing ownership issue was deliberately left unchanged during relocation; resolve separately before relying on direct user-level transfers. Never expose credential contents.
* **Dotfile Exclusion:** Never track `~/.config/rclone/rclone.conf` in unencrypted Git or plain chezmoi commits (RULE 6).
* **Encryption Policy:** If synchronizing via chezmoi, encrypt the entire file using age:
  ```bash
  chezmoi add --encrypt ~/.config/rclone/rclone.conf
  ```
* **OAuth Safety:** Google Cloud client credentials used for rclone should be dedicated desktop application credentials with user rate quotas.

---

## 6. Technical Limitations & Gaming Policy

1. **Storage and Viewing Only:**
   * This integration is designated strictly for file storage, browsing, media playback, and backups.
2. **Proton / Steam Incompatibility:**
   * Running Windows games via Steam Proton directly from the cloud mount is unsupported. Proton requires creating POSIX symlinks inside `compatdata/<appid>/pfx/dosdevices/` (`c:`, `z:`). Google Drive FUSE does not support POSIX symlink creation, causing Proton to immediately abort upon execution.
   * Games must always be installed on local NVMe storage (`/mnt/Games/SteamLibrary`).
3. **Bulk Transfers:**
   * For large file transfers (>1 GB), prefer direct CLI copy operations rather than copying through GUI file managers:
     ```bash
     rclone copy /path/to/source gdrive:4_Backups/ -P
     ```
   * Use `--dry-run` when testing `rclone sync` operations to prevent accidental deletions.
