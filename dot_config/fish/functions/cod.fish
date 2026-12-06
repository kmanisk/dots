function cod --description 'Jump to the coding directory'
    for dir in "$HOME/Documents/coding" "$HOME/coding" "$HOME/Coding" "$HOME/Projects" "$HOME/projects"
        if test -d "$dir"
            cd -- "$dir"
            return $status
        end
    end
    mkdir -p -- "$HOME/coding"; and cd -- "$HOME/coding"
end
