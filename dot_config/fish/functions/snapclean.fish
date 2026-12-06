function snapclean --description "Prune older snapshots and establish one fresh stable baseline"
    set -l desc "baseline-stable-"(date +%Y%m%d-%H%M%S)
    if test (count $argv) -gt 0
        set desc $argv[1]
    end

    echo "==> Gathering current root snapshots..."
    set -l old_ids (sudo snapper --csvout -c root list 2>/dev/null | awk -F',' 'NR > 1 && $3 > 0 {print $3}')

    echo "==> Creating new baseline snapshot: $desc"
    if not sudo snapper -c root create -d "$desc" -u "important=yes"
        echo "Error: Failed to create new baseline snapshot. Aborting."
        return 1
    end

    if test (count $old_ids) -gt 0
        echo "==> Pruning "(count $old_ids)" previous snapshot(s): $old_ids"
        sudo snapper -c root delete $old_ids
    end

    echo "==> Completed. Current snapshot baseline:"
    sudo snapper -c root list
end
