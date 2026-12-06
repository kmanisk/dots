-- Native Nvdash is configured in chadrc and initialized by configs.dashboard.
-- Retain the installed Alpha plugin lazy for rollback (no startup trigger).
return { "goolord/alpha-nvim", lazy = true }
