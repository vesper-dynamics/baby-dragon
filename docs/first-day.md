# First day on the live desktop

These need real hardware; private tests cannot prove them. Save your work
first and keep Plasma installed as the fallback. If anything sticks, follow
[If the desktop is stuck](development-overlay.md#if-the-desktop-is-stuck).

1. **Way out.** Log out of Plasma, press Ctrl+Alt+F3, log in and run
   `~/bd-dev session`. Then press Ctrl+Alt+Esc. You should be back at the text
   console. Start it again.
2. **Screen.** Resolution and refresh rate look right, with no flicker. Drag a
   window quickly and play a video fullscreen in VLC, which also proves X11
   apps work.
3. **Console switching.** Ctrl+Alt+F4, then back. The desktop redraws and
   keyboard and mouse still work.
4. **Sound.** Change volume from the shell and with media keys. Mute, unmute,
   and switch output in Settings.
5. **Network.** Wi-Fi or wired status is right. Disconnect and reconnect.
6. **Settings.** Change the theme and taskbar, save, then log out and back in.
   Both should stay.
7. **Shell restart.** With a terminal open, run `~/bd-dev reload`. The taskbar
   returns and the terminal stays open.
8. **Sleep.** Save everything, suspend and wake. Check the picture, sound and
   network.
9. **Lock.** Needs `swaylock` installed, then
   `~/bd-dev session --secure-lock on`. Check that a wrong password is refused
   and the right one unlocks. Until this passes, do not leave it unattended.

When a normal hour of use goes well, run `~/bd-dev good`. For anything that
fails, note the step number and the time.
