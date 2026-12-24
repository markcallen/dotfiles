set nomore

if !exists('g:plugs') || empty(g:plugs)
  call writefile(['vim-plug has no configured plugins'], $DOTFILES_VIM_PLUG_REPORT)
  cquit 1
endif

if $DOTFILES_VIM_PLUG_ACTION ==# 'install'
  PlugInstall --sync
else
  PlugUpdate --sync
endif

let s:lines = getline(1, '$')
if !empty(filter(copy(s:lines), 'v:val =~# "^x "'))
  call writefile([$DOTFILES_VIM_PLUG_ACTION . ' failed:'] + s:lines[:min([len(s:lines) - 1, 200])], $DOTFILES_VIM_PLUG_REPORT)
  cquit 1
endif

qa!
