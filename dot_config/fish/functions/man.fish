function man --wraps man --description 'View man page with automatic mandible TUI fallback'
    if command man $argv 2>/dev/null
        return 0
    end

    if type -q mandible; and type -q $argv[1]
        mandible $argv
    else if type -q $argv[1]
        $argv[1] --help 2>&1 | bat -l help -p --paging=always
    else
        echo "No manual entry or executable found for $argv[1]"
        return 16
    end
end
