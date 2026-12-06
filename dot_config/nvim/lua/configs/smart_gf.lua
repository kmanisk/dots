local M = {}

-- Checks if character is a delimiter, distinguishing line numbers (:123) from path separators (:dir)
local function is_delimiter_at(line, idx)
    local c = line:sub(idx, idx)
    if c == " " or c == "\t" or c == '"' or c == "'" or c == "<" or c == ">"
        or c == "(" or c == ")" or c == "[" or c == "]" or c == "`" or c == "=" or c == ";"
        or c == "," then
        return true
    end

    if c == ":" then
        -- If colon is followed by digits (:123 or :123:45), it is a line/col number, not a delimiter
        if line:sub(idx):match("^:%d+") then
            return false
        end
        return true
    end

    return false
end

local function resolve_target_under_cursor()
    local line = vim.api.nvim_get_current_line()
    local col = vim.api.nvim_win_get_cursor(0)[2] + 1
    col = math.max(1, math.min(#line, col))

    -- 1. Check if cursor is on a web URL
    for s, e in line:gmatch("()https?://[%w_.~!*%(%);:@&=+$,/?#%%-]+()") do
        if col >= s and col <= e then
            return { type = "url", target = line:sub(s, e - 1) }
        end
    end

    local target_col = col

    -- 2. If cursor is on variable assignment (e.g. PATH=...) before '=', advance past '='
    local eq_idx = line:find("=")
    if eq_idx and target_col <= eq_idx then
        local var_prefix = line:sub(1, eq_idx)
        if var_prefix:match("^[A-Za-z0-9_]+=$") then
            target_col = eq_idx + 1
        end
    end

    -- If cursor is on '=' or delimiter, step into the token
    if line:sub(target_col, target_col) == "=" and target_col < #line then
        target_col = target_col + 1
    elseif is_delimiter_at(line, target_col) and target_col < #line and not is_delimiter_at(line, target_col + 1) then
        target_col = target_col + 1
    end

    -- 3. Scan backwards to find start of path token (respecting ${VAR} curly braces)
    local start_col = target_col
    local inside_curly = false
    while start_col > 1 do
        local cur = line:sub(start_col, start_col)
        if cur == "}" then inside_curly = true end
        if cur == "{" and start_col > 1 and line:sub(start_col - 1, start_col - 1) == "$" then
            inside_curly = false
        end

        if not inside_curly and is_delimiter_at(line, start_col - 1) then
            break
        end
        start_col = start_col - 1
    end

    -- 4. Scan forwards to find end of path token
    local end_col = target_col
    inside_curly = false
    while end_col < #line do
        local cur = line:sub(end_col, end_col)
        local nxt = line:sub(end_col + 1, end_col + 1)
        if cur == "$" and nxt == "{" then inside_curly = true end
        if cur == "}" then inside_curly = false end

        if not inside_curly and is_delimiter_at(line, end_col + 1) then
            break
        end
        end_col = end_col + 1
    end

    local raw = line:sub(start_col, end_col)
    if not raw or raw == "" then
        return nil
    end

    -- Strip shell variable prefix like PATH= or FOO= if cursor was on it
    local path_part = raw:gsub("^[A-Za-z0-9_]+=", "")

    -- Extract line/column coordinates (:123:45, :123, #L123)
    local linenr, colnr = nil, nil
    local p, l, c = path_part:match("^(.-):(%d+):(%d+)$")
    if p then
        path_part, linenr, colnr = p, tonumber(l), tonumber(c)
    else
        local p2, l2 = path_part:match("^(.-):(%d+)$")
        if p2 then
            path_part, linenr = p2, tonumber(l2)
        else
            local p3, l3 = path_part:match("^(.-)#L(%d+)$")
            if p3 then
                path_part, linenr = p3, tonumber(l3)
            end
        end
    end

    -- Strip leading file://
    path_part = path_part:gsub("^file://", "")

    -- Expand ${VAR} and $VAR
    local expanded = path_part:gsub("%$%{([%w_]+)%}", function(v) return os.getenv(v) or "" end)
    expanded = expanded:gsub("%$([%w_]+)", function(v) return os.getenv(v) or "" end)

    -- Expand ~ to $HOME
    if expanded:sub(1, 2) == "~/" then
        expanded = (os.getenv("HOME") or "") .. expanded:sub(2)
    elseif expanded == "~" then
        expanded = os.getenv("HOME") or ""
    end

    expanded = vim.fs.normalize(expanded)

    return {
        raw = raw,
        path = expanded,
        linenr = linenr,
        colnr = colnr,
    }
end

function M.smart_goto_file()
    local target = resolve_target_under_cursor()

    if target and target.type == "url" then
        if vim.ui.open then
            vim.ui.open(target.target)
        else
            vim.fn.jobstart({ "xdg-open", target.target }, { detach = true })
        end
        return
    end

    if target and target.path and target.path ~= "" then
        -- 1. Check if directory
        if vim.fn.isdirectory(target.path) == 1 then
            local ok_oil, oil = pcall(require, "oil")
            if ok_oil then
                oil.open(target.path)
            else
                vim.cmd.edit(vim.fn.fnameescape(target.path))
            end
            return
        end

        -- 2. Check if readable file (absolute or relative to cwd/buffer)
        local resolved_file = nil
        if vim.fn.filereadable(target.path) == 1 then
            resolved_file = target.path
        else
            -- Check relative to current buffer's directory
            local buf_dir = vim.fn.expand("%:p:h")
            local candidate = vim.fs.normalize(buf_dir .. "/" .. target.path)
            if vim.fn.filereadable(candidate) == 1 then
                resolved_file = candidate
            end
        end

        if resolved_file then
            vim.cmd.edit(vim.fn.fnameescape(resolved_file))
            if target.linenr then
                local total_lines = vim.api.nvim_buf_line_count(0)
                local line = math.max(1, math.min(total_lines, target.linenr))
                local col = target.colnr and math.max(0, target.colnr - 1) or 0
                vim.api.nvim_win_set_cursor(0, { line, col })
            end
            return
        end
    end

    -- 3. Fallback: try Pathfinder's file resolution if available
    local ok_pf, pf = pcall(require, "pathfinder")
    if ok_pf and pf.navigate_to_file then
        local navigated = pcall(pf.navigate_to_file)
        if navigated then
            return
        end
    end

    -- 4. Final fallback to native gf
    local ok_gf, _ = pcall(function()
        vim.cmd("normal! gf")
    end)
    if not ok_gf then
        vim.notify("smart_gf: No valid file, directory, or URL found under cursor", vim.log.levels.WARN)
    end
end

return M
