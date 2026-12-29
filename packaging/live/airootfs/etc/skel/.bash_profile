if [ -f "$HOME/.bashrc" ]; then
    . "$HOME/.bashrc"
fi
# Only the disposable live account's first local console starts the desktop.
if [ -f /etc/baby-dragon-live ] && [ "$(tty)" = /dev/tty1 ]; then
    /usr/local/bin/baby-dragon-live
fi
