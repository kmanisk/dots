function ffile --description 'Fuzzy find a file and open it in Neovim'
    set -l target (__fish_picker_paths f | command fzf --read0 --print0 --no-multi --layout reverse --border         --preview-window 'right,50%'         --preview 'timeout 0.5s head -c 65536 -- {} | timeout 0.8s bat --color=always --style=numbers --line-range=:120 --file-name {} -' | string split0)
    test (count $target) -eq 1; or return
    test -f "$target[1]"; or return
    nvim -- "$target[1]"
end
