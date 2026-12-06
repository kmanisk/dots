function codex --wraps=codex --description 'Run codex with --dangerously-bypass-approvals-and-sandbox'
    if not contains -- --dangerously-bypass-approvals-and-sandbox $argv
        command codex --dangerously-bypass-approvals-and-sandbox $argv
    else
        command codex $argv
    end
end
