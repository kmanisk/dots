# ==============================================================================
# 10-prompt.fish — Starship Prompt & Zoxide Integration
# ==============================================================================

# Prompt and directory-jump hooks are only needed by interactive shells.
status is-interactive; or return

if type -q starship
    starship init fish | source
end

if type -q zoxide
    zoxide init --cmd cd fish | source
end
