return {
    {
        "HawkinsT/pathfinder.nvim",
        event = { "BufReadPost", "BufNewFile" },
        cmd = {
            "Pathfinder",
            "PathfinderSelectFile",
            "PathfinderSelectFileLine",
            "PathfinderSelectUrl",
        },
        keys = {
            {
                "<leader>pf",
                function()
                    require("pathfinder").select_file()
                end,
                desc = "Pathfinder select visible file",
            },
            {
                "<leader>pF",
                function()
                    require("pathfinder").select_file_line()
                end,
                desc = "Pathfinder select visible file + line",
            },
            {
                "<leader>px",
                function()
                    require("pathfinder").select_url()
                end,
                desc = "Pathfinder select visible URL",
            },
            {
                "]f",
                function()
                    require("pathfinder").next_file()
                end,
                desc = "Next file (Pathfinder)",
            },
            {
                "[f",
                function()
                    require("pathfinder").prev_file()
                end,
                desc = "Previous file (Pathfinder)",
            },
            {
                "]u",
                function()
                    require("pathfinder").next_url()
                end,
                desc = "Next URL (Pathfinder)",
            },
            {
                "[u",
                function()
                    require("pathfinder").prev_url()
                end,
                desc = "Previous URL (Pathfinder)",
            },
        },
        opts = {
            file_forward_limit = 0,
            url_forward_limit = 0,
            scan_unenclosed_words = true,
            use_column_numbers = true,
            open_mode = "edit",
            reuse_existing_window = true,
            remap_default_keys = false,
            selection_keys = { "a", "s", "d", "f", "j", "k", "l" },
        },
    },
}
