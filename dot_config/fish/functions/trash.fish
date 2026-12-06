function trash --description 'Move files to the system trash'
    test (count $argv) -gt 0; or return 2
    if not type -q gio
        echo 'gio command not available' >&2
        return 127
    end
    command gio trash -- $argv; or return $status
    echo "Moved to trash: $argv"
end
