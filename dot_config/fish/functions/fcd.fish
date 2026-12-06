function fcd --description 'Fuzzy find directory with bounded preview and cd'
    set -l dir (__fish_picker_paths d | command fzf --read0 --print0 --no-multi --height 40% --border         --preview 'timeout 0.5s ls -1AU --color=never -- {} | head -n 80' | string split0)
    test (count $dir) -eq 1; or return
    test -d "$dir[1]"; or return
    cd -- "$dir[1]"
end
