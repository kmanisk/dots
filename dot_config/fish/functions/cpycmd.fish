function cpycmd --description 'Run a command with literal arguments and copy its output'
    if test (count $argv) -eq 0
        echo 'Usage: cpycmd COMMAND [ARG ...]' >&2
        return 2
    end
    $argv | clip
    set -l result $pipestatus
    for rc in $result
        test $rc -eq 0; or return $rc
    end
    echo 'Command output copied to clipboard.'
end
