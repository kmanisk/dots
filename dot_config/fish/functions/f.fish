function f --description 'Bounded fuzzy search: enter a directory or open a file'
    set -l target (__fish_picker_paths both | command fzf --read0 --print0 --no-multi --layout reverse --border --with-shell '/bin/sh -c' --preview 'if [ -d {} ]; then timeout 0.5s ls -1AU --color=never -- {} | head -n 80; else timeout 0.5s head -c 65536 -- {} | timeout 0.8s bat --color=always --style=numbers --line-range=:120 --file-name {} -; fi' | string split0)
    test (count $target) -eq 1; or return
    if test -d "$target[1]"
        cd -- "$target[1]"
    else if test -f "$target[1]"
        nvim -- "$target[1]"
    end
end
