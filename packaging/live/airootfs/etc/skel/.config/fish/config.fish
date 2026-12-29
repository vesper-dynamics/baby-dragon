# Vesper live user defaults; interactive shells only.
if status is-interactive
    set -q EDITOR; or set -gx EDITOR micro
    set -q VISUAL; or set -gx VISUAL micro
    for tool in ls cat head tail wc cut sort uniq
        if command -sq "uu-$tool"
            alias "$tool=uu-$tool"
        end
    end
    if command -sq eza
        alias ll='eza -lah --group-directories-first'
    end
    if command -sq fzf
        fzf --fish | source
    end
    if command -sq zoxide
        zoxide init fish | source
    end
end
