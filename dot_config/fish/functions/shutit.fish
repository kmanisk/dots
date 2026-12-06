function shutit --description 'Save the Sway session and shut down without publishing dotfiles'
    if set -q SWAYSOCK
        command sway-session-save --all --quiet; or return $status
    end
    systemctl poweroff
end
