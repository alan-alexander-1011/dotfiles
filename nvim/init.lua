-- vimopts and constants
vim.g.mapleader = " "
vim.g.maplocalleader = " "

vim.opt.number = false
vim.opt.relativenumber = false
vim.opt.showmode = false
vim.opt.tabstop = 4
vim.opt.shiftwidth = 4
vim.opt.expandtab = true
vim.opt.smartindent = true
vim.opt.termguicolors = true
vim.opt.clipboard = "unnamedplus"

-- affect popups
vim.opt.pumblend = 0
vim.opt.winblend = 0

-- hide '~' on empty lines
vim.opt.fillchars = {
    eob = " ",
}

-- bootstrap lazy.nvim
local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.loop.fs_stat(lazypath) then
  vim.fn.system({
    "git",
    "clone",
    "--filter=blob:none",
    "https://github.com/folke/lazy.nvim.git",
    "--branch=stable",
    lazypath,
  })
end

vim.opt.rtp:prepend(lazypath)

-- Yuck filetype
vim.filetype.add({
  extension = {
    yuck = "yuck",
  },
})

-- plugins
require("lazy").setup({
  -- theme
  { "catppuccin/nvim", name = "catppuccin"},
  { "folke/tokyonight.nvim", priority = 1000 },
  { "rebelot/kanagawa.nvim" },
  { "rose-pine/neovim" },
  { "sainnhe/everforest" },
  { "sainnhe/gruvbox-material" },
  { "EdenEast/nightfox.nvim" },

  -- telescope
  { "nvim-telescope/telescope.nvim", dependencies = { "nvim-lua/plenary.nvim" } },

  -- treesitter
  {
  "nvim-treesitter/nvim-treesitter",
      build = ":TSUpdate",
      opts = {
        ensure_installed = { "c", "cpp", "python", "lua", "javascript", "typescript", "tsx", "html", "json", "yuck" },
        highlight = { enable = true },
      },
      config = function(_, opts)
        require("nvim-treesitter.config").setup(opts)
    end,
  },

  -- lsp
  { "neovim/nvim-lspconfig" },
  { "williamboman/mason.nvim" },
  { "williamboman/mason-lspconfig.nvim" },

  -- completion
  { "hrsh7th/nvim-cmp" },
  { "hrsh7th/cmp-nvim-lsp" },

  -- git
  { "lewis6991/gitsigns.nvim" },

  -- statusline
  {
      "nvim-lualine/lualine.nvim",
      dependencies = { 'nvim-tree/nvim-web-devicons' }
  },

  -- file explorer
  {
    "nvim-tree/nvim-tree.lua",
    dependencies = {
      "nvim-tree/nvim-web-devicons",
    },
    config = function()
      require("nvim-tree").setup({
        view = {
          width = 30,
          side = "left",
        },
        renderer = {
          icons = {
            show = {
              file = true,
              folder = true,
              folder_arrow = true,
            },
          },
        },
      })
    end,
  },

  { "hrsh7th/nvim-cmp" },
  { "hrsh7th/cmp-buffer" },
  { "hrsh7th/cmp-path" },
  { "L3MON4D3/LuaSnip" },
  { "saadparwaiz1/cmp_luasnip" },
  {
      "elkowar/yuck.vim",
      ft = "yuck",
  },
})



-- theme
vim.cmd.colorscheme("gruvbox-material")

-- transparency
local transparent_groups = {
  "Normal",
  "NormalNC",
  "NormalFloat",
  "FloatBorder",
  "SignColumn",
  "StatusLine",
  "StatusLineNC",
  "EndOfBuffer",
}

for _, group in ipairs(transparent_groups) do
  vim.api.nvim_set_hl(0, group, {
    bg = "NONE",
    ctermbg = "NONE",
  })
end




-- keybinds
local map = vim.keymap.set
map("n", "<leader>ff", "<cmd>Telescope find_files<cr>")
map("n", "<leader>fg", "<cmd>Telescope live_grep<cr>")

map("n", "<leader>b", "<cmd>NvimTreeToggle<cr>")

-- terminal
map("n", "<leader>t", "<cmd>split | terminal<cr>")

-- save
map("n", "<C-s>", "<cmd>w<cr>")
map("i", "<C-s>", "<esc><cmd>w<cr>a")

-- select all
map("n", "<C-a>", "ggVG")
map("i", "<C-a>", "<esc>ggVG")

map({"n","v"}, "<C-c>", '"+y')



-- lsp basic setup
require("mason").setup()

require("mason-lspconfig").setup({
  ensure_installed = {
    "clangd",
    "pyright",
    "lua_ls",
    "ts_ls",
  },
})

local caps = require("cmp_nvim_lsp").default_capabilities()
vim.lsp.config("*", { capabilities = caps })

vim.lsp.config("ts_ls", {
  filetypes = {
    "javascript",
    "javascriptreact",
    "typescript",
    "typescriptreact",
  },
  capabilities = caps,
})

vim.lsp.enable({ "clangd", "pyright", "lua_ls", "ts_ls", })

vim.api.nvim_create_autocmd("LspAttach", {
  callback = function(args)
    local map = vim.keymap.set
    local opts = { buffer = args.buf }

    map("n", "gd", vim.lsp.buf.definition, opts)
    map("n", "gr", vim.lsp.buf.references, opts)
    map("n", "<leader>ca", vim.lsp.buf.code_action, opts)
  end,
})

vim.diagnostic.config({
  update_in_insert = true,
  severity_sort = true,
  inlay_hints = true,

  virtual_text = {
    spacing = 4,
    source = "if_many",
    prefix = "●"
  }
})




-- autocompletion window
local cmp = require("cmp")
local luasnip = require("luasnip")

cmp.setup({
  snippet = {
    expand = function(args)
      luasnip.lsp_expand(args.body)
    end,
  },

  preselect = cmp.PreselectMode.None,

  mapping = {
    ["<C-Space>"] = cmp.mapping.complete(),

    -- Enter inserts a newline, never confirms completion
    ["<CR>"] = cmp.mapping(function(fallback)
      fallback()
    end, { "i", "s" }),

    -- Shift + Enter confirms selected completion
    ["<S-CR>"] = cmp.mapping.confirm({
      select = false,
    }),

    ["<Tab>"] = cmp.mapping.select_next_item({
      behavior = cmp.SelectBehavior.Insert,
    }),

    ["<S-Tab>"] = cmp.mapping.select_prev_item({
      behavior = cmp.SelectBehavior.Insert,
    }),
  },

  sources = cmp.config.sources({
    {
      name = "nvim_lsp",
      entry_filter = function(entry, ctx)
        return require("cmp.types").lsp.CompletionItemKind[
          entry:get_kind()
        ] ~= "Text"
      end,
    },
    { name = "luasnip" },
  }, {
    {
        name = "buffer",
        entry_filter = function(entry, ctx)
            return require("cmp.types").lsp.CompletionItemKind[
                entry:get_kind()
            ] ~= "Text"
        end,
    },
    { name = "path" },
  }),

  experimental = {
    ghost_text = true,
  },

  completion = {
    completeopt = "menu,menuone,noinsert,noselect",
  },
})



-- misc.
require("gitsigns").setup()

require("lualine").setup({
  options = { 
    theme = "gruvbox-material",
    globalstatus = true
  },
  sections = {
    lualine_a = { "mode" },
    lualine_b = { "branch" },
    lualine_c = {
      "filename", "diff",
      -- diagnostics component reading from vim.diagnostic
      {
        "diagnostics",
        sources = { "nvim_diagnostic" },
        sections = { "error", "warn", "info", "hint" },
        diagnostics_color = {
          error = "DiagnosticError",
          warn  = "DiagnosticWarn",
          info  = "DiagnosticInfo",
          hint  = "DiagnosticHint",
        },
        update_in_insert = true, -- show updates while typing
        always_visible = false,
      },
    },
    lualine_x = {},
    lualine_y = {},
    lualine_z = {},
  },
})

-- vim: set ts=2 sw=2 et:
