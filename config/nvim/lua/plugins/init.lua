return {
  {
    "stevearc/conform.nvim",
    -- event = 'BufWritePre', -- uncomment for format on save
    opts = require "configs.conform",
  },

--  {
--    "christoomey/vim-tmux-navigator",
--    keys = {
--      { "<c-h>", "<cmd><C-U>TmuxNavigateLeft<cr>" },
--      { "<c-j>", "<cmd><C-U>TmuxNavigateDown<cr>" },
--      { "<c-k>", "<cmd><C-U>TmuxNavigateUp<cr>" },
--      { "<c-l>", "<cmd><C-U>TmuxNavigateRight<cr>" },
--      { "<c-\\>", "<cmd><C-U>TmuxNavigatePrevious<cr>" },
--    },
--    lazy = false,
--  },

  -- These are some examples, uncomment them if you want to see them work!
  {
    "neovim/nvim-lspconfig",
    config = function()
      require "configs.lspconfig"
    end,
  },

  -- test new blink
  -- { import = "nvchad.blink.lazyspec" },

 {
  	"nvim-treesitter/nvim-treesitter",
  	opts = {
  		ensure_installed = {
  		 "vim", "lua", "vimdoc",
       "html", "css"
  		},
  	},
  },

}
