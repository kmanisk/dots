# ==============================================================================
# 20-aliases.fish — Shell Aliases (Navigation, CLI, Git, Chezmoi, Pkg, Theme)
# ==============================================================================

# Navigation
alias up="cd .."
alias ...="cd ../.."
alias g.="cd .."
alias home="cd ~"
alias doc="cd ~/Documents"
alias docs="cd ~/docs"
alias des="cd ~/Desktop"
alias dot="cd ~/.local/share/chezmoi"
alias dots="cd ~/.local/share/chezmoi"
alias local="cd ~/.local"
alias fm="yazi"
alias dfm="yazi ~/docs/"

# General Utilities
alias q="exit"
alias :q="exit"
alias cls="clear"
alias vim="nvim"
alias vi="nvim"
alias nivm="nvim"
alias ep="nvim ~/.config/fish/config.fish"
alias editdot="nvim ~/.local/share/chezmoi"
alias envs="spath"
alias fixtether="setup-tether-dns"
alias fixtethering="setup-tether-dns"
alias kg="killgame"
alias mhud="hudtest"
alias dsp="dsp-stat"
alias dspstat="dsp-stat"
alias edit="cd ~/.config/nvim"
alias spshell="cd ~/.config/systemd/user"
alias sysinfo="fastfetch"
alias idlebench="idle-bench"
alias sysidle="idle-bench"
alias spath='printf "%s\n" $PATH'
alias Show-PathValues="spath"
alias Get-PubIP="pubip"
alias Convert-WebmToMp4="webm2mp4"
alias speedtest="command speedtest --bytes"
alias speedtest-mbps="command speedtest --mbps"
alias speedtest-simple="command speedtest --bytes --simple"
alias fman="font"
alias cods="cod"
alias cenc="cadd-secret"
alias dc-remote="dc-start"
alias dc="dc-start"
alias start="dc-start"
alias awake="keep-awake"
alias caffeine="keep-awake"

# Waydroid
alias wd="waydroid-launcher"
alias wds="waydroid-stop"
alias wdr="waydroid-restart"

# Chezmoi
alias st="chezmoi status"
alias chm="chezmoi managed"
alias chu="chezmoi update"
alias madd="chezmoi re-add"

# Git
alias gs="git status"
alias ga="git add ."
alias gp="git push"
alias lgall="gitall something"

# Package Management (Arch / CachyOS / Paru / FZF)
alias pcheck="checkupdates; paru -Qua 2>/dev/null"
# uall is a PATH script (~/.local/bin/uall) - no alias so fish never caches a stale copy
alias paru="paru --noconfirm"
alias pki="pkg install"
alias pkia="pkg aur"
alias pkr="pkg remove"
alias pkc="pkg clean"
alias pkl="pkg list"
alias pku="pkg update"

# Theme Management
alias thrm="theme-rm"
alias theme_rm="theme-rm"
alias thls="theme-ls"
alias theme_ls="theme-ls"
alias thset="theme-set"
alias theme_set="theme-set"
alias thmenu="rofi-theme"
alias thsync="theme-sync"
alias theme_sync="theme-sync"

# Gaming & Performance Aliases
alias prun="gamemoderun prime-run"
alias gscope="gamescope -W 1920 -H 1200 -r 165 --prime -- gamemoderun"
alias cachy-sync="sudo cachyos-rate-mirrors && sudo pacman -Syu"

# GPU Mode Management (Short Aliases)
alias gm="gpu-mode"
alias gpu="gpu-mode"
alias gms="gpu-mode status"
alias gmd="gpu-mode switch dgpu"
alias gmi="gpu-mode switch hybrid"
alias gmr="gpu-switch menu"

# aria2c / Download Management
alias a2="aria2c -x16 -s16 -k1M"
alias a2c="aria2c --conf-path=$HOME/.config/aria2/aria2.conf"
alias a2start="aria2-daemon start"
alias a2stop="aria2-daemon stop"
alias a2stat="aria2-daemon status"

# Tmux Persistent Session (Attaches to 'main' or creates it if not running)
alias t="tmux new-session -A -s main"
alias ta="tmux attach"
alias tls="tmux list-sessions"

