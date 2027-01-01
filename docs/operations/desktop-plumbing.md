# Desktop integration checks

Desktop protocol and service tests run in isolated sessions with synthetic inputs. See the [compositor](../bd-desktop/compositor.md) and [shell](../bd-desktop/shell.md) designs for their responsibilities.

## Compositor

From the compositor checkout, `./scripts/check` verifies the implementation. Its focused checks exercise topology, window placement, input profiles, global shortcuts, scaling, the lock protocol and compatibility clients.

```sh
(cd ../bd-compositor && ./scripts/check)
(cd ../bd-compositor && ./scripts/topology-smoke)
(cd ../bd-compositor && ./scripts/scale-smoke)
(cd ../bd-compositor && ./scripts/lock-protocol-smoke)
```

## Desktop services

The nested suite can opt into a private XDG portal frontend and backend. The frontend and backend use temporary configuration and permission storage.

```sh
./scripts/nested-suite shared bottom --portal
./scripts/portal-frontend-smoke
./scripts/notification-smoke
./scripts/keyring-smoke
(cd ../bd-portal && ./scripts/screencast-smoke)
(cd ../bd-lock && ./scripts/pam-fixture-check)
(cd ../bd-polkit && ./scripts/helper-fixture-check)
```

These fixtures exercise specific protocol, transport and authentication-library behavior. They do not establish a working production login, lock screen, public screen sharing, or physical display/audio operation. Current support and limits are recorded in each owning repository's HANDOFF.md.

## Native desktop

Use the [first-day checklist](first-day.md) for hardware validation and [live updates](development-overlay.md) for development on a running session.
