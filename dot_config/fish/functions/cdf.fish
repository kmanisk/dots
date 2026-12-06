function cdf --description 'Bounded fuzzy search: enter a directory or the parent of a file'
    set -l sel (__fish_picker_paths both --shallow | command fzf --read0 --print0 --no-multi | string split0)
    test (count $sel) -eq 1; or return
    if test -d "$sel[1]"
        cd -- "$sel[1]"
    else if test -f "$sel[1]"
        cd -- (path dirname -- "$sel[1]")
    end
end
