function bdown --description 'Stop BridgeDev user service'
    set -l state (command systemctl --user show --property=ActiveState --value bridge-dev.service)
    or return $status
    switch "$state"
        case inactive failed
            echo 'BridgeDev is already stopped.'
            return 0
        case active
            command systemctl --user stop bridge-dev.service; and echo 'BridgeDev stopped successfully.'
        case '*'
            printf 'BridgeDev state: %s; no action taken.\n' "$state" >&2
            return 1
    end
end
