function dpush --description 'Prompt for a commit message and publish staged dotfiles'
    if test (count $argv) -gt 0
        dall $argv
        return $status
    end
    read -P 'Enter commit message: ' msg; or return $status
    dall "$msg"
end
