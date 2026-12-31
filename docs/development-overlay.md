# Live updates

`bd-dev` updates a running Baby Dragon desktop from local commits. The signed
n-local packages stay installed as the fallback: `/usr` and pacman are never
touched, and nothing is pushed.

```sh
~/bd-dev session              # start, from a spare text console
~/bd-dev update bd-files      # build, check and switch one app
~/bd-dev update core          # compositor, shell and Settings together
~/bd-dev reload               # restart only the shell
~/bd-dev good                 # save everything live as known good
~/bd-dev restore              # bring the known good set back
~/bd-dev restore previous     # undo only the last change
~/bd-dev status               # live programs and their exact commits
~/bd-dev history              # saved sets
```

Before relying on it, work through the [first-day checklist](first-day.md).

`update core` also brings `bdctl`. Ask it what is live and how the last session
ended: `~/bdctl status`, `~/bdctl log`.

## What makes it safe

- **Sets are complete.** Each holds every program, the session launcher and a
  manifest naming the commit of every repository each program was built from.
- **Sets never change.** An update makes a new one, then switches one symlink.
  A failed build or check leaves the live set as it was.
- **Only commits are built.** Uncommitted work is named and left out.
- **Checks come first.** Each program's repository, and every sibling it builds
  from, must pass `scripts/check` at those commits. The launcher has its own
  entry-point tests.
- **The core moves together.** A compositor that differs from the running one
  is queued with its matching shell and Settings until the next session.
- **Restore needs no checkout, build or desktop.** It verifies each file first.

## If the desktop is stuck

Press Ctrl+Alt+F3, log in, then:

```sh
~/bd-dev restore
pkill -x bd-compositor
~/bd-dev session
```

## Where things live

Sets and the tool itself are in `~/.local/share/baby-dragon/dev`. Build output
and logs are in `~/.cache/baby-dragon/dev` and can be deleted at any time.
`~/bd-dev` links to the installed tool, not this checkout. After changing
`scripts/bd-dev`, commit it and run `scripts/bd-dev install`.

## Limits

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
