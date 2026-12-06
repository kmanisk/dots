-- Language servers for the languages configured in Zed.
-- NvChad's defaults() has already registered capabilities and the lua_ls
-- bootstrap; this file supplies the project-wide server set and settings.

local nvchad = require("nvchad.configs.lspconfig")
local capabilities = nvchad.capabilities
local budget = require("configs.lsp_budget")

vim.lsp.config("*", {
    capabilities = capabilities,
})

vim.lsp.config("lua_ls", {
    cmd = budget.nice({"lua-language-server"}),
    root_dir = function(buf, on_dir)
        local dir = budget.lua_root(buf)
        if dir then on_dir(dir) end
    end,
    before_init = function(_, config)
        local dir = config.root_dir or ""
        local nvim_config = vim.fn.stdpath("config")
        if dir == nvim_config or vim.startswith(dir,nvim_config.."/") then
            config.settings.Lua.workspace.library = { vim.fn.expand("$VIMRUNTIME/lua") }
            config.settings.Lua.diagnostics.globals = {"vim"}
        end
    end,
    settings = {
        Lua = {
            runtime = {
                version = "LuaJIT",
                path = vim.split(package.path, ";"),
            },
            workspace = {
                library = {},
                maxPreload = 250,
                preloadFileSize = 80,
                useGitIgnore = true,
                checkThirdParty = false,
                ignoreDir = {
                    ".git",
                    "node_modules",
                    "target",
                    "dist",
                    "build",
                    ".cache",
                    "vendor",
                    "deps",
                    ".venv",
                },
            },
            telemetry = { enable = false },
            codeLens = { enable = false },
            diagnostics = { globals = {}, disable = { "missing-fields" }, workspaceDelay = -1 },
            completion = { callSnippet = "Replace" },
        },
    },
})

vim.lsp.config("pyright", {
    cmd = budget.nice({"pyright-langserver","--stdio"}),
    root_dir = function(buf, on_dir)
        local dir = budget.file_root(buf, {"pyrightconfig.json","pyproject.toml","setup.py","setup.cfg","requirements.txt","Pipfile"})
        if dir then on_dir(dir) end
    end,
    before_init = function(_, config)
        if config.root_dir then
            local python = require("configs.dev").python(config.root_dir .. "/_")
            if python then
                config.settings = vim.tbl_deep_extend("force", config.settings or {}, {
                    python = { pythonPath = python },
                })
            end
        end
    end,
    settings = {
        python = {
            analysis = {
                typeCheckingMode = "basic",
                autoImportCompletions = true,
                autoSearchPaths = true,
                useLibraryCodeForTypes = true,
                diagnosticMode = "openFilesOnly",
            },
        },
    },
})

vim.lsp.config("vtsls", {
    cmd = budget.nice({"vtsls","--stdio"}),
    root_dir = function(buf, on_dir)
        local dir=budget.ts_root(buf)
        if dir then on_dir(dir) end
    end,
    settings = {
        typescript = {
            tsserver = { maxTsServerMemory = 768, useSyntaxServer = "never" },
            disableAutomaticTypeAcquisition = true,
            updateImportsOnFileMove = { enabled = "always" },
            suggest = { completeFunctionCalls = true },
            preferences = { includePackageJsonAutoImports = "auto" },
        },
        javascript = {
            updateImportsOnFileMove = { enabled = "always" },
            suggest = { completeFunctionCalls = true },
            preferences = { includePackageJsonAutoImports = "auto" },
        },
        vtsls = {
            autoUseWorkspaceTsdk = true,
            enableMoveToFileCodeAction = true,
        },
    },
})

vim.lsp.config("html", {
    settings = {
        html = {
            suggest = { html5 = true },
            format = { wrapLineLength = 0 },
        },
    },
})

vim.lsp.config("cssls", {
    settings = {
        css = { validate = true },
        scss = { validate = true },
        less = { validate = true },
    },
})

vim.lsp.config("jsonls", {
    settings = {
        json = { validate = { enable = true } },
    },
})

vim.lsp.config("emmet_language_server", {
    settings = {
        emmet = {
            showExpandedAbbreviation = "always",
            showAbbreviationAsSuggestion = true,
            showSuggestionsAsSnippets = true,
        },
    },
})

vim.lsp.config("tailwindcss", {
    settings = {
        tailwindCSS = {
            validate = true,
            emmetCompletions = true,
            includeLanguages = {
                html = "html",
                javascript = "javascriptreact",
                javascriptreact = "javascriptreact",
                typescript = "typescriptreact",
                typescriptreact = "typescriptreact",
                vue = "vue",
                svelte = "svelte",
            },
        },
        editor = {
            quickSuggestions = { strings = true },
        },
    },
})

vim.lsp.config("rust_analyzer", {
    cmd = budget.nice({"rust-analyzer"}),
    root_dir = function(buf, on_dir)
        local dir = budget.rust_root(buf)
        if dir then on_dir(dir) end
    end,
    cmd_env = { CARGO_BUILD_JOBS = "2", CARGO_NET_OFFLINE = "true" },
    settings = {
        ["rust-analyzer"] = {
            cargo = {
                buildScripts = { enable = false, rebuildOnSave = false },
            },
            checkOnSave = false,
            check = { command = "check", allTargets = false },
            cachePriming = { enable = false, numThreads = 2 },
            numThreads = 2,
            procMacro = { enable = false },
            imports = {
                granularity = { group = "module" },
                prefix = "self",
            },
        },
    },
})

vim.lsp.config("gopls", {
    cmd = budget.nice({"gopls"}),
    cmd_env = { GOMAXPROCS = "2", GOMEMLIMIT = "512MiB" },
    root_dir = function(buf, on_dir)
        local dir=budget.root(buf, {"go.work"}) or budget.file_root(buf, {"go.mod"})
        if dir then on_dir(dir) end
    end,
    settings = {
        gopls = {
            gofumpt = true,
            usePlaceholders = true,
            completeUnimported = true,
            analyses = { unusedparams = true },
        },
    },
})

vim.lsp.config("clangd", {
    cmd = budget.nice({ "clangd", "--background-index", "-j=2", "--background-index-priority=low", "--header-insertion=iwyu" }),
    root_dir = function(buf, on_dir)
        local dir=budget.file_root(buf, {".clangd","compile_commands.json","compile_flags.txt","CMakeLists.txt","Makefile"})
        if dir then on_dir(dir) end
    end,
})

vim.lsp.config("eslint", {
    settings = {
        workingDirectory = { mode = "location" },
    },
})

vim.lsp.config("bashls", {})
vim.lsp.config("yamlls", {
    settings = {
        yaml = {
            validate = true,
            hover = true,
            completion = true,
        },
    },
})
vim.lsp.config("marksman", {})

budget.setup()

local servers = {
    "lua_ls",
    "pyright",
    "vtsls",
    "html",
    "cssls",
    "jsonls",
    "emmet_language_server",
    "tailwindcss",
    "rust_analyzer",
    "gopls",
    "clangd",
    "eslint",
    "bashls",
    "yamlls",
    "marksman",
}

local executables = {
    lua_ls = "lua-language-server", pyright = "pyright-langserver",
    vtsls = "vtsls", html = "vscode-html-language-server",
    cssls = "vscode-css-language-server", jsonls = "vscode-json-language-server",
    emmet_language_server = "emmet-language-server", tailwindcss = "tailwindcss-language-server",
    rust_analyzer = "rust-analyzer", gopls = "gopls", clangd = "clangd",
    eslint = "vscode-eslint-language-server", bashls = "bash-language-server",
    yamlls = "yaml-language-server", marksman = "marksman",
}
for _, server in ipairs(servers) do
    -- NvChad has already enabled lua_ls; explicitly disable unavailable
    -- executables rather than raising launch errors on each relevant file.
    vim.lsp.enable(server, vim.fn.executable(executables[server]) == 1)
end

-- NvChad's defaults() attaches through an LspAttach autocmd. Register the IDE
-- attach handler afterwards so it wins over NvChad's legacy workspace maps.
vim.api.nvim_create_autocmd("LspAttach", {
    group = vim.api.nvim_create_augroup("IdeLspAttach", { clear = true }),
    callback = function(args)
        local client = vim.lsp.get_client_by_id(args.data.client_id)
        require("configs.ide").on_attach(client, args.buf)
    end,
    desc = "Attach IDE LSP keymaps",
})
