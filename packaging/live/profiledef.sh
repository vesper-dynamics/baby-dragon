#!/usr/bin/env bash
# Archiso profile for the disposable development image, not an installer.
iso_name="baby-dragon"
iso_label="BABYDRAGON_$(date --date="@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y%m)"
iso_publisher="Baby Dragon <https://github.com/vesper-dynamics/baby-dragon>"
iso_application="Baby Dragon Experimental Live Desktop"
iso_version="$(date --date="@${SOURCE_DATE_EPOCH:-$(date +%s)}" +%Y.%m.%d)"
install_dir="arch"
bootmodes=('bios.syslinux' 'uefi.systemd-boot')
pacman_conf="pacman.conf"
airootfs_image_type="squashfs"
airootfs_image_tool_options=('-comp' 'zstd' '-b' '1M')
file_permissions=(
    ["/etc/shadow"]="0:0:400"
    ["/etc/gshadow"]="0:0:400"
    ["/usr/local/bin/baby-dragon-live"]="0:0:755"
    ["/usr/local/bin/baby-dragon-smoke-ready"]="0:0:755"
)
