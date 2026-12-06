-- Central policy: no broad home-directory workspaces, no resident supervisor.
local M = {}
local api, uv = vim.api, vim.uv
local home = vim.fs.normalize(vim.env.HOME)
local function safe_root(path)
    if not path or path == "" then return false end
    local real = uv.fs_realpath(path) or vim.fs.normalize(path)
    return real ~= "/" and real ~= (uv.fs_realpath(home) or home)
end
function M.root(buf, markers)
    local path = api.nvim_buf_get_name(buf)
    if path == "" or vim.bo[buf].buftype ~= "" or path:match("^%a[%w+.-]*://") then return end
    local dir = #markers > 0 and vim.fs.root(path, markers) or nil
    return safe_root(dir) and dir or nil
end
function M.file_root(buf, markers)
    local dir = M.root(buf, markers)
    if dir then return dir end
    local path = api.nvim_buf_get_name(buf)
    if path == "" or vim.bo[buf].buftype ~= "" or path:match("^%a[%w+.-]*://") then return end
    dir = vim.fs.dirname(path)
    if safe_root(dir) then return dir end
end
function M.ts_root(buf)
    local dir = M.root(buf, {"package-lock.json","yarn.lock","pnpm-lock.yaml","bun.lock","bun.lockb"})
        or M.root(buf, {"package.json","tsconfig.json","jsconfig.json"})
    local deno = M.root(buf, {"deno.json","deno.jsonc","deno.lock"})
    if deno and (not dir or #deno >= #dir) then return end
    return dir or M.file_root(buf, {})
end
function M.java_root(buf)
    return M.root(buf, {"pom.xml","build.gradle","build.gradle.kts","settings.gradle","settings.gradle.kts",".project"})
end
function M.rust_root(buf)
    if M.root(buf, {"tests/guarded_cargo.py"}) then return end
    return M.root(buf, {"Cargo.toml","rust-project.json"})
end
function M.lua_root(buf)
    local path=api.nvim_buf_get_name(buf)
    local explicit=M.root(buf,{".luarc.json",".luarc.jsonc",".emmyrc.json",".luacheckrc",".stylua.toml","stylua.toml"})
    if explicit then return explicit end
    local config=vim.fn.stdpath("config")
    if vim.startswith(path,config.."/") then return config end
    local dir=vim.fs.dirname(path)
    if safe_root(dir) then return dir end
end
function M.nice(argv)
    if vim.fn.executable("nice")==1 then
        return vim.list_extend({"nice","-n","10"},argv)
    end
    return argv
end
local function unused(client)
    return client and not client:is_stopped() and not next(client.attached_buffers)
end
function M.setup()
    local group=api.nvim_create_augroup("IdeLspBudget",{clear=true})
    api.nvim_create_autocmd("LspDetach",{
        group=group,
        callback=function(args)
            local id=args.data.client_id
            -- LspDetach fires before bookkeeping is removed.
            vim.schedule(function()
                local client=vim.lsp.get_client_by_id(id)
                if unused(client) then client:stop() end
            end)
        end,
    })
    api.nvim_create_user_command("IdeLspStop",function()
        local buf=api.nvim_get_current_buf()
        for _,c in ipairs(vim.lsp.get_clients({bufnr=buf})) do
            vim.lsp.buf_detach_client(buf,c.id)
        end
    end,{desc="Detach analysis from this buffer; stop unused clients"})
    api.nvim_create_user_command("IdeJavaLsp",function()
        local buf=api.nvim_get_current_buf()
        local path=api.nvim_buf_get_name(buf)
        if vim.bo[buf].filetype~="java" or path=="" or vim.bo[buf].buftype~="" then
            vim.notify("Select a named Java source buffer",vim.log.levels.WARN)
            return
        end
        local dir=M.java_root(buf) or vim.fs.dirname(path)
        if not safe_root(dir) then
            vim.notify("Refusing broad Java workspace; use a dedicated project directory",vim.log.levels.WARN)
            return
        end
        require("lazy").load({plugins={"nvim-java"}})
        local java=require("configs.java")
        java.setup()
        if not java.configured then return end
        local config=vim.deepcopy(vim.lsp.config.jdtls)
        config.root_dir=dir
        config.name="jdtls"
        vim.lsp.start(config,{bufnr=buf})
    end,{desc="Explicitly start bounded Java analysis for a standalone file"})
    api.nvim_create_user_command("IdeLspStatus",function()
        local lines={}
        for _,c in ipairs(vim.lsp.get_clients()) do
            lines[#lines+1]=c.name.." | "..(c.root_dir or "single file").." | "..vim.tbl_count(c.attached_buffers).." buffer(s)"
        end
        vim.notify(#lines>0 and table.concat(lines,"\n") or "No active language servers")
    end,{desc="Inspect active editor language servers"})
end
return M
