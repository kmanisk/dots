#!/bin/sh
# Reload tmux theme when theme-set switches system theme
if command -v tmux >/dev/null 2>&1 && tmux list-sessions >/dev/null 2>&1; then
    tmux source-file ~/.local/state/theme/tmux-theme.conf 2>/dev/null || true
fi
