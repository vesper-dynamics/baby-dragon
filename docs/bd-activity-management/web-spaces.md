# Web spaces

First concrete design under [activity management](overview.md). Ordinary virtual desktops organize work; the isolated/disposable web space is a distinct security and lifecycle capability.

I want to keep the different parts of my life separate without having to manage browser profiles, containers or Linux namespaces by hand. Banking, school, work, personal browsing, shopping, gaming and web development are examples, not fixed categories. A space is simply something I choose to name and use.

## Experience

- New Space: enter a name, select Keep or Temporary, and open it. Show a clear name/color/icon so I know where I am.
- Kept spaces remember their own settings, logins, bookmarks, downloads and permissions. Temporary spaces are disposable on close after their processes stop. Explicitly export anything worth keeping.
- Close/stop/reopen from one Space Manager. Deliberate deletion of a kept space shows exactly what will be removed. No secret automatic data movement or subscriptions.
- Default to my preferred Brave browser if available and verified; support Chromium and Firefox with separate browser adapters. Use the same securely updated installed browser binary, not a new browser build for every space.

## Isolation

Bubblewrap is the intended small foundation. Browser profiles give separation of cookies, login state, settings and extensions, not a complete security boundary. Each space needs a private profile and filesystem, process/IPC isolation, selected network rules, limited display/portal access, no unrestricted host D-Bus, personal home, SSH agent, secrets or other spaces' files. Keep the browser's own sandbox enabled. Internet access must not silently grant host localhost or LAN access. Downloads stay in the space, with explicit file import/export and selected folder permission. No elevated privileges or automatic access to host devices.

Vesper builds and tests a fail-closed permission policy over Bubblewrap rather than asking people to construct bwrap flags. Firejail is another option but I prefer one small foundation. A dedicated persistent VM, with no shared folders or clipboard by default, can offer stronger isolation for particularly sensitive activity; ordinary browser workspaces aim for practical compartmentalization, not anonymity or perfect sandbox security.

A separate local web-development space could use rootless containers for project directories, runtimes and dependencies, deliberate localhost forwarding and a local preview browser. Untrusted code requiring a separate kernel belongs in a VM. Never automatically import browser credentials or real work/school data into an AI or development sandbox.

## First tests

Use synthetic Browser A and B profiles and temporary storage. Test no shared cookies, profiles or downloads, failed permission grants, access refusal to unrelated files and host IPC, distinct lifecycle and cleanup after the browser exits, explicit export, and independent network policy. A separate VM test must establish what protections actually hold. Only advertise isolation after the real checks pass. This is not implemented in the current desktop yet.

See Vesper Linux installer image and [attention](../bd-intelligence/attention.md).
