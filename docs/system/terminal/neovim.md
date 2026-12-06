# Neovim IDE Architecture & Keybinding Reference (Zed-Parity Overhaul)

## Caps+U backward word deletion (2026-11-28)

The existing xremap Caps+U emits Ctrl+Backspace. Neovim lacked an explicit mapping; NvChad Ctrl+H movement remains unchanged. Added Ctrl+Backspace in insert mode (undo boundary then native Ctrl+W), command line (native Ctrl+W), and terminal insert/normal mode (same existing Ctrl+W channel-send behavior). No global input or Foot configuration changes. Isolated RPC insert/command-line deletion and terminal mapping checks passed; pseudo-terminal CSI-u Ctrl+Backspace decoding and deletion verified. Follow-up pseudo-terminal test verified actual integrated Fish deletion: typing echo CAPSWORD_KEEP CAPSWORD_REMOVE, sending CSI-u Ctrl+Backspace and Enter produced only CAPSWORD_KEEP. Java snippet-prefix deletion also passed, but completion visibility was false at sampling, so deletion with the completion menu visibly open remains unverified. Physical Caps+U keypress pending. Existing editors were not restarted. Active standalone TarjanSCC.java had no attached LSP, editor + UI PSS 37.1 MiB, plus Fish child PSS 4.2 MiB, no swap for these processes. Backup: /home/onyx/.local/state/nvim-word-delete.t67QrI.

## Native NvChad consolidation (2026-11-28)

Installed revisions audited: NvChad 87d6a41 (v2.5), ui efb7ede, base46 d870ec8. Native Nvdash now renders the start page instead of Alpha. Original NVIM header, f/r/g/n/c/q actions, cwd/version footer, Base46 palette roles, session-first startup, last-file close and repeated leader-q guards retained. Native rendering has different spacing and its own navigation implementation. The thin configs/dashboard.lua lifecycle adapter still protects edited scratch buffers, sidebars, terminals and session restoration, and restores nonmodifiable state after native resize. Alpha remains installed and lazy for rollback; no plugin deletion, update or lockfile edit. Existing native Telescope terms extension now loaded, making inherited Space p t usable without new mapping changes; generic terminal entries use upstream picker behavior. Native Base46, tabufline, cheatsheet, signature popup, colorify and Minty remain available.

Reviewed alternatives deliberately retained: ToggleTerm has different one-terminal/direction/size/exit and command semantics from native nvchad.term; native runner executes shell text and keeps a shell alive, unlike the bounded argv task runner. Custom hidden-by-default statusline and completion preserve their exact presentation; native signature popup and completion signature are separate UI surfaces. MasonInstallAll discovers a broader set of tools and refreshes the registry, so retain explicit installed-tool provisioning list. Native themes picker can edit chadrc and bypass authoritative system theme engine; retain system selector. No replacement merely to reduce plugin count when behavior differs. No added packages, services, timers or dependencies.

Validated via isolated RPC key-input tests: last-file close, repeated dashboard close, all six action mappings, new file, find picker open/return (two Esc from insert), theme redraw, runner output close preserving source, narrow resize read-only, and session preservation/edited unnamed buffer. Native terms extension invocation without terminals verified. Headless startup samples (three before/after, median 173.804 -> 154.488 ms; high variance), 7 -> 5 initially loaded plugins, 85 configured. No claims about interactive RAM or long-term reliability; real session restore, remaining dashboard action execution and terminal-picker selection with live jobs not exercised. No running editors restarted. Backup and logs ~/.local/state/nvim-native.zBdbdE.

## Command-line window and terminal leader conflict (2026-11-28)

Live read-only RPC inspection of the reported editor confirmed getcmdwintype() returned ":" and the No Name buffer had command=1, filetype vim, not a leftover task terminal. Native q: was unmapped; exact physical input sequence was not captured. Global normal-mode q: now does nothing to prevent accidental history windows. Intentional command history is still available via : then Ctrl+F; Space q closes it via the existing cmdwin guard. In terminal-normal mode, the previous buffer-local Space nowait mapping could consume the leader prefix; normal Space now waits for a possible mapping and buffer-local Space q invokes close. Terminal typing mode and other existing shortcuts unchanged. Isolated RPC-driven actual key input verified q: blocked, explicit history open and close, TypeScript runner output close preserving the source, last source returning to Alpha and repeat close staying there. The initial in-command Lua feedkeys test could not open history; the subsequent external RPC input test passed. No live editor changes/restarts, new plugins or services. Backup ~/.local/state/nvim-close-task.CmoPs7/original.

## Dashboard and session close regression (2026-11-28)

Reproduced the reported sequence: Space q closes last source file into Alpha; repeating it invoked NvChad's generic close on the unlisted Alpha buffer, leaving a blank No Name buffer. Auto-session then deleted the empty current session and disabled its own autosave. Fixed the tabufline close guard to leave Alpha intact; dashboard q and Space Q still quit. Dashboard scratch cleanup now refuses modified/content-bearing buffers and does not force deletion. Disabled auto_delete_empty_sessions, protected Alpha windows during session save, skip focus-loss session saves without named listed file buffers, and reject empty automatic session saves in pre_save. Intentional manual session deletion is unaffected. Last saved real session is preserved (may restore its previously saved files next launch); this does not recover a session already deleted before the fix. Reproduced and retested using isolated fixture sessions, not the user's real session directory. Repeated close, focus save, empty autosave and modified unnamed-buffer protection verified. Backup ~/.local/state/nvim-dashboard.EfLiZI. Existing editors need restart; no plugins or services added.

## Resource-aware language intelligence (2026-11-28)

The managed `lua/configs/lsp_budget.lua` centralizes workspace admission, lower-priority launch, explicit Java opt-in, and LSP lifecycle. This is a resource policy, not a hard memory sandbox. No new background services, polling, systemd units or dependencies are installed. Existing running editors were left untouched.

| Server | Current policy |
| --- | --- |
| Java/JDTLS | Loose Java files use Treesitter and normal compiler/runner without JVM. Real Maven/Gradle/Eclipse projects start JDTLS on demand. Explicit `:IdeJavaLsp` allows analysis of a loose file in a dedicated directory. Existing compatible Java/JDTLS/debug/test/Lombok packages only; auto-install and Spring Boot server disabled. JVM -Xms64m, -Xmx512m, ActiveProcessorCount=2, C1 compiler, 64 MiB reserved code cache, nice +10. Auto-build disabled, build config updates interactive. Cache keyed by actual resolved root, not global editor cwd. |
| Rust | Requires Cargo.toml or rust-project.json; loose files remain syntax/runner only. Guarded Cargo projects excluded from automatic LSP. Two analyzer threads, two Cargo jobs, offline Cargo environment, no eager cache priming, all-features setting removed, auto check/Clippy and build-script/proc-macro execution disabled. Use intentional build/test/check or project-approved workflow for complete diagnostics. Nearest manifest scope; complex multi-crate workspace sharing not tested. |
| Lua | Explicit project config or file directory; Neovim runtime library and vim global only for actual Neovim config. 250 preload files, 80 KiB per initial preload file, gitignore/generated/vendor exclusions, no automatic whole-workspace diagnostics or third-party checks. |
| Python | Project Python markers or source directory, never fallback to global cwd; open-file diagnostics, project venv, nice +10. |
| JS/TS | Lockfile/package/config root or source directory; Deno exclusion, 768 MiB tsserver V8 old-space budget, no second syntax server or automatic type acquisition, nice +10. |
| C/C++ | Compilation/build marker or source directory; two clangd workers, low-priority background index, nice +10. |
| Go | go.work/go.mod or source directory; GOMAXPROCS=2, GOMEMLIMIT=512MiB soft target, nice +10. |

Root admission refuses / and the home directory for these scoped servers. Other installed servers retain their existing filetype/project-specific launch logic and share the client lifecycle policy. Real project configuration and dependency discovery can still cost RAM and CPU; JVM heap, V8 old-space and Go GC targets are not total RSS limits, and nice is not a CPU quota. Explicit Rust builds and Java project imports may still perform their normal project-specific dependency work. Reduced Rust macro/build-script assistance and missing automatic Java LSP in loose files are deliberate tradeoffs. No broad changes to editor shortcuts, runner, theme or plugin lockfile.

`:IdeLspStatus` lists active server roots and attached buffer counts; `:IdeLspStop` detaches current buffer and shuts down a client once it has no attached buffers. On the last buffer detach/wipe, unused clients shut down without polling. Shared clients remain alive while another attached buffer needs them. Hidden but still attached buffers are intentionally not treated as closed.

Verification: standalone Java starts neither nvim-java nor JDTLS; standalone Rust starts no analyzer; guarded Rust project refused; tiny Rust Cargo project initialized and released. Lua initialized with empty unrelated library and 250 preload, and a two-buffer fixture retained shared server until final wipe. Java fixture JDTLS initialized with actual 64/512 MiB heap flags and 2 active processors, 186696 KiB RSS at initialization (190884 KiB high-water at sample), released cleanly. Explicit loose Java opt-in after five seconds measured 679964 KiB RSS/high-water; this is a short fixture sample, not a steady-state or upper-bound guarantee. Pyright, vtsls, clangd and gopls initialized from another cwd and resolved actual source directory. All checks used isolated fixtures; real large project indexing, full Java/Rust code intelligence and DAP not measured. Java test jobs 89fdac02619b46dd and 80985b2a34bc4ef6 exited 0; logs ~/.local/state/chatgpt-local-coder/jobs/<id>.log. Backup ~/.local/state/nvim-lsp-budget.oN2uya. Source/live parity, Lua syntax and lifecycle audit verified. No commit or push.

## Local toolchain-aware development (2026-11-28)

The managed `lua/configs/dev.lua` is the on-demand task resolver and native terminal runner. It replaces the fixed code_runner command configuration, retaining the installed old plugin lazy and its lock entry for rollback. It discovers executable paths on invocation, uses the current file's directory/project root rather than a global editor cwd, and never installs tools. Existing completion, formatting, diagnostics, debugging and theme integration remain separate modules.

Detected system toolchains at deployment: GCC/G++ 16.2.1, Clang/clangd, GNU Make, Rust 1.100/Cargo, Python 3.14.10, Node 26.13.1/npm, Java 27.0.1.1, Go 1.27.4, Lua/LuaJIT, Bash/Fish, Perl and GDB 18.1. Existing Mason language servers and formatters remain reachable through the editor PATH. Missing tools are not silently installed. The LSP setup enables only known servers with installed executables; normal filetype/project matching still governs attachment. Pyright and existing Python DAP configuration use the detected Python environment (active VIRTUAL_ENV, then project .venv/venv, then system Python).

| Shortcut | Command | Action |
| --- | --- | --- |
| Alt+r / Space r f | RunFile | Run current source; Cargo project takes precedence for Rust |
| Space r p | RunProject | Resolve project task |
| Space r b | DevBuild | Build detected project or compile-check standalone C/C++/Rust |
| Space r T | DevTest | Run detected project test command |
| Space r r | DevRerun | Rerun last native task from its original buffer |
| Space r i | DevInfo | Show resolved tasks and attached LSP |
| Space r s | DevStop | Stop only the runner-owned active job |
| Space r C | RunClose | Hide only the runner-owned terminal |
| Space r t | Task picker | Existing picker plus build/test/tool inspection |

Standalone C/C++/Rust compilation uses a private mktemp directory, quoted source paths and EXIT cleanup; the binary is ephemeral (standalone build is a compile check, not an artifact export). Java uses source-file execution. Python honors virtual environments. JS uses installed Node; TS uses local/global tsx, Bun or Deno if installed, otherwise Node type stripping (erasable syntax only; TSX requires a suitable runner or project script). Go, Lua, Bash/Fish and Perl are resolved on demand; Ruby/PHP are optional if installed later. Cargo run/build/test is limited to four jobs; repositories with an ancestor tests/guarded_cargo.py are refused and require their documented workflow. Go modules use package/module tasks; npm-style projects use declared package scripts and the lockfile-indicated manager. Makefile projects support explicit build, not guessed run targets. Python test defaults to unittest discovery. Maven/Gradle need installed executables and project-defined entrypoints; no wrappers are downloaded automatically. The separate existing live-server/npm-dev shortcuts remain, while DevRerun refers to native runner tasks.

One task owns a native terminal buffer and exit status. It does not terminate unrelated integrated terminals. Modified source is saved before a task; failures abort the run. No new plugin, dependency, systemd unit, timer or daemon is added by the configuration. Explicit project tasks can perform their normal build/dependency operations; no background package installation is introduced.

Verified source/live parity and Lua syntax, isolated real standalone execution for C (path with spaces/apostrophe), C++, Rust, TS, JS, Python, Java, Go, Lua, shell, and npm script; resolver tests for Cargo, guarded project refusal, Python venv and unsupported TSX. Installed headless terminal integration ran Python, checked exit status/output, hid its terminal while preserving the source, reran from the original buffer, stopped an owned sleep task (exit 129), and confirmed old runner not loaded. Pyright attachment verified; other LSP/DAP and full real-project builds were not exercised. Compiler test job 2edeb0451b964d39 exited 0; log ~/.local/state/chatgpt-local-coder/jobs/2edeb0451b964d39.log. Lifecycle audit zero findings. Backup and fixtures: ~/.local/state/nvim-dev.2PYZYc. Existing editor sessions were not restarted.

## Current startup and reliability audit (2026-11-28)

The active editor is Neovim 0.12.5 with NvChad v2.5 and 85 configured lazy.nvim plugins. All managed non-generated configuration matched the installed files before the audit. Deployed seven targeted Lua files without changing the plugin lockfile, removing plugins, upgrading the editor, or restarting any session.

- Removed automatic Mason integration startup events and unconditional Treesitter parser installation during file opens. Existing Mason tools remain available via the editor-local PATH; existing LSP setup remains file-driven. Provisioning is explicit through `:IdeToolsInstall` and `:IdeParsersInstall`, or the ordinary Mason/TSInstall commands. Mason's automatic LSP enable is disabled to keep the existing configured server list authoritative. These commands were registered and verified but no installation was triggered.
- Auto-session loads its Telescope extension on demand and uses current AutoSession search/save/toggle commands with unchanged shortcut chords. Focus-loss save uses auto_save_session, which respects the plugin's autosave and suppression policy.
- Terminal-local keymaps are installed once per buffer, border cleanup is deduplicated for repeated focus, and existing highlight state is restored where applicable. The terminal focus/typing workflow is retained.
- Autosave retains the existing 1200 ms event-driven debounce, now checks changedtick, avoids unloaded/nonmodifiable/URI/Git metadata buffers, releases completed timers and all remaining timers on exit, and reports write failures rather than silently swallowing them. Autosave still disables formatting for its own writes. Modified unnamed buffers are no longer eligible for the empty-buffer cleanup.
- Treesitter indentation is used only where highlighting actually started; native Java/C/C++ indentation is retained. Third-party deprecation warnings are no longer globally suppressed.

Five headless startup measurements in an isolated working directory (no 100 ms artificial wait) before/after: median 43.237 ms -> 28.057 ms, 13 -> 7 initially loaded plugins, with considerable timing variance (before 31.130–49.783 ms; after 20.909–81.644 ms). These are local samples, not a guaranteed interactive latency improvement. Lua file load after settling: 31 -> 27 plugins, existing Lua indentation, Treesitter and lua_ls attachment verified. Headless fixture tests passed for deferred Mason/Telescope loading, provisioning command registration, autosave persistence/toggle, modified unnamed buffer preservation, terminal map and cleanup idempotence, and Alpha tab navigation. No startup errors/deprecation warnings observed in sampled runs. Lifecycle audit zero findings. Full interactive workflows, session picker UI and other language servers have not been exercised. No new services or dependencies.

Backup and test logs: `~/.local/state/nvim-audit.k0yzKg/`; original managed files are under `original/`. Restore only those changed source files and apply their exact targets after validation if a regression occurs. No commit or push.

## Verified dashboard behavior, 2026-10-23

The managed `lua/configs/dashboard.lua` now excludes floating windows when
choosing a dashboard host. A focused floating tool previously received the
dashboard; it now stays intact while the dashboard opens in a normal window.
The two-condition change is in the chezmoi source and applied target.

Headless tests passed for startup, final normal-buffer closure with NvimTree
focused, one dashboard only, reopening NvimTree, preserving Oil, and preserving
a floating tool. `lua_ls` attached to a Lua test buffer. Neo-tree is not configured
here, and interactive keyboard/visual testing was not performed. Warm startup
samples for the active local Neovim 0.12.5 were 41.0/37.8/40.5 ms under concurrent
build activity; these are a baseline, not an optimization claim. The packaged
Neovim 0.12.6 remains installed and the existing executable selection is preserved.

Tests and exact rollback: [workstation audit](../../archive/audits/workstation-audit-2026-10-23.md).

## Verified tabufline dashboard guard, 2026-11-01

NvChad's current `nvchad.tabufline.next()` / `prev()` implementation assumes
`vim.t.bufs` contains at least one listed buffer. The Alpha dashboard is an
unlisted `nofile` buffer and legitimately starts with `vim.t.bufs = {}`; using
NvChad's default `<Tab>` / `<S-Tab>` mappings there therefore attempted
`nvim_set_current_buf(nil)` and raised `E5108: Invalid 'buf': Expected Lua number`.

The managed `lua/configs/ide.lua` now wraps the NvChad tabufline module once at
startup. Before next/previous navigation it removes stale/invalid entries from
`vim.t.bufs` and returns without changing buffers when no listed buffer exists.
The same wrapper keeps the existing command-line-window close guard, so the
protection applies to NvChad defaults and all custom mappings without patching
files under `~/.local/share/nvim/lazy/`.

Headless verification on Neovim 0.12.5 passed both cases: Alpha remained on the
same dashboard buffer with empty tab state and no error, while two real listed
files cycled previous/next correctly. The source and live chezmoi-managed
`ide.lua` are identical after apply.

This document specifies the architecture, keybindings, and plugin layer for the overhauled Neovim configuration in `~/.config/nvim`, designed as a full-featured, resource-light IDE mirroring Zed.

---

## 1. Architectural Highlights

* **Base Framework:** NvChad v2.5 with a decoupled, modular IDE layer (`lua/configs/ide.lua`, `lua/plugins/ide.lua`).
* **Startup Performance:** Lazy-loading via `lazy.nvim` achieves instant launch (7 plugins initially loaded out of 85 configured in the 2026-11-28 headless audit).
* **60% Keyboard Compliant:** Zero physical function keys (`F1`-`F12`) are bound. All debugger actions, terminal toggles, and diagnostics use mnemonic `<leader>` space-chords.
* **Terminal Key Invariant:** `Alt+o` is strictly unmapped in Neovim to prevent collisions with `foot` terminal's URL mode.
* **Autosave & Hygiene:** Native event-driven autosave (1200 ms debounce on TextChanged/TextChangedI/InsertLeave, skipping non-file buffers) and automatic trailing whitespace stripping on save without third-party plugin overhead.
* **Theme Synchronization:** Dynamic integration with system theme via `chadrc.lua` and base46.

---

## Verified light-theme background behavior, 2026-11-01

NvChad theme polarity is owned by Base46 rather than a fixed editor option. Dark system themes retain the existing transparent terminal-backed editor background; light system themes disable Base46 transparency so `Normal` receives the generated light `base00` background. `lua/options.lua` intentionally does not assign `vim.o.background`, because Base46's compiled `defaults` cache sets it from the selected theme type. `theme-set` updates `nvconfig.base46.transparency` together with the theme name for live RPC reloads and headless cache repair. This prevents a correct light Base46 palette from appearing black either through transparency or through a later hardcoded `background=dark` override.

## 2. Zed-Compatible Keybindings (`mappings.lua`)

### Navigation, Windows & Splits
* `<C-w>`: Standard Vim window management prefix restored (no longer hijacked for tab close).
* `<C-h>`, `<C-j>`, `<C-k>`, `<C-l>`: Instant split navigation.
* `<leader>w/` or `<leader>wv`: Vertical split.
* `<leader>w-` or `<leader>ws`: Horizontal split.
* `<leader>wd` / `<leader>wq`: Close active window.
* `<leader>wo`: Close all other windows (maximize current).

### File Explorers & Tools
* `<leader>e`: Toggle project tree (`nvim-tree`).
* `-`: Open parent directory in `Oil.nvim`.
* `<leader>-`: Open `Oil` in floating window.
* `<leader>oE`: Dedicated Oil file explorer toggle.
* `<leader>oy`: Open `Yazi` terminal file manager inside Neovim.
* `<leader>cs`: Toggle code outline (`symbols-outline`).
* `<leader>xx`: Toggle diagnostics list (`Trouble.nvim`).
* `<leader>tt`: Toggle floating terminal (`toggleterm`).
* `<leader>th`: Toggle bottom horizontal terminal.

### Search & Buffers
* `<leader>f` / `<leader>ff`: Find files (`Telescope find_files`).
* `<leader>fw` / `<leader>sp`: Live grep project search.
* `<leader>,`: Buffer switcher (`Telescope buffers`).
* `<Tab>` / `<S-Tab>`: NvChad next / previous buffer navigation, protected by the local empty-tab guard.
* `<S-j>` / `<A-j>`: Next buffer.
* `<S-k>` / `<A-k>`: Previous buffer.
* `<A-w>`, `<leader>q`, `<leader>dd`, `<leader>df`: Close current buffer through the guarded `tabufline.close_buffer()` path.
* `<leader>sr`: Search and replace (`search-replace.nvim`).
* `s` / `S`: Sneak forward / backward 2-character motion with single-letter label direct jumps.

### Enhanced File & URL Navigation (`smart_gf` & `Pathfinder`)
* `gf` / `gF` / `g f`: Smart Go to File / Directory / URL under cursor.
  * Expands environment variables: `${HOME}`, `${VAR}`, `$VAR`, and `~/`.
  * Isolates colon-separated `PATH` segments (e.g. `PATH=${HOME}/.local/bin:${HOME}/.cargo/bin:...`), even when cursor is on the `VAR=` assignment prefix.
  * Handles line and column coordinates (`file:line:col`, `file:line`, and `#L123`) and positions cursor accurately.
  * Automatically routes directory targets to `Oil.nvim` (`oil:///...`).
  * Automatically opens web URLs in the default browser via `xdg-open`.
  * Falls back to Pathfinder lookahead and native `gf` when no direct match is found.
* `gx` / `g x` / `g z`: Smart open URL or file under cursor.
* `<leader>pf`: Pathfinder visual file picker (displays Hop/Flash-style alphabet badges over all visible files on screen).
* `<leader>pF`: Pathfinder visual file + line picker.
* `<leader>px`: Pathfinder visual URL picker.
* `]f` / `[f`: Jump cursor to next / previous file target in the buffer.
* `]u` / `[u`: Jump cursor to next / previous URL target in the buffer.

---

## 3. LSP, Formatting & Code Intelligence

### Language Server Protocol (LSP)
* **Configured servers (enabled when executable is installed; attach only to matching buffers/projects):** `lua_ls`, `pyright`, `vtsls`, `html`, `cssls`, `jsonls`, `emmet_language_server`, `tailwindcss`, `rust_analyzer`, `gopls`, `clangd`, `eslint`, `bashls`, `yamlls`, `marksman`, `jdtls` (Java).
* **Keymaps on Attach:**
  * `gd`: Go to definition.
  * `gD`: Go to declaration.
  * `gr`: Find references.
  * `gi`: Go to implementation.
  * `<leader>cr` / `<leader>rn`: Rename symbol.
  * `<leader>ca`: Code actions.
  * `K`: Hover documentation.
  * `<leader>ih`: Toggle inlay hints.
  * `[d` / `]d`: Jump to previous / next diagnostic.

### Formatting & Linting
* **Format-on-Save:** Driven by `conform.nvim` with fallback to LSP formatting.
* **Formatters:** `stylua`, `ruff`, `gofumpt`, `goimports`, `prettierd`, `clang-format`, `google-java-format`, `shfmt`.
* **Manual Format:** `<leader>cf` / `<leader>fm`.

---

## 4. Debugging & AI Integration (60% Ergonomics)

### Debug Adapter Protocol (DAP)
Zero function keys. Debugging is driven via leader chords:
* `<leader>b`: Toggle breakpoint.
* `<leader>Db`: Toggle breakpoint.
* `<leader>DB`: Conditional breakpoint.
* `<leader>Dl`: Log point.
* `<leader>Dc`: Continue / Start debugger.
* `<leader>Do`: Step over.
* `<leader>Di`: Step into.
* `<leader>DI`: Step out.
* `<leader>Dp`: Pause.
* `<leader>Dr`: Restart session.
* `<leader>Dt`: Terminate session.
* `<leader>Du`: Toggle debugger UI (`dap-ui`).
* `<leader>De`: Evaluate expression.

### AI Assistant (`CodeCompanion`)
* `<leader>ia`: Inline AI code assist (Normal & Visual mode).
* `<leader>ic`: Toggle AI interactive chat buffer.
* `<leader>iA`: Open AI code actions menu.
* Adapter: Google Gemini via `GEMINI_API_KEY`.

---

## 5. Session Management & State
* `<leader>oR`: Restore session search (`auto-session`).
* `<leader>oS`: Save current session.
* `<leader>oA`: Toggle automatic session save.

---

## 6. Enhanced File & Path Navigation (`smart_gf` & `Pathfinder`)

* **`HawkinsT/pathfinder.nvim` (`lua/plugins/pathfinder.lua`):**
  * Provides visual jump badges across visible buffers (`<leader>pf` for files, `<leader>pF` for files with line numbers, `<leader>px` for URLs).
  * Multi-line and lookahead file/URL navigation (`]f`, `[f`, `]u`, `[u`).
  * Enclosure delimiter handling (`"..."`, `'...'`, `<...>`, `[...]`, `{...}`).

* **Smart Path Resolver (`lua/configs/smart_gf.lua`):**
  * Replaces standard `gf`, `gF`, `g f`, `gx`, `g x`, and `g z`.
  * Expands environment variables: `${HOME}`, `${VAR}`, `$VAR`, and `~/`.
  * Handles colon-separated path strings (such as `PATH=dir1:dir2:...`) without choking on colons.
  * Understands `file:line:col`, `file:line`, and `#L123` coordinates and automatically jumps to the target line and column.
  * Direct directory support: automatically opens directory targets inside `oil.nvim` (`oil:///...`).
  * Web URL handling: automatically delegates web URLs to the default browser (`brave-origin`) via `xdg-open`.
  * `isfname` integration in `lua/options.lua` (`vim.opt.isfname:append({ "{", "}" })`) allowing Neovim's filename parser to recognize curly brace environment variables.
