# OmniSearch for Kodi (`script.omnisearch`)

A Kodi program add-on for your [OmniSearch](https://github.com/P-Hoep/kodi) unified semantic media hub across **Audiobookshelf** (Audiobooks), **Jellyfin** (Movies & TV), and **Navidrome** (Music), with full **Hermes AI** library-verified recommendations and background downloads.

## Features

- **Federated Semantic Search** — Search by vibe, theme, plot, or mood across all three libraries at once with match percentages, library filter tabs, sorting, recent search history, and curated mood prompts.
- **Discovery Home** — Browse shuffled cross-library shelves and filter by live genres/vibes from your server.
- **Cross-Library "More Like This"** — Jump from any audiobook, movie, TV show, or track into semantically similar titles across all three libraries.
- **Rich Item Details & Local Playback** — Full synopsis/bio, metadata, cover art caching, cross-library related strip, and automatic playback lookup for local Kodi Video/Audio libraries and the Audioshelf Kodi add-on.
- **Hermes AI Recommendations** — Ask Hermes for recommendations based on any item, category, all viewable results, or a custom/follow-up question. Every suggestion is verified against your libraries before being shown.
- **Hermes Background Downloads** — Trigger Hermes's `media-downloader` directly from any recommendation (or enter a title manually), monitor active/completed jobs with live polling, inspect Hermes logs, stop active runs, retry failed jobs, or dismiss finished runs.
- **Cross-Media Saved Queue** — Bookmark items across libraries locally on your Kodi device.

## Setup

1. Install **OmniSearch** from `repository.phoep` (or from its zip file).
2. Open **Add-on Settings → Server** and enter:
   - **OmniSearch server URL** (e.g. `https://omnisearch.example.com` or `http://192.168.1.10:8320`)
   - **Username** and **Password** (if authentication is enabled on your server)
3. Select **Test connection & sign in...** to verify library counts and Hermes AI status.

Your server URL and credentials are stored only in Kodi's local add-on settings on your device; nothing is hardcoded in the add-on.
