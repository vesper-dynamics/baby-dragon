# Audio converter · bd-convert

Native GPUI batch converter using system FFmpeg/libmp3lame. LAME V0 default,
V2 and 320/256/192 CBR. Explicit local files/folders, reviewed destinations,
standard ID3v2.3 tags and embedded JPEG/PNG artwork.

**Preserve this.** Never overwrite original or target, never delete source,
no network. Private temporary output, source identity and output checks,
atomic no-clobber publication. CLI previews unless --apply.

Start in `bd-convert/src/plan.rs`, `bd-convert/src/convert.rs` and
`bd-convert/src/view.rs`. Run `(cd bd-convert && ./scripts/check)`
and private visual smoke. Four real synthetic MP3 outputs and byte-exact
artwork verified. Other output codecs/parallel encoding remain future work.
