# Shared on-demand ASUS profile transaction. No resident process.
game_power_read() {
    local p
    IFS= read -r p < /sys/firmware/acpi/platform_profile || return 1
    case "$p" in quiet|balanced|performance) printf '%s\n' "$p";; *) return 1;; esac
}
game_power_begin() {
    game_power_fd= game_power_old= game_power_changed=0
    local dir="${XDG_RUNTIME_DIR:-/run/user/$UID}/nonsteam-run"
    mkdir -p -m 700 -- "$dir" || return 1
    exec {game_power_fd}>"$dir/asus-profile.lock" || return 1
    if ! flock -n "$game_power_fd"; then
        printf 'Game power: profile owned by another launcher.\n' >&2
        exec {game_power_fd}>&-
        game_power_fd=
        return 1
    fi
    game_power_old=$(game_power_read) || return 1
    if [[ "$game_power_old" != performance ]]; then
        # Mark intent before the write so failure cleanup can recover partial changes.
        game_power_changed=1
        asusctl profile set Performance >/dev/null || return 1
        [[ $(game_power_read) == performance ]] || return 1
    fi
}
game_power_restore() {
    local current
    if [[ "${game_power_changed:-0}" == 1 ]]; then
        current=$(game_power_read) || current=
        # Respect changes by the user or existing AC/battery profile automation.
        if [[ "$current" == performance ]]; then
            if ! asusctl profile set "${game_power_old^}" >/dev/null ||
               [[ $(game_power_read) != "$game_power_old" ]]; then
                printf 'Game power: could not restore %s profile.\n' "$game_power_old" >&2
            fi
        fi
        game_power_changed=0
    fi
    if [[ -n "${game_power_fd:-}" ]]; then
        flock -u "$game_power_fd" || :
        exec {game_power_fd}>&-
        game_power_fd=
    fi
    return 0
}
