function share-media --description "Copy or move piped/selected photos or videos into Waydroid shared media"
    set -l mode copy
    set -l custom_dir ""
    set -l inputs

    set -l i 1
    while test $i -le (count $argv)
        set -l arg "$argv[$i]"
        switch "$arg"
            case -h --help
                echo "Usage: <paths> | share-media [--move | --copy] [--dir SUBDIR]"
                echo "       share-media [--move | --copy] [--dir SUBDIR] FILE..."
                echo ""
                echo "Default destination auto-routes by extension under /mnt/Games/Other/Media:"
                echo "  Videos -> Videos/   |   Images -> Photos/   |   Other -> AndroidMedia/"
                echo "  (-m/--move moves instead of copying; triggers waydroid-media-scan if running)"
                return 0
            case -m --move
                set mode move
            case -c --copy
                set mode copy
            case -d --dir
                set i (math $i + 1)
                if test $i -gt (count $argv)
                    echo "share-media: --dir requires a subdirectory name" >&2
                    return 2
                end
                set custom_dir "$argv[$i]"
            case '--dir=*'
                set custom_dir (string replace -r '^--dir=' '' -- "$arg")
            case '--'
                set -l next_idx (math $i + 1)
                if test $next_idx -le (count $argv)
                    set -a inputs $argv[$next_idx..-1]
                end
                break
            case '-*'
                echo "share-media: unknown option: $arg" >&2
                return 2
            case '*'
                set -a inputs "$arg"
        end
        set i (math $i + 1)
    end

    if not isatty stdin
        while read -l line
            set -l trimmed (string trim -- "$line")
            if test -n "$trimmed"
                set -a inputs "$trimmed"
            end
        end
    end

    if test (count $inputs) -eq 0
        echo "share-media: pass file paths as arguments or pipe them on stdin" >&2
        return 1
    end

    set -l media_root "/mnt/Games/Other/Media"
    if not mountpoint -q /mnt/Games; or not test -d "$media_root"
        echo "share-media: $media_root is not mounted/available" >&2
        return 1
    end

    if test -n "$custom_dir"
        if string match -q '*..*' -- "$custom_dir"; or string match -qr '^/' -- "$custom_dir"
            echo "share-media: invalid relative --dir: $custom_dir" >&2
            return 2
        end
    end

    set -l placed
    for src in $inputs
        if not test -f "$src"
            echo "share-media: skipping missing/non-file: $src" >&2
            continue
        end

        set -l base (path basename -- "$src")
        set -l ext (string lower -- (path extension -- "$base"))
        set -l subdir "$custom_dir"
        if test -z "$subdir"
            switch "$ext"
                case .mp4 .mkv .mov .webm .avi .m4v .3gp .mpeg .mpg
                    set subdir Videos
                case .jpg .jpeg .png .webp .heic .heif .avif .gif .bmp .jfif
                    set subdir Photos
                case '*'
                    set subdir AndroidMedia
            end
        end

        set -l dest_dir "$media_root/$subdir"
        mkdir -p -- "$dest_dir" || return 1

        set -l stem (string replace -r '\.[^.]+$' '' -- "$base")
        set -l dest "$dest_dir/$base"
        set -l n 1
        while test -e "$dest"
            set dest "$dest_dir/$stem"_"$n""$ext"
            set n (math $n + 1)
        end

        if test "$mode" = move
            command mv -- "$src" "$dest" || return 1
        else
            command cp -- "$src" "$dest" || return 1
        end
        chmod g+rw -- "$dest" 2>/dev/null || true
        set -a placed "$dest"
        echo "$dest"
    end

    if test (count $placed) -gt 0; and test -x "$HOME/.local/bin/waydroid-media-scan"
        if systemctl is-active -q waydroid-container.service 2>/dev/null
            "$HOME/.local/bin/waydroid-media-scan" $placed >/dev/null 2>&1 &
        end
    end
end
