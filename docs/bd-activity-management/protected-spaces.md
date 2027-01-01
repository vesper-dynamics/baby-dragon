# Protected spaces

Sensitive belongings should have a natural home in the desktop, without the person becoming an encryption or security expert. A protected space can hold private files, folders or activity material. It is a kept space with a meaningful lock and deliberate access, not merely a differently named folder or a virtual desktop.

## Experience

Create or open a named protected space, bring files into it, work with them as normal, and lock it when finished. The space can remain available in the Spaces interface while its contents are locked. Import, export, backup and recovery should feel like ordinary, understandable actions. Native file browsing, drag-and-drop and terminal access can present the same underlying space.

A space can have its own identity, files and access choices. A person can share a particular item with an application or AI for the task at hand without opening the rest of the space to that participant. Automatic locking and optional hardware-assisted unlocking should serve the person's workflow rather than add a burden. Portable encrypted backup and recovery are part of the experience; losing a device should not necessarily mean losing the space.

## Protection and boundaries

Encrypted storage and process isolation address different needs. A protected space may also use a kept isolated environment, but encryption at rest does not protect information from an authorized process while the space is open. Full-disk encryption is a separate protection. Labels and visible lock state should communicate which protections actually apply.

The underlying design uses proven authenticated encryption and established key-management/recovery mechanisms; TPM2 or FIDO2 may be useful options. Vault access, scoped sharing, backup and recovery are enforced by the owning security boundary, not model judgment. Sensitive contents, keys and credentials are not ambient collaboration or search context; only deliberately permitted information is visible outside the space. Importing an existing plaintext file into encrypted storage does not by itself erase its original copies, snapshots or storage traces.

The goal is a private part of the person's environment that is as easy to use as any other space, with clear expectations about what is protected and how access works. See [activity management](overview.md) and [web spaces](web-spaces.md) for the surrounding workflow design.
