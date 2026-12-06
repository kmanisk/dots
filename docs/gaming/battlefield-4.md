# Battlefield 4 (Steam)

## Initial configuration — 2026-11-29

Steam AppID 1238860; installed at `/mnt/Games/SteamLibrary/steamapps/common/Battlefield 4`. User confirmed successful multiplayer entry and smooth gameplay with Proton-CachyOS 11.0-100, official bundled EA App and PunkBuster service tests, initially no launch options. No anti-cheat modifications. Native-resolution handling via existing Sway game workspace helper and optional `~/.local/bin/steam-native-scale mangohud %command%`; user reported smooth gameplay afterward. At cap configuration time Steam localconfig reported empty launch options; do not assume the wrapper is saved. User requested engine FPS cap only: created game-local `user.cfg` containing `GameTime.MaxVariableFps 120`. File readback verified, no other game settings or launch options modified. Runtime cap and sustained PunkBuster session acceptance pending. No new services.

## EA App on-demand startup (2026-11-29)

Verified Steam, BF4, EA, PunkBuster and Wine processes stopped. BF4 prefix `user.reg` contained EADM in HKCU Software\Microsoft\Windows\CurrentVersion\Run, pointing to EALauncher.exe -silentOs. On user request removed only that value offline, with original registry backed up at `/home/onyx/.local/state/bf4-ea-autostart.aq3rl84p/user.reg.before`; exact file readback verified. EA launch through Steam remains intended; no EA services, PunkBuster, launch options, login files or other prefixes changed. EA may recreate the value after an update; next launch and exit not yet tested. No watcher or additional service.
