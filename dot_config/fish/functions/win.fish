# One installed Windows VM: native Nano11 on-demand. X-Lite was removed.
# All common desktop shortcuts, Fish actions and menus remain version-neutral.
function win --description 'Control the native Windows VM (Nano11)'
    set -l args $argv
    if set -q args[1]; and contains -- $args[1] 10 win10 xlite
        echo 'win: Windows 10 X-Lite was removed. See docs/virtualization/windows/windows-vm-rebuild-guide.md.' >&2
        return 1
    end
    if set -q args[1]; and contains -- $args[1] 11 win11 nano
        set -e args[1]
    end
    if set -q args[1]; and contains -- $args[1] switch select use
        set -l mode $args[1]
        if test (count $args) -ne 2
            echo 'Usage: win select 11 | win switch 11' >&2
            return 2
        end
        command windows-backend select $args[2]; or return $status
        if test $mode = switch
            command nano11 launch
        end
        return $status
    end
    set -l action status
    if set -q args[1]
        set action $args[1]
        set -e args[1]
    end
    if test (count $args) -gt 0
        echo 'win: unexpected arguments. Run win help.' >&2
        return 2
    end
    switch $action
        case help -h --help
            printf '%s\n' \
                'win [status]      Show Nano11 status (installed Windows VM)' \
                'win start         Open/focus Windows on workspace 5' \
                'win stop          Gracefully shut down Windows' \
                'win force-stop    Emergency poweroff (requires confirmation)' \
                'win logs          Follow QEMU logs (Ctrl+C exits)' \
                'win menu          Show the five-action Windows menu' \
                'win here          Move Windows to current workspace' \
                'win reconnect     Reopen Looking Glass client' \
                'win restart       Graceful Windows restart' \
                'win rdp           Open localhost RDP recovery' \
                'win current       Show active/default Windows backend' \
                'win select 11     Retain Nano11 as Windows backend' \
                'win switch 11     Retain selection and open Nano11' \
                'Windows 10 X-Lite was removed; no guest autostarts.'
        case current
            printf 'Selected: %s\n' (command windows-backend selected)
            printf 'Active: %s\n' (command windows-backend active)
            printf 'Effective: %s\n' (command windows-backend resolve)
        case status
            command nano11 status
            win current
        case menu
            command rofi-windows
        case start open launch
            command nano11 launch
        case stop
            command nano11 stop
        case force-stop
            command nano11 force-stop
        case logs log
            command nano11 logs
        case here
            command nano11 here
        case reconnect
            command nano11 glass
        case restart
            command nano11 restart
        case rdp
            command nano11 rdp
        case fps-on fps-off
            echo 'win: Looking Glass FPS/UPS overlay is toggled with Right Ctrl + D.' >&2
            return 2
        case source-status client-status
            echo 'win: these diagnostics belonged to the removed Windows 10 experiment.' >&2
            return 2
        case '*'
            printf 'win: unknown action: %s\nRun win help.\n' "$action" >&2
            return 2
    end
end
