function __fish_picker_paths --description 'Stream bounded local paths for the fuzzy pickers'
    set -l kind $argv[1]
    set -l cwd (pwd -P)
    set -l opts --threads 4 --one-file-system --print0         --exclude .git --exclude node_modules --exclude target --exclude __pycache__         --exclude .venv --exclude .cache --exclude .snapshots
    switch $kind
        case d f
            set -a opts --type $kind
        case both
            set -a opts --type d --type f
        case '*'
            return 2
    end
    if test "$kind" = d; or contains -- --shallow $argv
        set -a opts --max-depth 4
    end
    if test "$cwd" = (realpath -- "$HOME")
        # Do not even descend into Cloud: its automount must stay asleep.
        set -a opts --exclude /Cloud
    else if test "$cwd" = "$HOME/Cloud"
        set -a opts --exclude /GoogleDrive
    else if test "$kind" != d
        # Keep dotfiles searchable within an explicitly selected project.
        set -a opts --hidden
    end
    command fd $opts 2>/dev/null
end
