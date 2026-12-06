function dall --description 'Publish only explicitly staged dotfile changes'
    if test (count $argv) -eq 0
        command dots-publish 'update dotfiles'
    else
        command dots-publish (string join ' ' -- $argv)
    end
end
