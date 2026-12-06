# Morning alarm (retired 2026-11-27)

> Historical evidence, archived 2026-11-27. Do not use as current configuration or execute old recovery commands without re-verification.

**Historical reference only.** Removed alarm, alarm-start, alarm-morning and alarm-stop from live and canonical sources at user request. Dedicated alarm units/timers absent; obsolete fixture test retired. Tracks/logs retained. Rollback files: ~/.local/state/system-tools-backup.rqC1fo/alarm. Do not restore automatically.

Verified locally on 2026-11-17. This is an opt-in, **one-time alarm**, not a daily timer or persistent process.

## Owning implementation

- Chezmoi sources: `dot_local/bin/executable_alarm-morning`, `executable_alarm-start`, `executable_alarm-stop`.
- Installed user commands: `~/.local/bin/alarm-morning`, `alarm-start`, `alarm-stop`. Update the canonical chezmoi sources first; the reviewed scripts were installed with targeted copies, not a full chezmoi apply.
- Offline test: `bash scripts/test-alarm-morning.sh` (isolated fake player/audio/systemd tools, no output).
- Tracks: `~/Music/Alarms/undertaker.mp3` (symlink to valid MP3) and `satisfaction.mp3`.
- Dependencies: Bash, mpv, coreutils timeout, systemd-run/user manager, PipeWire Pulse-compatible audio; pactl used for preferred-sink discovery.
- Historical log: `~/.local/state/alarm-morning.log`.
- Original installed-script backups: `~/.local/state/alarm-morning/backups/20261117-113710/`.

## One-time operator workflow

`alarm-morning --check` validates dependencies and both tracks without sound.

`alarm-start --dry-run` shows the next 05:30 activation; it **never executes any installed worker**. A future date may be passed for preview.

`alarm-start` schedules the next 05:30 local time at least 60 seconds ahead. `alarm-start YYYY-MM-DD` chooses a specific future date. Only this explicit command creates a transient user systemd timer/service. No daily enabled unit and no resident sleeper. Check with `systemctl --user list-timers alarm-morning.timer`.

`alarm-stop` cancels just the dedicated pending timer and/or active alarm service; it does not use filename-based pkill and cannot kill unrelated mpv sessions. `alarm-stop --status` inspects units. No sudo, new package, or permanent service was installed.

The timer uses a single dated OnCalendar trigger with AccuracySec=1s, Persistent=false. The transient user service uses KillMode=control-group, TimeoutStopSec=8s, RuntimeMaxSec=7200 and --collect. It does not modify other services.

## Audio and schedule

| Local time | Track | Playback bound |
| --- | --- | --- |
| 05:30 | Undertaker | up to 270 seconds |
| 05:35 | Undertaker | up to 270 seconds |
| 05:40 | Undertaker | up to 270 seconds |
| 05:45 | Satisfaction | loop until dismissed, bounded by two-hour service runtime |

The worker checks the exact calendar date and skips stages over 75 seconds late (after sleep/suspend), rather than bursting missed alarms on resume or playing on a later day. It selects the preferred specifically configured Boult Bluetooth sink, otherwise laptop analog, otherwise the current default. It targets just the mpv stream using PULSE_SINK and --volume=90, without changing the global default device, hardware volume or mute state. If the physical sink is muted or its volume is low, the alarm might not be audible; changing the user's master mixer automatically was deliberately removed. A failed audio player attempts the next sink. Short stages use both mpv length and bounded timeout-kill; desktop notifications are best effort.

User timers cannot guarantee waking a suspended or powered-off laptop. An actual unattended next-morning run, audible playback, Bluetooth mid-track handoff, reboot wake, and full two-hour cap are not yet verified.

## Failure cause and acceptance

The original one-off transient unit started after midnight on 2026-11-17 and logged playback at 05:30, 05:35 and 05:40. At 05:45:54 it stopped; a nested timeout/mpv child remained and systemd SIGKILLed it at 05:46:04, resulting in Result=timeout. The previous alarm-stop used broad pkill filename matches.

A first dry-run of the scheduler mistakenly called the **old installed worker** with --check; that old worker began playing at 11:32. The three exact test process IDs were stopped and the Boult sink hardware volume was restored to its pre-test 100%. The launcher was corrected to return before invoking any worker on dry-run, and refuses old/unrecognized worker code on normal scheduling.

After remediation: three script syntax checks passed; isolated fixture passed silent dry-run, skip of missed alarms, failure from Bluetooth to analog, no global sink mutation, mock scheduling and scoped stopping. Both real MP3s decoded with mpv --ao=null (no sound). A separate dummy user systemd timer ran with /usr/bin/true as its target and confirmed proper date and timer properties; it was then removed. Installed script SHA256 values match the managed sources. Resetting the historical failed unit yielded zero failed user units. No actual alarm timer is currently armed, and no alarm audio player remains running.

The original scripts are retained in the backup folder for forensic comparison; do not restore their unsafe process and volume handling without review.
