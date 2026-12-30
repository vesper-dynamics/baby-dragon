# Screenshot gallery

These are genuine application captures from isolated nested or terminal
fixtures with example data. They are
not design mockups or demonstrations
of verified native hardware operation. Gallery copies are resized only
to keep page loading quick; the original images and README context remain
in each owning repository. No user documents, music, shell history,
credentials, or physical desktop content is intentionally captured.

| Application | Original capture (exact revision) | Gallery copy |
| --- | --- | --- |
| Vesper Linux desktop | [PNG](https://github.com/vesper-dynamics/bd-desktop/blob/b2b5fbee3255fe4e627fd109495f7b6cc8bddf62/assets/screenshots/desktop.png) | [PNG](../assets/screenshots/desktop.png) |
| Ember | [PNG](https://github.com/vesper-dynamics/bd-ember/blob/f5a4970f453b797920b400d03439ff9468b6fba7/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-ember.png) |
| Baby Dragon Files | [PNG](https://github.com/vesper-dynamics/bd-files/blob/6444c01052bbf723bbed79d56847c41ca01197af/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-files.png) |
| Vesper Edit | [PNG](https://github.com/vesper-dynamics/bd-edit/blob/b7359ddc786a266a2665b89be1ff290b21f77f84/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-edit.png) |
| Baby Dragon Player | [PNG](https://github.com/vesper-dynamics/bd-player/blob/ba349b23e658f54a788a1fbda1958d5a6ab72c9c/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-player.png) |
| Baby Dragon Convert | [PNG](https://github.com/vesper-dynamics/bd-convert/blob/9323163380f1daf5c99f108a215b6b4567d17248/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-convert.png) |
| Baby Dragon Video | [PNG](https://github.com/vesper-dynamics/bd-video/blob/f612b4885f79125da9d35206f3bc97ddf692d45b/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-video.png) |
| Synweft | [PNG](https://github.com/vesper-dynamics/synweft/blob/fafcc85841d755e5b887c1e9545a8d5fe722588e/assets/screenshots/main.png) | [PNG](../assets/screenshots/synweft.png) |
| Baby Dragon Monitor | [PNG](https://github.com/vesper-dynamics/bd-monitor/blob/309f1cae95204a31c23c2a2b2161332f4bffc538/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-monitor.png) |
| Image & PDF Viewer | [PNG](https://github.com/vesper-dynamics/bd-viewer/blob/09eac172bd0ab149565b359ec9b35447562eea9c/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-viewer.png) |
| Baby Dragon Notes | [PNG](https://github.com/vesper-dynamics/bd-notes/blob/4508e726a328af312f56230003a7e7bddf9a854d/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-notes.png) |
| Control Center | [PNG](https://github.com/vesper-dynamics/bd-settings/blob/c8940ea4cf7316ff7f3e9c8cadb2731d7f5c5dd9/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-settings.png) |
| MP3 Diags | [PNG](https://github.com/vesper-dynamics/bd-mp3diags/blob/3b5f75ee78f1cb67b74e6c3bcb7f562ebe595b43/assets/screenshots/main.png) | [PNG](../assets/screenshots/bd-mp3diags.png) |
| Weft | [PNG](https://github.com/vesper-dynamics/weft/blob/bf2bc6f194ee313c9eba10b09e35498512a49035/assets/screenshots/main.png) | [PNG](../assets/screenshots/weft.png) |
| Spool | [PNG](https://github.com/vesper-dynamics/spool/blob/04ed14a138d5da8a2bb15598b8e4bdb958bf83cf/assets/screenshots/main.png) | [PNG](../assets/screenshots/spool.png) |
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
