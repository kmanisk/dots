function gcom --description 'Git add and commit outside managed dotfiles'
    test (count $argv) -gt 0; or return 2
    __fish_git_stage_guard; or return $status
    command git add .; or return $status
    command git commit -m (string join ' ' -- $argv); or return $status
end
