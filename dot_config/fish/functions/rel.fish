function rel --description 'Reload Fish environment, aliases and keybindings without restarting the session'
    set -l cfg "$__fish_config_dir"
    for part in 00-env 20-aliases
        source "$cfg/conf.d/$part.fish"; or return $status
    end
    if status is-interactive
        source "$cfg/conf.d/30-bindings.fish"; or return $status
    end
    source "$cfg/config.fish"; or return $status
    echo 'Fish configuration reloaded; prompt initialization and login hooks unchanged.'
end
