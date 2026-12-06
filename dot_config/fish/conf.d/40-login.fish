# ==============================================================================
# 40-login.fish — TTY1 Graphical Session Autostart
# ==============================================================================

if status is-login
    if test -z "$DISPLAY" -a -z "$WAYLAND_DISPLAY" -a "$XDG_VTNR" = 1
        "$HOME/.local/bin/launch-desktop"
        if test $status -eq 0
            exit
        else
            echo "Desktop session exited with error ($status). Dropping to interactive shell on tty1..."
        end
    end
end
