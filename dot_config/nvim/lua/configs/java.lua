-- Installed nvim-java packages only; no installer on opening a buffer.
local M = {}
local budget = require("configs.lsp_budget")
local function existing(path)
    return vim.uv.fs_stat(path) and path or nil
end

function M.setup()
    if M.configured then return end
    local defaults = require("java.config")
    local base = vim.fn.stdpath("data") .. "/nvim-java/packages/"
    local jdtls = existing(base .. "jdtls/" .. defaults.jdtls.version)
    local jdk = vim.fn.glob(base .. "openjdk/" .. defaults.jdk.version .. "/jdk-*", false, true)[1]
    local lombok = existing(base .. "lombok/" .. defaults.lombok.version .. "/lombok-" .. defaults.lombok.version .. ".jar")
    local tests = existing(base .. "java-test/" .. defaults.java_test.version .. "/extension")
    local debug = existing(base .. "java-debug/" .. defaults.java_debug_adapter.version .. "/extension")
    if not jdtls or not jdk or vim.fn.executable(jdk.."/bin/java")~=1 then
        vim.notify("Java LSP requires existing compatible JDTLS/JDK packages; no automatic install.",vim.log.levels.WARN)
        return
    end
    local builder = require("java-core.ls.servers.jdtls.cmd")
    -- Override only JVM resource flags and use the resolved project root,
    -- not Neovim's global cwd, for JDTLS's workspace cache.
    if not builder._local_budget then
        builder._local_budget = true
        local original=builder.get_jvm_args
        builder.get_jvm_args=function(config)
            local args=original(config)
            for i=#args,1,-1 do
                if args[i]:match("^%-Xm[sx]") then table.remove(args,i) end
            end
            for _,flag in ipairs({
                "-Xms64m","-Xmx512m","-XX:ActiveProcessorCount=2",
                "-XX:MinHeapFreeRatio=10","-XX:MaxHeapFreeRatio=40",
                "-XX:TieredStopAtLevel=1","-XX:ReservedCodeCacheSize=64m",
            }) do args:push(flag) end
            return args
        end
        builder.get_cmd=function(config)
            return function(dispatchers,lsp_config)
                local args=builder.get_jvm_args(config):concat(builder.get_jar_args(config,lsp_config.root_dir))
                return vim.lsp.rpc.start(budget.nice(args),dispatchers,{
                    cwd=lsp_config.root_dir,env=lsp_config.cmd_env,detached=lsp_config.detached,
                })
            end
        end
    end
    require("java").setup({
        jdtls={path=jdtls,auto_install=false},
        jdk={path=jdk,auto_install=false},
        lombok={path=lombok,enable=lombok~=nil,auto_install=false},
        java_test={path=tests,enable=tests~=nil,auto_install=false},
        java_debug_adapter={path=debug,enable=debug~=nil,auto_install=false},
        spring_boot_tools={enable=false,auto_install=false},
    })
    vim.lsp.config("jdtls",{
        root_dir=function(buf,on_dir)
            local dir=budget.java_root(buf)
            if dir then on_dir(dir) end
        end,
        settings={java={
            autobuild={enabled=false},
            configuration={updateBuildConfiguration="interactive"},
            referencesCodeLens={enabled=false},
            implementationsCodeLens={enabled=false},
            completion={maxResults=60},
        }},
    })
    M.configured=true
    vim.lsp.enable("jdtls")
end
return M
