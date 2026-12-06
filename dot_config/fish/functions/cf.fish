function cf --description 'Copy file contents to the Wayland clipboard'
    if test (count $argv) -ne 1; or not test -f "$argv[1]"
        echo 'Usage: cf FILE' >&2
        return 1
    end
    clip "$argv[1]"; or return $status
    echo "Copied $argv[1] to clipboard."
end
