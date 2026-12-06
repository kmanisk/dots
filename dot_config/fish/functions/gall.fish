function gall --wraps dall --description 'Publish staged dotfile changes'
    if test (count $argv) -eq 0
        dall 'update dotfiles'
    else
        dall $argv
    end
end
