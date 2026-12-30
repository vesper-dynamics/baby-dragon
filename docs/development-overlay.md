# Live development without packaging

The signed n-local packages are a checkpoint and a rollback channel, not
the way to deploy every tiny edit during a day of desktop development.

The user-owned checkout-local development overlay is
`baby-dragon/target/dev-session/bin/`. A development session uses it first
in PATH and launches its compositor and shell directly from there. No
package archive is built, no pacman database is edited, and no installed
`/usr/bin` binary is overwritten.

The user-local entry point is `~/bd-dev` (a symbolic link to
`scripts/bd-dev` in this checkout).

```sh
# On the spare active VT; Split is the development default.
~/bd-dev session

# During development, from an ordinary terminal:
~/bd-dev update bd-files
~/bd-dev update bd-desktop
~/bd-dev reload

# Restore the previous overlay binary, then reopen the app.
~/bd-dev rollback bd-files

# Coordinated compositor/schema changes:
~/bd-dev update core
# End the development session and start it again.
```

Updates build the owning repository's current local source using the shared
release target (optional `--debug`), then atomically replace the overlay ELF.
A live process retains its previous mapped inode; the next app launch sees
the new one. The previous version is kept in the overlay's rollback directory.
`stage NAME BUILT_EXECUTABLE` can deploy an exact existing checkout artifact.
`seed` initializes missing core and app binaries from installed packages but
never overwrites an existing overlay copy.

Only an explicitly launched development compositor installs the shell-reload
signal and private runtime identity marker. `reload` verifies the same UID,
PID start time and executable path before sending that signal. The compositor
supervises the shell child, preserves ordinary Wayland clients, reuses the
private control endpoint and bounds automatic crash restart attempts. A
compositor executable update still needs a session restart.

The native secure locker is deliberately opt-in with `--secure-lock on`
and requires the installed trusted swaylock PAM provider. Synthetic authentication
and lock/clipboard protocol tests are not a substitute for a physical native
lock test. Do not leave a session unattended until that test succeeds.

GPU-reset recovery is a separate compositor reliability requirement. The
shell supervisor does not claim renderer or hardware reset recovery.
