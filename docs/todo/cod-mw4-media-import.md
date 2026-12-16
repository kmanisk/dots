# TODO — Import COD MW4 recordings into Waydroid shared media

Status: Pending (deferred; do not start automatically).
Added: 2026-12-01. Estimated download: 132 GB; verify before starting.

## Checklist

- [ ] Read AGENTS.md and current system, rclone, media-library and Waydroid documentation; run agent-context system.
- [ ] Inventory COD MW4 recordings in Google Drive `2_Media/Game_Recordings`; compare with existing `/mnt/Games/Other/Media/COD MW4/`.
- [ ] Verify Games mount, free capacity and existing transfer jobs.
- [ ] Download missing recordings directly to the existing Games media library using a resumable tracked rclone transfer. Avoid root partition caches, duplicates and overwrites.
- [ ] Record job ID, logs, exit status and checksum verification. Preserve cloud originals.
- [ ] Verify recordings are accessible under Android `/sdcard/Shared/`; test Google Photos indexing separately. Do not initiate cloud uploads without approval.
- [ ] Add this pending task to Notion when the connector is available.

References: `docs/system/storage/media-library.md`, `docs/system/storage/rclone.md`, `docs/virtualization/waydroid/waydroid.md`.

The previous Drive media import intentionally excluded COD MW4. This TODO is not authorization to start the download automatically.
