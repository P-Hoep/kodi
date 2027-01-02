# P-Hoep Kodi Add-ons

Screensavers, apps and a music visualisation for Kodi, published as one Kodi repository so Kodi
installs them and keeps them up to date:

- **Maps and live data:** a live local map of flights, satellites, weather and transit; the whole
  Earth in thirteen projections; the real night sky outside your window; a weather station;
  public live cameras; a street-view guessing game; a green-phosphor radar scope of the aircraft
  overhead; a ship tracker; a bird-sighting photo mosaic.
- **Clocks:** a maths-puzzle clock, a word clock, and clocks of crumbling sand or melting liquid.
- **Words and quizzes:** a Jeopardy! slideshow, a trivia quiz, Google Sheets flashcards, RSS
  live tiles and Hacker News at reading speed.
- **Games and generative art:** the bouncing DVD logo, an AI playing Tetris, an endless
  landscape, a growing plant, a maze builder, Particle Life, cellular automata in 2D and 3D, a
  slime mould on the GPU or the CPU, a flock of dancing boids, the slime, the flock and Particle
  Life living together in one world,
  lichen and coral growth models, a floating space crab, artificial-life cell creatures, creatures
  that evolve bodies and brains, and an AI that teaches itself to play NES games.
- **Apps and services:** a screensaver scheduler, an Audiobookshelf audiobook player, an
  OmniSearch unified semantic media hub & Hermes AI assistant, and a slime mould music
  visualisation.

Most add-ons are pure Python and run on any Kodi 19 (Matrix) or later device. The OpenGL add-ons
are native, GPU-drawn add-ons built for macOS (Intel and Apple Silicon) and Android, with
separate 32-bit Android builds for Fire TV and Google TV boxes. They were developed and tested
on Kodi 21 (Omega) on macOS; many also on Fire TV Sticks and Android TV boxes.

- **[Deployment guide](docs/deployment.md)**: build, package, publish and install.
- **[Development guide](docs/development.md)**: develop the Python and OpenGL add-ons and test them.
- **[Fire TV notes](docs/fire-sticks.md)**: the sticks on the home network and how to deploy to them.

## Add-ons at a glance

Versions below are the ones in each add-on's `addon.xml`, which is authoritative. Kodi shows the
installed version in **Add-ons → My add-ons**.

### Screensavers — Python (Kodi 19+ unless noted)

| Add-on | Add-on id | Version | What it is |
|---|---|---|---|
| [God's Eye Map](#gods-eye-map) | `screensaver.godseye.map` | 0.2.2 | A live map of a place you choose: flights, satellites, weather, traffic and transit |
| [God's World Map](#gods-world-map) | `screensaver.godsworld.map` | 0.1.1 | The whole Earth in thirteen projections, with live weather and events |
| [Math Clock](#math-clock) | `screensaver.math.clock` | 0.1.1 | The date and time as maths puzzles, typeset like LaTeX |
| [Couchstronomy](#couchstronomy) | `screensaver.couchstronomy` | 0.1.3 | Your TV as a window onto the real night sky |
| [SkyWatch](#skywatch) | `screensaver.skywatch` | 1.0.0 | A live weather station: radar, forecasts, warnings and conditions |
| [Vintage Radar](#vintage-radar) | `screensaver.vintageradar` | 1.0.1 | A green-phosphor radar scope showing the aircraft flying over you right now (Kodi 20+) |
| [Live Cams](#live-cams) | `screensaver.livecams` | 1.0.0 | A window onto public live cameras around the world |
| [GeoGuess](#geoguess) | `screensaver.geoguess` | 0.4.1 | A random street-view panorama, answered after a few sweeps |
| [Word Clock](#word-clock) | `screensaver.wordclock` | 1.0.0 | The time in words on a grid of letters, with your own fonts and colours |
| [Sand Clock](#sand-clock) | `screensaver.sandclock` | 1.0.1 | A clock whose digits crumble into falling sand every second |
| [Jeopkodi](#jeopkodi) | `screensaver.jeopkodi` | 1.1.0 | An endless Jeopardy! slideshow: clue, then the response |
| [OpenTrivia](#opentrivia) | `screensaver.opentrivia` | 1.0.0 | A trivia question, a countdown, then the answer |
| [DVD Logo](#dvd-logo) | `screensaver.dvdlogo` | 1.0.1 | The classic bouncing DVD logo, with corner tricks |
| [Tetris AI](#tetris-ai) | `screensaver.tetris` | 1.1.1 | An AI plays Tetris edge to edge, with a clock made of blocks |
| [Sheetcards Screensaver](#sheetcards) | `screensaver.sheetcards` | 1.0.0 | Flashcards from a Google Sheet (Kodi 20+) |
| [RSS Live Tiles Screensaver](#rss-live-tiles) | `screensaver.rsslivetiles` | 1.0.0 | Your RSS and Atom feeds as Windows Phone style live tiles (Kodi 20+) |
| [Hacker News](#hacker-news) | `screensaver.hackernews` | 0.1.0 | Top Hacker News stories and their best comments, paced to reading speed |
| [Ship Tracker](#ship-tracker) | `screensaver.shiptracker` | 0.3.0 | Live ships in up to ten areas you choose, rotating on a timer, on Sentinel-2 satellite maps, with a list and ship photos |
| [Local Bird Sightings](#local-bird-sightings) | `screensaver.birdsightings` | 1.0.0 | Recent bird sightings near you as a living photo mosaic, with occasional spotlight cards |

### Native screensavers — OpenGL / OpenGL ES (Kodi 21)

| Add-on | Add-on id | Version | Platforms |
|---|---|---|---|
| [Tetris AI (OpenGL)](#tetris-ai-opengl) | `screensaver.tetris.gl` | 1.0.2 | macOS, Android 64-bit |
| [Tetris AI (OpenGL, 32-bit Android)](#tetris-ai-opengl) | `screensaver.tetris.gl.armv7` | 1.0.2 | Android 32-bit |
| [Endless World (OpenGL)](#endless-world-opengl) | `screensaver.infworld.gl` | 1.0.1 | macOS, Android 64-bit |
| [Endless World (OpenGL, 32-bit Android)](#endless-world-opengl) | `screensaver.infworld.gl.armv7` | 1.0.1 | Android 32-bit |
| [Growing Plant (OpenGL)](#growing-plant-opengl) | `screensaver.plant.gl` | 1.0.1 | macOS, Android 64-bit |
| [Growing Plant (OpenGL, 32-bit Android)](#growing-plant-opengl) | `screensaver.plant.gl.armv7` | 1.0.1 | Android 32-bit |
| [Particle Life (OpenGL)](#particle-life-opengl) | `screensaver.particlelife.gl` | 1.0.2 | macOS, Android 64-bit |
| [Particle Life (OpenGL, 32-bit Android)](#particle-life-opengl) | `screensaver.particlelife.gl.armv7` | 1.0.2 | Android 32-bit |
| [Particle Life v2 (OpenGL)](#particle-life-v2-opengl) | `screensaver.particlelife_v2` | 1.1.0 | macOS, Android 64-bit |
| [Particle Life v2 (OpenGL, 32-bit Android)](#particle-life-v2-opengl) | `screensaver.particlelife_v2.armv7` | 1.1.0 | Android 32-bit |
| [Lichen & Coral (OpenGL)](#lichen--coral-opengl) | `screensaver.lichencoral` | 1.0.0 | macOS, Android 64-bit |
| [Lichen & Coral (OpenGL, 32-bit Android)](#lichen--coral-opengl) | `screensaver.lichencoral.armv7` | 1.0.0 | Android 32-bit |
| [Space Crab (OpenGL)](#space-crab-opengl) | `screensaver.spacecrab` | 1.0.0 | macOS, Android 64-bit |
| [Space Crab (OpenGL, 32-bit Android)](#space-crab-opengl) | `screensaver.spacecrab.armv7` | 1.0.0 | Android 32-bit |
| [Dancing Boids (OpenGL)](#dancing-boids-opengl) | `screensaver.dancingboids` | 1.0.0 | macOS, Android 64-bit |
| [Dancing Boids (OpenGL, 32-bit Android)](#dancing-boids-opengl) | `screensaver.dancingboids.armv7` | 1.0.0 | Android 32-bit |
| [Physarum v2 (OpenGL)](#physarum-v2-opengl) | `screensaver.physarum_v2` | 1.0.0 | macOS, Android 64-bit |
| [Physarum v2 (OpenGL, 32-bit Android)](#physarum-v2-opengl) | `screensaver.physarum_v2.armv7` | 1.0.0 | Android 32-bit |
| [Emergence (OpenGL)](#emergence-opengl) | `screensaver.emergence` | 1.0.0 | macOS, Android 64-bit |
| [Emergence (OpenGL, 32-bit Android)](#emergence-opengl) | `screensaver.emergence.armv7` | 1.0.0 | Android 32-bit |
| [Sand Clock v2 (OpenGL)](#sand-clock-v2-opengl) | `screensaver.sandclock_v2` | 1.0.0 | macOS, Android 64-bit |
| [Sand Clock v2 (OpenGL, 32-bit Android)](#sand-clock-v2-opengl) | `screensaver.sandclock_v2.armv7` | 1.0.0 | Android 32-bit |
| [Alien Life (OpenGL)](#alien-life-opengl) | `screensaver.alienlife` | 2.0.0 | macOS, Android 64-bit |
| [Alien Life (OpenGL, 32-bit Android)](#alien-life-opengl) | `screensaver.alienlife.armv7` | 2.0.0 | Android 32-bit |
| [EvolveLife (OpenGL)](#evolvelife-opengl) | `screensaver.evolvelife` | 1.2.0 | macOS, Android 64-bit |
| [EvolveLife (OpenGL, 32-bit Android)](#evolvelife-opengl) | `screensaver.evolvelife.armv7` | 1.2.0 | Android 32-bit |
| [AI Arcade](#ai-arcade-opengl) | `screensaver.aiarcade` | 1.0.3 | macOS, Android 64-bit |
| [AI Arcade (32-bit Android)](#ai-arcade-opengl) | `screensaver.aiarcade.armv7` | 1.0.2 | Android 32-bit |
| [ScreenMazer (OpenGL)](#screenmazer-opengl) | `screensaver.screenmazer` | 1.0.0 | macOS, Android 64-bit |
| [ScreenMazer (OpenGL, 32-bit Android)](#screenmazer-opengl) | `screensaver.screenmazer.armv7` | 1.0.0 | Android 32-bit |
| [Sand Clock (OpenGL)](#sand-clock-opengl) | `screensaver.sandclock.gl` | 1.0.0 | macOS, Android 64-bit |
| [Sand Clock (OpenGL, 32-bit Android)](#sand-clock-opengl) | `screensaver.sandclock.gl.armv7` | 1.0.0 | Android 32-bit |
| [Cellular Automata (32-bit Android)](#cellular-automata) | `screensaver.automata.armv7` | 1.1.0 | Android 32-bit |
| [Cellular Automata Lite (32-bit Android)](#cellular-automata) | `screensaver.automata.lite.armv7` | 1.1.0 | Android 32-bit |
| [Cellular Automata 3D (32-bit Android)](#cellular-automata-3d) | `screensaver.automata3d.armv7` | 1.0.0 | Android 32-bit |
| [Liquid Clock (32-bit Android)](#liquid-clock) | `screensaver.liquidclock.armv7` | 1.1.0 | Android 32-bit |
| [Physarum (32-bit Android)](#physarum) | `screensaver.physarum.armv7` | 1.0.0 | Android 32-bit |
| [Physarum Lite (32-bit Android)](#physarum-lite) | `screensaver.physarum.lite.armv7` | 1.3.0 | Android 32-bit |

### Apps, services and visualisation

| Add-on | Add-on id | Version | What it is |
|---|---|---|---|
| [Screensaver Switcher](#screensaver-switcher) | `service.screensaver.switcher` | 0.2.0 | Different screensavers at different times of day (Kodi 19+) |
| [Audioshelf](#audioshelf) | `plugin.audio.audioshelf` | 1.1.0 | Audiobooks from an Audiobookshelf server (Kodi 19+) |
| [OmniSearch](script.omnisearch/README.md) | `script.omnisearch` | 1.0.0 | Unified semantic search and Hermes AI recommendations/downloads across Audiobookshelf, Jellyfin and Navidrome (Kodi 20+) |
| [AsciiFin Console](skin.asciiconsole/README.md) | `skin.asciiconsole` | 1.0.1 | CRT phosphor terminal console skin for Kodi 21 (Omega) with JetBrains Mono typography and 5 phosphor colour palettes |
| [Sheetcards](#sheetcards) | `script.sheetcards` | 1.0.0 | The flashcard study app (Kodi 20+) |
| [RSS Live Tiles](#rss-live-tiles) | `script.rsslivetiles` | 1.0.0 | The live-tile news reader (Kodi 20+) |
| [OpenTrivia](#opentrivia) | `script.opentrivia` | 1.0.0 | The trivia quiz you play with the remote (Kodi 20+) |
| [Vintage Radar](#vintage-radar) | `script.vintageradar` | 1.0.2 | The Vintage Radar scope in a driveable window (Kodi 20+) |
| [Physarum Visualisation (macOS and 64-bit Android)](#physarum-visualisation) | `visualization.physarum.lite` | 1.0.0 | Physarum driven by Kodi's audio (Kodi 21) |
| [Physarum Visualisation (32-bit Android)](#physarum-visualisation) | `visualization.physarum.lite.armv7` | 1.0.0 | The same visualisation for 32-bit Android Kodi |

### Library modules and repository

| Add-on | Add-on id | Version | What it is |
|---|---|---|---|
| Sheetcards library | `script.module.sheetcards` | 1.0.0 | Shared code for the Sheetcards app and screensaver |
| RSS Live Tiles library | `script.module.rsslivetiles` | 1.0.0 | Shared code for the RSS Live Tiles app and screensaver |
| OpenTrivia library | `script.module.opentrivia` | 1.0.0 | The questions database, shared window and skin for the OpenTrivia add-ons |
| Vintage Radar library | `script.module.vintageradar` | 1.0.1 | The scope's model, feeds, window, text renderer and textures, shared by the Vintage Radar app and screensaver |
| P-Hoep Add-ons | `repository.phoep` | 1.0.20 | The Kodi repository that installs and updates everything |

The library modules are installed automatically as dependencies; there is nothing to configure.

## Requirements

| Add-ons | Kodi | Notes |
|---|---|---|
| Most Python add-ons | 19 (Matrix) or later | Pure Python, no compiled code; any platform |
| Sheetcards, RSS Live Tiles, OpenTrivia, Vintage Radar and their modules | 20 (Nexus) or later | They require `xbmc.python` 3.0.1 |
| Native OpenGL add-ons | 21 (Omega) | Compiled against the Kodi 21 add-on API |

The Python add-ons need no imaging library at run time: all artwork is generated ahead of time and
shipped in the add-on. Some add-ons use `script.module.certifi` (and RSS Live Tiles also
`script.module.pyqrcode`), which Kodi installs from its official repository by itself.

### Which native build do I need?

| Device | Install |
|---|---|
| macOS, Intel or Apple Silicon | the base add-on (universal `.dylib`) |
| 64-bit Android Kodi (for example Nvidia Shield, many recent Android TV boxes) | the base add-on (arm64-v8a `.so`) |
| 32-bit Android Kodi: Fire TV, many Google TV boxes, Chromecast with Google TV | the **32-bit Android** add-on (armeabi-v7a `.so`) |

A 64-bit library cannot load in 32-bit Kodi, and vice versa. That is why the 32-bit builds are
separate add-ons with their own ids and names rather than a second file in the same zip.

## Install from the repository

All the add-ons are published as a Kodi repository at **https://p-hoep.github.io/kodi/**, so Kodi
installs them and updates them itself.

1. **Settings → System → Add-ons → Unknown sources → On.**
2. **Settings → File manager → Add source →** enter `https://p-hoep.github.io/kodi/` and name it
   `phoep`.
3. **Settings → Add-ons → Install from zip file → phoep →**
   `repository.phoep-1.0.18.zip`.
4. **Settings → Add-ons → Install from repository → P-Hoep Add-ons.**
   - Screensavers are under **Look and feel → Screensaver**.
   - The Switcher is under **Services**.
   - Sheetcards, RSS Live Tiles, OpenTrivia and Vintage Radar are under **Program add-ons**.
   - Audioshelf is under **Music add-ons**.
   - Physarum Visualisation is under **Music → Visualisation** (inside Kodi's player settings, or
     from the music OSD while a song plays).
5. To turn a screensaver on, go to **Settings → Interface → Screensaver → Screensaver mode**,
   pick it, then open **Settings** below it to configure it. **Preview** starts it straight away.

Kodi checks the repository for new versions and updates installed add-ons automatically. To check
now, open **Add-ons → My add-ons**, open the add-on and choose **Update**.

## Updates and version numbers

Bump `version="…"` in an add-on's `addon.xml` and push to `main`. The
[Kodi repository workflow](.github/workflows/kodi-repo.yml) rebuilds the repository and deploys it
to GitHub Pages; installed copies update on Kodi's next repository check. Without a version bump
Kodi sees no update. Any new top-level folder with an `addon.xml` is picked up automatically.

The full procedure — local builds, the repository index, native libraries, Fire TV sideloading and
troubleshooting — is in the **[deployment guide](docs/deployment.md)**.

---

## God's Eye Map

![God's Eye Map: Minneapolis at metro and street zoom with live flights, buses and light rail](release/gifs/gods-eye-map.gif)

A Kodi screensaver that shows a live map of a place you choose, with layers inspired by
[Bilawal Sidhu's God's Eye View](https://github.com/bilawalsidhu/gods-eye-view): flights, military
aircraft, satellites overhead, earthquakes, tropical storms, rain radar, infrared clouds,
lightning, rail/subway lines, live transit vehicles and traffic, plus a local weather card with
the moon phase and optional sensor looks (night vision, FLIR, CRT…).

Pure Python, no compiled dependencies. Tested on Kodi 21.1 (macOS) and 21.2 / 21.3 (Fire TV
Stick).

| Category | Settings |
|---|---|
| Location | Place name, **Find a place by name…** (searches and fills in the coordinates), latitude, longitude, zoom, home icon, base map (OpenStreetMap, Dark, Satellite, Satellite + labels, NASA satellite image of the day) |
| Air & space | Flights, military aircraft, flight refresh, satellites overhead and which group (space stations, 100 brightest, GPS, weather, Starlink) |
| Weather & Earth | Rain radar (US), infrared clouds (zoom ≤ 10), lightning (Americas), overlay opacity, earthquakes (period, minimum magnitude), tropical storms |
| Traffic & transit | TomTom API key, traffic flow, traffic incidents, traffic refresh, rail/subway/tram lines, live transit vehicles, extra GTFS-realtime URL |
| Weather card | Local weather (Open-Meteo), moon phase, °F/°C |
| Display | Sensor look, info card (place, clock, counts), marker labels, marker limit, dimming, slow drift for OLED/plasma screens |

Defaults: home (44.9031, -93.3096) at zoom 16. Zoom guide: 3 ≈ a continent, 9 ≈ a metro area,
13 ≈ streets, 16 ≈ a few blocks. Flights show from zoom 4, transit vehicles from zoom 8, rail
lines from zoom 7.

Layer notes:

- **Traffic** uses TomTom and needs a free TomTom API key, entered in the "TomTom API key"
  setting (nothing is built in). The free tier is 200,000 tiles/month; the default 10-minute
  refresh uses a few thousand a day.
- **Live transit vehicles** come from the keyless GTFS-realtime feeds God's Eye View uses:
  Boston (MBTA), Austin (CapMetro), Minneapolis–St Paul, Helsinki (HSL), the Netherlands
  (OVapi), Norway (Entur) and South East Queensland (TransLink). For another city, paste its
  GTFS-realtime *vehicle positions* URL into "Extra GTFS-realtime vehicle positions URL" (it
  must not need a key).
- **Rail, subway & tram lines** (OpenRailwayMap) work worldwide.
- **Rain radar and lightning** cover the US / the Americas only (NOAA). Infrared clouds are
  global but only drawn at zoom 10 and further out.
- **Satellites** are computed on the device from CelesTrak orbital elements (refreshed every
  6 hours) with the bundled `sgp4` library.

Data from adsb.lol, OpenSky Network, CelesTrak, USGS, NOAA, NASA GIBS, OpenRailwayMap, transit
agencies and TomTom. Map tiles © OpenStreetMap contributors, CARTO and Esri.

```bash
python3 tools/make_media.py                  # marker icons, icon and fanart (Pillow)
python3 tools/make_settings.py               # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py screensaver.godseye.map
KODI_ADDON=screensaver.godseye.map python3 tools/kodi.py install   # then select / run / shot
python3 -m unittest tests.test_core
```

Full documentation: **[docs/godseye-screensaver.md](docs/godseye-screensaver.md)**.

## God's World Map

![God's World Map: Waterman butterfly, Robinson as ASCII, Dymaxion and Peirce quincuncial](release/gifs/gods-world-map.gif)

The whole Earth as an ambient world map, in thirteen projections:

- **Classics:** Mercator, Robinson, Winkel tripel, Equal Earth, Gall–Peters and cylindrical
  equal-area.
- **Interrupted maps:** Goode homolosine and Sinu-Mollweide.
- **Unusual ones:** Fuller's Dymaxion, Peirce's quincuncial square, an octahedral butterfly,
  Waterman's butterfly on his W5 polyhedron, and a spinning globe.

Each projection can use a satellite, relief, OpenStreetMap or atlas base map, or be drawn as
**Dwarf Fortress-style ASCII art**, either from geography or from satellite imagery. Layers
include infrared clouds, precipitation, temperature, flowing wind particles, tropical storms,
earthquakes, erupting volcanoes, wildfires, lightning, live flights, the International Space
Station, the moving day/night line and city lights. It can cycle through projections and styles
on a timer, pan or rotate slowly, and keep working from cached data when the network drops.

Data from NASA (Blue Marble, GIBS, GPM IMERG, FIRMS), NOAA (nowCOAST, NHC), GDACS, USGS, the
Smithsonian Global Volcanism Program, Open-Meteo.com (CC BY 4.0), Natural Earth and Mapzen terrain
tiles. Map tiles © OpenStreetMap contributors, © CARTO.

```bash
python3 tools/make_world_data.py              # bundled world data (needs Pillow, numpy)
python3 tools/derive_dymaxion.py tools/.world-cache/OSM_Land_Water_Map_2048.png   # re-derive the Dymaxion net
python3 tools/make_settings_godsworld.py      # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py screensaver.godsworld.map
KODI_ADDON=screensaver.godsworld.map python3 tools/kodi.py install   # then select / run / shot
python3 -m unittest tests.test_world
```

Design: all layers are composed in longitude/latitude (`world.py`); every projection is a triangle
mesh rasterised once into a cached lookup table (`projections.py`, `reproject.py`), and each frame
is one C-level table lookup plus a PNG write, in pure Python. Kodi animates panning, cross-fades
and the wind particles at display rate. Spinning views (the globe) are re-rendered frames, about
3–10 a second on a Mac.

The Dymaxion layout is not hand-copied: `tools/derive_dymaxion.py` scores each of the
icosahedron's 30 edges by how much land its arc crosses, tries random spanning trees of the faces
biased towards land, rejects nets whose triangles overlap, and keeps the one that cuts the least
land and has the most TV-friendly shape — what Fuller did by hand. It prints the `DYMAXION_TREE`
and `DYMAXION_TURN` constants used by `projections.py`. The source imagery `make_world_data.py`
downloads (Blue Marble, city lights, land/water and land-class maps, Natural Earth countries) is
kept in `tools/.world-cache/`.

Full documentation: **[docs/godsworld-screensaver.md](docs/godsworld-screensaver.md)**.

## Math Clock

![Math Clock: each row is an equation whose answer is the current year, month, day, hour, minute or second](release/gifs/math-clock.gif)

A clock you solve. The year, month, day, hours, minutes and seconds each appear as a random
equation whose answer is the current value, typeset in Computer Modern like a LaTeX document. For
example, `√144` might stand for the hour, and `log₃(m + 32) = 4` for the minute.

Based on the web clock themathclock.com (`mathclock-old/`) and keeps all its settings: seconds,
24-hour time, the date, labels, inverted colours and day/night mode.

- **Equation sets:** *Classic* (the original 17 puzzles, ported one for one), *Advanced*
  (fractions, powers, logs, sums, binomials, floors) and **Algebra 2** (the default), which mixes
  the classic and advanced puzzles with quadratics by factoring and by the quadratic formula,
  linear systems, exponential and log equations, log rules, rational exponents and nth roots,
  radical, rational and absolute-value equations, f(x) evaluation, composition and inverses,
  complex numbers, arithmetic and geometric sequences and series, 2×2 determinants, permutations
  and combinations. Every puzzle has exactly one answer; a quadratic with two roots says which
  one, e.g. `h² − 13h + 36 = 0, h > 4`.
- **The original's settings:** seconds, 24-hour clock (with a 24h badge), date, labels, inverted
  colours, day/night mode. **Extras:** date order, distinct M for month, refresh rate, text size,
  separators, fade or cut, dimming, OLED drift.

No TeX at run time: `tools/make_mathclock_media.py` renders each glyph once from the BaKoMa
Computer Modern fonts that ship with matplotlib, `texmath.py` is a small TeX math layout engine
(scripts, radicals, fractions, big operators, delimiters, matrices), and Kodi positions and fades
the glyph images. Kodi uses about 10–20 % CPU on a Mac while it runs.

```bash
python3 tools/make_mathclock_media.py      # glyphs, metrics, icon (needs Pillow, matplotlib)
python3 tools/make_settings_mathclock.py   # settings.xml + strings.po from resources/lib/config.py
python3 tools/preview_mathclock.py out.png equation_set=3 colours=0   # draw the face with Pillow
python3 tools/build_zip.py screensaver.math.clock
KODI_ADDON=screensaver.math.clock python3 tools/kodi.py install       # then select / run / shot
python3 -m unittest tests.test_mathclock   # solves every generated puzzle from its LaTeX
```

Full documentation: **[docs/math-clock.md](docs/math-clock.md)**.

## Couchstronomy

![Couchstronomy: the real sky facing east with constellation lines, labels and an object spotlight](release/gifs/couchstronomy.gif)

*This clip is real time sped up 6×.*

Tell Couchstronomy where your TV is and which way it faces: compass heading, tilt, and field of
view (or screen width and viewing distance). It then shows the patch of sky that would be outside
that window right now, computed for the real time.

- About 41,000 stars down to magnitude 8, from the Hipparcos-based HYG catalogue.
- The Sun, and the Moon with its phase and earthshine.
- The planets, with their phases and Saturn's rings.
- Messier and bright NGC objects, shown as real photographs.
- Constellation lines and boundaries.
- Live satellites that cross the screen when they really pass.

Stars drift as the Earth turns. Twilight, daylight, moonlight, light pollution, atmospheric
extinction and refraction are all modelled. **Labels** can be off (a quiet natural sky), on for
named objects, or in **Explorer** mode, which spotlights one object every 30 seconds with its
distance, magnitude, altitude and azimuth. Rendering is *Realistic* by default (only what the eye
could see, with faint stars fading in twilight and moonlight) or *Enhanced* (brighter faint stars,
larger Moon and planets).

Accuracy, checked by `tests/test_couch.py` against Skyfield/JPL DE421 for both hemispheres, day
and night: stars, Sun and planets within 5″, the Moon within 10″ and the ISS within 0.02° of
SGP4, for 2020–2030. On screen, the error is dominated by how precisely you enter the TV's
heading (a 1° heading error moves the whole sky 32 pixels at a 60° field).

It works offline from the bundled catalogues. Satellite orbits refresh from CelesTrak when the
device is online. Data: HYG database (CC BY-SA 4.0), d3-celestial (BSD), VSOP87 via astronomia
(MIT), NASA SVS Moon imagery and CelesTrak. The Messier photographs are by Fred Espenak
(AstroPixels.com), used with permission and **not** covered by the MIT licence; the originals are
in `tools/couch-src/messier`.

```bash
python3 tools/make_couch_data.py       # bundled catalogues and textures (needs Pillow, numpy; sources in tools/.couch-cache)
python3 tools/make_couch_media.py      # icon, fanart, sprites
python3 tools/make_settings_couch.py   # settings.xml + strings.po from resources/lib/config.py
python3 tools/preview_couch.py out.png time=2026-10-12T04:00 tilt=25 labels=2   # draw without Kodi
python3 tools/build_zip.py screensaver.couchstronomy
KODI_ADDON=screensaver.couchstronomy python3 tools/kodi.py install   # then select / run / shot
python3 -m unittest tests.test_couch   # acceptance tests (pip install skyfield for the accuracy ones)
```

Design: pure Python, no compiled code. For a fixed TV each screen pixel looks at a fixed altitude
and azimuth, so the ground mask is computed once and the sky colour is a small image Kodi
stretches. Stars, planets and lines are drawn into a transparent full-HD PNG with cached sprites,
re-rendered as often as the sky moves half a pixel (about every 4 s at 60°). Satellites are Kodi
controls that slide between positions at display rate.

Full documentation: **[docs/couchstronomy.md](docs/couchstronomy.md)**.

## SkyWatch

A live weather station screensaver: the TV becomes a weather station. An animated radar
loop over a map of your location runs into a future-radar extension, with a PAST / NOW / FUTURE
timeline. After the radar comes a playlist of scenes you can switch on, reorder and time: regional
radar with NWS warning polygons, a national mosaic, satellite + radar, "what's coming" (HRRR to
18 h), current conditions, the next 2 hours, a 48-hour graph, 7 or 10 daily cards, today against
the 1991–2020 normal, a year in temperature, a fishing score with solunar periods, sun and moon,
air quality and pollen, marine and tides, the NWS forecast discussion, and an ambient clock. Active
warnings pin a banner to every scene and put a warning scene at the front of the playlist.

- **Data is keyless by default**: IEM NEXRAD and HRRR (via WMS), Open-Meteo (forecast, ERA5
  archive, air quality, marine, geocoding), NWS, NOAA CO-OPS, USGS, NASA GIBS and
  Esri/OpenStreetMap base maps. Outside the US it uses RainViewer. A free Rainbow.ai key adds a
  global nowcast, capped by a monthly tile budget that falls back to HRRR; a LibreWXR server URL
  and a Stadia terrain key are optional extras.
- **Degrades quietly**: each source is OK, Stale or Down. On HTTP 429 or a server error it backs
  off from 1 minute, doubling to 60, and the radar chain falls back from Rainbow to HRRR to
  past-only. A scene with no data is skipped. With no network at all it runs from cache and the
  overlay shows "offline, data from …".
- **A background service** warms data and radar frames in the 30 minutes before Kodi's
  screensaver would start ("Smart" refresh), and sleeps during playback.
- **Interactive mode** (optional): waking SkyWatch reopens it as a normal window, where
  left/right skip scenes, up/down zoom the radar, OK pauses and Back exits.

```bash
python3 tools/make_skywatch_media.py     # Meteocons icons, Inter glyphs, backgrounds, icon (Pillow + Chrome)
python3 tools/make_splash.py skywatch    # loading splash
python3 tools/make_settings_skywatch.py  # settings.xml + strings.po from resources/lib/config.py
python3 tools/preview_skywatch.py all /tmp/sw   # draw every panel scene with live data, no Kodi
python3 tools/build_zip.py screensaver.skywatch
KODI_ADDON=screensaver.skywatch python3 tools/kodi.py install   # then set lat=… lon=… / select / run / shot
python3 -m unittest tests.test_skywatch  # offline: tile math, astronomy, fishing, climate, fallback, playlist
```

Design: the spec composites frames with Pillow, but Kodi on Android and Fire TV has no imaging
library, so SkyWatch lets Kodi composite on the GPU instead. Each radar frame is one WMS image
fetched at exactly the view's bounding box, so it lines up with the base-map tiles and the labels
layer drawn above it. Frames are a fixed stack of image controls that playback only shows and
hides, with a 120 ms fade. Charts are drawn by a small pure-Python rasteriser (`raster.py`,
`charts.py`) with Kodi labels on top, and the big numbers are pre-rendered glyph images. Scenes
are plain layouts, built and tested without Kodi.

Full specification: **[docs/skywatch-spec.md](docs/skywatch-spec.md)**.

## Live Cams

A screensaver that turns the idle TV into a window onto live outdoor scenes. It rotates through
public camera feeds from the
[Live-Environment-Streams](https://github.com/william-ricchiuti/Live-Environment-Streams) dataset
(beaches, mountains, lakes, harbours, towns; traffic cameras optional), with a small overlay
giving the place, the source and the local time there.

- **Choosing a camera**: a weighted draw that favours places in daylight right now (offline NOAA
  sun position), premium and HD streams and your favourites. It plays down cameras shown in the
  last 6 hours and the source or country already on screen. If the filters leave nothing, it
  relaxes daylight, then minimum resolution, then unverified streams.
- **Self-healing**: each pick's manifest is probed first (4 s), so a dead feed costs no screen
  time. A stream that shows no picture in 15 s, or stalls for 10 s, is skipped. Failures are
  remembered (skip for 1 hour, 1 day, then a week), and a source where more than half the
  attempts fail in an hour is skipped for 6 hours. After 5 failures in a row, or with no network,
  a fallback card with a clock shows and it retries every minute.
- **Safe with your media**: if your own video or music is loaded (paused), it shows only a clock
  and never touches the player. Any key, mouse move or remote button exits straight away. Streams
  play muted unless *Play audio* is on. After 2 hours (*Stop streaming after*) it switches to a
  clock that uses no network.
- **Catalogue**: downloaded at run time (nothing bundled; the dataset has no licence yet), cached
  as a slim index and refreshed weekly in the background with an ETag. A bad download keeps the
  old index.

```bash
python3 tools/make_livecams_media.py     # icon, fanart, fallback card (Pillow)
python3 tools/make_splash.py livecams    # loading splash (Chrome)
python3 tools/make_settings_livecams.py  # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py screensaver.livecams
KODI_ADDON=screensaver.livecams python3 tools/kodi.py install   # then select / Preview
python3 -m unittest tests.test_livecams  # offline: sun, local time, catalogue, selector, health, HLS, watchdog
```

Notes from building it:

- Kodi wakes a screensaver as soon as anything starts playing, then stops its script. So
  `default.py` (the screensaver) only checks for your media and starts `session.py` as an
  ordinary script, which owns the window and the player and ignores the wake-up its own `play()`
  causes. Before the first camera, any key still wakes Kodi's screensaver and the session closes.
- The video layer is drawn under the whole GUI, so the window's black backdrop is hidden while a
  camera plays, and two black bars, sized from the video and screen aspect, cover the letterbox.
- The default pool (active, HLS, no token or browser needed, not traffic) is **282 cameras**, not
  the dataset README's 2,929 or 4,229. In October 2026, 131 of them answered a strict probe. The
  45 Balticlivecam URLs carry tokens that expired in April 2026, and about 40 others return 404;
  health tracking learns this within a few sessions. The 58 `ls.tkchopin.pl` cameras send an
  incomplete certificate chain: with *Allow cameras with incomplete HTTPS certificates* (on by
  default) they are probed and played without certificate checks. No source needed special
  headers (User-Agent or Referer made no difference).

Full documentation: **[docs/livecams-screensaver.md](docs/livecams-screensaver.md)**.

## GeoGuess

![GeoGuess: a street-view panorama panning, then a zoomed satellite answer map with a pin and the country name](release/gifs/geoguess.gif)

`screensaver.geoguess` turns the idle TV into a guessing game. Each location is a random
street-view panorama from around the world, scaled to the full screen height and panned slowly
across the screen, as many times back and forth as you choose. The answer appears only when the
final pass begins, so every earlier sweep is played without it; after a while the next panorama
crossfades in over one second. The panoramas are streamed at run time from the Hugging Face
dataset
[`yunusserhat/random_streetview_images`](https://huggingface.co/datasets/yunusserhat/random_streetview_images)
through its datasets server, with one metadata request per batch.

- **Guessing:** reveal the answer 8 seconds into the final pass (1–60) and show each place for 25
  seconds (5–120) per pass, all adjustable. Pan one to ten times back and forth over the same
  panorama for another look before the next place arrives, and the name stays hidden for every
  pass but the last.
- **Map answer:** instead of the place name, show a zoomed satellite map centred on the row's
  latitude and longitude, with a pin on the spot and the English country name underneath. The
  map comes from NASA GIBS on demand, so it needs no key and is in the public domain.
- **Unseen places:** a batch is fetched from a random offset, shuffled, and the last 200 shown
  row indices are dropped, so the same street does not come back soon.
- **Labels:** the address's coordinate suffix is stripped; the country's ISO alpha-2 code is
  appended as its English name unless the address already ends with a known spelling of it.
  Small, medium and large label sizes.
- **Images:** a wide panorama pans at a constant speed; a narrow one is centred. The next image is
  prefetched while the current one is shown, at most eight files are kept in Kodi's temp folder
  (two per row when the map is on), and they are deleted on exit.
- **Clock:** an optional fixed clock in the top right corner, as plain white text in Kodi's own
  time format.
- **Offline:** a black screen with **No connection. Retrying…**, retrying at 10, 20, 40 and 60
  seconds and resuming when the connection returns. Any input exits immediately.

| Category | Settings |
|---|---|
| Playback | Reveal the location (seconds into the last pass), seconds per panorama pass, locations fetched per request |
| Display | Append the full country name, pan the panorama, passes across each panorama, clock, zoomed map instead of the name, label size |

```bash
python3 tools/make_settings_geoguess.py  # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_geoguess_media.py     # icon, fanart, textures and pin (Pillow)
python3 tools/build_zip.py screensaver.geoguess
KODI_ADDON=screensaver.geoguess python3 tools/kodi.py install   # then select / run / shot
python3 -m unittest tests.test_geoguess  # offline: labels, layout, client, downloader, files
```

The imagery is © Google and its contributors and is subject to Google's terms; the add-on is not
affiliated with Google. The second dataset in `config.py` is a mirror whose parquet row groups
currently exceed the datasets server's scan limit, so the add-on uses the first.

Full documentation: **[docs/geoguess.md](docs/geoguess.md)**.

## Word Clock

![Word Clock: IT IS FIVE TO TWO PM turning to TWO O'CLOCK, a ripple, midnight in blue with a glow, rainbow words, an amber dot-matrix face, a serif walnut card, minute dots, and the day colours blending into night](release/gifs/word-clock.gif)

A word clock like the ones sold for walls and desks: an 11 × 11 grid of letters where the words
that tell the time light up. At 1:55 PM it reads **IT IS FIVE TO TWO PM**, and at ten past twelve
at night **IT IS TEN PAST MIDNIGHT**. Out of the box it looks like the classic graphite word
clock: bold white letters over dim grey ones on a rounded dark card.

- **Clock:** round down or to the nearest five minutes, minute dots in the corners, and IT IS,
  A QUARTER, AM/PM and MIDNIGHT can each be turned off. AM/PM follows the hour that is named, so
  11:45 AM reads QUARTER TO TWELVE PM. The grid has no NOON (row 11 ends `NOO`).
- **Letters:** eight OFL fonts (Inter, Montserrat, Raleway, Playfair Display, JetBrains Mono,
  Comfortaa, Doto dot matrix, Big Shoulders Stencil), bold or regular lit letters, unlit letters
  shown, faint or hidden, a soft or strong glow, and letter size.
- **Colours:** eight palettes or Custom (Kodi 20+ colour pickers for background, card, lit and
  unlit), separately for day and night. Lit words can be one colour, each word its own colour, or
  a slow rainbow cycle.
- **Day and night:** night colours, day colours, or both by the clock (an 8 s blend at the
  switch), and dimming at night.
- **Screen:** rounded card, square card or full screen, size, fade / ripple / cut transitions,
  dimming and an OLED drift. Any input exits in about 0.02 s.

```bash
python3 tools/make_wordclock_media.py      # glyphs for 8 fonts, card textures, icon, fanart (Pillow; downloads the fonts)
python3 tools/make_settings_wordclock.py   # settings.xml + strings.po from resources/lib/config.py
python3 tools/preview_wordclock.py out.png 13:55 font=6 glow=2 night_palette=3   # draw the face with Pillow
python3 tools/build_zip.py screensaver.wordclock
KODI_ADDON=screensaver.wordclock python3 tools/kodi.py install         # then select / run
python3 -m unittest tests.test_wordclock   # offline: the grid, every minute of the day, settings, colours, layout
```

Notes from building it (Kodi 21.1, macOS): letters are white glyph PNGs tinted with
`setColorDiffuse`, because add-ons cannot load fonts. Each cell has an unlit, a glow and a lit
image whose `setVisibleCondition()` watches a Home window property, with Visible/Hidden fade
animations. A time change is a few `setProperty` calls and Kodi does the cross-fade, so Kodi uses
about 3 % CPU while it runs. The rounded card is an XML image with a 9-slice `border`, so its
corners stay the same at any size. Setting the Home property `wordclock.demo` to `HH:MM` shows
that time, for testing.

Full documentation: **[docs/wordclock.md](docs/wordclock.md)**.

## Sand Clock

![Sand Clock: 17:52 crumbling every second into neon sand that piles into striped mountains, a pixel font crumbling into round beads, a digital font in a slow rainbow, and a stencil clock in desert sand](release/gifs/sand-clock.gif)

A big clock that crumbles into sand. Shortly before each second ticks over, the digits break into
grains that fall under gravity, drift a little sideways and slide into heaps at the bottom of the
screen. Each change can bring a new colour, so the heaps build up in stripes, and the pile sinks
slowly through the floor so it stays the same size.

- **Clock:** seconds on or off, 24 or 12 hour, the whole clock crumbles (as in the video it is
  based on) or only the digits that change, and a slow, normal or quick crumble.
- **Font:** nine OFL fonts (Inter, Montserrat, Orbitron, Pixelify Sans, Doto, JetBrains Mono,
  Comfortaa, Playfair Display, Big Shoulders Stencil), light, regular or bold, width and position.
- **Sand:** fine, medium or coarse grains that look like sand, flat squares or round beads,
  floaty, normal or heavy gravity, and how tall the pile gets.
- **Colours:** a new colour each change or per digit, one colour of your own, or a slow rainbow;
  eight palettes; a background colour.
- **Day and night:** a different palette at night, dimming at night or all the time, and a slow
  drift to protect OLED screens.

```bash
python3 tools/make_sandclock_media.py      # glyphs and masks for 9 fonts x 3 weights, grain textures, icon, fanart
python3 tools/make_settings_sandclock.py   # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py screensaver.sandclock
KODI_ADDON=screensaver.sandclock python3 tools/kodi.py install         # then select / run
python3 -m unittest tests.test_sandclock   # offline: fonts, layout, the physics, the sinking pile, colours
```

Notes from building it (Kodi 21.1, macOS): Python plans and Kodi animates. Each grain is an image
control with a chain of `Conditional` slide animations (wait, fall, drift, slide down the pile,
sink) keyed to one Home window property per crumble. Landed sand is merged every 1.5 s into
strips of same-coloured grains, one image each, so a minute of sand is a few hundred controls, not
tens of thousands. The sinking speed follows how much sand falls and how wide the heap is, and
changes only once every grain in the air has landed. When the whole clock crumbles the grains get
coarser if needed to stay under 1000 per second. It uses about 50 % of one core on a retina Mac,
where Kodi alone takes about 37 % while anything animates. Setting the Home property
`sandclock.demo` to `HH:MM:SS` starts the clock at that time, for testing.

For the GPU version, see [Sand Clock (OpenGL)](#sand-clock-opengl).

Full documentation: **[docs/sandclock.md](docs/sandclock.md)**.

## Jeopkodi

![Jeopkodi: a $800 clue in CHAMPAGNE PROBLEMS, the response WHO IS MICHELANGELO?, a Final Jeopardy clue about the ravens of the Tower of London, and a clue shown without the category and value](release/gifs/jeopkodi.jpg)

An endless Jeopardy! slideshow. Each clue comes up on the classic blue screen (#060CE9) in white
Korinna capitals with the hard drop shadow, and a few seconds later the response replaces it,
phrased as a question ("WHAT IS THE JORDAN?"). There are 533,168 clues from 42 seasons.

- **Clues:** easy ($200 and $400), medium ($600) and hard ($800 and $1000) rows, each on or off,
  plus Daily Doubles and Final Jeopardy. Clues from before the 2001 value doubling count by their
  row on the board, so an old $100 clue is easy.
- **Years:** only clues first aired between two years, 1984 to 2026 by default (first season to
  the 42nd).
- **Timing:** how long a clue stays up (12 seconds by default, with more time for long clues) and
  how long the response stays up.
- **Display:** the category at the top, the value in Jeopardy yellow at the bottom left (or
  neither), and the clue's year at the bottom right or not; WHAT IS / WHO IS phrasing or the bare
  response; text size and dimming.

```bash
python3 tools/make_jeopkodi_db.py combined_season1-42.tsv     # J! Archive TSV -> resources/data/clues.db
python3 tools/make_jeopkodi_media.py KorinnaStd-Bold.ttf     # glyph images (white and yellow), vignette, icon, fanart
python3 tools/make_settings_jeopkodi.py                      # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py screensaver.jeopkodi
KODI_ADDON=screensaver.jeopkodi python3 tools/kodi.py install           # then select / run
python3 -m unittest tests.test_jeopkodi                      # offline: settings, database, chunks, phrasing, layout
```

Notes from building it (Kodi 21.1, macOS): add-ons can't load fonts, so every character is a
pre-rendered PNG with its shadow, and `metrics.json` holds the advances and kerning. Python then
wraps and centres the text itself: it picks the largest size that fits, then narrows the column
as far as it can without adding a line, which gives the show's stacked look (the W.C. Handy clue
breaks exactly as on air). Two pools of image controls, 70 for the header and 250 for the text,
are created once and re-textured for each slide, and they fade through Home window properties.
The database is 70 MB of SQLite with the rows already in random order, so a chunk is one indexed
read of 600 consecutive ids, filtered by the settings and shuffled again. Clues that need a
picture, video or audio clip are left out. The window is shown with `show()` and a loop instead
of `doModal()`: when Kodi wakes a screensaver itself (a `RunScript` or a screenshot) it closes the
window without telling Python, `doModal()` never returns and Kodi kills the script after 5
seconds. The loop also watches `System.ScreenSaverActive`, so it always exits.

An unofficial fan project, not affiliated with Jeopardy Productions, Inc. Jeopardy! is a
trademark of Jeopardy Productions, Inc.; the clue data comes from the J! Archive.

## OpenTrivia

![OpenTrivia: the Ink screensaver asking a sports question with its countdown bar draining, the same card with Paul Simon revealed in green, and the Paper-theme app showing a question in its two-column layout, then the wrong pick in red and the right answer in green](release/gifs/opentrivia.jpg)

`screensaver.opentrivia` and `script.opentrivia` (an app under **Add-ons → Program add-ons**): a
trivia quiz that runs itself on the television, and the same quiz played with the remote. Both use
the shared library `script.module.opentrivia`, which Kodi installs with them and which holds the
database, the one window skin and the textures. Requires Kodi 20 or later.

- **The questions.** 49,110 questions in 22 categories, converted from the
  [OpenTriviaQA](https://github.com/uberspot/OpenTriviaQA) collection into one SQLite database.
  Every category has its own on/off switch, grouped Everyday, Arts & media, Knowledge, Words &
  ideas and Life & leisure. Each question is backed by two to four answers.
- **The screensaver** picks a question at random, drains an accent bar as a countdown, turns the
  correct answer green with a check and the others back, then moves on. Countdown bar, clock,
  category, reveal time and dimming after a few minutes are all optional.
- **The app** offers Start, Settings and Quit, and rounds of 10, 20, 30, 50 or endless questions.
  Select a choice and it turns red or green at once with the correct one; score, streak and the
  question number stay in the top bar. Back pauses. The results screen shows your score, accuracy,
  best streak and how many you missed.
- **Look**: Ink, Paper, Midnight and Auto themes, seven accent colours or your own, custom colours
  for every part of the screen, Auto / Cards / List answer layouts, A/B/C/D letters, text size and
  dimming. Answers are laid out in a quiet card sheet, not a copy of Sheetcards' style.

```bash
python3 tools/make_opentrivia_db.py        # OpenTrivia/ -> resources/data/trivia.db
python3 tools/make_opentrivia_media.py     # textures, icon and fanart (Pillow)
python3 tools/make_settings_opentrivia.py  # both settings.xml + strings.po from lib/opentrivia/config.py
python3 tools/make_opentrivia_skin.py      # the one shared WindowXML
for a in script.module.opentrivia script.opentrivia screensaver.opentrivia; do python3 tools/build_zip.py $a; done
python3 -m unittest tests.test_opentrivia  # offline: settings, database, blocks, theme, quiz, skin, strings
```

Notes from building it (Kodi 21.1, macOS): both add-ons show the same `WindowXMLDialog` from the
library, and Python only ever sets `ot.*` window properties — the generated XML decides what is
visible, what colour it takes and how it animates. The app runs its logic on a worker thread and
reads an event queue fed by `onAction`/`onClick`, so a remote press is never delayed by a timer.
The screensaver uses `show()` and a loop on `System.ScreenSaverActive` instead of `doModal()`, for
the same reason as Jeopkodi. Questions are read in blocks: one indexed query picks up 600
consecutive rows, the block is filtered by the chosen categories and shuffled in memory, and every
block is used before any is revisited. Estuary's font names are checked against the real set in
the test, because a name it does not have silently falls back to a tiny default.

Full documentation: **[docs/opentrivia.md](docs/opentrivia.md)**.

## DVD Logo

![DVD Logo: the white logo bouncing across a black screen, landing exactly in a corner, then lining up another corner and veering away at the last second](release/gifs/dvd-logo.gif)

The classic waiting game. The white DVD logo — the picture in `dvd-asset/image.png`, trimmed and
rendered white-on-transparent by `tools/make_dvd_media.py` — drifts across a black screen and
bounces off the edges, changing colour when it lands a corner.

- **Corner tricks:** *Off*, *Hit the corner*, *Veer off at the last second*, or *Alternate* (the
  default: hit a corner, then fake the next one). A slider sets how often it tries (every 10
  seconds by default).
- **Logo:** size and speed, from a slow drift to a quick scoot.
- **Colours:** white, a new colour on every bounce (the classic), a new colour only at corner
  hits, a slow rainbow, or one fixed colour; the background is any colour too.

How the corner hits work: in a rectangle a bouncing diagonal is a straight line folded back into
the screen, so a corner is a lattice point of the unfolded plane. `aim()` turns the direction onto
one of those points by at most 12° at a bounce, where it reads as part of the bounce, and the logo
then really does land exactly in the corner, however many walls later. The fake-out uses the same
aim but starts a six-step swerve half a second before arrival: the logo gets within about 100 px
and then turns away. `bounce.py` has no Kodi imports, and `tests/test_dvdlogo.py` simulates whole
screens against it, including that a plain run never hits a corner and a fake-out never does
either.

```bash
python3 tools/make_dvd_media.py              # media, icon and fanart from dvd-asset/image.png
python3 tools/make_settings_dvdlogo.py       # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_dvdlogo_gif.py release/gifs/dvd-logo.gif   # demo frames from the same motion code
python3 tools/build_zip.py screensaver.dvdlogo
KODI_ADDON=screensaver.dvdlogo python3 tools/kodi.py install   # then select / run
python3 -m unittest tests.test_dvdlogo       # fold, aiming, fake-outs, settings and media
```

The logo moves as one Kodi slide animation per wall, so Python wakes only a few times a minute.
The window is shown with `show()` and a `System.ScreenSaverActive` loop rather than `doModal()`,
so it always exits, and `Dialog.Close` closes it without waiting for Kodi's main thread.

The DVD logo is a trademark of DVD Format/Logo Licensing Corporation; this is an unaffiliated fan
project.

## Tetris AI

![Tetris AI: the AI stacks tetrominoes edge to edge, clears rows, and plays around a clock made of blocks suspended above the floor](release/gifs/tetris.gif)

An AI plays Tetris across the whole screen, forever. The playfield is always 18 rows tall and
reaches all four edges; the *block size* setting sets how wide the blocks are in pixels. At the
default 96 pixels there are 20 columns of 96 × 60 pixels — exactly 16:9 — and smaller blocks fit
more, narrower columns, so a wide screen does not fill up with huge squares: 64 gives 30
near-square columns, the minimum 32 gives 60. All seven classic tetrominoes come from a seven-bag
randomizer, with the Guideline rotation counts (I, S and Z have two orientations, O one, T, J and
L four).

- **AI skill:** *Perfect*, *Expert*, *Skilled*, *Average* or *Beginner*. Perfect always takes the
  best placement under the El-Tetris heuristic (landing height, rows cleared, row and column
  transitions, holes and wells). The lower levels increasingly pick a runner-up instead, so the
  stack grows and the board tops out now and then — and clears itself and starts again.
- **Speed:** an overall slider from 25 % to 400 %. *Speed up as lines are cleared* shortens every
  step with each level, as on a real machine, and the starting level can begin higher.
- **Colours:** the *Classic* Guideline rainbow (cyan I, yellow O, purple T, green S, red Z, blue J,
  orange L), the muted *NES* palette, plus Neon, Pastel, Monochrome, Game Boy, Sunset, Ocean and
  Vaporwave, or seven colours of your own. The background is any colour too.
- **The clock:** on by default, drawn as text in the top-left panel or — *Clock style: Tetris
  blocks* — as HH:MM in a 3 × 5 block font, with seconds when the board has 27 columns for them.
  *Block clock position* leaves it resting on the floor or suspended three rows above it. Its
  digits are fixed cells: pieces collide with them and have to be placed around them, they never
  fall with the stack, and a row that clears leaves them exactly where they are. The digits are
  redrawn once a minute (every second with seconds on), as soon as no locked piece is in the way;
  a piece resting on a digit that vanishes falls into the gap it leaves. The clock can be any
  colour. If the clock is off, the game is plain Tetris.
- **Look:** block width from 32 to 96 pixels (60 down to 20 columns), the grid, the stats panel
  (score, lines, level and best), its opacity, the landing ghost and the next-piece preview can
  each be switched off.

The playfield is a bitmask per row (`board.py`), so collisions, landings in all four orientations
and full-row detection are integer operations, and the AI scores every legal placement of the
current piece in one pass (`ai.py`). `game.py` keeps the seven-bag, the score (100/300/500/800 ×
level), the level every ten lines and the best score; `clockface.py` turns a `struct_time` into
board cells. None of the engine modules import Kodi.

```bash
python3 tools/make_tetris_media.py           # blocks, a grid per column count, panels, icon, fanart
python3 tools/make_settings_tetris.py        # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_tetris_gif.py release/gifs/tetris.gif   # demo frames from the same engine
python3 tools/build_zip.py screensaver.tetris
KODI_ADDON=screensaver.tetris python3 tools/kodi.py install   # then select / run
python3 -m unittest tests.test_tetris        # engine, clock, settings, AI and media
```

Tetris is a trademark of The Tetris Company; this is an unaffiliated fan project.

## Tetris AI (OpenGL)

`screensaver.tetris.gl` is the same game drawn by the GPU instead of by Kodi image controls:
everything about the rules, the AI, the colours, the clock and the settings is the same, but the
piece does not jump cell to cell. It slides and falls at sub-pixel positions on eased curves, so
the motion is as smooth as the display, dropped pieces land exactly on the ghost, a line clear
flashes twice and collapses, and a piece resting on a clock digit that changes slides down into
the gap. Blocks are antialiased rounded tiles, so they look right at any block size and stay sharp
on a high-DPI screen.

It is a native add-on (C++ / OpenGL 2.1, OpenGL 3.2 core and OpenGL ES 2.0), so it is built per
platform. There are two Kodi add-ons for it:

- **Tetris AI (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Tetris AI (OpenGL, 32-bit Android)** — for 32-bit Android Kodi, which the Fire TV, many Google
  TV boxes and the Chromecast with Google TV use. Install this one on those devices; the 64-bit
  library cannot load in a 32-bit Kodi.

It has the same 25 settings as Tetris AI: the five skill levels, speed and progressive levels,
nine colour schemes or your own seven colours, the block size (96 pixels down to 32, so 20 to 60
columns), the grid, the score panel and its opacity, the ghost and next-piece preview, the
background colour, and the clock (text or blocks, 12/24 hour, seconds, on the floor or floating,
any colour). The engine is a C++ port of the Python one, so the AI behaves the same.

The source lives in the shared native project
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#tetris-ai-opengl), together with
Sand Clock (OpenGL), Liquid Clock, the Cellular Automata family and Physarum. The engine is
`src/tetris.*` (tested by `tests/test_tetris.cpp`), the renderer is `src/tetris_app.*`, and the
settings are generated from the Python add-on's table by `tools/make_settings_tetris_gl.py`.

```bash
cd screensaver.sandclock.gl
cmake -S . -B build && cmake --build build      # tetris_glfw test window (macOS also tetris_glfw_core)
./build/tetris_glfw --no-clock --shot out.ppm --shot-after 8
ctest --test-dir build -R tetris                # engine, rotations, AI, clock cells
```

See the [development guide](docs/development.md) for the macOS universal and Android build
commands, and the [deployment guide](docs/deployment.md) for packaging the libraries.

Tetris is a trademark of The Tetris Company; this is an unaffiliated fan project.

## Endless World (OpenGL)

![Endless World: a slow glide over hills, a lake and forests that are generated as they come into view, with rippling water and drifting clouds](release/gifs/endless-world.gif)

`screensaver.infworld.gl` flies a camera slowly over an endless, procedurally generated landscape
drawn with OpenGL. Mountains, green hills, sandy beaches, lakes and seas, pine and broadleaf
forests, and a sky with drifting clouds: nothing is loaded from disk except the textures, because
the height of every hill and the position of every tree come from the seed when a chunk comes into
view. The world is drawn in five levels of detail around the camera, so it never ends and the near
ground stays detailed. The flight can glide, circle or drift; the seed, render distance, detail,
tree density, height and speed are all settings, and Automatic resolution plus adaptive quality
keep a slow box smooth.

It is a native add-on (C++ / OpenGL 2.1, 3.2 core and OpenGL ES 2.0), with two Kodi add-ons:

- **Endless World (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Endless World (OpenGL, 32-bit Android)** — for 32-bit Android Kodi, which many Google TV boxes
  and the Chromecast with Google TV use. The 64-bit library cannot load there.

It is a port of [infworld](https://github.com/NULLPTR-ERROR/infworld) by Jeremy Li "Nullptr Error"
(MIT); the textures are from its assets (CC-BY-SA 3.0). The world model is a C++ port
(`src/infworld.*`, tested by `tests/test_infworld.cpp`), the renderer is `src/infworld_app.*`, and
the settings come from `tools/make_settings_infworld.py`. The code lives in its own project,
[screensaver.infworld.gl](screensaver.infworld.gl/README.md).

```bash
cd screensaver.infworld.gl
cmake -S . -B build && cmake --build build      # infworld_glfw test window (macOS also infworld_glfw_core)
./build/infworld_glfw_core --assets resources/textures --seed 2 --shot out.ppm --shot-after 8
ctest --test-dir build                          # noise, chunks, LOD rings, tree placement
python3 ../tools/make_infworld_media.py /tmp/iw-fanart.ppm /tmp/iw-icon.ppm   # icon + fanart from two harness shots
```

The add-on is MIT licensed for the code and CC-BY-SA 3.0 for the textures; the credits are in
`LICENSE.txt` and `resources/textures/credits.txt`.

## Growing Plant (OpenGL)

`screensaver.plant.gl` grows a single procedural plant from a seed, sways it in the wind and then
holds while the camera moves around it. Each cycle is a new plant from the TwoOL plant / L-system
core: a tree, bush, fern, fan-leaf plant, or a glowing 2D L-system pattern. Six hand-tuned skies
range from dawn to night to an aurora, plus a flat no-background option with no sky pass at all.

- **Growth is on the GPU:** the plant is one static mesh whose vertices know their birth time, so
  the stem slides out of its parent branch and leaves open without rebuilding anything.
- **Settings:** plant type (or Automatic), seed, leaf density, growth time, hold time, camera
  movement (orbit, sway, spiral, crane, still), camera speed, framing, background, ground and
  contact shadow, drifting pollen, detail (Low / Normal / High) and dimming.
- **Weak boxes:** Detail Low, Background None and pollen off is the lightest configuration. The
  32-bit Android build defaults to Low detail.

It is a native add-on (C++ / OpenGL 2.1, 3.2 core and OpenGL ES 2.0), with two Kodi add-ons:

- **Growing Plant (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Growing Plant (OpenGL, 32-bit Android)** — for 32-bit Android Kodi, as on Fire TV and many
  Google TV boxes.

The code and build notes are in [screensaver.plant.gl/README.md](screensaver.plant.gl/README.md).
That README also explains the rendering technology: Kodi's native screensaver API draws with
**OpenGL, not WebGL** — a Kodi binary add-on is a compiled shared library, and there is no browser
engine or WebGL context inside Kodi.

```bash
cd screensaver.plant.gl
cmake -S . -B build -DPLANT_HARNESS=OFF && cmake --build build && ctest --test-dir build
cmake -S . -B build && cmake --build build      # harness: plant_glfw (macOS also plant_glfw_core)
./build/plant_glfw --preset 1 --background 1 --motion 1 --seed 42
./build/plant_glfw_core --preset 1 --background 1 --motion 1 --seed 42   # what Kodi uses on macOS
python3 ../tools/make_settings_plant_gl.py      # settings (add the .armv7 id, name and `low` for the 32-bit build)
```

## Particle Life (OpenGL)

`screensaver.particlelife.gl` is a native port of Particle Life: particles of two to eight species
attract or repel each other according to a small square matrix of pair forces, and out of those
simple rules come cells, worms, membranes, orbiting rings and drifting colonies. There is no
collision detection and nothing scripted; the patterns are what the rules do.

![Particle Life: thousands of glowing particles gathering into multi-coloured clusters and threads](screensaver.particlelife.gl/fanart.jpg)

- **Rules:** ten presets reproduce the best matrices from the original Particle Life demo (DNA,
  Worm, Waves, Soap, Photon, Ladybug, Flower, Cells, Vacuum, Y), including each model's 4 x 4
  table of pair radii. Type a matrix of your own, or let it invent a completely random one; "when
  it starts over" can keep the rules, pick new ones, or also change the colours and layout. A seed
  makes a run repeatable.
- **The same physics as the original:** every neighbour inside its pair's radius pulls or pushes
  with a constant force (the original's `dx / distance` law, with no invented repulsion core), and
  each species is updated once per other species, in place, with the viscosity applied on every
  pass. That sequential update is why the original keeps churning for minutes instead of settling
  into a still cluster.
- **Built for weak boxes and high-end alike:** a uniform neighbour grid (counting sort, rebuilt
  each pass) makes a step cost the particles plus the pairs inside the radius, not every possible
  pair. Positions are interpolated between fixed simulation steps, so motion is smooth even at 30
  steps a second, and the scene is drawn into a capped offscreen target that fades itself for soft
  trails, then scaled up once with a hue-preserving tone map. Everything from 256 particles at
  180p to 32,768 at full resolution is a setting; the 32-bit build starts at 2,048 particles, a
  7% mean radius and a 720p target.
- **An automatic camera:** optionally let the view slowly pan across the particle field, or pan
  and zoom in and out, or zoom around the middle. The move is a slow, non-repeating drift over
  the torus — no input needed — with its own zoom and speed settings. The camera only changes
  what is drawn, never the simulation.
- **Look:** eight palettes, colour by species, speed or a shimmer, particle size, glow, trails,
  background and dimming, plus six starting arrangements. Mean radius, force, viscosity
  (damping), wrap-around (torus or bounce), simulation speed, restart and rule-evolution intervals
  are all settable.
- **Testing:** a GLFW harness draws the same scene with every option as a flag, with `--selftest`,
  a benchmark and a headless `--simulate` mode; `ctest` checks the grid forces against a brute-force
  calculation, interpolation at the wrap edges, parsing and the preset tables.

It is a native add-on (C++ / OpenGL 3.2 core and OpenGL ES 2.0), with two Kodi add-ons:

- **Particle Life (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Particle Life (OpenGL, 32-bit Android)** — for 32-bit Android Kodi, as on Fire TV and many
  Google TV boxes.

The code lives in [screensaver.sandclock.gl](screensaver.sandclock.gl/README.md), which also holds
Sand Clock, Liquid Clock, the Cellular Automata family, Physarum and Tetris AI (OpenGL). Particle
Life was created by Hunar Ahmad ([life_code](https://github.com/hunar4321/life_code), MIT); this is
an independent native port, and the ten preset matrices come from that project.

```bash
cd screensaver.sandclock.gl
cmake -S . -B build && cmake --build build && ctest --test-dir build
./build/particle_life_glfw --preset 1 --particles 5 --seed 42
./build/particle_life_glfw --random --species 8 --shot /tmp/pl.ppm --shot-after 6
python3 ../tools/make_settings_particle_life.py   # settings; `screensaver.particlelife.gl.armv7 '…' low` for the lighter 32-bit defaults
python3 ../tools/make_particle_life_media.py /tmp/pl-fanart.ppm /tmp/pl-icon.ppm   # icon + fanart from harness shots
```

A copy of the original project, Hunar Ahmad's `life_code` (MIT: the openFrameworks app, the 2D and
3D JavaScript demos and the Python version), is kept in `particle-life-main/` for reference.

## Particle Life v2 (OpenGL)

`screensaver.particlelife_v2` is a second, self-contained Particle Life port: the physics of the
original openFrameworks app with the GUI panel replaced by Kodi settings. Colours of particles
attract or repel each other under a matrix of pair forces, and out of those rules come cells,
chains, membranes, orbiting clusters and drifting colonies. The matrix is replaced every 60 seconds
by default, so a run keeps changing.

![Particle Life v2: four colours of particles gathering into clusters and rings](screensaver.particlelife_v2/fanart.jpg)

- **Presets from the original:** the 19 models saved with the original app (Worm, Flower cell, DNA,
  Ladybug, Soap, Teleport, Waves and more; generated into `src/Presets.h` from
  `particle-life-main/particle_life/bin/interesting_models`) can be shown in order, shuffled, mixed 50/50 with random
  rules, or one of them on its own.
- **One to eight colours:** random rule sets use 1–8 colour groups (the original had four; the extras
  come from the JavaScript version), optionally a random count for each new set. Palettes: Classic,
  Neon, Pastel, Rainbow, or random hues that change with each rule set.
- **More randomness:** symmetric rules, "evolve" (every rule drifts a little, from the C++ app),
  "random exploration" (one rule flips at a time, from the JavaScript app), a random viscosity per
  rule set, and random pulses that blow the particles apart or pull them together.
- **The original's physics:** every group pair is updated per step, with viscosity and wall
  repulsion applied on each pair, plus the original's gravity slider. A uniform neighbour grid
  keeps a step cheap: 4,000 particles take about 2 ms on a desktop.
- **The look:** round, square or glowing (additive) particles, particle size, and motion trails
  (the original's motion blur) drawn through an off-screen buffer that fades each frame.

It ships as two Kodi add-ons, like the other native screensavers:

- **Particle Life v2 (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Particle Life v2 (OpenGL, 32-bit Android)** — for 32-bit Android Kodi, with lighter defaults
  (500 particles per colour at 30 steps a second).

The code and the build instructions are in
[screensaver.particlelife_v2](screensaver.particlelife_v2/README.md). Particle Life was created by
Hunar Ahmad ([life_code](https://github.com/hunar4321/life_code), MIT); this is an independent port
of the same simulation.

```bash
cd screensaver.particlelife_v2
cmake -S . -B build-uni -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_OSX_ARCHITECTURES="x86_64;arm64" \
  -DKODI_DEVKIT_INCLUDE=<xbmc>/xbmc/addons/kodi-dev-kit/include
cmake --build build-uni
```

## Lichen & Coral (OpenGL)

`screensaver.lichencoral` grows lichen and coral live on screen from published growth models.
Three scenes take turns, each with fresh random parameters:

![Lichen & Coral: a lichen-covered rock, reef ridges and a sea fan](screensaver.lichencoral/fanart.jpg)

- **Lichen on rock:** up to eight species grow by Open-DLA (Desbenoit et al. 2004). Biomass
  particles stick with probability `P = E·A`, where `E = min(light, indirect light, moisture)`
  and `A = α + (1−α)·exp(−σ(n−τ)²)`. Each colony's radius follows `dR/dt = v·R/(R+r0)` (Hill
  1981; Seminara et al. 2018). New colonies arrive at a rate set by Jettestuen et al.'s 2D
  coverage-time law, so the rock fills in about one scene length. Some species die back into rings.
- **Reef ridges:** a Mistr & Bercovici (2003)-style reef and nutrient field, with autocatalytic
  calcification, a current and erosion. Spur-and-groove ridges, labyrinths and spots form and creep
  upstream, and storms break up patches now and then.
- **Coral colony (3D):** staghorn, bushy, table and sea-fan forms use the polyp-oriented model of
  Merks et al. (2004): nutrient uptake shaded by the skeleton above, a Michaelis–Menten growth
  step, budding past a spacing limit and death when crowded. The massive boulder grows by Laplacian
  DLA (Merks et al. 2003).

Lichen and reef are shown from straight above or as a lit 3D surface under a drifting camera; the
coral is drawn as shaded sphere sprites with a circling camera. Settings choose the scenes, scene
length, view, natural or vivid colours, lichen species and form, reef current and storms, coral
form and colonies, and detail (the 32-bit build defaults to Low).

The code, the models' parameters and the build notes are in
[screensaver.lichencoral/README.md](screensaver.lichencoral/README.md).

```bash
python3 tools/make_settings_lichencoral.py   # settings; add `screensaver.lichencoral.armv7 '…' low` for the 32-bit build
cd screensaver.lichencoral
c++ -O2 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/sim_test && /tmp/sim_test
./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## Space Crab (OpenGL)

`screensaver.spacecrab` floats an animated crab, or up to twelve, in empty space. The crab is a
rigged, textured and normal-mapped model playing its walk cycle on a loop, legs scuttling through
nothing, skinned on the graphics card.

![Space Crab: a crab floating among the stars](screensaver.spacecrab/fanart.jpg)

- **Crab:** number of crabs; animation speed; a steady walk, a walk that speeds up, rests and
  sometimes reverses, or back and forth; floating in place, wandering around the screen or
  scuttling sideways across space; gentle sway, slow turning or tumbling head over heels; bob.
- **Camera:** zoom (25 to 400 %), a slow push in and out, orbit speed and direction, height,
  lens (wide, normal, telephoto) and a gentle handheld drift.
- **Space:** black, deep blue or nebula background; stars (density; still, drifting or rushing
  past at warp speed); warm, cool, rim or colour-cycling light. Detail Low halves the textures
  and drops the normal map (the 32-bit build defaults to Low).

Crab model: "Animated Crab rigged FREE" by TwilightFox on Sketchfab, Sketchfab Standard licence.

The code and build notes are in [screensaver.spacecrab/README.md](screensaver.spacecrab/README.md).

```bash
python3 tools/make_settings_spacecrab.py    # settings; add `screensaver.spacecrab.armv7 '…' low` for the 32-bit build
python3 tools/make_crab_model.py crab.glb   # bake the glTF into resources/model/ (both add-ons)
cd screensaver.spacecrab && ./build_all.sh  # macOS dylib + Android arm64/armv7 libraries
```

## Dancing Boids (OpenGL)

`screensaver.dancingboids` is a native take on [Dancing Boids](https://github.com/netlight/dancing-boids),
Netlight's macOS screensaver: thousands of birds following Craig Reynolds' three rules (keep
apart, fly the way your neighbours fly, stay with the group) pour, split, swirl and join again.
A slowly wandering point leads the flock in loops, a hawk dives through it, and every 90 seconds
the flock fades out and a new one, with a slightly different temperament, fades in.

![Dancing Boids: flocks of glowing darts coloured by heading](screensaver.dancingboids/fanart.jpg)

- **Flock:** 100 to 10,000 boids; up to four flocks that keep to their own kind; speed; vision;
  separation, alignment and cohesion strength; turn at the edges or wrap around; the wandering
  lead; up to four hawks; how often a new flock starts and whether its behaviour varies.
- **Look:** the original's blue triangles, one colour per flock, rainbow by heading, colour by
  speed or random colours; triangles, slim darts or dots; size, glow, motion trails, dim; or dark
  starlings against a dusk sky.
- **Performance:** steps per second, simulation threads (automatic: one per core, up to 4) and
  how many neighbours each boid listens to.

Built the same way as Particle Life v2: a uniform grid rebuilt every step by counting sort, with
the boid data itself permuted into cell order; a synchronous update split over worker threads
(bit-identical to one thread); no square root in the neighbour loop; a cap on neighbours per
boid; the whole flock streamed as one vertex buffer and drawn with one call. Measured per step:
3,000 boids 1.0 ms on an Apple Silicon Mac in Kodi; 1,500 boids (the 32-bit default) 2.1 ms in
Kodi on a Fire TV Stick 4K Max. Kodi's log gets one line with the step time and frame rate 20 s
after the screensaver starts. The code and build notes are in
[screensaver.dancingboids/README.md](screensaver.dancingboids/README.md).

```bash
c++ -O2 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/boids_test -pthread && /tmp/boids_test
python3 tools/make_settings_dancingboids.py   # settings for both add-ons
cd screensaver.dancingboids && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## Physarum v2 (OpenGL)

`screensaver.physarum_v2` is the Physarum slime mould (Jeff Jones's agent model) rebuilt to run on
the CPU, so it stays smooth on 32-bit TV sticks whose GPUs struggle with the GPU Physarum add-ons
(float render targets, vertex texture fetch, a dozen passes a step). The GPU only gets one small
8-bit texture per step and draws one quad.

![Physarum v2: the fine web preset](screensaver.physarum_v2/fanart.jpg)

- **Behaviour:** the eleven Physarum presets, a different one at every restart, or Custom; up to
  three species that avoid each other; pattern scale; six starting patterns; restart timer.
- **Look:** palette, neon, fire or one colour; eight palettes, colour cycling, brightness,
  background, dim.
- **Performance:** 25 thousand to 1 million agents, trail map 320 x 180 to 1920 x 1080, speed
  (30/60/120 steps a second), simulation threads.

How it is made cheap (following Particle Life v2 and Dancing Boids): 16-bit fixed-point trail with
species interleaved; 16.16 fixed-point positions and 32-bit angles; a ghost border around the
trail so a sensor read is `trail[cell + delta[heading]]` with no wrapping; branch-free turning;
agents processed in batches and counting-sorted by tile every 16 steps; an integer, NEON-vectorised
diffuse/decay pass that also writes the 8-bit picture; a worker pool on a driver thread of its
own, so Kodi's render thread never waits for a step. Measured in Kodi: 250,000 agents on 960 x 540
take 1.6 ms a step on an Apple Silicon Mac; 150,000 agents on 640 x 360 (the 32-bit default) take
6.1 ms a step on a Fire TV Stick 4K Max, at 60 steps and 60 frames a second. Kodi's log gets one
line with the step time and frame rate 20 s after the screensaver starts. The code and build notes
are in [screensaver.physarum_v2/README.md](screensaver.physarum_v2/README.md).

```bash
c++ -O3 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/physarum_test -pthread && /tmp/physarum_test
python3 tools/make_settings_physarum_v2.py   # settings for both add-ons
cd screensaver.physarum_v2 && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## Emergence (OpenGL)

`screensaver.emergence` puts three of the CPU simulations above into one world: the Physarum v2
slime mould, the Dancing Boids flock and Particle Life v2's colour cells. It rotates through seven
scenes, fading to black between them. Three show each simulation alone; four couple them through
the slime's trail map, which works as the shared chemistry:

![Emergence: the Ecosystem scene, particle cells feeding a slime network that guides the flock](screensaver.emergence/fanart.jpg)

| Scene | What happens |
|---|---|
| Slime mould | Physarum v2 alone: any of its eleven behaviours, sometimes two species, five starts |
| Murmuration | Dancing Boids alone, with the wandering lead point and a hawk |
| Particle life | Particle Life v2 alone: random rules (changing one rule at a time) or the original's saved models, with random pulses |
| Slime highways | Every bird lays scent as it flies; the slime grows along the flight paths, and the birds steer up its veins, so flock and network pull each other into rivers |
| Cell garden | The particle cells are food: every particle lays scent, and the slime forages a transport network between the cells (Physarum's food-source experiments, with food that walks) |
| Reef | The flock swims round the particle cells: the particles are splatted into a small blurred density map, the birds steer down its gradient, and the map glows softly behind the cells |
| Ecosystem | All three: the cells feed the slime, the slime's veins guide the flock, and the flock's scent feeds the slime |

- **Scenes:** all seven at random (never the same twice in a row), only the combinations, only the
  three alone, or one scene; a new scene every 1 to 30 minutes; how strongly the simulations feel
  each other.
- **Variety:** every scene draws a new slime behaviour and palette, flock temperament and particle
  rules. The combinations pick from the slime behaviours with veins thick enough to follow and the
  particle models that stay lively at a short reach; Reef uses the original's cell-forming models
  (Flower cell, Cells I-III) at 60 % of their reach.
- **Look:** slime palette, neon or fire, eight palettes or a different one each scene, colour
  cycling and brightness; one to four flocks, hawks, bird colour (blue alone and pale over the
  slime by default, or per flock, heading or silver), shape and size; particle rules, colour count,
  palette, size and glow; motion trails for the scenes without slime; dim.
- **Performance:** a detail level (Low for TV sticks, Medium, High) that sizes each simulation for
  the scene (a combination gives each a smaller share), speed (30/60/120 steps a second), threads.

It is built the way its parents are: the simulations run on the CPU on a driver thread of its own
with a worker pool, one step ahead of the picture, so Kodi's render thread never waits; scene
changes happen on that thread behind the fade. The GPU gets one 8-bit texture and one vertex
stream per step and draws one quad, the particles as points and the birds as triangles. The
couplings cost little: a deposit per particle or bird, and four byte reads per bird. The three
cores are copies with one hook each (`Deposit()` on the slime, a steering `Field` on the flock,
and a Particle Life step split over the pool, which the original runs on one thread). Measured in
Kodi at the Medium detail level on an Apple Silicon Mac: Ecosystem 3.9 ms a step, Reef 2.2-3.1 ms,
Slime mould 2.7 ms, Particle life 4.0 ms, Murmuration 1.2-1.4 ms. Kodi's log gets one line with
the step time and frame rate 20 s after the screensaver starts, and one line per scene. The code
and build notes are in [screensaver.emergence/README.md](screensaver.emergence/README.md).

```bash
c++ -O3 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/emergence_test -pthread && /tmp/emergence_test
python3 tools/make_settings_emergence.py   # settings for both add-ons
cd screensaver.emergence && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## Sand Clock v2 (OpenGL)

`screensaver.sandclock_v2` is the Sand Clock rebuilt around real particle physics, and with a
second clock in the same add-on whose digits melt. Both run on the CPU, built the way Dancing
Boids and Particle Life v2 are, so they stay smooth on 32-bit TV sticks.

![Sand Clock v2: the seconds crumble into the pile while new sand pours in](screensaver.sandclock_v2/fanart.jpg)

- **Sand:** every grain carries a velocity and a sub-cell position (fixed point), so it
  accelerates as it falls, scatters part of its fall sideways when it lands, rolls down slopes
  gaining speed, steps over 2:1 lips while it is still flowing and slides to a stop under
  friction. A poured heap settles at about 33 degrees and a collapsing block at about 42, as dry
  sand does (`tests/sim_test.cpp` measures both). A changed digit crumbles (from the bottom up, all
  at once, or grain by grain) and falls as a body; the new digit is poured in from the top of the
  screen, filling each column from the bottom, or builds up in place. A funnel under each
  character drains the pile back to the amount of sand it started with, draining where the sand
  over a hole stands highest, so heaps never reach the clock.
- **Liquid:** a FLIP fluid (particles on a MAC grid, after Matthias Muller's "Ten Minute
  Physics"). The digits are frozen particles and solid to the fluid; a changed digit thaws
  (dripping from the bottom, slumping, or running down from the top), clings and stretches as
  fresh melt sticks to what is left, and splashes into a pool that rocks gently; the new digit
  condenses once the old one has run out of its cells. Water, oil, syrup or honey; the standing
  digits can drip now and then.
- **Clock:** the nine Sand Clock fonts in regular or bold, seconds, 12-hour clock, size and
  position.
- **Colours:** a new palette colour for every change, a colour per digit, one colour or a slow
  rainbow; eight palettes, background, dim.
- **Performance:** grain size (180 to 360 rows), liquid detail (54 to 108 rows), threads.

How it is made cheap: the sand grid is one byte per cell (the palette index, which is the texture
the GPU gets, uploading only the rows that changed) plus an 8-byte motion record; 16 x 16 chunks
with an activity flag, so a settled pile costs nothing; 32-column strips updated in two passes on
worker threads (a grain moves at most 7 columns a step); hashed randomness, so four threads give
exactly the same grains as one. The liquid sorts its particles by cell every step, splats them to
the grid in bands of rows on the worker threads, solves pressure over a list of the fluid cells,
and draws its picture with a table-driven kernel in SIMD (NEON on the sticks), keeping the standing
digits in a picture of their own. The GPU draws one quad: the sand shader lights the top of the
pile and rounds the grains, the liquid shader cuts the surface out of the density and lights it
like a glossy liquid. Measured in Kodi on a Fire TV Stick 4K Max (32-bit, 3 threads): sand 2.0 ms
a step on 384 x 216, liquid 8.6 ms a step on 128 x 72, both at 60 steps and 60 frames a second;
on an Apple Silicon Mac the sand takes 0.3-0.4 ms a step in Kodi and the liquid about 2 ms in the
benchmark. Kodi's log gets one line with the step time and frame rate 20 s after the screensaver
starts. The code and build notes are in
[screensaver.sandclock_v2/README.md](screensaver.sandclock_v2/README.md).

```bash
c++ -O3 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/sandclock2_test -pthread && /tmp/sandclock2_test
python3 tools/make_sandclock_v2_fonts.py   # glyph masks (src/Glyphs.h) from the Sand Clock fonts
python3 tools/make_settings_sandclock_v2.py   # settings for both add-ons
cd screensaver.sandclock_v2 && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## Alien Life (OpenGL)

`screensaver.alienlife` is a small CPU take on [ALIEN](https://github.com/chrxh/alien), Christian
Heinemann's GPU artificial life simulator. Every creature is a body of glowing cells held together
by elastic connections and built cell by cell from its genome. Each cell has a type and a tiny
neural network, and signals travel from the last node of the genome towards node 0, one cell per
cycle, so a sensor at the tail steers the muscles in front of it. Energy never appears out of
nothing: a fixed budget circulates between an external pool, the energy particles that radiation
sources emit, and the creatures.

![Alien Life: grazers of every colour crowd a radiation source while red hunters roam](screensaver.alienlife/fanart.jpg)

- **Cells:** thirteen types. Sensors (look for food, prey or kin on a coarse density map and
  report how strong and in which direction, against the creature's front), muscles (push the body
  directly, bend their joint in a wave that runs down the body, or crawl by stretching their
  connection), generators (a heartbeat), digestors (raw energy needs them, as in ALIEN: a creature
  without one keeps a tenth of what it eats), attackers (steal energy from touching cells of other
  lineages), defenders (blunt attacks and injections), depots (store energy and give it back),
  injectors (write their genome into a foreign creature, whose next offspring is then of the
  injector's kind), reconnectors (grab prey, or rock, and let go), detonators (count down and blast
  everything nearby away, sometimes setting off others), memory cells (smooth or hold a signal),
  communicators (send a signal to, or receive it from, nearby creatures of their colour) and base
  cells. Bodies are worms, stiff ribbons of triangles, rings, flowers of six petals with a tail,
  filled hexagonal jellies (7 or 19 cells) and tadpoles (a hexagonal head and a swimming tail);
  a node can have a colour of its own.
- **Life:** a creature pays upkeep for every cell (muscles, attackers and injectors twice) and dies
  when its energy (and its depots) run out or it grows old; its cells grey, fall apart and release
  their energy as particles. A well-fed creature builds an offspring at its tail, cell by cell, and
  cuts it free with half its surplus and a copy of its genome that may have mutated: a network
  weight, a bend, a cell type or mode, a node colour, a node more or less, the body shape, now and
  then a new colour. Ten mutations found a new lineage. Static rocks block creatures and particles.
- **Worlds:** Grazers (every grazer design), Grazers and hunters (red predators that grab and bite
  among them), a Primordial soup of random genomes, and an Ecosystem of every design with hunters,
  puffers (detonators) and viruses (injectors); a different one each time or one of them; a new
  world every 20 minutes or never. World size (Small for TV sticks, Medium, Large), energy,
  mutation rate, number of radiation sources, rocks and muscle strength.
- **Look:** *Organic*, after ALIEN's renderer: the bodies (the triangles between connected cells,
  thick connections, and cells shaded as vesicles with a nucleus tinted by type) go into an
  off-screen layer that is blurred and turned into fused, translucent tissue by a metaball
  threshold, relief lighting from the density gradient, a membrane rim, crevice shading and a
  sheen; energy particles, the radiation sources' nebulae and the events (attack and injection
  beams, grabs, detonation flashes and shock waves, birth rings) glow on top; a two-level bloom and
  a soft shoulder finish it over a drifting nebula background. *Classic*: the glowing cells and
  lines of 1.0. The camera shows the whole world, tours the busiest places (default) or follows
  one creature after another. Colour by genome as ALIEN does, by cell type, by lineage or by
  energy; cell size; bloom; connections; energy particles; the sources' glow; events; motion
  trails; dim.
- **Performance:** picture resolution of the organic look (automatic = half on Android), speed
  (30/60/120 steps a second) and simulation threads.

Built the way Dancing Boids and Emergence are: cells live in fixed structure-of-arrays slots with a
free list; a contact grid is rebuilt every step by counting sort with the positions gathered into
cell order; the contact, connection, muscle and integration pass and the energy particle pass each
write only their own element, so they are split over a worker pool with results bit-identical to
one thread; everything else (eating, attacks, building, death, emission) is a short serial pass;
creature logic runs once per 6-step cycle, staggered over the creatures; no square root in the
contact loop unless two cells touch. The world steps on a driver thread one step ahead of the
picture, and builds the vertex streams for the camera's view (body triangles and connection
quads, cell sprites, particle glows, effect quads), so only what is on screen is drawn. Measured in
Kodi 1.0: 0.9-1.0 ms a step at the Medium size on an Apple Silicon Mac (118 frames a second);
2.0 with the organic look on the same Mac: 115 frames a second; 2.0 was not yet measured on a
stick (it draws the organic look at half resolution there; Classic is the fallback); 2.2 ms a step at the Small size on a Fire TV Stick 4K Max (32-bit, 3
threads, 60 steps and 60 frames a second), where the benchmark alone takes 1.0-1.1 ms a step with
1,500-1,750 cells. Kodi's log gets one line with the step time and frame rate 20 s after the
screensaver starts. The code and build notes are in
[screensaver.alienlife/README.md](screensaver.alienlife/README.md).

```bash
c++ -O3 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/alien_test -pthread && /tmp/alien_test
python3 tools/make_settings_alienlife.py   # settings for both add-ons
cd screensaver.alienlife && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## EvolveLife (OpenGL)

`screensaver.evolvelife` is an aquarium for evolution, built from a written specification
(`EvolveLife.md`, since removed from the repository; it is in the git history). The code and build
notes are in [screensaver.evolvelife/README.md](screensaver.evolvelife/README.md). A population of soft, luminous creatures tries a goal; the first
generations flail and topple, and within minutes the bodies and the way they move visibly improve.
Every run starts from a new random seed with random creatures and random goals, and nothing is
saved, so no two sessions end up in the same place.

![EvolveLife: evolved creatures on their course, with the goal, the ticker and the champion's live brain](screensaver.evolvelife/fanart.jpg)

- **Bodies** grow from a genome after Karl Sims: a graph of parts whose edges hang a child segment
  off one end of its parent, with repeat counts (chains, tails), mirrored twins (front and back
  legs) and bounded recursion. Mutation adds, removes, duplicates and reattaches parts, changes
  symmetry and grows fins; every offspring is repaired, re-rolled if degenerate, and never
  crashes or explodes (200,000 fuzzed offspring, 0 invalid).
- **Brains** are evolved with NEAT (innovation numbers, crossover, speciation, recurrent links)
  behind a fixed interface: 16 joint slots, 8 foot contacts, body sense, the direction to the goal
  and two clocks for rhythm. Body and brain are inherited together. No gait is written anywhere.
- **Goals:** travel far, reach a beacon, climb a hill to a beacon, cross a chasm, jump as high as
  possible (with no air, so only the push off the ground counts), glide from a cliff, run the
  hurdles, fly as high as possible (thick air: flapping fins lift; scored on height held over
  time, so a hop scores little), each on its own seeded terrain with its own
  gravity, friction and wind. A goal lasts 8 to 40 generations (or until progress stalls) and the
  population carries over. Anti-exploit rules: progress counts along the goal's axis only, glitch
  speeds and solver blow-ups score zero, jittering joints are penalised, motors weaken when the
  energy budget runs out.
- **The stage** replays each finished generation live: the champion, the best of the rest and a
  random sample run their exact evaluated trial in one world (they never collide), and a camera
  Director eases between a reveal of the goal, wide shots and the leader; at the end the winners
  brighten and the rest fade.
- **The show:** goal and world, the event ticker (records, species born and extinct, fins
  appearing, milestones, exploits caught), live best/mean sparklines, the champion's brain firing
  as it moves, and a rotating card: champion profile, goal briefing, run totals, fitness history,
  species over time, brain growth, family tree, then and now (with a ghost of an early champion on
  the course), milestones, hall of fame, commentary, facts, species map. Off, Light, Rich (the
  default) or Full; panels drift and swap sides every ten minutes against burn-in.
- **Smooth** (Performance profile or Visual quality) is for the weakest boxes: four creatures on
  stage, one background layer, no motes or fog, the scene drawn at half resolution and scaled up
  (the HUD and text stay sharp), no dithering, and one evaluation thread.
- **Settings:** performance profile, population, evolution speed (generations per round), goal,
  goal change, complexity, mutation, immigrants, gravity; quality, camera, information level,
  brain view, ticker, names, palette (warm dusk, cool night, neon, mono), motes, brightness cap,
  text size; each info card; Kodi log detail, threads and a fixed seed.

The spec names Box2D and MultiNEAT; this build has neither, so it stays dependency-free and light
enough for 32-bit TV sticks, the way Dancing Boids, Emergence and Alien Life are. A creature is at
most 17 point masses and 16 rods stepped by a position-based solver whose joint motors conserve
momentum (a creature only moves by pushing on the ground or the air): about 2 us a step. Each
generation is evaluated headless over low-priority worker threads, handed out one creature at a
time, bit-identical to one thread, and the stage's live replay matches the evaluation exactly.
The evolver never runs more than a few generations ahead of the stage; the stage and HUD are
built on a driver thread one step ahead of Render(), and the GPU gets three draw calls a frame
(one shader for every shape, one for text) from a baked Inter atlas. An adaptive governor shows
fewer creatures if a stage tick gets expensive. Measured on an Apple Silicon Mac: a generation
takes 21 ms (Low, 32 creatures), 44 ms (Balanced, 60) and 190 ms (High, 120 creatures, 2 trials
each) on 3 threads; the stage costs well under a millisecond a tick. Not yet measured on a Fire
TV stick. Kodi's log gets a line per generation (Summary) and the stage cost 20 s after start.

```bash
c++ -O3 -std=c++17 -Isrc tests/sim_test.cpp -o /tmp/evolve_test -pthread && /tmp/evolve_test
python3 tools/make_settings_evolvelife.py   # settings for both add-ons
python3 tools/make_evolvelife_font.py       # bake Inter SemiBold into src/Font.h (run-length-coded atlas, no font files at run time)
cd screensaver.evolvelife && ./build_all.sh   # macOS dylib + Android arm64/armv7 libraries
```

## AI Arcade (OpenGL)

`screensaver.aiarcade` picks a NES ROM from a folder, teaches itself to play it with no human
input, and shows the result. Give it ROMs, watch it. Built from the specification in
[docs/aiarcade-spec.md](docs/aiarcade-spec.md).

![AI Arcade](screensaver.aiarcade/fanart.jpg)

- **ROMs:** `.nes` (iNES) files in the add-on's own `roms/` folder (packaged with it; sub-folders
  too), plus an optional folder from the settings, which may be a Kodi network source. A library
  of 98 NES games ships in `roms/` in both builds (macOS/64-bit and 32-bit Android), so installing
  from the repository brings the games with it; add more of your own there. A ROM's id is the SHA-1 of its PRG and CHR
  data, so header edits do not lose its progress. A ROM Nestopia cannot run is marked bad and
  skipped. Each activation picks one ROM, never one of the last three played, weighted toward
  the least trained; optionally it switches every N minutes.
- **Finding gameplay:** from power-on it presses Start and buttons, and every 2 seconds probes
  whether the game reacts: 60 frames of nothing against 60 frames of Right+A, from the same
  savestate. Three reacting probes in a row mean gameplay; that state is `start.state`. (Start is
  not pressed while probes look live, since it would pause the game.)
- **Exploring (Go-Explore):** an archive of up to 1500 savestates, one per screen "cell" (the frame
  shrunk to 11 x 8 grey, 8 levels). It restores a cell, plays random button motifs, and keeps every
  new cell it reaches, with its RAM and its depth (motifs from the start).
- **Learning objectives:** with no game knowledge it finds what "progress" is: RAM bytes (and
  16-bit pairs) that react to input in a counterfactual test, are not clocks or constants, and rise
  with archive depth (Spearman rho >= 0.30). The top 8 make a Value from 0 to 1. On Contra the top
  one is the 16-bit pair at $0064/$0065; on Castlevania $0076 and $002F/$002E. If nothing
  qualifies, it falls back to novelty and the HUD says so. A death is a sudden jump of RAM back
  toward the start while Value falls.
- **Evolving (NEAT):** networks see a 16 x 15 grey screen, the objective bytes and their last
  action, decide every 4th frame, and press A, B, Select, Start and the d-pad. Fitness rewards the
  best and final Value and new cells. Half the generations start deeper in the game. Objectives
  are re-learned every 20 generations, or sooner as the archive gets deeper.
- **On screen:** the champion plays from the start in real time (exactly the run it was scored
  on), looping on death; before there is a champion it shows exploration. The HUD shows the ROM,
  phase, generation, best fitness, species, archive size and training time, and a graph of best
  and average fitness over the last 100 generations.
- **Saved per ROM** in `userdata/addon_data/screensaver.aiarcade/<rom id>/` (`meta.json`,
  `start.state`, `archive.bin`, `objectives.json`, `neat.bin`, `champion.bin`), written to a
  temporary file and renamed, every 5 minutes, on a new champion and on stop. A missing or corrupt
  file only restarts that stage.
- **Settings:** ROM folder, sub-folders, switch ROM every N minutes, HUD; training threads (default
  1), CPU cap per thread (default 60% of a core), population (default 100); and a switch that
  resets the learning of every ROM at the next start.

Nestopia (GPL-2.0-or-later) is compiled in through its class-based API, so the display and each
training thread run their own emulator; two instances on two threads are bit-identical to one.
That makes this add-on GPL-2.0-or-later. On an Apple Silicon Mac one emulator runs 1,100 to 2,500
frames a second; a generation of 100 genomes takes 10 to 50 s on 4 uncapped threads, or several
minutes at the default 1 thread at 60%. Expect hours before a game shows clear progress;
side-scrollers learn best, and puzzle, RPG and menu-heavy games will mostly look like exploration.
Stopping saves in about 0.1 s. Checked in the local Kodi on macOS; the Android builds (64-bit, and
`screensaver.aiarcade.armv7` for 32-bit Fire TV sticks) are not yet run on a device. Kodi's log gets the objectives, one line per generation and the save time.

The code and build notes are in [screensaver.aiarcade/README.md](screensaver.aiarcade/README.md).
The top-level `roms/` folder holds the source of the game library (`roms/nes/`, the same 98 games
as a folder and as `nes.zip`) and the original simplified spec, *Kodi AI Arcade Simplified Spec*,
of which `docs/aiarcade-spec.md` is the working copy.

```bash
cd screensaver.aiarcade
cmake -S . -B build-tools -DARCADE_KODI=OFF -DARCADE_TOOLS=ON && cmake --build build-tools -j8
build-tools/arcade_test game.nes /tmp/arcade-data 300 4 1.0   # the pipeline without Kodi
python3 ../tools/make_settings_aiarcade.py                    # settings for both add-ons
python3 ../tools/make_aiarcade_media.py                       # icon + fanart: pixel lettering, a network wired to a pad, CRT glow
./build_all.sh                                                # macOS dylib + Android arm64/armv7 libraries
```

## ScreenMazer (OpenGL)

`screensaver.screenmazer` is a port of [ScreenMazer](https://github.com/dado3212/ScreenMazer), Alex
Beals' macOS screensaver that builds a maze and then solves it, over and over. A randomised
depth-first search carves the maze cell by cell across the screen, around a block that shows the
time the maze was made. When the maze is complete, the path from the entrance (bottom left) to the
exit (right edge) is traced in a second colour, then everything fades to black and a new maze
starts.

![ScreenMazer: a grey maze with the time carved into it and the white solution path](screensaver.screenmazer/fanart.jpg)

- **The original's settings:** cell size (2–15), build time (30 s by default), solve time (10 s),
  solve on or off, path and solution colours, clock size (1–3) and a 12- or 24-hour clock.
- **Added for Kodi:** a wall colour, the clock centred instead of at a random spot, and the clock
  turned off. Cell sizes are measured on a 1080p screen and scaled, so the maze looks the same at
  720p, 1080p and 4K.
- **Rendering:** one texel per maze cell, updated on the CPU (only cells that are fading are
  touched) and drawn as a single nearest-filtered quad, so even the densest maze is cheap.

It ships as two Kodi add-ons, like the other native screensavers:

- **ScreenMazer (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **ScreenMazer (OpenGL, 32-bit Android)** — for 32-bit Android Kodi.

The code and the build instructions are in
[screensaver.screenmazer](screensaver.screenmazer/README.md). The original Swift source was
kept in `ScreenMazer-master/` while porting and has since been removed (it is in the git history
and at the upstream repository).

```bash
cd screensaver.screenmazer
c++ -O2 -std=c++17 -Isrc tests/maze_test.cpp -o /tmp/maze_test && /tmp/maze_test
```

## Sand Clock (OpenGL)

`screensaver.sandclock.gl` is the GPU version of Sand Clock. Every second (or minute) the digits
that change break into thousands of grains that fall, slide into a heap and sink slowly through
the floor. The sand is simulated in native code and drawn in one GPU pass, so it can use far
finer grains than the Python version at a smooth frame rate, even on small boxes. It has the same
settings as Sand Clock: nine fonts, palettes, night colours, grain size and look, gravity, crumble
speed, pile height, dimming and an OLED-friendly drift.

It is a native add-on (C++ / OpenGL 2.1, 3.2 core and OpenGL ES 2.0), with two Kodi add-ons:

- **Sand Clock (OpenGL)** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Sand Clock (OpenGL, 32-bit Android)** — for 32-bit Android Kodi.

The code lives in [screensaver.sandclock.gl](screensaver.sandclock.gl/README.md), which also
holds Liquid Clock, the Cellular Automata family, Physarum, Particle Life and Tetris AI (OpenGL).
Its settings are generated from the Python Sand Clock's own table by
`tools/make_settings_sandclock_gl.py`, so the two versions cannot drift apart.

```bash
python3 tools/make_settings_sandclock_gl.py   # add `screensaver.sandclock.gl.armv7 'Sand Clock (OpenGL, 32-bit Android)'` for the 32-bit build
cd screensaver.sandclock.gl
cmake -S . -B build && cmake --build build && ctest --test-dir build -R sand
./build/sandclock_glfw --fonts ../screensaver.sandclock/resources/media/fonts/fonts.json
```

## Vintage Radar

![Vintage Radar: a green phosphor scope with a sweeping beam, aircraft blips trailing echoes, a nearest-first contact list and a spotlight card of one aircraft's transponder data](release/gifs/vintage-radar.gif)

`screensaver.vintageradar` turns the idle TV into an old radar scope: a green (or amber,
ice-blue or white) phosphor disc with range rings, a compass rose, a sweeping beam and glowing
aircraft blips. It shows the aircraft actually overhead right now, live from
[adsb.lol](https://adsb.lol/) with the [OpenSky Network](https://opensky-network.org/) as a
fallback, centred on the place and range you choose. Contacts are dead-reckoned between feeds so
blips glide instead of jumping, and the last three sweep echoes stay on the glass. The right side
carries a nearest-first contact list and a spotlight card that rotates through every contact:
callsign, registration, type, squawk, category, altitude, speeds, headings, vertical rates,
navigation settings, position, signal quality and the fix source. Four phosphors, CRT scanlines
and vignette, dimming and a detail setting for slow boxes are included.

The companion **Vintage Radar** app (`script.vintageradar`, Kodi 20+) puts the same scope in a
window you can drive: click a blip, a label or a list row (or press Select) for a three-column
contact sheet with every field the transponder reports; Left and Right step the spotlight, Page Up
and Page Down turn the list, Menu opens the settings and Back leaves the scope. Both front-ends
run the same session from the shared library `script.module.vintageradar`, which Kodi installs
with them, and they share one settings table and one set of textures. The app's own notes are in
[script.vintageradar/README.md](script.vintageradar/README.md).

| Category | Settings |
|---|---|
| Location | Place name, **Find a place by name…** (Photon search, or `lat, lon`), latitude, longitude |
| Scope | Range (5–400 km), metric or aviation units, fetch interval, sweep time, on-ground contacts, minimum altitude |
| Contacts | Scope labels and what they show, sweep echoes, most contacts to track |
| Information panel | Show the list and spotlight card, how long each contact holds the spotlight, how long the list follows it |
| Look | Four phosphors, CRT scanlines and vignette, dimming, detail (Low / Normal / High) |

**Find a place by name** writes the coordinates to both add-ons (`script.vintageradar` searches,
so it must be installed). Aircraft data is volunteer-run and used as-is; it is not for navigation
or flight safety.

```bash
python3 tools/make_vintageradar_media.py     # radar art, panels, font atlases, icon, fanart (Pillow)
python3 tools/make_settings_vintageradar.py  # both settings.xml + strings.po + the library defaults
for a in script.module.vintageradar screensaver.vintageradar script.vintageradar; do python3 tools/build_zip.py $a; done
for a in script.module.vintageradar screensaver.vintageradar script.vintageradar; do KODI_ADDON=$a python3 tools/kodi.py install; done
python3 -m unittest tests.test_vintageradar # offline: geometry, parsing, model, formatting, settings, media
```

Notes from building it (Kodi 21.1, macOS): the window is built at run time from `ControlImage`
and invisible `ControlButton` controls, and every string is drawn into a PNG by a pure-Python
renderer (`fontdraw.py`, `pngcodec.py`) because a WindowXML skin cannot load an add-on's own
font. The sweep is one image control with a `rotate` animation, so Kodi animates it at display
rate and Python only updates positions twice a second. Both front-ends run the session on a worker
thread and read an event queue fed by `onAction`/`onClick`; the screensaver closes on any input
or when Kodi deactivates it. The typeface is Doto (SIL Open Font License 1.1), baked into the
atlases. adsb.lol data is ODbL.

Full documentation: **[docs/vintageradar.md](docs/vintageradar.md)**.

## Cellular Automata

`screensaver.automata.armv7` computes Conway's Life and other cellular automata entirely on the
GPU: the whole grid lives in a texture and one fragment shader pass makes one generation, so even
millions of cells run smoothly.

- **18 rules** — Conway's Life, HighLife, Day and Night, Seeds, Maze, Brian's Brain, Star Wars and
  more, including multi-state Generations rules — or type your own, such as `B36/S125` or
  `B2/S/C3`.
- **Grids** from 14 thousand cells up to 3840 × 2160 (8.3 million), at 1 to 960 generations per
  second or "Maximum". Starts include random soup, clusters, a mirrored kaleidoscope, an
  R-pentomino or acorn, four Gosper glider guns, or a swarm of gliders.
- **Looks:** age / position / time colouring, eight palettes, one colour or a rainbow, trails,
  glow, square / rounded / dot cells, random sparks and dimming.
- **A clock** can sit on top, burst into life at every change, be cut out of the cells, or be made
  of living cells. The camera can drift, zoom or fly, and the board can be shown as raised blocks,
  a landscape, a tunnel or a spinning globe.

This is a 32-bit Android build (`armeabi-v7a`), in `screensaver.automata.armv7`, for the devices
that run 32-bit Kodi. There is no macOS or 64-bit Android build of this add-on in the repository.

### Cellular Automata Lite

`screensaver.automata.lite.armv7` is the same GPU automata tuned for weak 32-bit Android devices.
The shaders are specialised at start with the selected rule, wrap, colour, clock, view and effect
compiled in, the wrapping arithmetic is cheaper, the scene is drawn at a capped resolution and
scaled up, and the clock is optional and off by default. It shares the rule, pattern and CPU
reference code with the full add-on. 32-bit Android only.

### Cellular Automata 3D

`screensaver.automata3d.armv7` takes the 2D automata into a cube: an N × N × N volume of voxels
running Life-like rules on all 26 neighbours, drawn by ray marching. It has no clock, nine presets,
an inside view and an endless cube. Because OpenGL ES 2.0 has no 3D textures, the volume lives in
a 2D RGBA8 atlas laid out as slices with a one-cell border, so the update shader reads fixed
offsets with no wrap arithmetic. 32-bit Android only.

All three live in the shared native project
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#cellular-automata), with GLFW test
windows (`automata_glfw`, `automata_lite_glfw`, `voxel_glfw`) whose `--selftest` compares the GPU
generations with a CPU reference. Their settings come from `tools/make_settings_automata.py`
(which also writes the C++ option tables, `src/automata_tables.hpp`, so the settings and the code
agree on what each option index means), `tools/make_settings_automata_lite.py` and
`tools/make_settings_voxel.py`.

## Liquid Clock

`screensaver.liquidclock.armv7` is a clock that melts. Every second (or minute) the digits that
change shimmer, then melt into stretched drops that run together into streams and fall into a pool
at the bottom of the screen. The pool is a conservative 1-D shallow-water simulation: it ripples
where the streams land, throws splash droplets and foam, and rocks from side to side now and then.
Every colour is a liquid of its own that never mixes with the others, so the pool settles into
unmixed coloured layers, the heavier colours underneath, and each stream keeps its colour all the
way down. It drains slowly through the floor so it never overflows.

Settings: nine fonts and weights, only the changing digits or the whole clock, melt speed,
droplet size, liquid looks (glossy, flat, glowing), gravity, sloshing, liquid level, eight
palettes or a custom colour or a slow rainbow, night colours, dimming and an OLED-friendly drift.
32-bit Android only. The code is in
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#liquid-clock); the settings come from
`tools/make_settings_liquidclock.py`.

## Physarum

![Physarum: pink and cyan slime trails weaving through black and growing into the clock digits, with food nodes linked like a rail map](release/gifs/physarum.gif)

`screensaver.physarum.armv7` simulates *Physarum polycephalum*, the slime mould, on the GPU after
Jeff Jones's agent model (Artificial Life, 2010) and Sage Jenson's Physarum art. Each agent senses
the trail ahead, ahead-left and ahead-right, turns towards the strongest scent, moves and leaves
its own trail, which spreads and fades; together they weave networks that branch, merge and keep
reorganising.

- **The clock** in the middle can be food the slime grows into, made of slime kept inside the
  digits, cut out of the network, or simply on top.
- **Eleven behaviours**, from Jones's transport network and Sage Jenson's fine web to worms,
  spots, comets, foam and long threads. It can wander through them or expose the sensor angle,
  turn, sensor distance, step, decay, diffusion and deposit directly.
- **Up to three species**, each following its own trail and avoiding the others, and from 16
  thousand to 8 million agents on a trail map of up to 3840 × 2160.
- **Starts and food:** everywhere, a disc, a ring, colonies, a big bang, the clock digits, or each
  species in its own third; scatter food that the network links like a rail map.
- **Looks:** density, species, fire, neon, ink on paper, one colour, a drifting rainbow or plasma,
  with glow, vignette or CRT, and relief / landscape / tunnel / globe views.

32-bit Android only. The code is in
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#physarum); the settings come from
`tools/make_settings_physarum.py`.

### Physarum Lite

`screensaver.physarum.lite.armv7` is the slime mould tuned for low-resource devices. Every timer
is gone: the simulation never restarts on a schedule and the behaviour never wanders on its own.
What is left is the four-pass agent model and the draw pass, running continuously, plus an
optional clock in the middle. The clock is off by default, and while it is off nothing about it
runs: no font, no clock texture, no mask sampler in the update shader. The defaults are light (16
thousand agents, a 480 × 270 trail, no glow, no screen effect, no clock), and the simulation is
locked to the display instead of a clock.

32-bit Android only. The code is in
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#physarum-lite); the settings come
from `tools/make_settings_physarum_lite.py`.

## Physarum Visualisation

`visualization.physarum.lite` is Physarum Lite as a **music visualisation**: the same GPU slime
mould, with no clock and no timers, driven by whatever Kodi is playing. An analyser in the add-on
reads Kodi's samples and measures the overall level, five bands (bass, low, mid, treble, air), a
beat and a 32-band spectrum, with automatic gain so quiet tracks still move the picture. Loud
passages make the agents travel further, bass thickens the trails and slows their fade, and a beat
jolts the agents, pulses the zoom and sends a ring across the screen that drags the network with
it; the palette drifts with the music. The spectrum is drawn as bars along the bottom by default,
and can also be a ring around the edge or hidden. One Reactivity slider sets how much the music
does — at 0 it is exactly the Physarum Lite screensaver running still — and each reaction (speed,
trails, beat, colour) can be switched off on its own.

It is a native add-on (C++ / OpenGL 2.1, 3.2 core and OpenGL ES 2.0), with two Kodi add-ons:

- **Physarum Visualisation** — macOS (universal, Intel and Apple Silicon) and 64-bit Android.
- **Physarum Visualisation (32-bit Android)** — for 32-bit Android Kodi.

Pick it under **Settings → Player → Music → Visualisation** (or from the music OSD) while a song
plays; Kodi starts and stops it with each track. It is not a screensaver, so `tools/kodi.py
select` does not apply. The code is in
[screensaver.sandclock.gl](screensaver.sandclock.gl/README.md#physarum-visualisation); the
settings come from `tools/make_settings_physarum_audio.py`.

```bash
cd screensaver.sandclock.gl
cmake -S . -B build && cmake --build build      # physarum_audio_glfw test window
./build/physarum_audio_glfw --selftest          # analyser + a rendered synthetic track
./build/physarum_audio_glfw --spectrum 2 --shot out.ppm --shot-after 20
KODI_ADDON=visualization.physarum.lite python3 ../tools/kodi.py install
```

## Screensaver Switcher

![Screensaver Switcher](release/gifs/word-clock.gif)

`service.screensaver.switcher` picks a different screensaver for different times of day. For
example: Math Clock in the morning, God's World Map during the day, and Black at night.

- **Time windows:** set up to twelve, each with a start time, an end time and a screensaver
  chosen from the ones you have installed. A default covers the rest of the day.
- **Alternating:** a window can switch between two screensavers every 1–1440 minutes, counted
  from the window's start. Each window has its own interval; 0 uses the general one (30 minutes
  by default), so a fast lunchtime rotation and a slow evening one can coexist.
- **Flexible windows:** a window can cross midnight (22:00–06:00); start = end means all day; if
  two windows overlap, the lowest-numbered one wins.
- **Instant switching:** at each boundary it changes Kodi's `screensaver.mode`, and restarts a
  screensaver that is already running so the change shows within a second or two (*Restart a
  running screensaver*, on by default).
- **Manual choices stick:** a screensaver you pick by hand stays until the next window boundary.

Open **Programs → Screensaver Switcher** to see what is scheduled now, apply the schedule,
preview it or change the settings.

```bash
python3 tools/make_settings_switcher.py      # settings.xml + strings.po from resources/lib/config.py
python3 tools/build_zip.py service.screensaver.switcher
KODI_ADDON=service.screensaver.switcher python3 tools/kodi.py install   # then restart Kodi
python3 -m unittest tests.test_switcher
```

Kodi loads an add-on's strings only at start-up, so after a first install by symlink the settings
show blank labels until Kodi restarts.

Full documentation: **[docs/screensaver-switcher.md](docs/screensaver-switcher.md)**.

## Audioshelf

`plugin.audio.audioshelf` plays the audiobooks on an [Audiobookshelf](https://www.audiobookshelf.org/)
server. It lives under **Add-ons → Music add-ons** and opens on Continue Listening, Recently Added,
All Audiobooks (sorted by title, author or date added, paged), Series (in reading order), Authors,
Genres and Search, plus **Play a random book**. Every book shows its cover and its progress: a blue
percentage while in progress, greyed with a green "Finished" when done.

Renamed from `plugin.audio.audiobookshelf` (1.0–1.1.0) to avoid clashing with another add-on of
that id. If the old one is installed, uninstall it and install **Audioshelf**; you will need to
sign in again.

- **Sign in**: the first time it opens, **Sign in to your Audiobookshelf server…** asks for the
  server address, your username and your password, one box at a time. The add-on keeps the
  server's access and refresh tokens and renews them itself, so you sign in once. An API key still
  works (**Sign in with → API key** in the settings), and an install that already has a key keeps
  using it until a username is entered. Nothing about the server is built in. With several
  audiobook libraries, **Choose library…** picks one.
- **Random**: **Play a random book** picks one you haven't finished, and each genre starts with
  **Play a random *genre* book**. The server does the shuffling; an in-progress pick resumes.
- **Playback** uses Kodi's own player on the book's original files (no transcoding). A book's page
  offers Resume (with the time left), Play from start, Chapters and About this book. A finished
  book starts again from the beginning rather than from an old position.
- **Progress** goes back to Audiobookshelf through a playback session, the same way the official
  apps do it: every 30 s while playing (configurable), on pause, and on stop, from a small
  background service. If the server has forgotten the session it opens a new one or writes the
  position directly; if it can't be reached, the position is kept on the device and sent later.
  Nothing is reported until playback has actually reached the point it was asked to start from, so
  a failed seek can't wind your position back to the start of a file.
- **Skip back / forward** by your own steps (15 s / 30 s by default) with
  `RunPlugin(plugin://plugin.audio.audioshelf/?action=skip&dir=back)` (or `dir=forward`) in a
  keymap; these work across a book's files. Kodi's own seek steps work too.

```bash
python3 tools/make_settings_audioshelf.py   # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_audioshelf_media.py      # icon.png, fanart.jpg (Pillow)
python3 tools/build_zip.py plugin.audio.audioshelf
KODI_ADDON=plugin.audio.audioshelf python3 tools/kodi.py install   # then open it: Sign in to your server…
python3 -m unittest tests.test_audioshelf   # offline; LIVE=1 ABS_URL=… ABS_KEY=… adds read-only server checks
```

Full documentation: **[docs/audioshelf.md](docs/audioshelf.md)**.

## Sheetcards

![Sheetcards: deck picker, flashcards, multiple choice, pause sheet and results](release/gifs/sheetcards.gif)

`script.sheetcards` (an app under **Add-ons → Program add-ons**) and `screensaver.sheetcards`:
flashcards from any public Google Sheet. Column A is the question, column B the answer, and every
tab is a deck. Share the sheet as "Anyone with the link can view", then paste its ID or link in the
settings. You need no Google login or API key. Both add-ons use the shared library
`script.module.sheetcards`, which Kodi installs with them. Requires Kodi 20 or later.

- **Modes**: Flashcard (question, then the card flips), Multiple choice (3 or 4 options) and
  Mixed. Wrong options come from other cards' answers of the same kind (number, year, date, word,
  phrase, sentence) and similar length. A deck with too few different answers runs as flashcards.
  Direction can be Question → Answer, Answer → Question, or both.
- **The app**: a deck picker (multi-select, cards, due count and mastery per deck), study by
  remote, mouse or touch (number keys 1–4 answer directly, Back pauses, Info shows the card's
  stats), score and streaks, and results with the missed cards and **Review missed**. Spaced
  repetition uses Leitner boxes (1, 2, 4, 8 and 16 days). A missed card comes back 3–5 cards
  later. Order can be Smart, Shuffle, Sheet order or Hardest first.
- **The screensaver**: a question, a timer bar, then the answer, card after card from a shuffle
  bag. Any input exits at once. The card drifts ±24 px at each change, and it can show a clock and
  dim. By default it uses the app's sheet, decks and look.
- **Data**: cards load from the cache first and refresh in the background every 6 hours by
  default. If the network is down, the cached cards keep working. Tabs are found through the
  sheet's `htmlview` page, with an optional API key or a list of tab names as fallbacks.
- **Look**: Night, Day or Auto (by time), six accent colours or a custom one, optional custom
  background and card colours (the text colour follows for contrast), and a soft glow. All
  textures are white and tinted from window properties, so they look the same in every skin.

```bash
python3 tools/make_sheetcards_media.py     # textures, icons, fanart (Pillow)
python3 tools/make_sheetcards_skin.py      # the three WindowXML files
python3 tools/make_settings_sheetcards.py  # both settings.xml + strings.po from lib/sheetcards/config.py
python3 tools/build_zip.py script.module.sheetcards   # and script.sheetcards, screensaver.sheetcards
for a in script.module.sheetcards script.sheetcards screensaver.sheetcards; do KODI_ADDON=$a python3 tools/kodi.py install; done
python3 -m unittest tests.test_sheetcards  # offline: parsing, tabs, loader fallbacks, distractors, Leitner, theme
```

Notes from building it (Kodi 21.1, macOS): `$INFO[Window.Property(...)]` works in `textcolor`,
`selectedcolor` and texture `colordiffuse`, including inside list layouts, so one XML serves every
theme. A bare number in a `<label>` is read as a string ID, so the option badges use `$NUMBER[n]`.
Any EventServer packet (`kodi.py shot`, `kodi.py builtin`) wakes a screensaver. To take
screenshots of one, run a script inside Kodi that activates it and calls `TakeScreenshot`.

Full documentation: **[docs/Sheetcards.md](docs/Sheetcards.md)**.

## RSS Live Tiles

![RSS Live Tiles: the hub of live tiles, a tile expanding into its story, the menu, the Mixed wall, Magazine, Spotlight and Mosaic layouts in the Classic, Modern and Outline styles, and the screensaver](release/gifs/rss-live-tiles.gif)

`script.rsslivetiles` (an app under **Add-ons → Program add-ons**) and
`screensaver.rsslivetiles`: RSS and Atom feeds as Windows Phone style live tiles. Both use the
shared library `script.module.rsslivetiles`, which Kodi installs with them (with
`script.module.certifi` and `script.module.pyqrcode` from Kodi's repository). It ships with three
sample feeds: BBC News, r/kodi and NASA Image of the Day. Requires Kodi 20 or later.

- **Tiles**: flat accent squares and rectangles in four sizes (small, medium, wide, large) on a
  130 px grid. Picture tiles have a scrim, the headline and "SOURCE · 12 MIN AGO". Text tiles show
  the headline, plus a summary on wide and large tiles. Count tiles show the feed icon (or its
  initials) and how many items are new.
- **Live**: a scheduler animates a random on-screen tile every few seconds (Calm / Normal /
  Lively, 1–4 at once, never the focused tile). Feed tiles flip or roll to their next story,
  picture tiles peek to their text, text tiles flip to their summary and count tiles pulse when
  the count changes. Tiles drop in column by column on open. Reduced motion uses fades only.
- **Layouts**: Feed groups (a scrolling Start-screen hub, one group per feed), Mixed wall,
  Magazine, Spotlight (one feed per screen) and Mosaic (pictures only; headlines on peek).
  **Styles**: Classic, Modern (rounded, translucent panels) and Outline.
- **Look**: the 20 Windows Phone accents or your own hex (warns below 3:1 contrast), per-feed
  accents, shade variation, and Night / Day / Scheduled / Sunrise–sunset themes (sun times are
  computed locally) with a crossfade.
- **Detail view**: Select expands the tile into the story: picture, headline, author and time, the
  article text (bold, italics and paragraphs kept) and a QR code of the link. Left / Right go
  through the feed. Podcasts and video enclosures play.
- **Feeds**: add by URL (checked, title detected), edit title, accent, max items, refresh
  interval, enabled and pinned tile size; reorder; OPML import and export. A background thread
  refreshes them with conditional GET, a 5 MB cap and backoff up to 6 h. Everything renders from
  the cache first and works offline. A failing feed shows a warning glyph.
- **The screensaver**: the grid fills the screen without scrolling, rotates fresh stories in every
  few minutes, shifts a few pixels every two minutes (optionally drifts), can show a clock tile
  and dims at night. Any input exits at once.

```bash
python3 tools/make_rsslivetiles_media.py     # textures, icons, fanart (Pillow)
python3 tools/make_rsslivetiles_skin.py      # one window XML per tile style
python3 tools/make_settings_rsslivetiles.py  # both settings.xml + strings.po from lib/rsslivetiles/config.py
for a in script.module.rsslivetiles script.rsslivetiles screensaver.rsslivetiles; do KODI_ADDON=$a python3 tools/kodi.py install; done
python3 -m unittest tests.test_rsslivetiles  # offline: parsing, images, layouts, scheduler, theme, sun, QR
```

Notes from building it (Kodi 21.1, macOS):

- **Fixed slots.** The board is a set of tile slots generated into the window XML (pools per
  size). Python moves a slot with `setPosition()` and fills it through window properties, and Kodi
  animates everything. Only tiles near the visible part of the hub are bound, so a hub of any
  length fits the pools. Each face is double-buffered: new content goes into the hidden face, then
  a property swaps them and XML `Hidden`/`Visible` animations play.
- **No clipping.** Kodi groups and grouplists do not clip animated children, so peeks and rolls are
  squashes that stay inside the tile, not slides.
- **No 3D flips.** Kodi's `rotatex`/`rotatey` use a close camera, so a flipping picture tile
  balloons out of its rectangle. Flips are 2D squashes with a slight shrink at the midpoint.
- **Scrolling** restarts a `condition=true` slide with `setAnimations()` and then `setPosition()`s
  the strip, which gives a smooth 300 ms scroll.
- **Frames** are four solid bars. A small bordered texture, stretched, renders soft.
- **Fonts.** Add-ons cannot register fonts without editing the skin, so tiles use Estuary's font
  names. The hub title uses `font_clock` (Roboto Thin) for the light Metro look.
- **Speed.** A window file is about 1.5 MB and ~3,800 controls. It loads in about 0.15 s, and the
  board fills from the cache in 0.01 s.

Full documentation: **[docs/RSSliveTiles.md](docs/RSSliveTiles.md)**.

---

## Hacker News

![Hacker News: a story slide with its rank, title and meta line, then comment slides with their authors and formatted text](release/gifs/hacker-news.gif)

`screensaver.hackernews`: the front page of Hacker News, read at reading speed. Each story gets a
slide with its rank, title, domain, points, author, age and comment count, and then up to ten of
its top-level comments follow, one at a time, for as long as they take to read. Choose the list
(Top, Best, New, Ask, Show), how many stories and comments, whether the first reply comes along,
the reading speed and the theme. Requires Kodi 20 or later.

- **Comments as text.** The HTML comments arrive in is reduced to plain text: paragraphs, line
  breaks, italics (`[I]`), indented `<pre>` blocks, entities decoded, links shown as their visible
  text (or just the domain when the link text is a raw URL), and literal brackets turned into
  parentheses so Kodi never reads a comment as a tag. Long comments are cut at a sentence or word
  boundary with an ellipsis.
- **Reading speed.** A comment's time on screen is its word count at your words per minute (220 by
  default), clamped to a minimum and a maximum. Story slides get a fixed number of seconds.
- **Crossfades and burn-in drift.** Two property-bound layers let Kodi cross-fade between slides
  while Python fills the hidden one. An optional slow drift moves everything a few pixels every
  minute for OLED and plasma panels.
- **Cache first.** The last fetch is cached on disk for the refresh interval (30 minutes by
  default), so the screensaver starts instantly and keeps showing stories. A background thread
  refreshes at the end of the queue. With no network and no cache it says so and retries at 60
  seconds, doubling to 5 minutes; with a stale cache it keeps playing and marks itself offline.
- **Read-only.** Story titles, scores and comments are read from Hacker News' public API (Firebase,
  with Algolia for comment trees and Firebase's `kids` as the fallback). Nothing is posted or voted
  on, no account is used, and there are no requests to any other host.

```bash
python3 tools/make_hackernews_settings.py      # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_hackernews_media.py         # icon, fanart and the white texture (Pillow)
python3 -m unittest tests.test_hackernews      # offline: formatter, queue, cache, API trimming, skin
```

Notes from building it (Kodi 21.3, macOS and Fire TV):

- **Every content control exists twice.** Groups 100 and 200 hold the same story block and comment
  card, reading `a.*` and `b.*` properties, and a `hn.front` property decides which is visible. The
  fade animations sit on those groups, so a slide change is a crossfade Kodi renders, not Python.
- **No dynamic controls.** Kodi cannot add labels at run time, so the window XML holds the whole
  layout once per layer. Python only sets window properties and the progress bar's width with
  `setWidth()`.
- **Font scale** cannot change a font at run time, so 80, 90, 110 and 120 percent are conditional
  zoom animations on the drift group; 100 percent is no animation at all.
- **The window is shown, not `doModal()`ed**, and watched by the runner like Jeopkodi: Kodi can
  close a screensaver itself (a screenshot, a notification), and `doModal()` then never returns.
  `Dialog.Close(id, true)` is posted to Kodi's thread instead of `Window.close()`.

Full documentation: **[docs/hackernews.md](docs/hackernews.md)**.

## Ship Tracker

![Ship Tracker: the Sentinel-2 satellite map of Lake Superior with ship markers, the vessel list and a ship photograph](release/gifs/shiptracker.jpg)

`screensaver.shiptracker`: a live map of the ships in up to ten areas you choose, moving on from one
to the next on a timer. The left of the screen is a Copernicus Sentinel-2 satellite image of the
current area, sharp enough to see harbours, locks and berths, with a top-down ship marker for every
AIS-equipped vessel, coloured by type and turned to its course. The right-hand panel lists the
ships six at a time — name, flag state, type, speed, length and voyage status — and a slideshow
underneath shows photographs of them, with their names, from Wikimedia Commons.

- **Ten areas, on and off.** Each area has its own name and south, west, north and east edges, plus
  an **Enabled** switch. They ship filled in with interesting water: Lake Superior, the Strait of
  Hormuz, San Diego, San Francisco Bay, Hawaii, the Singapore Strait, Rotterdam, the Panama Canal,
  the Suez Canal and New York Harbor. **Minutes per area before switching** (1–60, default 5) sets
  the rotation; disabled areas are skipped.
- **Anywhere on Earth.** The map window is padded to the screen's shape with a `1/cos(latitude)`
  correction, so the satellite image is not stretched. Sentinel-2 is 10 m per pixel, so the
  screen can zoom down to a harbour or a lock; a box under 0.05° tall is shown with that much
  surrounding water so it stays sharp. Each area's image is fetched in the background when the
  rotation reaches it.
- **Only the ships you can see.** All enabled boxes go to aisstream.io in one subscription, but
  markers and the list are limited to the current area. Ships are sorted by name and dropped after
  **Keep a ship listed for** minutes without a position. The status line says whether the stream
  is live, connecting, retrying or showing last known positions.
- **Cache first.** The last AIS state of every ship is kept in a small SQLite database, so the
  screen has ships to show while the WebSocket reconnects, and a ship that only sends position
  reports keeps the name and dimensions it broadcast days ago. Maps are cached per area box and
  photographs are cached on disk.
- **Details and photos.** A background worker looks ships up once by IMO/MMSI on Wikidata, and
  their photographs on Wikimedia Commons. The database remembers the answer for a month (a week
  for "nothing found"), keyed by the identifiers it was built from, so a regular visitor is not
  looked up again every night.
- **A free key.** aisstream.io needs an account; paste its API key into the settings. Nothing is
  bundled, and the key is never written to the repository. The map works without it.

Requires Kodi 19 or later. The AIS stream and the map and photo lookups need a network connection;
the ship list and cached map still draw without one.

```bash
python3 tools/make_settings_shiptracker.py     # settings.xml + strings.po from resources/lib/config.py
python3 tools/make_shiptracker_media.py        # icon, fanart, textures and ship icons (Pillow)
python3 -m unittest tests.test_shiptracker     # offline: settings, geometry, AIS, WebSocket, database
KODI_ADDON=screensaver.shiptracker python3 tools/kodi.py install   # then select / run / shot
```

Data from aisstream.io; map from the EOX Sentinel-2 cloudless 2025 mosaic (Contains modified
Copernicus Sentinel data 2025, CC BY-NC-SA 4.0); ship details from Wikidata (CC0) and photographs
from Wikimedia Commons, each under its own licence. The add-on code is MIT-licensed and bundles no
photographs, map image or API key.

Full documentation: **[docs/shiptracker.md](docs/shiptracker.md)**.

## Local Bird Sightings

![Local Bird Sightings: the photo mosaic of recent sightings near Minneapolis and a spotlight card for a Cooper's Hawk](release/gifs/birdsightings.jpg)

`screensaver.birdsightings`: the latest bird sightings around a place you choose, as a constantly
shifting mosaic of iNaturalist photographs. Each tile is a real observation with its species and
how long ago it was seen; tiles pop and swap on their own, and every so often one sighting takes
over the screen with a large photograph, the species' common and scientific names, where it was
seen, how far away, who observed it and when.

- **A place and a window.** Set the latitude and longitude, or use **Find coordinates by place
  name…** (a settings button that runs the add-on's `lookup.py`) to fill them in; the location name shown on screen is yours to edit. **Search radius**
  (1–200 km) and **Days to look back** (1–30) decide how far and how recent the sightings are.
  The header shows the sighting and species counts, the radius, the window and the clock.
- **Only birds, only photos.** Observations come from iNaturalist's Aves taxon and must have a
  photo. Captive or cultivated birds are excluded by default; you can also keep only
  research-grade identifications or only photos with an open CC licence.
- **A mosaic that keeps moving.** Up to **Maximum sightings to load** (25–200) fill the grid.
  **Swap a tile every** seconds (1–10, jittered) preloads the next photo behind the current one
  and pops it in; the layout picks a few large feature tiles at random. **Photos across the
  screen** (4–12) sets the maximum column count, and the rows follow the display's shape.
- **Spotlights.** Every **Spotlight a sighting every** seconds (0 turns it off, default 30) one
  sighting fills the screen for the **Spotlight duration** (5–40 s, default 12), with the
  photographer and licence credit and a line for how often the species was reported. Recent
  spotlights are not repeated, and half of them favour the freshest sightings.
- **Refreshes by itself.** The list is fetched again every **Refresh data every** minutes (5–180),
  so the mosaic follows the day's sightings. If the network is failing, the photos already on
  screen stay up and it retries.

Requires Kodi 19 or later. The first fetch and the photographs need a network connection; Kodi's
texture cache keeps the photos after that. No account or API key is needed.

```bash
python3 tools/build_zip.py screensaver.birdsightings
KODI_ADDON=screensaver.birdsightings python3 tools/kodi.py install   # then select / run / shot
```

Data and photographs from [iNaturalist](https://www.inaturalist.org/) and its observers, each
photo under the licence shown in its credit. Not affiliated with iNaturalist. The add-on code is
MIT-licensed and bundles no photographs.

---

## Documentation

- **[Deployment guide](docs/deployment.md)**: building zips, the repository, GitHub Pages, native
  libraries, Fire TV, troubleshooting.
- **[Development guide](docs/development.md)**: the Python add-on conventions and the native
  OpenGL/GLES projects, with build and test recipes.
- **[docs/godseye-screensaver.md](docs/godseye-screensaver.md)**: every God's Eye Map setting,
  layer, data source, rendering detail and troubleshooting note.
- **[docs/fire-sticks.md](docs/fire-sticks.md)**: the Fire TV Sticks on the home network (models,
  status) and how to connect with adb and deploy.
- Per-add-on documentation: [God's World Map](docs/godsworld-screensaver.md),
  [Math Clock](docs/math-clock.md), [Couchstronomy](docs/couchstronomy.md),
  [SkyWatch](docs/skywatch-spec.md), [Live Cams](docs/livecams-screensaver.md),
  [Sheetcards](docs/Sheetcards.md), [RSS Live Tiles](docs/RSSliveTiles.md),
  [OpenTrivia](docs/opentrivia.md),
  [Word Clock](docs/wordclock.md), [Sand Clock](docs/sandclock.md),
  [Screensaver Switcher](docs/screensaver-switcher.md), [Audioshelf](docs/audioshelf.md),
  [Vintage Radar](docs/vintageradar.md), [GeoGuess](docs/geoguess.md),
  [Hacker News](docs/hackernews.md), [Ship Tracker](docs/shiptracker.md),
  [AI Arcade spec](docs/aiarcade-spec.md).
- App notes: [Vintage Radar app](script.vintageradar/README.md).
- Native projects: [sandclock.gl](screensaver.sandclock.gl/README.md) (Sand Clock, Liquid Clock,
  Cellular Automata, Cellular Automata 3D, Physarum, Physarum Lite, Physarum Visualisation,
  Particle Life, Tetris AI),
  [infworld.gl](screensaver.infworld.gl/README.md),
  [plant.gl](screensaver.plant.gl/README.md),
  [particlelife_v2](screensaver.particlelife_v2/README.md),
  [lichencoral](screensaver.lichencoral/README.md),
  [spacecrab](screensaver.spacecrab/README.md),
  [dancingboids](screensaver.dancingboids/README.md),
  [physarum_v2](screensaver.physarum_v2/README.md),
  [emergence](screensaver.emergence/README.md),
  [sandclock_v2](screensaver.sandclock_v2/README.md),
  [alienlife](screensaver.alienlife/README.md),
  [evolvelife](screensaver.evolvelife/README.md),
  [aiarcade](screensaver.aiarcade/README.md),
  [screenmazer](screensaver.screenmazer/README.md).
- **[release/README.md](release/README.md)**: a shorter overview of the add-ons for release
  notes, with the demo GIFs and stills in `release/gifs/` that this README also uses.

## Develop

```
screensaver.godseye.map/        a Python add-on (see any add-on folder)
  default.py                    entry point
  resources/lib/                Kodi-free core modules and the Kodi glue
  resources/settings.xml        GENERATED from resources/lib/config.py
  resources/language/…/strings.po  GENERATED
  resources/skins/…             window XML
  resources/media/, data/       bundled, generated artwork and data
screensaver.dancingboids/       a native add-on (most native folders look like this)
  addon.xml, icon.png, fanart.jpg, LICENSE.txt, README.md
  CMakeLists.txt, src/, tests/  the C++ code and its tests
  build_all.sh                  macOS universal dylib + Android arm64-v8a / armeabi-v7a libraries
  resources/settings.xml        GENERATED by tools/make_settings_<name>.py
screensaver.dancingboids.armv7/ the 32-bit Android twin: same settings, the armeabi-v7a .so
tools/make_settings*.py         generate settings.xml + strings.po from one table
                                (make_settings.py is God's Eye Map's and holds the shared writer)
tools/make_*_media.py           generate icons, fanart, textures and glyphs (Pillow)
tools/make_*_skin.py            generate the WindowXML of the Sheetcards, RSS Live Tiles, OpenTrivia windows
tools/make_*_db.py, make_*_data.py  build bundled databases and catalogues
tools/preview_*.py              draw a screensaver's face with Pillow, without Kodi
tools/make_*_gif.py             render demo GIFs from the add-on's own engine
tools/make_splash.py            the loading splash (SVG sources in tools/splash/)
tools/build_zip.py              build one installable zip
tools/make_repo.py              build the Kodi repository
tools/kodi.py                   drive a local Kodi over JSON-RPC for testing
tools/kodi_set.py               runs inside Kodi (via RunScript) for `kodi.py set`
tests/test_*.py                 offline unit tests (LIVE=1 also hits real feeds)
tests/fixtures/                 saved feed responses (Hacker News, RSS, Google Sheets)
```

```bash
python3 -m unittest discover tests        # offline tests
LIVE=1 python3 -m unittest discover tests # plus every live feed
python3 tools/kodi.py install             # symlink into a local Kodi and enable
python3 tools/kodi.py select              # make it Kodi's screensaver
python3 tools/kodi.py set zoom=12 basemap=0
python3 tools/kodi.py run                 # start it now
python3 tools/kodi.py shot out.png        # screenshot via Kodi
python3 tools/make_splash.py godseye      # redraw one loading splash (needs Chrome)
```

`tools/kodi.py set key=value …` writes settings by running `tools/kodi_set.py` inside Kodi:
numbers and `true`/`false` are typed automatically, and a list setting takes `;` between items
(`projection_list=0;3;11`). `KODI_ADDON=<id>` picks the add-on for every `kodi.py` command.

God's Eye Map, God's World Map, Math Clock, Couchstronomy, SkyWatch and Live Cams share a loading
splash: `tools/make_splash.py` draws each one as SVG (kept in `tools/splash/`), renders it with
headless Chrome to `resources/media/splash.png` plus the pulsing `splash_dots.png`, and each
add-on's `resources/lib/splash.py` shows it on black until the first frame is ready.
`tests/test_splash.py` checks it against a stand-in for Kodi's `xbmcgui`.

After renaming an add-on or changing `strings.po`, restart Kodi: it caches an add-on's strings, and
the settings labels show up blank until it reloads them. The full conventions, the settings-table
workflow, the native build matrix and the Kodi API gotchas are in the
**[development guide](docs/development.md)**.

## Repository layout

Besides one folder per add-on, the repository holds:

| Path | What it is |
|---|---|
| `docs/` | The deployment, development and Fire TV guides and the per-add-on documentation |
| `tools/` | Generators, build, packaging and Kodi test scripts (see [Develop](#develop)) |
| `tools/splash/` | SVG sources of the loading splashes |
| `tools/couch-src/messier/` | Fred Espenak's original Messier photographs for Couchstronomy (used with permission, not MIT) |
| `tools/.world-cache/`, `tools/.couch-cache/` | The source data `make_world_data.py` and `make_couch_data.py` download (NASA imagery, Natural Earth, HYG and d3-celestial catalogues, Moon textures), kept so the bundled data can be rebuilt offline |
| `tests/` | The Python unit tests and their saved fixtures |
| `.github/workflows/kodi-repo.yml` | Builds the repository with `tools/make_repo.py --out _site` on every push to `main` and deploys it to GitHub Pages |
| `release/` | A shorter release overview (`README.md`) and the demo GIFs and stills in `gifs/` |
| `OpenTrivia/` | The [OpenTriviaQA](https://github.com/uberspot/OpenTriviaQA) source (CC BY-SA 4.0): the 22 category files and its converter scripts, which `tools/make_opentrivia_db.py` turns into the OpenTrivia database |
| `particle-life-main/` | Hunar Ahmad's original [Particle Life](https://github.com/hunar4321/life_code) (MIT), the reference for both Particle Life ports and the source of Particle Life v2's presets |
| `mathclock-old/` | The original themathclock.com web page that Math Clock is based on |
| `dvd-asset/` | The DVD logo picture that `tools/make_dvd_media.py` turns into the add-on's media |
| `roms/` | The NES game library shipped in AI Arcade (`nes/` and `nes.zip`) and the original AI Arcade spec |
| `dist/`, `_site/` | Local build output of `build_zip.py` and `make_repo.py` (git-ignored) |

## Data and terms

Map tiles © OpenStreetMap contributors, Esri, NASA GIBS, OpenRailwayMap (CC BY-SA). Data from
adsb.lol (ODbL), OpenSky Network, CelesTrak, USGS, NOAA nowCOAST and NHC, TomTom, and the transit
agencies listed above. Credits are shown on screen. This is for personal use; follow each
provider's terms, and use a different tile provider if you deploy it widely (the OpenStreetMap
tile servers are not meant for heavy use).

The OpenTrivia questions and answers © the OpenTriviaQA contributors, licensed
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and converted into a database;
each OpenTrivia add-on's `LICENSE.txt` carries the attribution and lists the changes made.

The GeoGuess street-view panoramas come from the Hugging Face dataset
`yunusserhat/random_streetview_images`; the imagery is © Google and its contributors and is
subject to Google's terms. The add-on is not affiliated with, endorsed by or sponsored by Google.

Hacker News stories, scores and comments are read at run time from Hacker News' public read-only
API and remain the work of their authors. The Hacker News screensaver is unaffiliated with and
not endorsed by Y Combinator or Hacker News; its name and orange square only say what it shows.

Ship positions are read at run time from aisstream.io, which requires a free API key and is not
affiliated with this add-on. The map is the EOX Sentinel-2 cloudless 2025 mosaic (Contains modified
Copernicus Sentinel data 2025), used non-commercially under CC BY-NC-SA 4.0 with credit shown on
screen. Ship details come from Wikidata (CC0); photographs are loaded from Wikimedia Commons and
remain under their own licences, with credit shown on screen. No photographs, map image or API key
are bundled with the Ship Tracker add-on.

The add-on code is MIT-licensed. Bundled data and imagery keep their own licences, listed above
and in each add-on's `LICENSE.txt` or `addon.xml`.
