# Vesper live user defaults; interactive shells only.
[[ -o interactive ]] || return
export EDITOR="${EDITOR:-micro}" VISUAL="${VISUAL:-micro}"
autoload -Uz compinit && compinit -D
for tool in ls cat head tail wc cut sort uniq; do
    if command -v "uu-$tool" >/dev/null 2>&1; then
        alias "$tool=uu-$tool"
    fi
done
unset tool
if command -v eza >/dev/null 2>&1; then
    alias ll='eza -lah --group-directories-first'
fi
if command -v fzf >/dev/null 2>&1; then
    source <(fzf --zsh)
fi
if command -v zoxide >/dev/null 2>&1; then
    eval "$(zoxide init zsh)"
fi
