# Music Cleaner v1.0

Safe, metadata-independent music filename normalizer.

## Features

- Normalize `feat.` / `featuring` / `ft` → `ft.`
- Strip embedded URLs, standalone domains, and parenthetical site tags
- Strip non-title upload/quality/version tags (Official Video/Audio, Lyrics, Live, Acoustic, Remaster, etc.)
- During scan, asks with a warning whether to also strip the leading `Artist - ` prefix
- Fix spacing around brackets `()` `[]` and punctuation `,` `;`
- Replace underscores with spaces
- Preserve extension and original capitalization
- **Never overwrite** an existing file (checked at scan and again at rename)
- Skips duplicate targets within the same batch
- Fully reversible via history at `~/.local/share/music-cleaner/history.json`
- Does **not** read, write, or touch embedded metadata

## Install

Requires Python 3.10+ and `rich`:

```bash
pip install rich# Music-Cleaner-CLI
