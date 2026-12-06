-- Local, on-demand development tasks. No installers, watcher or task daemon.
local M = {}
local api, fn, uv = vim.api, vim.fn, vim.uv
local active, last

local function exe(...)
    for _, name in ipairs({...}) do
        if name and fn.executable(name) == 1 then
            return fn.exepath(name) ~= "" and fn.exepath(name) or name
        end
    end
end

local function root(path, markers)
    return vim.fs.root(path, markers)
end

local function exists(path)
    return uv.fs_stat(path) ~= nil
end

local function json(path)
    local ok, value = pcall(function()
        return vim.json.decode(table.concat(fn.readfile(path), "\n"))
    end)
    return ok and type(value) == "table" and value or {}
end

function M.python(path)
    local directory = vim.fs.dirname(path)
    local virtual = vim.env.VIRTUAL_ENV
    if virtual and virtual ~= "" then
        local p = exe(virtual .. "/bin/python")
        if p then return p end
    end
    for parent in vim.fs.parents(path) do
        local p = exe(parent .. "/.venv/bin/python", parent .. "/venv/bin/python")
        if p then return p end
        if exists(parent .. "/.git") then break end
    end
    return exe(directory .. "/.venv/bin/python", "python3", "python")
end

local function local_node(path, name)
    for parent in vim.fs.parents(path) do
        local p = exe(parent .. "/node_modules/.bin/" .. name)
        if p then return p end
        if exists(parent .. "/.git") then break end
    end
end

local function plan(argv, cwd, label)
    if not argv[1] then return nil, "Required executable is not installed: " .. label end
    return { argv = argv, cwd = cwd, label = label }
end

local function compile(compiler, path, args, label, build_only)
    if build_only then label = label .. " compile check" end
    if not compiler then return nil, "No installed compiler for " .. label end
    local command = { compiler }
    vim.list_extend(command, args)
    command[#command+1] = path
    command[#command+1] = "-o"
    local escaped = vim.tbl_map(fn.shellescape, command)
    -- Each invocation owns a private directory, not a predictable /tmp binary.
    local script = 'd=$(mktemp -d "${TMPDIR:-/tmp}/nvim-build.XXXXXXXX") || exit 1\n'
        .. 'trap \'rm -rf -- "$d"\' EXIT\n'
        .. table.concat(escaped, " ") .. ' "$d/program"'
    if not build_only then script = script .. ' && "$d/program"' end
    return plan({exe("bash"), "-c", script}, vim.fs.dirname(path), label)
end

local function cargo(path, action)
    local dir = root(path, {"Cargo.toml"})
    if not dir then return nil, "No Cargo.toml found" end
    -- Respect the workstation's project-specific guarded build policy.
    if root(path, {"tests/guarded_cargo.py"}) then
        return nil, "This project requires its own guarded Cargo workflow; use its documented task."
    end
    return plan({exe("cargo"), action, "--jobs", "4"}, dir, "Cargo " .. action)
end

local function package_task(path, action)
    local dir = root(path, {"package.json"})
    if not dir then return nil, "No package.json found" end
    local pkg = json(dir .. "/package.json")
    local scripts = type(pkg.scripts) == "table" and pkg.scripts or {}
    local script = action
    if action == "run" then
        script = scripts.dev and "dev" or scripts.start and "start" or nil
    end
    if not script or type(scripts[script]) ~= "string" then
        return nil, "No configured package.json script for " .. action
    end
    local manager = "npm"
    if exists(dir .. "/pnpm-lock.yaml") then manager = "pnpm"
    elseif exists(dir .. "/yarn.lock") then manager = "yarn"
    elseif exists(dir .. "/bun.lock") or exists(dir .. "/bun.lockb") then manager = "bun" end
    return plan({exe(manager), "run", script}, dir, manager .. " run " .. script)
end

local web = {javascript=true,javascriptreact=true,typescript=true,typescriptreact=true,html=true,css=true,scss=true}
function M.resolve(path, ft, action)
    if type(path) ~= "string" or path == "" then return nil, "Open a named source file first" end
    path = vim.fs.normalize(fn.fnamemodify(path, ":p"))
    local dir = vim.fs.dirname(path)
    action = action or "file"
    if action ~= "file" then
        local target = action == "project" and "run" or action
        if ft == "rust" and root(path, {"Cargo.toml"}) then
            return cargo(path, target)
        elseif web[ft] and root(path, {"package.json"}) then
            return package_task(path, target)
        elseif ft == "go" and root(path, {"go.mod","go.work"}) then
            local go_dir = root(path, {"go.mod","go.work"})
            if target == "run" then return plan({exe("go"),"run","."}, dir,"Go package") end
            return plan({exe("go"),target,"./..."},go_dir,"Go " .. target)
        elseif ft == "python" and target == "test" then
            return plan({M.python(path),"-m","unittest","discover"},root(path,{"pyproject.toml","setup.py",".git"}) or dir,"Python unittest")
        elseif ft == "java" then
            local project = root(path,{"pom.xml","build.gradle","build.gradle.kts"})
            if project then
                if exists(project .. "/pom.xml") then
                    local goal = target == "test" and "test" or target == "build" and "package" or nil
                    if goal then return plan({exe("mvn"),goal},project,"Maven " .. goal) end
                else
                    return plan({exe("gradle"),target},project,"Gradle " .. target)
                end
                return nil, "Maven run requires a project-specific main class/plugin"
            end
        elseif ft == "c" or ft == "cpp" then
            local project = root(path, {"Makefile","makefile","GNUmakefile"})
            if project and target == "build" then return plan({exe("make"),"-j4"},project,"Make build") end
            if project and target == "run" then return nil, "Use Build project; this Makefile has no inferred run target" end
        end
        if target == "test" then return nil, "No detected test task for " .. ft end
        if target == "build" and ft ~= "c" and ft ~= "cpp" and ft ~= "rust" then
            return nil, "No detected build task for " .. ft
        end
    end
    if ft == "c" then return compile(exe("gcc","clang","cc"),path,{"-Wall","-Wextra","-g"},"C",action=="build")
    elseif ft == "cpp" then return compile(exe("g++","clang++","c++"),path,{"-Wall","-Wextra","-g","-std=c++20"},"C++",action=="build")
    elseif ft == "rust" then
        if root(path,{"Cargo.toml"}) then return cargo(path,action=="build" and "build" or "run") end
        return compile(exe("rustc"),path,{"-g","--edition=2024"},"Rust",action=="build")
    elseif ft == "python" then return plan({M.python(path),"-u",path},dir,"Python")
    elseif ft == "java" then return plan({exe("java"),path},dir,"Java source")
    elseif ft == "go" then return plan({exe("go"),"run",path},dir,"Go file")
    elseif ft == "javascript" then return plan({exe("node","bun","deno"),path},dir,"JavaScript")
    elseif ft == "typescript" or ft == "typescriptreact" then
        local tsx = local_node(path,"tsx") or exe("tsx")
        if tsx then return plan({tsx,path},dir,"TypeScript (tsx)") end
        local bun = exe("bun")
        if bun then return plan({bun,path},dir,"TypeScript (Bun)") end
        if ft == "typescriptreact" then return nil,"TSX requires an installed tsx/Bun runner or a project script" end
        if exe("deno") then return plan({exe("deno"),"run",path},dir,"TypeScript (Deno)") end
        return plan({exe("node"),"--experimental-strip-types",path},dir,"TypeScript (Node, erasable syntax)")
    elseif ft == "sh" then return plan({exe("bash","sh"),path},dir,"Shell")
    elseif ft == "fish" then return plan({exe("fish"),path},dir,"Fish")
    elseif ft == "lua" then return plan({exe("lua","luajit"),path},dir,"Lua")
    elseif ft == "perl" then return plan({exe("perl"),path},dir,"Perl")
    elseif ft == "ruby" then return plan({exe("ruby"),path},dir,"Ruby")
    elseif ft == "php" then return plan({exe("php"),path},dir,"PHP")
    end
    return nil, "No detected runnable tool for " .. ft
end

local function warn(msg)
    vim.notify(msg, vim.log.levels.WARN)
end

function M.launch(task)
    if active and active.running then
        warn("A development task is already running. Use :DevStop to stop it.")
        return false
    end
    if active and api.nvim_buf_is_valid(active.buf) then
        -- The only old buffer eligible for deletion belongs to this runner.
        pcall(api.nvim_buf_delete, active.buf, {force=true})
    end
    vim.cmd("botright 8new")
    local buf=api.nvim_get_current_buf()
    local state={buf=buf,running=true}
    active=state
    vim.bo[buf].bufhidden="hide"
    vim.bo[buf].buflisted=false
    local ok, job=pcall(fn.jobstart,task.argv,{
        term=true,cwd=task.cwd,
        on_exit=function(_,code)
            state.running=false
            state.exit_code=code
            vim.schedule(function()
                if api.nvim_buf_is_valid(buf) then
                    vim.b[buf].dev_exit_code=code
                end
            end)
        end,
    })
    if not ok or job<=0 then
        state.running=false
        warn("Unable to launch " .. task.label .. ": " .. tostring(job))
        return false
    end
    state.job=job
    vim.cmd("startinsert")
    return true
end

function M.run(action, bufnr)
    local buf=bufnr or api.nvim_get_current_buf()
    if active and active.running then warn("Development task already running; :DevStop stops it."); return end
    if not api.nvim_buf_is_valid(buf) or vim.bo[buf].buftype~="" then
        warn("Select a source buffer first")
        return
    end
    local path=api.nvim_buf_get_name(buf)
    local task, err=M.resolve(path,vim.bo[buf].filetype,action)
    if not task then warn(err); return end
    if vim.bo[buf].modified then
        local ok, why=pcall(api.nvim_buf_call,buf,function() vim.cmd("write") end)
        if not ok or vim.bo[buf].modified then warn("Save failed: " .. tostring(why));return end
    end
    if not exists(path) then warn("Source file does not exist");return end
    if M.launch(task) then last={buf=buf,action=action} end
end

function M.rerun()
    if last then M.run(last.action,last.buf) else M.run("file") end
end

function M.close()
    if not active then return end
    for _, win in ipairs(fn.win_findbuf(active.buf)) do
        pcall(api.nvim_win_hide,win)
    end
end

function M.stop()
    if active and active.running and active.job then
        fn.jobstop(active.job)
    end
end

function M.info()
    local buf=api.nvim_get_current_buf()
    if vim.bo[buf].buftype=="terminal" and last and api.nvim_buf_is_valid(last.buf) then
        buf=last.buf
    end
    local path=api.nvim_buf_get_name(buf)
    local ft=vim.bo[buf].filetype
    local lines={"Filetype: " .. ft}
    for _, action in ipairs({"file","project","build","test"}) do
        local task,err=M.resolve(path,ft,action)
        lines[#lines+1]=action .. ": " .. (task and task.label .. " (" .. task.cwd .. ")" or err)
    end
    local clients=vim.lsp.get_clients({bufnr=buf})
    lines[#lines+1]="LSP: " .. table.concat(vim.tbl_map(function(c)return c.name end,clients),", ")
    vim.notify(table.concat(lines,"\n"))
end

return M
