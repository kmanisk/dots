function mpv --description 'Launch mpv in tabbed view and dismiss scratchpad if active'
    swaymsg '[app_id="scratch-term"] move to scratchpad' >/dev/null 2>&1
    command mpv $argv
end
