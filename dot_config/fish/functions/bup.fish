function bup --description 'Start BridgeDev user service'
    set -l state (command systemctl --user show --property=ActiveState --value bridge-dev.service)
    or return $status
    switch "$state"
        case active
            echo 'BridgeDev is already running.'
            return 0
        case inactive failed
            command systemctl --user start bridge-dev.service; and echo 'BridgeDev started successfully.'
        case '*'
            printf 'BridgeDev state: %s; no action taken.\n' "$state" >&2
            return 1
    end
end
