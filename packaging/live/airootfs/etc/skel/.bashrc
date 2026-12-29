# Vesper live user defaults; never sourced for noninteractive scripts.
case $- in *i*) ;; *) return ;; esac
export EDITOR="${EDITOR:-micro}" VISUAL="${VISUAL:-micro}"
# These aliases are limited to interactive, non-mutating Coreutils commands.
# The GNU executables remain on PATH for scripts and the recovery console.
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
    source <(fzf --bash)
fi
if command -v zoxide >/dev/null 2>&1; then
    eval "$(zoxide init bash)"
fi
