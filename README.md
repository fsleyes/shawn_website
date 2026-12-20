# Portfolio Site

A minimal photography portfolio. Plain static HTML/CSS/JS — no build tooling to
deploy, no dependencies. Type is Helvetica, headers bold (Off-White style);
photos run caption-free and stand on their own.

## Structure

```
index.html               Projects (home) — the zine sequences, nothing else
<project>.html           please-be-seated, scenic-area, general-public, be-right-back — title, then the spreads
works.html               Works — the years (click to open), each listing that year's shoots
<shoot>.html             Shoot gallery — hero + staggered grid + lightbox (under Works)
archive/portraits/travel/misc.html   old URLs; just redirect to works.html
styles.css               all styling (Helvetica; project titles in Baskerville)
script.js                lightbox, scroll reveal, footer year
generate.py              regenerates every HTML page from the data at its top
assets/full/             web-optimized images for hero + lightbox
assets/thumb/            smaller images for the grids
```

Navigation: **Projects · Works · Contact**. Two top-level sections: Projects (the zines)
and Works (everything else: Works → year → shoot). Shoot pages carry a
`Works / 2024 / Beach` breadcrumb; the year links to `works.html#2024`, which opens it.
Hovering (or tabbing to) **Works** in the top bar drops down the same years → shoots list
(`years_menu()` in `generate.py` builds both, so they can't drift apart). Mouse/keyboard only:
on touch screens the link just goes to the Works page.

## Projects (zine sequences)

`ZINES` in `generate.py` holds each project as a list of spreads, copied from the
printed zine: `(image id, left, top, width, height)` in percent of a 5:3 spread. The
web page keeps that placement; on phones the photos stack one per row in the same
order. A photo the book crops is exported already cropped (e.g. `back-07`). The sequence and spacing are the artist's edit — change them only to match a
new version of the zine. Positions were read from the PDF (`pdftocairo -svg`).
Some project photos reuse a Works image (same file), the rest are `seated-NN` /
`scenic-NN` / `public-NN` / `back-NN`. Project titles use Baskerville (system font; Libre Baskerville from
Google Fonts where the system has none).

## Works

Shoots are grouped by the year of their `date` in `PROJECTS` (`YYYY-MM-DD`, the first
day of the shoot — from the original folder name, else the photos' EXIF). The Works page
lists years newest first and shoots newest first within a year; each year is a
`<details>` drop-down. Site titles are location/theme only; subject noted here for
maintenance since one subject recurs across several shoots (Paint, Dunes, Palos Verdes,
Bathroom Lights, Salton Sea).

| Year | Shoots |
|------|--------|
| 2026 | Blur, Xinjiang |
| 2025 | Lighthouse & Bell Works |
| 2024 | Asia, Idaho, Boise, Bathroom Lights, Palos Verdes, Studio, Dunes, Beach |
| 2023 | Seattle, Paint, Orange Tree, Poppies |
| 2022 | Home, Iceland, Salton Sea |

## Run it

Open `index.html` in a browser, or serve locally:

```bash
python3 -m http.server 8000   # then visit http://localhost:8000
```

## The generator

The 28 pages are generated so they stay consistent. Edit the data at the top of
`generate.py` (zines, shoots, and each shoot's ordered `images` list),
then run:

```bash
python3 generate.py
```

`images` order == display order in the viewer — reorder that list to re-sequence a
project. The first image **is** the hero: it is shown once, full-bleed at the top of the
project page, and the grid below shows the rest (so no photo appears twice). Clicking the
hero opens the viewer at photo 1 so its full frame can be seen. `hero` must equal
`images[0]` (the generator checks) and `hero_pos` is its crop focal point. `cover` is a
separate thumbnail choice (the Works page is text-only, so nothing shows it right now).

## Adding a shoot

1. Drop originals in `photos/<category>/<date> <shoot>/` (originals live outside this repo
   and are never committed).
2. Optimize into `assets/full` and `assets/thumb`, naming them `<prefix>-01.jpg`, …
   in capture order. Use Pillow, not `sips` — it compresses ~35% smaller at the
   same visual quality and strips EXIF:
   ```python
   from PIL import Image
   for kind, px, q in (("full", 1500, 70), ("thumb", 850, 68)):
       im = Image.open(src).convert("RGB")      # convert() drops EXIF/ICC
       im.thumbnail((px, px), Image.LANCZOS)
       im.save(f"assets/{kind}/{name}.jpg", "JPEG",
               quality=q, optimize=True, progressive=True)
   ```
3. Add a project dict to `PROJECTS` in `generate.py` (slug, title, `date`, cover,
   hero, and the curated `images` order), then run `python3 generate.py`.

## Notes

- **Branding:** the nav wordmark and contact email are set in `generate.py`
  (currently Shawn Wang / shawn.wang.1667@gmail.com) — edit there, then regenerate.
- **Titles** are location/theme only — no subject names.
- **Image weight:** keep `assets/` lean, it is the only heavy thing in the repo
  (~31 MB for 167 photos). Re-run the optimizer above rather than committing
  anything straight out of Lightroom.
- **Grid crop:** grid thumbnails are a uniform 4:5 crop for a consistent wall;
  the lightbox always shows the full frame. Landscape shots (a few in Iceland /
  Dunes) are center-cropped in the grid only.
- **Unused images:** a project's `images` list is what ships on the site. Seven Dunes
  frames (06, 08, 11, 12, 15, 17, 04) were cut as near-duplicates but their files are
  still in `assets/` — add an id back to the list to restore it.
- Colors and fonts are CSS variables at the top of `styles.css`.

## Deploy

Fully static — drop the folder on Netlify, Vercel, GitHub Pages, or any host.
`generate.py`, `photos/`, and `README.md` aren't required at runtime.
