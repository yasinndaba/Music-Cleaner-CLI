# Music Cleaner CLI
A safe, metadata-independent music filename normalizer. Renames files only...
never reads, writes, or touches embedded audio tags.

<img width="943" height="806" alt="Screenshot_20261226_174210" src="https://github.com/user-attachments/assets/81181817-e361-4e88-b79b-01383a6fc028" />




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


## Example

Dreamville_-Jozi_Flows(with_Bas_feat._EARTHGANG)(256k).mp3
→ Dreamville - Jozi Flows (with Bas ft. EARTHGANG).mp3

01.Intro-_(www.SongsLover.pk).mp3
→ Intro.mp3

Saosin_-You_re_Not_Alone%5BMusic_Video_Lyrics%5D(128k).mp3
→ Saosin - You re Not Alone [Music Video Lyrics].mp3


## Rules applied

| # | Rule | Example |
|---|------|---------|
| 0 | Drop leading track numbers | `01._Intro` → `Intro` |
| 1 | Strip `http://`, `https://`, `www.` URLs | `www.x.com - Song` → `Song` |
| 2 | Normalize featuring → `ft.` | `feat._X`, `ft.X` → `ft. X` |
| 3 | Strip parenthetical site tags | `(song365.cc)` |
| 4 | Strip standalone domains | `spotifydown.com - Step 1` → `Step 1` |
| 5 | Drop empty brackets | `Song ()` → `Song` |
| 6 | Strip bitrate tags | `(128k)`, `[320kbps]` |
| 7 | Underscores → spaces | `J._Cole_-_Track` → `J. Cole - Track` |
| 8 | Fix bracket spacing | `Song(Official)` → `Song (Official)` |
| 9 | Fix `,` / `;` spacing | `A,B` → `A, B` |
| 10 | Collapse whitespace | `Song   Name` → `Song Name` |
| 11 | Trim stray separators | `- Song - ` → `Song` |
| 12 | Preserve extension + case | `Song.MP3` → `Song.MP3` |
| 13 | Decode URL-encoding first | `%5B` → `[`, `%2C` → `,` |
| 14 | Empty-stem guard | `11-.mp3` → unchanged |

### What it does NOT do

- Never modifies embedded metadata (ID3, Vorbis, MP4 atoms)
- Never overwrites an existing file — collisions skipped and reported
- Never fixes unclosed brackets or truncated titles
- Never guesses artist/title — filename hygiene only
- Never touches files outside the folder you point at

---

2. Install the `rich` dependency:
   ```bash
   pip install rich
   ```

   > **Linux / Externally Managed Environments:** If your system blocks global `pip` installs, use a virtual environment instead:
   > ```bash
   > python -m venv .venv
   > source .venv/bin/activate
   > pip install rich
   > ```

3. Run the tool:
   ```bash
   python main.py
   ```


## Safety Guarantees

- **No overwrites.** Destination paths are checked at scan time and re-verified right before renaming.
- **No duplicate targets in a batch.** All resolved destination paths are tracked at plan time to prevent collisions.
- **No empty stems.** Files like `11-.mp3` remain `11-.mp3` and are never stripped down to `.mp3`.
- **No half-renamed filesystem.** Each file rename runs independently—any failures are collected while successful renames are still safely recorded to history.


## Known Limitations

- **Apostrophe-splits stay split.** `Jamie_s_Crying` → `Jamie s Crying`. Because the original filename is already lossy, guessing apostrophes would break valid titles like *Us and Them*.
- **Truncated titles stay truncated.** Any unclosed `(` in the source filename is preserved as-is.
- **Hash filenames stay hashed.** Filenames like `tumblr_mduqch...` have no recoverable title metadata to extract.
- **`(Official Music Video)` and `(Lyrics)` survive.** These are treated as user preference rather than technical noise (see [Customizing](#customizing)).
- **Non-ASCII domains are not stripped.** These occur rarely in practice and are left untouched.


## FAQ

### Will it rename `.lrc` files or `.jpg` covers?
No. Only extensions defined in `audio_formats` are scanned.

### Can I undo more than one batch?
Yes—press `[6]` repeatedly. Batches are independent, so undoing batch *N* never touches batch *N−1*.

### What if I point it at my entire `~/Music` folder?
It recurses through subdirectories using `Path.rglob("*")`, examining every matching file under that path. Filename collisions are detected per batch across the entire directory tree, and a full preview is shown before you confirm any changes.

### Why does `(Official Music Video)` survive while `(256k)` gets removed?
`(256k)` is unambiguous technical metadata, whereas `(Official Music Video)` indicates provenance—which some music libraries rely on to distinguish single edits from album versions. By default, bitrate tags are stripped while content tags are left up to user preference (see **Customizing**). 

# Licence 

Copyright (c) 2026 Voidara 

Licensed under the MIT License. See LICENSE file in the project root. 

