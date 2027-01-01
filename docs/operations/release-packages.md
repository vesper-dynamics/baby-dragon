# Standalone development release archives

The [Arch split package recipe](arch-packages.md) remains the common source of
binary construction and runtime metadata. A user can also build an independent
PKGBUILD for Player, MP3 Diags, Files, Monitor or Fetch without compiling the
rest of the desktop:

```sh
./scripts/package-arch --app bd-fetch target/fetch-package
(cd target/fetch-package && makepkg)
./scripts/check-arch-packages --app bd-fetch target/fetch-package
./scripts/package-release --app bd-fetch target/fetch-package target/fetch-release
(cd target/fetch-release && sha256sum --strict -c SHA256SUMS.txt)
```

Substitute any of the five named apps. Scoped package generation also supports Settings, Edit, Ember, Video, Convert, Notes and Viewer; the standalone release archive exporter is still limited to the five release apps. Choose fresh output directories.
The generated recipe includes the pinned source archive for local Rust
dependencies but builds only the selected app. Nothing is installed.
Every new package embeds the revision manifest alongside its license and
resolved Cargo notices.

Build all five release apps together, sharing the build cache without building
the desktop or greeter:

```sh
./scripts/package-arch --release-apps target/apps-package
(cd target/apps-package && makepkg)
./scripts/check-arch-packages --release-apps target/apps-package
./scripts/package-release target/apps-package target/apps-release
(cd target/apps-release && sha256sum --strict -c SHA256SUMS.txt)
```

A whole verified package snapshot can also produce all five archives at once:

```sh
./scripts/package-release target/arch-local target/release-local
(cd target/release-local && sha256sum --strict -c SHA256SUMS.txt)
```

The generator accepts the prior complete eleven-package development snapshot
or the expanded complete suite, including the earlier snapshot before Ember. It never silently combines mixed versions.
All archives contain a top-level named directory, Linux x86-64 executables in
`bin/`, any desktop entries and icons in `share/`, local license notices,
a revision manifest, and a README identifying required runtime packages.
Archives are deterministic from the package contents and version;
`SHA256SUMS.txt` hashes the complete artifacts. The MP3 Diags archive contains
both its CLI and GUI; Fetch includes the original Fastfetch logo notices.

The resulting `.tar.gz` and checksums are **GitHub Release-ready development
artifacts**, not a declaration of stable API, cross-distro compatibility,
or completed release. Binaries use dynamically linked Arch runtime libraries.
Review license declarations and notices, test the exact exported binaries
on a current clean Arch VM and complete the hardware/GUI tests before
publishing a versioned GitHub Release. There is no automatic tag, upload,
release, system install or dependency installation in these scripts.
