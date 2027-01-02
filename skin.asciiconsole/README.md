# AsciiFin Console (`skin.asciiconsole`)

A production-quality **CRT Terminal Console** skin for **Kodi 21 (Omega)**, designed to match the
AsciiFin Android TV / Google TV / Fire TV ecosystem.

## Visual Language

- **Canvas**: Pitch-black CRT phosphor (`#030604`) with subtle toggleable horizontal scanlines and
  a top neon gradient bar (`#00FF66` → `#00E5FF`).
- **Surfaces & Focus**: Dark terminal panels (`#08110B` / `#0D1B12`), crisp 2–3 px corners, dim
  `#1E402B` borders when idle, glowing `#00FF66` focus frames, and solid inverted `#00FF66` /
  `#030604` focus blocks with `▶ ` prefix for unmistakable 10-foot D-pad navigation.
- **Typography**: Bundled static **JetBrains Mono** (Regular, SemiBold, Bold) rendered crisply on
  every Fire TV Stick, Google TV, and desktop Kodi installation.
- **Five Colour Themes** (**Settings → Interface → Skin → Colours**):
  - `SKINDEFAULT` — **AsciiFin CRT** (`#00FF66` green / `#00E5FF` cyan / `#FFB000` amber)
  - `matrix` — **Matrix Phosphor**
  - `amber` — **Amber Terminal**
  - `cyan` — **Cyber Cyan**
  - `mono` — **Monochrome CRT**
- **Views & Integration**:
  - Home terminal rail with live widgets (Movies, TV Shows, Add-ons, Music, Favourites, Programs,
    Pictures, Files, Settings, Power, plus automatic **OmniSearch** integration when
    `script.omnisearch` is installed).
  - Three media views across all libraries: **Terminal List** (with right-hand Inspector dossier),
    **Poster Grid**, and **Wide Banner**.
  - Full playback HUD, OSD, SeekBar, Stream Diagnostics, Subtitles, Bookmarks, Keyboard, Numeric,
    Settings, System Info, and Skin Settings.

## Regenerating Assets & Packaging

```bash
python3 tools/make_asciiconsole_media.py
python3 -m unittest tests/test_asciiconsole.py
python3 tools/build_zip.py skin.asciiconsole
python3 tools/make_repo.py
```
