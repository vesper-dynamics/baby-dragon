# Vesper Setup · vesper-setup

User-local app selection and explicit reviewed installation of built binaries and application assets.

Start in the [installer architecture](../docs/installers.md), then open
`vesper-setup/AGENTS.md` and the owning README. The eight standalone
applications, approved desktop entries and icons can be staged separately
from the operating system. No root, package-manager, default-association,
service, login-session or system configuration change. Existing unrelated
paths remain untouched. Plan and review before Apply; test only an
explicit disposable HOME/prefix during installer development.

Run `(cd ../vesper-setup && ./scripts/check)`.
