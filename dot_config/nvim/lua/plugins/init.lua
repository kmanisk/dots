return {
    {
        "mason-org/mason.nvim",
        init = function()
            vim.api.nvim_create_user_command("IdeToolsInstall", function()
                require("lazy").load({ plugins = { "mason.nvim", "mason-lspconfig.nvim", "mason-conform.nvim", "mason-nvim-lint" } })
            end, { desc = "Provision configured IDE tools on demand" })
            vim.api.nvim_create_user_command("IdeParsersInstall", function()
                require("lazy").load({ plugins = { "nvim-treesitter" } })
                require("nvim-treesitter").install(vim.g.ide_parser_languages)
            end, { desc = "Provision configured Treesitter parsers on demand" })
        end,
    },
    {
        "nvim-treesitter/nvim-treesitter",
        branch = "main",
        event = { "BufReadPost", "BufNewFile" },
        build = ":TSUpdate",
        config = function()
            require("configs.treesitter")
        end,
    },

    {
        "nvim-java/nvim-java",
        lazy = true,
        init = function()
            vim.api.nvim_create_autocmd("FileType", {
                group = vim.api.nvim_create_augroup("IdeJavaProject", { clear = true }),
                pattern = "java",
                callback = function(args)
                    if require("configs.lsp_budget").java_root(args.buf) then
                        require("lazy").load({ plugins = { "nvim-java" } })
                        require("configs.java").setup()
                    end
                end,
            })
        end,
    },

    {
        "neovim/nvim-lspconfig",
        event = { "BufReadPre", "BufNewFile" },
        config = function()
            require("nvchad.configs.lspconfig").defaults()
            require("configs.lspconfig")

            -- Enforce diagnostic severity filter: completely suppress warnings/hints/info inline & signs
            local x = vim.diagnostic.severity
            vim.diagnostic.config({
                virtual_text = {
                    severity = { min = x.ERROR },
                    spacing = 2,
                    prefix = ">>",
                    source = "if_many",
                },
                signs = {
                    severity = { min = x.ERROR },
                    text = { [x.ERROR] = "E" },
                },
                underline = {
                    severity = { min = x.ERROR },
                },
                update_in_insert = false,
                severity_sort = true,
                float = {
                    border = "single",
                    source = true,
                    header = "",
                    prefix = "",
                },
            })
        end,
    },

    {
        "williamboman/mason-lspconfig.nvim",
        lazy = true,
        dependencies = { "nvim-lspconfig" },
        config = function()
            require("configs.mason-lspconfig")
        end,
    },

    {
        "mfussenegger/nvim-lint",
        event = { "BufReadPre", "BufNewFile" },
        config = function()
            require("configs.lint")
        end,
    },

    {
        "rshkarin/mason-nvim-lint",
        lazy = true,
        dependencies = { "nvim-lint" },
        config = function()
            require("configs.mason-lint")
        end,
    },

    {
        "stevearc/conform.nvim",
        event = { "BufReadPre", "BufNewFile" },
        config = function()
            require("configs.conform")
        end,
    },

    {
        "zapling/mason-conform.nvim",
        lazy = true,
        dependencies = { "conform.nvim" },
        config = function()
            require("configs.mason-conform")
        end,
    },

    {
        "hrsh7th/nvim-cmp",
        cond = function()
            return not vim.g.vscode
        end,
        dependencies = {
            "hrsh7th/cmp-nvim-lsp",
            "hrsh7th/cmp-nvim-lsp-signature-help",
            "hrsh7th/cmp-nvim-lua",
            "hrsh7th/cmp-buffer",
            "hrsh7th/cmp-path",
            "L3MON4D3/LuaSnip",
            "saadparwaiz1/cmp_luasnip",
            "onsails/lspkind-nvim",
            "kyazdani42/nvim-web-devicons",
        },
        config = function()
            require("configs.cmp").setup()
        end,
    },
    {
        "NvChad/nvterm",
        enabled = false,
    },

    -- Native tasks replace code_runner's command triggers. Keep its installed
    -- version and lock entry available for rollback, with no startup load.
    {
        "CRAG666/code_runner.nvim",
        lazy = true,
    },

    {
        "Mofiqul/vscode.nvim",
        cond = function()
            return not vim.g.vscode
        end,
    },
    {
        "wellle/targets.vim",
        event = { "BufReadPost", "BufNewFile" },
        cond = function()
            return not vim.g.vscode
        end,
    },
    {
        "kdheepak/lazygit.nvim",
        lazy = true,
        cmd = {
            "LazyGit",
            "LazyGitConfig",
            "LazyGitCurrentFile",
            "LazyGitFilter",
            "LazyGitFilterCurrentFile",
        },
        dependencies = {
            "nvim-lua/plenary.nvim",
        },
        keys = {
            { "<leader>lg", "<cmd>LazyGit<cr>", desc = "LazyGit" },
        },
        config = function()
            vim.g.lazygit_floating_window_winblend = 0
            vim.g.lazygit_floating_window_scaling_factor = 0.9
            vim.g.lazygit_floating_window_border_chars = { "╭", "─", "╮", "│", "╯", "─", "╰", "│" }
            vim.g.lazygit_floating_window_use_plenary = 0
            vim.g.lazygit_use_neovim_remote = 1
            vim.g.lazygit_use_custom_config_file_path = 0
            vim.g.lazygit_config_file_path = {}
            vim.g.lazygit_on_exit_callback = nil
        end,
    },

}
