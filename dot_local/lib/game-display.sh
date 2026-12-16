# On-demand, shared Sway game display transaction. Sourced by Bash launchers.
# Only a single cooperating native-scale game session owns display changes.
game_scale_reserve() {
    game_scale_fd= game_scale_output= game_scale_old= game_scale_changed=0
    game_scale_conf="${XDG_CONFIG_HOME:-$HOME/.config}/sway/config.d/99-ui-scale.conf"
    # Steam may omit SWAYSOCK. Recover only the current user-manager Sway socket.
    if [[ -z "${SWAYSOCK:-}" ]]; then
        local socket
        socket=$(systemctl --user show-environment 2>/dev/null | sed -n 's/^SWAYSOCK=//p') || socket=
        if [[ -n "$socket" && -S "$socket" ]] && swaymsg -s "$socket" -r -t get_outputs >/dev/null 2>&1; then
            export SWAYSOCK="$socket"
        fi
    fi
    [[ -n "${SWAYSOCK:-}" ]] || return 0
    local dir="${XDG_RUNTIME_DIR:-/run/user/$UID}/game-display"
    mkdir -p -m 700 -- "$dir" || return 1
    exec {game_scale_fd}>"$dir/scale.lock" || return 1
    if ! flock -n "$game_scale_fd"; then
        printf '%s
' 'Game display already owned by another launcher; exit that game first.' >&2
        exec {game_scale_fd}>&-
        game_scale_fd=
        return 1
    fi
}
game_scale_config_identity() {
    if [[ -f "$game_scale_conf" ]]; then
        sha256sum -- "$game_scale_conf" | cut -d' ' -f1
    else
        printf 'absent
'
    fi
}
game_scale_begin() {
    [[ -n "${game_scale_fd:-}" ]] || return 0
    local outputs workspaces preferred selected
    outputs=$(swaymsg -r -t get_outputs 2>/dev/null) || return 0
    workspaces=$(swaymsg -r -t get_workspaces 2>/dev/null) || return 0
    preferred=$(jq -r '[.[]|select(.num==4)|.output] | if length==1 then .[0] else "" end' <<<"$workspaces") || return 0
    selected=$(jq -r --arg output "$preferred" '
        [.[]|select(.active)] as $a |
        (if $output!="" then [$a[]|select(.name==$output)]
         elif ($a|length)==1 then $a
         else [$a[]|select(.focused)] end) |
        if length==1 then .[0]|[.name,.scale]|@tsv else empty end' <<<"$outputs") || return 0
    [[ -n "$selected" ]] || return 0
    IFS=$'	' read -r game_scale_output game_scale_old <<<"$selected"
    [[ "$game_scale_output" =~ ^[A-Za-z0-9_.-]+$ && "$game_scale_old" =~ ^[0-9]+([.][0-9]+)?$ ]] || return 0
    awk -v s="$game_scale_old" 'BEGIN{exit !(s>1.01 || s<0.99)}' || return 0
    game_scale_saved_conf=$(game_scale_config_identity) || return 0
    if swaymsg -r output "$game_scale_output" scale 1.0 2>/dev/null | jq -e 'length>0 and all(.[];.success)' >/dev/null; then
        game_scale_changed=1
    else
        printf 'Game display: native scale request rejected; continuing.
' >&2
    fi
    return 0
}
game_scale_restore() {
    local current identity
    if [[ "${game_scale_changed:-0}" == 1 ]]; then
        current=$(swaymsg -r -t get_outputs 2>/dev/null | jq -r --arg n "$game_scale_output" '.[]|select(.active and .name==$n)|.scale') || current=
        identity=$(game_scale_config_identity) || identity=unknown
        # Respect manual changes, reloads, disconnected outputs, and changed persisted UI scale.
        if [[ "$identity" == "$game_scale_saved_conf" ]] && [[ "$current" == 1 || "$current" == 1.0 ]]; then
            swaymsg -r output "$game_scale_output" scale "$game_scale_old" 2>/dev/null | jq -e 'length>0 and all(.[];.success)' >/dev/null || printf 'Game display: restore failed; use ui-scale apply.
' >&2
        fi
        game_scale_changed=0
    fi
    if [[ -n "${game_scale_fd:-}" ]]; then
        flock -u "$game_scale_fd" || :
        exec {game_scale_fd}>&-
        game_scale_fd=
    fi
    return 0
}
