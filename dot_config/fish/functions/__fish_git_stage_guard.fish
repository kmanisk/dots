function __fish_git_stage_guard --description 'Refuse implicit staging in the managed dotfiles repository'
    set -l repo (command git rev-parse --show-toplevel 2>/dev/null); or return 1
    set -l dots (command chezmoi source-path 2>/dev/null); or return 1
    if test (path resolve "$repo") = (path resolve "$dots")
        echo 'Dotfiles: stage intended files explicitly, then use dots-publish.' >&2
        return 2
    end
end
