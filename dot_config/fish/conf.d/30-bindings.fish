# ==============================================================================
# 30-bindings.fish — Keybindings (Top-Row Right-Hand Sequence: U, O, P, [, ])
# ==============================================================================

# Noninteractive scripts have no command line editor.
status is-interactive; or return

# Helper function: Smart uall (runs uall if prompt is empty; otherwise kills line)
function __fish_smart_uall --description 'Run uall on empty prompt, otherwise clear line'
    set -l cmd (commandline)
    if test -z "$cmd"
        commandline -r 'uall'
        commandline -f execute
    else
        commandline -f backward-kill-line
    end
end

# Helper function: Smart sudo toggle (prepends sudo or recalls last command with sudo)
function __fish_toggle_sudo --description 'Prepend or toggle sudo on command line'
    set -l cmd (commandline)
    if test -z "$cmd"
        commandline -r "sudo $history[1]"
    else if string match -q "sudo *" "$cmd"
        commandline -r (string sub -s 6 "$cmd")
    else
        commandline -r "sudo $cmd"
    end
end

# Helper function: Fuzzy directory jump and repaint
function __fish_fuzzy_cd --description 'Fuzzy directory jump with preview'
    fcd
    commandline -f repaint
end

# File-only picker; leave the pending shell command intact.
function __fish_fuzzy_file --description 'Fuzzy find file and open in Neovim'
    ffile
    commandline -f repaint
end

# Define each binding once; install the same map in default and insert modes.
function __fish_install_workstation_bindings --argument-names mode
    bind -M $mode \cu '__fish_smart_uall'
    bind -M $mode \e\[105\;5u 'concord; commandline -f repaint'
    bind -M $mode \co 'btop; commandline -f repaint'
    bind -M $mode \cp 'yazi; commandline -f repaint'
    bind -M $mode \e\[91\;5u '__fish_fuzzy_cd'
    bind -M $mode \x1d '__fish_fuzzy_file'
    bind -M $mode \e\[93\;5u '__fish_fuzzy_file'
    bind -M $mode \x1f '__fish_toggle_sudo'
end

function fish_user_key_bindings
    __fish_install_workstation_bindings default
    if bind -M insert >/dev/null 2>&1
        __fish_install_workstation_bindings insert
    end
end

fish_user_key_bindings
