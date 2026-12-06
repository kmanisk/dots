complete -c mandible -l doctor -d 'Print extraction diagnostics for TOOL (tier statuses, node/flag counts, %described, catalog vendoring date, timing) instead of opening the TUI. See spec §5.3' -r -f -a "(__fish_complete_command)"
complete -c mandible -l report -d 'Print a paste-ready bug report for TOOL (mandible\'s version, TOOL\'s version if resolvable, the `--doctor` diagnostic, and a raw `--help` capture) instead of opening the TUI, followed by the issues URL. Symmetric with `--doctor`, not a `report` subcommand: `mandible` already takes a bare `[TOOL]` positional (`mandible git`), so a `report` subcommand would be ambiguous against a tool literally named `report`' -r -f -a "(__fish_complete_command)"
complete -c mandible -l completions -d 'Print a shell completion script for SHELL to stdout and exit, instead of opening the TUI. Packaged builds also install pre-generated completions to the standard per-distro paths (spec §15); this flag exists for `cargo install` users and anyone scripting their own install (e.g. `mandible --completions zsh > ~/.zfunc/_mandible`)' -r -f -a "bash\t''
elvish\t''
fish\t''
powershell\t''
zsh\t''"
complete -c mandible -l shell-init -d 'Print the shell integration for SHELL (`bash` or `zsh`) to stdout and exit: a widget that opens `mandible --print-selection` on the word already on your command line and replaces the line with what you select. Add `eval "$(mandible --shell-init bash)"` to your shell\'s rc file' -r -f -a "bash\t'bash 4.0 or newer (`READLINE_LINE` in a `bind -x` function)'
zsh\t'zsh (`BUFFER` in a zle widget)'"
complete -c mandible -l review -d 'Review `<dir>/<SEED>.toml`\'s pending entries (`xtask audit sample`\'s output) one at a time, inside the real TUI: each tool opens exactly as `mandible <tool>` would, and a verdict — `c`/`i`/`w`/`s` for correct/incomplete/wrong/skip, then Enter — is written back to the manifest immediately, before the next tool opens. Mutually exclusive with `TOOL`/`--doctor`/`--report` in practice (checked first)' -r
complete -c mandible -l audit-dir -d 'The directory `--review` reads and writes `<SEED>.toml` under. Mirrors `xtask audit`\'s own `--dir` default' -r -F
complete -c mandible -l print-selection -d 'Browse as usual, but make `Enter` print the selected command (plus the selected flag, if search landed on one) to stdout and exit, instead of expanding the row. The TUI itself draws on stderr, so stdout carries the composed line and nothing else — which is what lets a shell binding put it on the prompt, ready to edit: `mandible --shell-init bash` prints one'
complete -c mandible -l no-timeout -d 'Let `--doctor` and `--report` probes run as long as they need. Without it each probe is stopped after 30 seconds and the timeout is reported as a failure'
complete -c mandible -l allow-root -d 'Proceed when running as root (uid 0) instead of refusing. mandible never asks for or gains privileges itself; this only lifts the refusal on privilege the user already brought. See spec §6 rule 10'
complete -c mandible -s h -l help -d 'Print help (see more with \'--help\')'
complete -c mandible -s V -l version -d 'Print version'
