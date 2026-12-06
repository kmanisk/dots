function vmount --description 'Restore Veyl shared NTFS Cargo cache bind mount'
    if test (count $argv) -gt 1; or begin; test (count $argv) -eq 1; and not contains -- --check $argv; end
        echo 'Usage: vmount [--check]' >&2
        return 2
    end

    set -l state "$HOME/.local/share/veyl-development"
    set -l lock "$state/guarded-cargo.lock"
    if not test -f "$lock"; or test -L "$lock"; or not test -O "$lock"
        echo 'Veyl build lock missing or unsafe; no action taken.' >&2
        return 1
    end

    command flock -n -E 75 "$lock" /usr/bin/fish --no-config -c '
        set -l source /mnt/Games/Development/BuildCache/veyl
        set -l target "$HOME/Projects/veyl/target"
        set -l config "$HOME/.local/share/veyl-development/build-storage.json"
        set -l uuid (command jq -er --arg backing "$source" \'select(.version == 1 and .volume == "/mnt/Games" and .backing == $backing) | .uuid | select(type == "string" and test("^[0-9A-Fa-f]{16}$"))\' "$config")
        or return 1

        for path in "$source" "$target"
            if not test -d "$path"; or test (command realpath -e -- "$path") != "$path"
                echo "Unsafe or missing directory: $path" >&2
                return 1
            end
        end

        set -l physical (command findmnt -rn -T "$source" -o TARGET,FSTYPE,UUID,FSROOT)
        or return 1
        if test "$physical" != "/mnt/Games ntfs3 $uuid /"
            echo "Expected Games NTFS volume is not mounted; no action taken." >&2
            return 1
        end

        set -l expected "$target ntfs3 $uuid /Development/BuildCache/veyl"
        set -l current (command findmnt -rn -T "$target" -o TARGET,FSTYPE,UUID,FSROOT)
        or return 1
        if test "$current" = "$expected"; and test "$source" -ef "$target"
            echo "Veyl build cache is already mounted."
            return 0
        end

        if command findmnt -rn --mountpoint "$target" >/dev/null
            echo "Unexpected mount at $target; no action taken." >&2
            return 1
        end

        if not test (command stat -c "%a" -- "$target") = 0
            echo "Unmounted target is not the protected mode-000 mountpoint; no action taken." >&2
            return 1
        end

        command pgrep -x "cargo|rustc|rustdoc|clippy-driver|rust-lld|ld.lld" >/dev/null
        set -l scan $status
        if test $scan -eq 0
            echo "Cargo or compiler processes are active; no action taken." >&2
            return 75
        else if test $scan -ne 1
            echo "Could not check compiler processes; no action taken." >&2
            return 1
        end

        if contains -- --check $argv
            echo "Veyl cache bind is missing; preflight passed. Run vmount locally."
            return 0
        end

        command sudo /usr/bin/mount --bind "$source" "$target"
        or return $status
        set current (command findmnt -rn -T "$target" -o TARGET,FSTYPE,UUID,FSROOT)
        or return 1
        if test "$current" = "$expected"; and test "$source" -ef "$target"
            echo "Veyl build cache mounted successfully."
        else
            echo "Mount verification failed; inspect the mount before building." >&2
            return 1
        end
    ' -- $argv
    set -l rc $status
    if test $rc -eq 75
        echo 'Build-cache guard busy; retry after the active build finishes.' >&2
    end
    return $rc
end
