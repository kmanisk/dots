function nonsteam-install --description "Download, extract, audit via ProtonDB, install PhysX if bundled, and register a non-Steam Windows game"
    set -l options \
        "h/help" \
        "t/title=" \
        "e/exe=" \
        "a/appid=" \
        "p/perf" \
        "l/lsfg=" \
        "no-lsfg" \
        "no-mangohud" \
        "ge" \
        "slr" \
        "exp" \
        "nvapi" \
        "prefix=" \
        "keep-archive" \
        "dry-run"

    argparse $options -- $argv
    or return 2

    if set -q _flag_help
        echo "Usage: nonsteam-install [OPTIONS] [URL|ARCHIVE_PATH] [TITLE]"
        echo ""
        echo "Automates the non-Steam game install pipeline from just a link or archive path:"
        echo "  0. If no URL/path is given, auto-detects from Wayland clipboard or /mnt/Games/Downloads"
        echo "  1. Download archive to /mnt/Games/Downloads via aria2c (NTFS3-safe flags)"
        echo "  2. Extract with bounded threads (7z -mmt=4) into /mnt/Games/NonSteamGames"
        echo "  3. Discover primary .exe, clean game title, and ensure executable permissions"
        echo "  4. Resolve Steam AppID and audit ProtonDB compatibility"
        echo "  5. Register via proton-add-game (Alt+G Rofi + .desktop, never auto-launches)"
        echo "  6. Auto-install bundled PhysX runtime into the new prefix if present"
        echo "  7. Clean up downloaded archive and .aria2 metadata"
        echo ""
        echo "Options:"
        echo "  -t, --title TITLE      Override inferred game title"
        echo "  -e, --exe PATH         Override executable path (absolute or relative to game dir)"
        echo "  -a, --appid ID         Override Steam AppID"
        echo "  -p, --perf             Opt in to ASUS Performance mode for this game"
        echo "  -l, --lsfg 2x|3x|4x    Override default LSFG 2x multiplier"
        echo "      --no-lsfg          Disable LSFG frame generation"
        echo "      --no-mangohud      Disable MangoHud overlay"
        echo "      --ge|--slr|--exp   Force Proton runner (GE-Proton, CachyOS-SLR, Experimental)"
        echo "      --nvapi            Enable NVIDIA NVAPI / DLSS support"
        echo "      --prefix NAME      Override compatdata prefix name"
        echo "      --keep-archive     Keep the archive in /mnt/Games/Downloads after install"
        echo "      --dry-run          Preview resolved steps without modifying files"
        echo "  -h, --help             Show this help message"
        return 0
    end

    if test (count $argv) -gt 2
        echo "nonsteam-install: expected [URL|ARCHIVE_PATH] [TITLE]" >&2
        return 2
    end

    set -l games_root "/mnt/Games"
    set -l downloads_dir "$games_root/Downloads"
    set -l install_root "$games_root/NonSteamGames"

    if not mountpoint -q "$games_root"
        echo "nonsteam-install: $games_root is not mounted" >&2
        return 1
    end

    set -l source_arg ""
    if test (count $argv) -ge 1
        set source_arg (string trim -- "$argv[1]")
    else
        if command -sq wl-paste
            set -l clip (wl-paste -n 2>/dev/null | head -n 1 | string trim)
            if string match -rqi '^https?://' -- "$clip"
                set source_arg "$clip"
                echo "==> Using URL from clipboard: $source_arg"
            else if test -f "$clip"; and string match -rqi '\.(rar|zip|7z|tar\.gz|tgz|tar\.xz|tar\.zst)$' -- "$clip"
                set source_arg "$clip"
                echo "==> Using archive path from clipboard: $source_arg"
            end
        end

        if test -z "$source_arg"; and test -d "$downloads_dir"; and isatty stdin; and command -sq fzf
            set -l dl_archives (find "$downloads_dir" -maxdepth 1 -type f \( -iname '*.rar' -o -iname '*.zip' -o -iname '*.7z' -o -iname '*.tar.*' \) | sort)
            if test (count $dl_archives) -gt 0
                set source_arg (printf '%s\n' $dl_archives | fzf --prompt="Archive > " --height=40% --reverse)
            end
        end

        if test -z "$source_arg"
            echo "nonsteam-install: pass a URL or archive path (none found in clipboard)" >&2
            return 2
        end
    end

    set -l title_override ""
    if set -q _flag_title
        set title_override $_flag_title
    else if test (count $argv) -eq 2
        set title_override $argv[2]
    end

    set -l runner_flags
    set -q _flag_ge; and set -a runner_flags --ge
    set -q _flag_slr; and set -a runner_flags --slr
    set -q _flag_exp; and set -a runner_flags --exp
    if test (count $runner_flags) -gt 1
        echo "nonsteam-install: specify at most one of --ge, --slr, --exp" >&2
        return 2
    end

    if set -q _flag_lsfg; and set -q _flag_no_lsfg
        echo "nonsteam-install: --lsfg and --no-lsfg are mutually exclusive" >&2
        return 2
    end

    if set -q _flag_appid
        if not string match -rq '^[0-9]+$' -- "$_flag_appid"
            echo "nonsteam-install: --appid must be numeric" >&2
            return 2
        end
    end

    for cmd in aria2c 7z curl jq proton-add-game nonsteam-run
        if not command -sq $cmd
            echo "nonsteam-install: required command not found: $cmd" >&2
            return 1
        end
    end

    set -l is_url 0
    if string match -rqi '^https?://' -- "$source_arg"
        set is_url 1
    end

    if set -q _flag_dry_run
        echo "[dry-run] Source: $source_arg"
        echo "[dry-run] Mode: "(test $is_url -eq 1; and echo "URL download -> extract -> register"; or echo "local archive -> extract -> register")
        test -n "$title_override"; and echo "[dry-run] Title override: $title_override"
        set -q _flag_appid; and echo "[dry-run] AppID override: $_flag_appid"
        set -q _flag_exe; and echo "[dry-run] Executable override: $_flag_exe"
        echo "[dry-run] Downloads dir: $downloads_dir"
        echo "[dry-run] Install root: $install_root"
        return 0
    end

    mkdir -p -- "$downloads_dir" "$install_root"
    or return 1

    set -l archive_path ""
    set -l delete_archive 0

    if test $is_url -eq 1
        echo "==> Downloading archive via aria2c..."
        set -l dl_log (mktemp /tmp/nonsteam-aria2-XXXXXX.log)
        nice -n 10 ionice -c 2 -n 4 aria2c \
            --enable-rpc=false \
            --file-allocation=none \
            --disk-cache=0 \
            -x 16 -s 16 -k 1M -c \
            --dir="$downloads_dir" \
            "$source_arg" 2>&1 | tee "$dl_log"
        set -l dl_status $pipestatus[1]

        if test $dl_status -ne 0
            rm -f -- "$dl_log"
            echo "nonsteam-install: aria2c failed (exit $dl_status); partial download preserved for resume" >&2
            return $dl_status
        end

        set archive_path (awk -F'|' '$2 ~ /^[[:space:]]*OK[[:space:]]*$/ { path=$4 } END { gsub(/^[[:space:]]+|[[:space:]]+$/, "", path); print path }' "$dl_log")
        if test -z "$archive_path" -o ! -f "$archive_path"
            set archive_path (awk '/^FILE: \/mnt\/Games\/Downloads\// { sub(/^FILE: /, ""); path=$0 } END { print path }' "$dl_log")
        end
        rm -f -- "$dl_log"

        if test -z "$archive_path" -o ! -f "$archive_path"
            echo "nonsteam-install: download finished, but could not determine downloaded file path" >&2
            return 1
        end
        set delete_archive 1
    else
        if not test -f "$source_arg"
            echo "nonsteam-install: archive not found: $source_arg" >&2
            return 1
        end
        set archive_path (realpath -e -- "$source_arg")
        if string match -q "$downloads_dir/*" -- "$archive_path"
            set delete_archive 1
        end
    end

    set -q _flag_keep_archive; and set delete_archive 0

    set -l archive_base (basename -- "$archive_path")
    set -l inferred_title "$title_override"
    if test -z "$inferred_title"
        set inferred_title (string replace -ri '\.(rar|zip|7z|tar\.gz|tgz|tar\.xz|tar\.zst)$' '' -- "$archive_base")
        set inferred_title (string replace -ri '[-._ ]+(SteamRIP\.com|SteamRIP|FitGirl|DODI|Repack|ElAmigos|GOG|Portable|RUNE|TENOKE|CODEX|SKIDROW|P2P).*$' '' -- "$inferred_title")
        set inferred_title (string replace -ri '[-._ ]+v[0-9]+(\.[0-9]+)*.*$' '' -- "$inferred_title")
        set inferred_title (string replace -a '.' ' ' -- "$inferred_title")
        set inferred_title (string replace -a '_' ' ' -- "$inferred_title")
        if not string match -q '* *' -- "$inferred_title"
            set inferred_title (string replace -a '-' ' ' -- "$inferred_title")
        end
        set inferred_title (string trim -- (string replace -ra '[[:space:]]+' ' ' -- "$inferred_title"))
    end

    echo "==> Extracting $archive_base (bounded threads: -mmt=4)..."
    set -l stage_dir (mktemp -d "$install_root/.extract-XXXXXX")
    or return 1

    nice -n 10 ionice -c 2 -n 4 7z x -o"$stage_dir" -mmt=4 -aoa "$archive_path"
    set -l ext_status $status
    if test $ext_status -ne 0
        if command -sq unrar; and string match -rqi '\.rar$' -- "$archive_path"
            echo "nonsteam-install: 7z exited $ext_status, retrying with unrar..."
            nice -n 10 ionice -c 2 -n 4 unrar x -o+ "$archive_path" "$stage_dir/"
            set ext_status $status
        end
    end

    if test $ext_status -ne 0
        rm -rf -- "$stage_dir"
        echo "nonsteam-install: extraction failed (exit $ext_status)" >&2
        return $ext_status
    end

    # Keep any root _CommonRedist/Redist inside a separate temp dir until dependency check finishes
    set -l redist_stage ""
    set -l stage_dirs
    for entry in $stage_dir/*
        if test -d "$entry"
            set -l b (basename -- "$entry")
            switch (string lower -- "$b")
                case '_commonredist' 'commonredist' 'redist'
                    continue
                case '*'
                    set -a stage_dirs "$entry"
            end
        end
    end

    if test (count $stage_dirs) -ge 1
        set redist_stage (mktemp -d "$install_root/.redist-XXXXXX")
        for junk in $stage_dir/_CommonRedist $stage_dir/CommonRedist $stage_dir/Redist
            if test -d "$junk"
                mv -- "$junk" "$redist_stage/" 2>/dev/null
            end
        end
        for junk in $stage_dir/*.txt $stage_dir/*.nfo $stage_dir/*.url $stage_dir/*.md
            if test -e "$junk"
                rm -rf -- "$junk"
            end
        end
    end

    set -l remaining $stage_dir/*

    if test (count $remaining) -eq 0
        rm -rf -- "$stage_dir"
        test -n "$redist_stage"; and rm -rf -- "$redist_stage"
        echo "nonsteam-install: archive extracted no usable files" >&2
        return 1
    end

    set -l game_dir ""
    if test (count $remaining) -eq 1 -a -d "$remaining[1]"
        set -l extracted_name (basename -- "$remaining[1]")
        set -l dest_name "$extracted_name"
        if test -n "$title_override" -a -d "$install_root/$extracted_name"
            set dest_name "$title_override"
        else if test -n "$inferred_title" -a ! -e "$install_root/$inferred_title"
            # Prefer clean spaced title when extracted folder is compact (e.g. FarCry5 -> Far Cry 5)
            set -l norm_ext (string replace -ra '[^a-z0-9]' '' -- (string lower -- "$extracted_name"))
            set -l norm_inf (string replace -ra '[^a-z0-9]' '' -- (string lower -- "$inferred_title"))
            if test "$norm_ext" = "$norm_inf"
                set dest_name "$inferred_title"
            end
        end
        set game_dir "$install_root/$dest_name"
        if test -e "$game_dir"
            rm -rf -- "$stage_dir"
            echo "nonsteam-install: target directory already exists: $game_dir" >&2
            return 1
        end
        mv -- "$remaining[1]" "$game_dir"
        or begin
            rm -rf -- "$stage_dir"
            return 1
        end
        rmdir -- "$stage_dir" 2>/dev/null
    else
        set -l dest_name "$inferred_title"
        test -z "$dest_name"; and set dest_name "NonSteamGame-"(date +%Y%m%d-%H%M%S)
        set game_dir "$install_root/$dest_name"
        if test -e "$game_dir"
            rm -rf -- "$stage_dir"
            echo "nonsteam-install: target directory already exists: $game_dir" >&2
            return 1
        end
        mv -- "$stage_dir" "$game_dir"
        or begin
            rm -rf -- "$stage_dir"
            return 1
        end
    end

    echo "==> Installed game directory: $game_dir"

    set -l title "$title_override"
    if test -z "$title"
        set title (basename -- "$game_dir")
        set title (string replace -ri '[-._ ]+(SteamRIP\.com|SteamRIP|FitGirl|DODI|Repack|ElAmigos|GOG|Portable|RUNE|TENOKE|CODEX|SKIDROW|P2P).*$' '' -- "$title")
        set title (string replace -a '_' ' ' -- "$title")
        set title (string trim -- (string replace -ra '[[:space:]]+' ' ' -- "$title"))
    end

    # Locate executable
    set -l exe_path ""
    if set -q _flag_exe
        if string match -q '/*' -- "$_flag_exe"
            set exe_path "$_flag_exe"
        else
            set exe_path "$game_dir/$_flag_exe"
        end
        if not test -f "$exe_path"
            echo "nonsteam-install: specified executable not found: $exe_path" >&2
            return 1
        end
    else
        set -l candidates (find "$game_dir" -maxdepth 3 -type f -iname '*.exe' \
            ! -iname '*unins*' ! -iname '*setup*' ! -iname '*install*' \
            ! -iname '*crash*' ! -iname '*redist*' ! -iname '*vcredist*' \
            ! -iname '*update*' ! -iname '*dxsetup*' ! -iname '*benchmark*' \
            ! -iname '*physx*' ! -iname 'pbsvc*' | sort)

        if test (count $candidates) -eq 0
            echo "nonsteam-install: no game executable found under $game_dir" >&2
            return 1
        else if test (count $candidates) -eq 1
            set exe_path "$candidates[1]"
        else
            set -l folder_norm (string replace -ra '[^a-z0-9]' '' -- (string lower -- "$title"))
            set -l shipping_matches
            set -l exact_matches
            for cand in $candidates
                set -l stem (string replace -ri '\.exe$' '' -- (basename -- "$cand"))
                set -l stem_norm (string replace -ra '[^a-z0-9]' '' -- (string lower -- "$stem"))
                if test "$stem_norm" = "$folder_norm"
                    set -a exact_matches "$cand"
                end
                if string match -rqi -- '-(win64-)?shipping\.exe$' "$cand"
                    set -a shipping_matches "$cand"
                end
            end

            if test (count $exact_matches) -eq 1
                set exe_path "$exact_matches[1]"
            else if test (count $shipping_matches) -eq 1
                set exe_path "$shipping_matches[1]"
            else if isatty stdin
                echo "==> Multiple candidate executables found:"
                for idx in (seq (count $candidates))
                    echo "  [$idx] $candidates[$idx]"
                end
                set -l pick ""
                read -P "Select executable [1-"(count $candidates)"]: " pick
                if not string match -rq '^[0-9]+$' -- "$pick"; or test "$pick" -lt 1 -o "$pick" -gt (count $candidates)
                    echo "nonsteam-install: invalid selection" >&2
                    return 1
                end
                set exe_path "$candidates[$pick]"
            else
                echo "nonsteam-install: multiple executables found; rerun with --exe:" >&2
                printf '  %s\n' $candidates >&2
                return 1
            end
        end
    end

    set exe_path (realpath -e -- "$exe_path")
    chmod +x -- "$exe_path"
    echo "==> Executable: $exe_path"

    # Resolve Steam AppID (local steam_appid.txt -> Steam Store search)
    set -l appid ""
    if set -q _flag_appid
        set appid "$_flag_appid"
    else
        set -l exe_dir (dirname -- "$exe_path")
        for appid_file in "$exe_dir/steam_appid.txt" "$game_dir/steam_appid.txt"
            if test -f "$appid_file"
                set -l candidate_id (string trim -- (head -n 1 "$appid_file"))
                if string match -rq '^[0-9]+$' -- "$candidate_id"; and test "$candidate_id" != "480"
                    set appid "$candidate_id"
                    break
                end
            end
        end

        if test -z "$appid"
            set -l encoded_title (jq -rn --arg q "$title" '$q | @uri')
            set -l store_json (curl -fsSL --max-time 10 "https://store.steampowered.com/api/storesearch/?term=$encoded_title&l=english&cc=US" 2>/dev/null)
            if test -n "$store_json"
                set appid (echo "$store_json" | jq -r '.items[0].id // empty' 2>/dev/null)
                set -l steam_name (echo "$store_json" | jq -r '.items[0].name // empty' 2>/dev/null)
                if test -n "$appid" -a -n "$steam_name"
                    echo "==> Steam Store match: $steam_name (AppID: $appid)"
                end
            end
        end
    end

    # ProtonDB compatibility audit
    if test -n "$appid"
        echo "==> ProtonDB audit for AppID $appid ($title):"
        set -l pdb_json (curl -fsSL --max-time 10 "https://www.protondb.com/api/v1/reports/summaries/$appid.json" 2>/dev/null)
        if test -n "$pdb_json"
            echo "$pdb_json" | jq '{tier, trendingTier, bestReportedTier, confidence, total}' 2>/dev/null
        else
            echo "  (no ProtonDB summary returned)"
        end
    else
        echo "==> Steam AppID not resolved automatically; registering without AppID."
    end

    # Register via proton-add-game
    set -l add_args
    set -q _flag_perf; and set -a add_args --perf
    set -q _flag_no_mangohud; and set -a add_args --no-mangohud
    set -q _flag_lsfg; and set -a add_args --lsfg "$_flag_lsfg"
    set -q _flag_no_lsfg; and set -a add_args --no-lsfg
    test -n "$appid"; and set -a add_args --appid "$appid"
    for rf in $runner_flags
        set -a add_args $rf
    end
    set -q _flag_nvapi; and set -a add_args --nvapi
    set -q _flag_prefix; and set -a add_args --prefix "$_flag_prefix"

    echo "==> Running proton-add-game --dry-run..."
    proton-add-game --dry-run $add_args "$exe_path" "$title"
    or return $status

    echo "==> Registering game..."
    proton-add-game $add_args "$exe_path" "$title"
    or return $status

    set -l slug (printf '%s' "$title" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g;s/^-+|-+$//g')
    set -l prefix_name "$slug"
    set -q _flag_prefix; and set prefix_name "$_flag_prefix"

    set -l desktop_file "$HOME/.local/share/applications/proton-$slug.desktop"
    if command -sq desktop-file-validate; and test -f "$desktop_file"
        desktop-file-validate "$desktop_file"
        or return $status
    end

    # Smart dependency check & remediation (PhysX, DirectX, VC++, OpenAL)
    set -l proton_bin "$HOME/.local/share/Steam/compatibilitytools.d/proton-cachyos-slr/proton"
    if set -q _flag_ge
        set -l ge_match (find "$HOME/.local/share/Steam/compatibilitytools.d" -maxdepth 1 -type d -iname 'GE-Proton*' | sort -V | tail -n 1)
        test -n "$ge_match"; and set proton_bin "$ge_match/proton"
    else if set -q _flag_exp
        set -l exp_bin "$HOME/.local/share/Steam/steamapps/common/Proton - Experimental/proton"
        test -x "$exp_bin"; and set proton_bin "$exp_bin"
    end

    if command -sq nonsteam-deps
        set -l deps_args --prefix "$prefix_name" --appid (test -n "$appid"; and echo "$appid"; or echo "0") --proton "$proton_bin" --redist-dir "$game_dir"
        if test -n "$redist_stage" -a -d "$redist_stage"
            set -a deps_args --redist-dir "$redist_stage"
        end
        nonsteam-deps $deps_args "$exe_path"
        or echo "nonsteam-install: warning: dependency check reported non-zero status" >&2
    end

    if test -n "$redist_stage" -a -d "$redist_stage"
        rm -rf -- "$redist_stage"
    end

    if test $delete_archive -eq 1
        echo "==> Cleaning up archive: $archive_path"
        rm -f -- "$archive_path" "$archive_path.aria2"
    else
        echo "==> Preserving archive: $archive_path"
    end

    echo "==> Done. Installed and registered '$title' in Alt+G (not auto-launched)."
end
