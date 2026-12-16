# Shared capture policy: exact focused workspace number, not app/title guesses.
capture_workspace_number() {
    local ipc
    if [ -n "${SWAYSOCK:-}" ] || [ -n "${WAYLAND_DISPLAY:-}" ]; then
        ipc=swaymsg
    else
        ipc=i3-msg
    fi
    "$ipc" -t get_workspaces 2>/dev/null | jq -r '.[] | select(.focused == true) | .num' 2>/dev/null || true
}

capture_gaming_workspace() {
    case "$(capture_workspace_number)" in
        3|4) return 0 ;;
        *) return 1 ;;
    esac
}
