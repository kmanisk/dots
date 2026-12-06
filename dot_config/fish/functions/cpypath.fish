function cpypath --description 'Copy absolute path to the Wayland clipboard'
    if test (count $argv) -ne 1; or not test -e "$argv[1]"
        echo 'Usage: cpypath EXISTING_PATH' >&2
        return 1
    end
    set -l resolved (realpath -- "$argv[1]"); or return $status
    printf '%s' "$resolved" | clip
    or return $status
    echo 'Path copied to clipboard.'
end
