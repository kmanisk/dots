function cpytree --description 'Copy a bounded directory tree to the Wayland clipboard'
    set -l p .
    if set -q argv[1]
        set p $argv[1]
    end
    test -d "$p"; or return 1
    if type -q tree
        command tree -L 3 -I 'node_modules|next|build|.git|target|dist|__pycache__|Cloud|GoogleDrive' -- "$p" | clip
    else
        command find "$p" -maxdepth 3 \( -name .git -o -name node_modules -o -name target -o -name Cloud -o -name GoogleDrive \) -prune -o -not -path '*/.*' -print | clip
    end
    set -l result $pipestatus
    for rc in $result
        test $rc -eq 0; or return $rc
    end
    echo 'Directory tree copied to clipboard.'
end
