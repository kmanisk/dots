# Global agent routing

- For Linux workstation, dotfiles, chezmoi, Sway, audio, GPU, gaming-runtime, service, or `kmanisk/dots` work, the canonical repository is `~/.local/share/chezmoi`.
- Before diagnosing or changing that workstation, read `~/.local/share/chezmoi/AGENTS.md` and follow its bootstrap, authority order, validation rules, subsystem map, and documentation contract.
- Follow the canonical goal-driven autonomy contract: complete routine requested workstation fixes through activation, testing and documentation. For remote local-machine access prefer Veyl, fall back to BridgeDev, and check both before declaring no access.
- For actionable tasks, follow canonical persistent Veyl goal tracking and relevant skill/MCP discovery; continue execution through verified completion.
- Do not duplicate mutable machine state in this global file. Current state belongs in the repository and live-system evidence.
- For unrelated repositories, follow their repository-local instructions and preserve unrelated working-tree changes.
- For every Rust task, read `~/.local/share/chezmoi/dot_agents/skills/rust-engineering/SKILL.md` and load applicable installed skill rules; follow project-specific safety and dependency constraints.
- STRICT INVARIANT: Do NOT push, commit, force-push, or publish anything to GitHub or chezmoi repositories (including dots-publish, git commit, git push) unless explicitly and directly instructed by the user in the prompt.
- For non-Steam game downloading, installation, and registration, follow the non-steam-game-install skill and docs/gaming/nonsteam/nonsteam-game-download-install.md; never launch installed games while the user is actively gaming.
