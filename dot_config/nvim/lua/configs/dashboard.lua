-- Start page (native NvChad Nvdash).
--
-- Two entry points:
--   1. Launching nvim without arguments shows the start page.
--   2. Closing the last buffer returns to it instead of leaving an empty
--      "No Name" buffer behind.
--
-- Colours come from the base46 integration, so the
-- page follows the active theme without any hardcoded hex values.

local M = {}

--- True when every listed buffer is an empty, unnamed scratch buffer, which is
--- all that is left after the last real file is closed.
local function only_scratch_buffers()
    for _, buf in ipairs(vim.api.nvim_list_bufs()) do
        if vim.api.nvim_buf_is_valid(buf) and vim.api.nvim_buf_is_loaded(buf) and vim.bo[buf].buflisted then
            if vim.api.nvim_buf_get_name(buf) ~= "" then
                return false
            end
            if vim.bo[buf].buftype ~= "" or vim.bo[buf].filetype ~= "" then
                return false
            end
            if vim.bo[buf].modified or vim.api.nvim_buf_line_count(buf) > 1 then
                return false
            end
            local lines = vim.api.nvim_buf_get_lines(buf, 0, 1, false)
            if lines[1] ~= nil and lines[1]:match("%S") ~= nil then
                return false
            end
        end
    end
    return true
end

local busy = false

-- Sidebar windows must never host the start page. The BufDelete hook can fire
-- while the tree has focus, and Nvdash paints into the current window,
-- which would replace the tree buffer with the dashboard.
local SIDEBAR_FILETYPES = {
    NvimTree = true,
    oil = true,
    ["neo-tree"] = true,
}

local function is_sidebar(win)
    local buf = vim.api.nvim_win_get_buf(win)
    return SIDEBAR_FILETYPES[vim.bo[buf].filetype] == true
        or vim.bo[buf].buftype ~= ""
end

--- Every window currently showing a nvdash buffer.
local function dashboard_windows()
    local wins = {}
    for _, win in ipairs(vim.api.nvim_tabpage_list_wins(0)) do
        if vim.bo[vim.api.nvim_win_get_buf(win)].filetype == "nvdash" then
            wins[#wins + 1] = win
        end
    end
    return wins
end

--- A normal editing window: the current one, any other non-sidebar window, or
--- a fresh split when only sidebars are open.
local function editor_window()
    local current = vim.api.nvim_get_current_win()
    if not is_sidebar(current) and vim.api.nvim_win_get_config(current).relative == "" then
        return current
    end
    for _, win in ipairs(vim.api.nvim_tabpage_list_wins(0)) do
        if not is_sidebar(win) and vim.api.nvim_win_get_config(win).relative == "" then
            return win
        end
    end
    vim.cmd("new")
    return vim.api.nvim_get_current_win()
end

local function open_start_page()
    if busy then
        return
    end
    -- Already visible in some window: never paint a second start page.
    if #dashboard_windows() > 0 or vim.g.nvdash_displayed then
        return
    end
    if not only_scratch_buffers() then
        return
    end
    local target = editor_window()
    busy = true
    local ok, err = pcall(function()
        vim.api.nvim_set_current_win(target)
        require("nvchad.nvdash").open()
        -- Like the former start page, discard the dashboard buffer on leave.
        vim.bo.bufhidden = "wipe"
        vim.wo.virtualedit = ""
    end)

    if not ok then
        busy = false
        vim.notify("Nvdash: " .. tostring(err), vim.log.levels.WARN)
        return
    end

    -- Deleting the last buffer makes Neovim create a replacement empty buffer.
    -- Purge those so no phantom "No Name" tab is left in the tab bar.
    for _, buf in ipairs(vim.api.nvim_list_bufs()) do
        if
            vim.api.nvim_buf_is_valid(buf)
            and vim.bo[buf].buflisted
            and vim.api.nvim_buf_get_name(buf) == ""
            and vim.bo[buf].buftype == ""
            and vim.bo[buf].filetype == ""
            and not vim.bo[buf].modified
            and vim.api.nvim_buf_is_loaded(buf)
            and vim.api.nvim_buf_line_count(buf) == 1
            and (vim.api.nvim_buf_get_lines(buf, 0, 1, false)[1] or ""):match("^%s*$")
            and buf ~= vim.api.nvim_get_current_buf()
        then
            for _, tab in ipairs(vim.api.nvim_list_tabpages()) do
                local bufs = vim.t[tab].bufs
                if bufs then
                    vim.t[tab].bufs = vim.tbl_filter(function(nr)
                        return nr ~= buf and vim.api.nvim_buf_is_valid(nr)
                    end, bufs)
                end
            end
            pcall(vim.api.nvim_buf_delete, buf, { force = false })
        end
    end
    pcall(vim.cmd, "redrawtabline")
    busy = false
end

--- Show the start page when there is nothing else to show. Called from the
--- session layer when no session was restored for this directory, and from the
--- BufDelete hook after the last real buffer is closed.
function M.start()
    open_start_page()
end

function M.setup()
    -- Native redraw leaves the scratch buffer modifiable after a resize.
    -- Restore read-only state after NvChad's synchronous resize handler.
    vim.api.nvim_create_autocmd({ "WinResized", "VimResized" }, {
        group = vim.api.nvim_create_augroup("DashboardResizeGuard", { clear = true }),
        callback = function()
            if not vim.g.nvdash_displayed then return end
            local buf = vim.g.nvdash_buf
            vim.schedule(function()
                if type(buf) == "number" and vim.api.nvim_buf_is_valid(buf)
                    and vim.bo[buf].filetype == "nvdash" then
                    vim.bo[buf].modifiable = false
                end
            end)
        end,
    })
    vim.api.nvim_create_autocmd({ "BufDelete", "BufWipeout" }, {
        group = vim.api.nvim_create_augroup("DashboardAfterLastBuffer", { clear = true }),
        callback = function(args)
            if busy then
                return
            end
            local ok, ft = pcall(function()
                return vim.bo[args.buf].filetype
            end)
            if ok and ft == "nvdash" then
                return
            end
            vim.schedule(open_start_page)
        end,
        desc = "Show the start page when the last buffer is closed",
    })

    -- Re-theme the page after a live theme switch.
    vim.api.nvim_create_autocmd("User", {
        group = vim.api.nvim_create_augroup("DashboardThemeRefresh", { clear = true }),
        pattern = "NvThemeReload",
        callback = function()
            local buf = vim.g.nvdash_buf
            local win = vim.g.nvdash_win
            if vim.g.nvdash_displayed and type(buf) == "number" and type(win) == "number"
                and vim.api.nvim_buf_is_valid(buf) and vim.api.nvim_win_is_valid(win)
                and vim.api.nvim_win_get_buf(win) == buf then
                vim.bo[buf].modifiable = true
                pcall(require("nvchad.nvdash").open, buf, win, "redraw")
                vim.bo[buf].modifiable = false
            end
        end,
        desc = "Redraw the start page after a theme change",
    })
end

return M
