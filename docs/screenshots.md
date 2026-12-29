# Screenshot gallery

These are genuine application captures from isolated nested or terminal
fixtures with example data, plus one explicitly selected movie still. They are
not design mockups or demonstrations
of verified native hardware operation. Gallery copies are resized only
to keep page loading quick; the original images and README context remain
in each owning repository. No user documents, music, shell history,
credentials, or physical desktop content is intentionally captured.

Baby Dragon Video displays one paused frame from *Good Will Hunting* (1997)
to demonstrate the interface. Film content belongs to its respective rights
holders and is not covered by the project license; no movie or soundtrack
is distributed here.

| Application | Original capture (exact revision) | Gallery copy |
| --- | --- | --- |
| Vesper Linux desktop | [PNG](https://github.com/vesper-dynamics/bd-desktop/blob/ccba424e5c3cb9a50cdd7efe07a38e173e3ba9c0/assets/screenshots/desktop.png) | [PNG](../assets/screenshots/desktop.png) |
| Baby Dragon Files | [PNG](https://github.com/vesper-dynamics/bd-files/blob/e4e0000a5a0e306a46933f40602f4a068a46a970/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-files.png) |
| Vesper Edit | [PNG](https://github.com/vesper-dynamics/bd-edit/blob/b7359ddc786a266a2665b89be1ff290b21f77f84/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-edit.png) |
| Baby Dragon Player | [PNG](https://github.com/vesper-dynamics/bd-player/blob/4d1f6e4067e90ae4807e94af60d0beec29a3c69d/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-player.png) |
| Baby Dragon Convert | [PNG](https://github.com/vesper-dynamics/bd-convert/blob/966bf109a4a85b8bdf46f698ab17860d5979999c/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-convert.png) |
| Baby Dragon Video | [PNG](https://github.com/vesper-dynamics/bd-video/blob/840fa9ada99cd96b39793a7b52dd4efddd927972/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-video.png) |
| Synweft | [PNG](https://github.com/vesper-dynamics/synweft/blob/068d34ce44c5cd9a11b1e9f753bf5a1fb08f33b6/assets/screenshots/main.png) | [PNG](../assets/screenshots/synweft.png) |
| Baby Dragon Monitor | [PNG](https://github.com/vesper-dynamics/bd-monitor/blob/d4ea16469095e7e74bb4117bcd3ed7da13b1f21f/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-monitor.png) |
| Image & PDF Viewer | [PNG](https://github.com/vesper-dynamics/bd-viewer/blob/b219dd7ab8cbbc6a22e0b2aee39fc0097ce9b5b8/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-viewer.png) |
| Baby Dragon Notes | [PNG](https://github.com/vesper-dynamics/bd-notes/blob/b2af5ada009df6d9574d612f873a1ff9fff34bac/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-notes.png) |
| Control Center | [PNG](https://github.com/vesper-dynamics/bd-settings/blob/85073a1b090872d82221ae05668d4f2a2b35e302/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-settings.png) |
| MP3 Diags | [PNG](https://github.com/vesper-dynamics/bd-mp3diags/blob/8f7855d0bd2b6d3ddd6f83200816203f1a2c2c61/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-mp3diags.png) |
| Weft | [PNG](https://github.com/vesper-dynamics/weft/blob/bf2bc6f194ee313c9eba10b09e35498512a49035/assets/screenshots/main.png) | [PNG](../assets/screenshots/weft.png) |
| Spool | [PNG](https://github.com/vesper-dynamics/spool/blob/2b57ed47ab99cea8136d3da0bba02a5a32796e1d/assets/screenshots/main.png) | [PNG](../assets/screenshots/spool.png) |
| bd-fetch | [PNG](https://github.com/vesper-dynamics/bd-fetch/blob/1511fd7ef1b34c18ddac44f04e58abeaaa34dad4/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-fetch.png) |
| bd-process | [PNG](https://github.com/vesper-dynamics/bd-process/blob/e8e924d42e4e0d3687a0941027359a17e1a8f427/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-process.png) |
| Showcase | [PNG](https://github.com/vesper-dynamics/bd-showcase/blob/4ea1a47c3a50b48bc1c3a35e843ce242bc6de6e5/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-showcase.png) |

Maintain the gallery after a reviewed screenshot update:

```sh
# Requires Pillow for thumbnail resampling; no display access.
./scripts/gallery --refresh
./scripts/gallery --check
```

Check verifies the exact source and gallery hashes and README section.
Inspect the source screenshots before deliberately refreshing; never
use images of a host desktop or private work. Keep the archived
source commits reachable in their owning public repositories.
