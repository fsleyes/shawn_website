#!/usr/bin/env python3
"""
Static site generator for the Shawn Wang photography portfolio.

Structure:
  index.html            Home — the Projects (zine sequences) and nothing else
  <zine>.html           One project — title, then the zine's spreads
  archive.html          Archive — "Selected Work" grid, then the three category tiles
  <category>.html       Portraits / Travel / Misc — grid of project covers
  <project>.html        Individual project — full-bleed hero + photo grid + lightbox

Everything is plain static HTML/CSS/JS; this script just keeps the pages
consistent. Edit the data below and re-run:  python3 generate.py

Image order in each project's `images` list == display order in the viewer. The first
image is the project's hero (shown full-bleed once at the top); the grid shows the rest.
Reorder to re-sequence a project; `hero` must equal `images[0]`.
"""
import html

BRAND = "Shawn Wang"

# ---- category order + overview hero shots -------------------------------
CATEGORIES = [
    # `pos` is the crop focal point of the home-page tile (titles sit at the bottom of every tile)
    {"slug": "portraits", "name": "Portraits", "hero": "dunes-05",   "pos": "50% 74%"},
    {"slug": "travel",    "name": "Travel",    "hero": "iceland-11", "pos": "50% 50%"},
    {"slug": "misc",      "name": "Misc",      "hero": "home-09",    "pos": "50% 45%"},
]

# ---- projects (curated sequence lives in `images`) ----------------------
PROJECTS = [
    # Portraits — five recurring-subject shoots interspersed among five others
    {"slug": "beach", "title": "Beach", "category": "portraits",
     "year": "2024", "hero": "claire-02", "hero_pos": "50% 40%", "cover": "claire-05",
     "images": ["claire-02", "claire-05", "claire-07", "claire-03", "claire-01",
                "claire-09", "claire-04", "claire-06", "claire-08"]},
    {"slug": "paint", "title": "Paint", "category": "portraits",
     "year": "2023", "hero": "paint-02", "hero_pos": "50% 30%", "cover": "paint-01",
     "images": ["paint-02", "paint-05", "paint-03", "paint-04", "paint-01"]},
    {"slug": "studio", "title": "Studio", "category": "portraits",
     "year": "2024", "hero": "studio-01", "hero_pos": "50% 40%", "cover": "studio-01",
     "images": ["studio-01", "studio-02", "studio-03", "studio-04"]},
    {"slug": "dunes", "title": "Dunes", "category": "portraits",
     "year": "2024", "hero": "dunes-05", "hero_pos": "50% 50%", "cover": "dunes-14",
     # trimmed from 17 to 10: the dropped frames (06, 12, 11, 04, 08, 17, 15) are
     # near-duplicates of a kept one; dunes-* assets stay on disk
     "images": ["dunes-05", "dunes-14", "dunes-13", "dunes-10", "dunes-07", "dunes-02",
                "dunes-09", "dunes-03", "dunes-01", "dunes-16"]},
    {"slug": "poppies", "title": "Poppies", "category": "portraits",
     "year": "2023", "hero": "poppies-01", "hero_pos": "50% 62%", "cover": "poppies-01",
     "images": ["poppies-01", "poppies-02", "poppies-03",
                "poppies-04", "poppies-05", "poppies-06"]},
    {"slug": "palos-verdes", "title": "Palos Verdes", "category": "portraits",
     "year": "2024", "hero": "palos-05", "hero_pos": "50% 45%", "cover": "palos-04",
     "images": ["palos-05", "palos-04", "palos-02", "palos-03", "palos-01",
                "palos-06", "palos-07", "palos-08", "palos-09"]},
    {"slug": "orange-tree", "title": "Orange Tree", "category": "portraits",
     "year": "2023", "hero": "orangetree-01", "hero_pos": "50% 60%", "cover": "orangetree-05",
     "images": ["orangetree-01", "orangetree-02", "orangetree-03",
                "orangetree-04", "orangetree-05", "orangetree-06"]},
    # neon mirror set turning into stark white tile
    {"slug": "bathroom-lights", "title": "Bathroom Lights", "category": "portraits",
     "year": "2024", "hero": "bathroom-04", "hero_pos": "50% 55%", "cover": "bathroom-02",
     "images": ["bathroom-04", "bathroom-01", "bathroom-02", "bathroom-03",
                "bathroom-06", "bathroom-05", "bathroom-07"]},
    {"slug": "idaho", "title": "Idaho", "category": "portraits",
     "year": "2024", "hero": "idaho-01", "hero_pos": "50% 68%", "cover": "idaho-01",
     "images": ["idaho-01", "idaho-02", "idaho-03", "idaho-04"]},
    {"slug": "salton-sea", "title": "Salton Sea", "category": "portraits",
     "year": "2022", "hero": "salton-07", "hero_pos": "50% 40%", "cover": "salton-01",
     "images": ["salton-07", "salton-01", "salton-04",
                "salton-03", "salton-05", "salton-06"]},
    # long-exposure light-trail portraits, most abstract to least
    {"slug": "blur", "title": "Blur", "category": "portraits",
     "year": "2026", "hero": "blur-01", "hero_pos": "50% 50%", "cover": "blur-06",
     "images": ["blur-01", "blur-02", "blur-03",
                "blur-04", "blur-05", "blur-06"]},
    # Travel
    {"slug": "asia", "title": "Asia", "category": "travel",
     "year": "2024", "hero": "asia-02", "hero_pos": "50% 55%", "cover": "asia-09",
     "images": ["asia-02", "asia-01", "asia-06", "asia-09", "asia-03", "asia-12",
                "asia-04", "asia-10", "asia-07", "asia-08", "asia-11", "asia-05"]},
    {"slug": "iceland", "title": "Iceland", "category": "travel",
     "year": "", "hero": "iceland-11", "hero_pos": "50% 55%", "cover": "iceland-16",
     "images": ["iceland-11", "iceland-01", "iceland-06", "iceland-05", "iceland-02",
                "iceland-16", "iceland-07", "iceland-13", "iceland-03", "iceland-12",
                "iceland-08", "iceland-19", "iceland-04", "iceland-18", "iceland-09",
                "iceland-14", "iceland-10", "iceland-17", "iceland-15", "iceland-20"]},
    {"slug": "xinjiang", "title": "Xinjiang", "category": "travel",
     "year": "", "hero": "xinjiang-01", "hero_pos": "50% 46%", "cover": "xinjiang-01",
     # town and its people -> roadside edge (19 echoes the camera in 08) -> open desert
     # -> the mountain park (12 echoes the camera again) -> two figures on the lakebed
     "images": [f"xinjiang-{i:02d}" for i in
                (1, 2, 3, 4, 5, 6, 7, 8, 19, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)]},
    # high desert -> abandonment -> the river
    {"slug": "boise", "title": "Boise", "category": "travel",
     "year": "2024", "hero": "boise-01", "hero_pos": "50% 50%", "cover": "boise-07",
     "images": ["boise-01", "boise-07", "boise-02", "boise-03",
                "boise-04", "boise-05", "boise-06"]},
    # black-and-white city breaking into warm color
    {"slug": "seattle", "title": "Seattle", "category": "travel",
     "year": "", "hero": "seattle-04", "hero_pos": "50% 40%", "cover": "seattle-07",
     "images": ["seattle-04", "seattle-01", "seattle-02", "seattle-05",
                "seattle-03", "seattle-06", "seattle-07"]},
    # Misc
    {"slug": "home", "title": "Home", "category": "misc",
     "year": "2022", "hero": "home-09", "hero_pos": "50% 45%", "cover": "home-08",
     "images": ["home-09", "home-01", "home-03", "home-02", "home-05", "home-07",
                "home-04", "home-06", "home-10", "home-08", "home-11", "home-12", "home-13"]},
    {"slug": "lighthouse-bell-works", "title": "Lighthouse & Bell Works", "category": "misc",
     "year": "2025", "hero": "lighthouse-09", "hero_pos": "50% 50%", "cover": "lighthouse-09",
     "images": ["lighthouse-09", "lighthouse-01", "lighthouse-03", "lighthouse-05",
                "lighthouse-02", "lighthouse-04", "lighthouse-06", "lighthouse-08",
                "lighthouse-07", "lighthouse-10"]},
]

# ---- projects: the zine sequences ----------------------------------------
# Each spread is one row of the page, copied from the printed zine: a list of
# (image id, left, top, width, height), the last four in percent of a 1080 x 648 spread.
# The order and placement are the artist's edit — don't re-sequence or re-space them.
ZINES = [
    {"slug": "please-be-seated", "title": "Please Be Seated",
     "spreads": [
         [("seated-01", 64.278, 21.574, 22.0, 55.0)],
         [("seated-02", 6.482, 11.074, 36.48, 76.0), ("asia-06", 57.036, 11.074, 36.484, 76.0)],
         [("seated-04", 5.04, 8.074, 39.365, 82.0), ("seated-05", 55.6, 8.074, 39.356, 82.0)],
         [("seated-06", 6.482, 11.074, 36.48, 76.0), ("idaho-01", 60.078, 11.074, 30.4, 76.0)],
         [("xinjiang-06", 10.083, 18.574, 29.278, 61.0), ("xinjiang-03", 55.116, 7.074, 40.324, 84.0)],
         [("xinjiang-05", 58.96, 15.074, 32.636, 68.0)],
         [("xinjiang-16", 6.002, 10.074, 37.44, 78.0), ("seated-12", 56.558, 10.074, 37.44, 78.0)],
         [("seated-13", 9.362, 17.074, 30.72, 64.0)],
         [("boise-06", 2.472, 19.409, 44.5, 59.33), ("boise-05", 59.078, 8.574, 32.4, 81.0)],
         [("seated-16", 55.118, 7.074, 40.32, 84.0)],
     ]},
    {"slug": "scenic-area", "title": "Scenic Area",
     "spreads": [
         [("scenic-01", 57.278, 11.574, 36.0, 75.0)],
         [("scenic-02", 8.522, 8.574, 32.4, 81.0), ("scenic-03", 55.838, 8.574, 38.88, 81.0)],
         [("scenic-04", 8.164, 14.574, 33.117, 69.0)],
         [("xinjiang-11", 55.118, 7.074, 40.32, 84.0)],
         [("xinjiang-12", 8.722, 9.074, 32.0, 80.0), ("scenic-07", 59.278, 9.074, 32.0, 80.0)],
         [("scenic-08", 6.003, 10.074, 37.438, 78.0), ("scenic-09", 56.558, 10.074, 37.44, 78.0)],
         [("scenic-10", 5.042, 8.074, 39.36, 82.0), ("scenic-11", 55.599, 8.074, 39.358, 82.0)],
         [("xinjiang-08", 5.762, 9.574, 37.92, 79.0), ("xinjiang-19", 56.318, 9.574, 37.92, 79.0)],
         [("scenic-14", 10.082, 18.574, 29.28, 61.0), ("xinjiang-07", 56.317, 9.574, 37.922, 79.0)],
         [("scenic-16", 6.962, 12.074, 35.52, 74.0), ("xinjiang-15", 57.518, 12.074, 35.52, 74.0)],
         [("scenic-18", 5.522, 9.074, 38.4, 80.0), ("scenic-19", 56.078, 9.074, 38.4, 80.0)],
     ]},
    {"slug": "general-public", "title": "General Public",
     "spreads": [
         [("asia-02", 58.718, 14.574, 33.12, 69.0)],
         [("public-02", 9.122, 10.074, 31.2, 78.0), ("public-03", 59.678, 10.074, 31.2, 78.0)],
         [("public-04", 5.762, 9.574, 37.92, 79.0), ("asia-01", 59.478, 9.574, 31.6, 79.0)],
         [("public-06", 5.04, 8.074, 39.364, 82.0), ("public-07", 55.598, 8.074, 39.36, 82.0)],
         [("public-08", 5.761, 9.574, 37.922, 79.0), ("asia-04", 56.318, 9.574, 37.92, 79.0)],
         [("public-10", 6.963, 12.074, 35.518, 74.0), ("public-11", 57.518, 12.074, 35.52, 74.0)],
         [("public-12", 8.402, 15.074, 32.64, 68.0)],
         [("public-13", 5.042, 8.074, 39.36, 82.0), ("xinjiang-13", 55.598, 8.074, 39.36, 82.0)],
         [("xinjiang-18", 5.04, 8.074, 39.365, 82.0)],
         [("public-16", 55.598, 8.074, 39.36, 82.0)],
     ]},
    {"slug": "be-right-back", "title": "Be Right Back",
     "spreads": [
         [("home-11", 59.537, 9.722, 31.481, 78.704)],
         [("back-02", 5.833, 9.722, 37.778, 78.704)],
         [("back-03", 8.981, 9.722, 31.481, 78.704), ("back-04", 56.384, 9.722, 37.787, 78.704)],
         [("back-05", 5.833, 9.722, 37.778, 78.704), ("back-06", 56.389, 9.722, 37.778, 78.704)],
         [("back-07", 9.057, 9.722, 31.33, 78.704), ("back-08", 59.613, 9.722, 31.33, 78.704)],
         [("boise-02", 5.833, 9.722, 37.778, 78.704), ("boise-04", 56.389, 9.722, 37.778, 78.704)],
         [("back-11", 5.831, 9.722, 37.782, 78.704)],
         [("home-07", 59.537, 9.722, 31.481, 78.704)],
     ]},
]

# ---- archive page "Selected Work" grid (project slugs, in display order) -----
SELECTED = ["dunes", "iceland", "beach", "xinjiang", "blur", "home"]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'"
           "%3E%3Crect width='32' height='32' fill='%231c1a17'/%3E%3Ccircle cx='16' cy='16' r='8'"
           " fill='none' stroke='%23f6f3ee' stroke-width='1.5'/%3E%3Cline x1='16' y1='8' x2='16'"
           " y2='24' stroke='%23f6f3ee' stroke-width='1.5'/%3E%3Cline x1='8' y1='16' x2='24' y2='16'"
           " stroke='%23f6f3ee' stroke-width='1.5' transform='rotate(45 16 16)'/%3E%3C/svg%3E")

# ------------------------------------------------------------------ helpers
def cat_by_slug(slug):
    return next(c for c in CATEGORIES if c["slug"] == slug)

def projects_in(cat_slug):
    return [p for p in PROJECTS if p["category"] == cat_slug]

SERIF_FONT = ('\n  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
              'family=Libre+Baskerville&display=swap" />')

def head(title, desc, serif=False, body_class=""):
    font = SERIF_FONT if serif else ""
    cls = f' class="{body_class}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}" />
  <link rel="icon" href="{FAVICON}" />
  <link rel="stylesheet" href="styles.css" />{font}
</head>
<body{cls}>"""

def header(current):
    here = lambda page: ' aria-current="page"' if page == current else ""
    return f"""
  <header class="site-header" id="top">
    <a class="wordmark" href="index.html" aria-label="{BRAND} — home">
      Shawn<span class="wordmark__thin">Wang</span>
    </a>
    <nav class="nav" aria-label="Primary">
      <a href="index.html"{here("projects")}>Projects</a>
      <a href="archive.html"{here("archive")}>Archive</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>"""

def contact():
    return """
    <section class="contact" id="contact">
      <div class="contact__inner reveal">
        <p class="eyebrow">Contact</p>
        <a class="contact__email" href="mailto:shawn.wang.1667@gmail.com">shawn.wang.1667@gmail.com</a>
      </div>
    </section>"""

def footer():
    return f"""
  <footer class="site-footer">
    <span>&copy; <span id="year"></span> {BRAND}</span>
    <a href="#top">Back to top &uarr;</a>
  </footer>"""

def lightbox():
    return """
  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
    <button class="lightbox__close" id="lb-close" aria-label="Close">&times;</button>
    <button class="lightbox__nav lightbox__nav--prev" id="lb-prev" aria-label="Previous image">&#8249;</button>
    <figure class="lightbox__stage">
      <img class="lightbox__img" id="lb-img" src="" alt="" />
      <figcaption class="lightbox__caption"><span id="lb-count"></span></figcaption>
    </figure>
    <button class="lightbox__nav lightbox__nav--next" id="lb-next" aria-label="Next image">&#8250;</button>
  </div>

  <script src="script.js"></script>
</body>
</html>
"""

# ------------------------------------------------------------------ pages
def project_tile(p):
    return f"""
      <a class="project reveal" href="{p['slug']}.html">
        <span class="project__frame">
          <img class="project__img" src="assets/thumb/{p['cover']}.jpg" loading="lazy"
               width="800" height="1000" alt="{html.escape(p['title'])} — cover" />
        </span>
        <span class="project__label">
          <span class="project__title">{html.escape(p['title'])}</span>
        </span>
      </a>"""

def plate_img(img, box, sizes, alt, lazy=True):
    """One zine photo. Width/height carry the true shape; srcset serves a sharp file."""
    w, h = round(box[2] * 10.8), round(box[3] * 6.48)
    ar = w / h
    small, large = (850, 1500) if ar >= 1 else (round(850 * ar), round(1500 * ar))
    load = ' loading="lazy"' if lazy else ""
    return (f'<img src="assets/full/{img}.jpg" '
            f'srcset="assets/thumb/{img}.jpg {small}w, assets/full/{img}.jpg {large}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{load} />')

def render_home():
    """Home = the projects, and nothing else."""
    parts = [head(f"{BRAND} — Projects", f"Photography projects by {BRAND}.", serif=True),
             f'<h1 class="sr-only">{BRAND} — Projects</h1>',
             header("projects"),
             '\n  <main>\n    <div class="covers">']
    for z in ZINES:
        img, *box = z["spreads"][0][0]
        cover = plate_img(img, box, "(max-width: 720px) 90vw, 40vw", "", lazy=False)
        parts.append(f"""
      <a class="cover" href="{z['slug']}.html">
        {cover}
        <span class="serif cover__title">{html.escape(z['title'])}</span>
      </a>""")
    parts.append("\n    </div>\n" + contact() + "\n  </main>")
    parts.append(footer())
    parts.append('\n  <script src="script.js"></script>\n</body>\n</html>\n')
    return "".join(parts)

def render_zine(z):
    title = html.escape(z["title"])
    spreads, n = [], 0
    for s, spread in enumerate(z["spreads"]):
        plates = []
        for img, *box in spread:
            n += 1
            x, y, w, h = box
            picture = plate_img(img, box, f"(max-width: 720px) 90vw, {round(w)}vw",
                                f"{title} — {n}", lazy=s > 0)
            plates.append(f"""
        <a class="plate" href="assets/full/{img}.jpg" data-full="assets/full/{img}.jpg"
           style="--x:{x}%;--y:{y}%;--w:{w}%;--h:{h}%">
          {picture}
        </a>""")
        spreads.append(f"""
      <div class="spread">{''.join(plates)}
      </div>""")
    parts = [head(f"{z['title']} — {BRAND}", f"{z['title']} — a photography project by {BRAND}.",
                  serif=True, body_class="proj"),
             header("projects"),
             f"""
  <main>
    <h1 class="serif zine-title">{title}</h1>
    <div class="zine">{''.join(spreads)}
    </div>""",
             contact() + "\n  </main>",
             footer(),
             lightbox()]
    return "".join(parts)

def render_archive():
    """Everything that was on the home page before the projects took its place."""
    by_slug = {p["slug"]: p for p in PROJECTS}
    selected = [by_slug[s] for s in SELECTED]
    parts = [head(f"Archive — {BRAND}",
                  f"Archive of photography by {BRAND} — portraits, travel, and more."),
             f'<h1 class="sr-only">{BRAND} — Archive</h1>',
             header("archive"),
             """
  <main class="overview">
    <div class="page-head reveal">
      <h2 class="page-head__title">Selected Work</h2>
    </div>
    <div class="projects projects--selected">"""]
    parts.extend(project_tile(p) for p in selected)
    parts.append("""
    </div>
    <p class="browse-label eyebrow">All work</p>
    <div class="browse">""")
    for c in CATEGORIES:
        parts.append(f"""
    <a class="cat-hero reveal" href="{c['slug']}.html" aria-label="{c['name']} — view series">
      <img class="cat-hero__img" src="assets/full/{c['hero']}.jpg" alt="" style="object-position:{c['pos']}" />
      <span class="cat-hero__scrim" aria-hidden="true"></span>
      <span class="cat-hero__content">
        <span class="cat-hero__title">{c['name']}</span>
        <span class="cat-hero__cta">View</span>
      </span>
    </a>""")
    parts.append("\n    </div>\n" + contact() + "\n  </main>")
    parts.append(footer())
    # no gallery here, but keep the script for the footer year (lightbox markup omitted)
    parts.append('\n  <script src="script.js"></script>\n</body>\n</html>\n')
    return "".join(parts)

def render_category(c):
    parts = [head(f"{c['name']} — {BRAND}",
                  f"{c['name']} photography by {BRAND}."),
             header("archive"),
             f"""
  <main>
    <div class="page-head reveal">
      <p class="eyebrow">Archive</p>
      <h1 class="page-head__title">{c['name']}</h1>
    </div>
    <div class="projects{' projects--even' if len(projects_in(c['slug'])) % 2 == 0 else ''}">"""]
    parts.extend(project_tile(p) for p in projects_in(c["slug"]))
    parts.append("\n    </div>")
    parts.append(contact() + "\n  </main>")
    parts.append(footer())
    parts.append("\n  <script src=\"script.js\"></script>\n</body>\n</html>\n")
    return "".join(parts)

def render_project(p):
    c = cat_by_slug(p["category"])
    # The hero is photo 1 of the sequence and is shown once, full-bleed at the top; the
    # grid carries the rest. Clicking the hero opens the viewer at photo 1 so its full
    # frame (the hero itself is cropped to widescreen) can still be seen.
    assert p["hero"] == p["images"][0], f"{p['slug']}: hero must be the first image"
    grid = p["images"][1:]
    figs = []
    for i, img in enumerate(grid, start=1):
        figs.append(f"""
        <figure class="shot reveal" data-full="assets/full/{img}.jpg" data-index="{i}">
          <img src="assets/thumb/{img}.jpg" loading="lazy" width="800" height="1000"
               alt="{html.escape(p['title'])} — {i + 1}" />
        </figure>""")
    parts = [head(f"{p['title']} — {BRAND}",
                  f"{p['title']} — photography by {BRAND}."),
             header("archive"),
             f"""
  <h1 class="sr-only">{html.escape(p['title'])} — {c['name']} — {BRAND}</h1>
  <section class="hero hero--viewable" aria-label="{html.escape(p['title'])}" data-full="assets/full/{p['hero']}.jpg">
    <img class="hero__img" src="assets/full/{p['hero']}.jpg" alt="{html.escape(p['title'])}"
         style="object-position:{p['hero_pos']}" />
    <div class="hero__scrim" aria-hidden="true"></div>
    <a class="hero__scroll" href="#work" aria-label="Scroll to photographs">
      <span>Scroll</span>
      <span class="hero__scroll-line" aria-hidden="true"></span>
    </a>
  </section>

  <main>
    <p class="breadcrumb">
      <a href="archive.html">Archive</a><span>/</span><a href="{c['slug']}.html">{c['name']}</a><span>/</span>{html.escape(p['title'])}
    </p>
    <section class="work{' work--even' if len(grid) % 2 == 0 else ''}" id="work">
      <div class="gallery" id="gallery">{''.join(figs)}
      </div>
    </section>""",
             contact() + "\n  </main>",
             footer(),
             lightbox()]
    return "".join(parts)

def main():
    written = []
    with open("index.html", "w") as f:
        f.write(render_home())
    written.append("index.html")
    with open("archive.html", "w") as f:
        f.write(render_archive())
    written.append("archive.html")
    for z in ZINES:
        fn = f"{z['slug']}.html"
        with open(fn, "w") as f:
            f.write(render_zine(z))
        written.append(fn)
    for c in CATEGORIES:
        fn = f"{c['slug']}.html"
        with open(fn, "w") as f:
            f.write(render_category(c))
        written.append(fn)
    for p in PROJECTS:
        fn = f"{p['slug']}.html"
        with open(fn, "w") as f:
            f.write(render_project(p))
        written.append(fn)
    print(f"Generated {len(written)} pages:")
    for w in written:
        print("  " + w)

if __name__ == "__main__":
    main()
