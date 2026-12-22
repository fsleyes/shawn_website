#!/usr/bin/env python3
"""
Static site generator for the Shawn Wang photography portfolio.

Structure:
  index.html            The four projects side by side (4:5 covers)
  <zine>.html           One project — title, then the zine's spreads
  <shoot>.html          One shoot — every photo whole, in one column
  works/archive/portraits/travel/misc.html   Old URLs, now redirects to index.html#works

Every page carries the same sidebar: Projects and Works, folded; Works opens into years
and each year into its shoots.

Everything is plain static HTML/CSS/JS; this script just keeps the pages
consistent. Edit the data below and re-run:  python3 generate.py

Image order in each shoot's `images` list == display order, on the page and in the viewer.
Reorder to re-sequence a shoot.
"""
import html

BRAND = "Shawn Wang"

# ---- works: one entry per shoot (curated sequence lives in `images`) -------
# `date` is the first day of the shoot (from the original folder name, else the photos'
# EXIF); Works groups by its year, newest first.
PROJECTS = [
    {"slug": "beach", "title": "Beach",
     "date": "2024-01-18", "cover": "claire-05",
     "images": ["claire-02", "claire-05", "claire-07", "claire-03", "claire-01",
                "claire-09", "claire-04", "claire-06", "claire-08"]},
    {"slug": "paint", "title": "Paint",
     "date": "2023-10-08", "cover": "paint-01",
     "images": ["paint-02", "paint-05", "paint-03", "paint-04", "paint-01"]},
    {"slug": "studio", "title": "Studio",
     "date": "2024-02-18", "cover": "studio-01",
     "images": ["studio-01", "studio-02", "studio-03", "studio-04"]},
    {"slug": "dunes", "title": "Dunes",
     "date": "2024-02-11", "cover": "dunes-14",
     # trimmed from 17 to 10: the dropped frames (06, 12, 11, 04, 08, 17, 15) are
     # near-duplicates of a kept one; dunes-* assets stay on disk
     "images": ["dunes-05", "dunes-14", "dunes-13", "dunes-10", "dunes-07", "dunes-02",
                "dunes-09", "dunes-03", "dunes-01", "dunes-16"]},
    {"slug": "poppies", "title": "Poppies",
     "date": "2023-04-23", "cover": "poppies-01",
     "images": ["poppies-01", "poppies-02", "poppies-03",
                "poppies-04", "poppies-05", "poppies-06"]},
    {"slug": "palos-verdes", "title": "Palos Verdes",
     "date": "2024-05-11", "cover": "palos-04",
     "images": ["palos-05", "palos-04", "palos-02", "palos-03", "palos-01",
                "palos-06", "palos-07", "palos-08", "palos-09"]},
    {"slug": "orange-tree", "title": "Orange Tree",
     "date": "2023-06-12", "cover": "orangetree-05",
     "images": ["orangetree-01", "orangetree-02", "orangetree-03",
                "orangetree-04", "orangetree-05", "orangetree-06"]},
    # neon mirror set turning into stark white tile
    {"slug": "bathroom-lights", "title": "Bathroom Lights",
     "date": "2024-05-14", "cover": "bathroom-02",
     "images": ["bathroom-04", "bathroom-01", "bathroom-02", "bathroom-03",
                "bathroom-06", "bathroom-05", "bathroom-07"]},
    {"slug": "idaho", "title": "Idaho",
     "date": "2024-07-07", "cover": "idaho-01",
     "images": ["idaho-01", "idaho-02", "idaho-03", "idaho-04"]},
    {"slug": "salton-sea", "title": "Salton Sea",
     "date": "2022-07-17", "cover": "salton-01",
     "images": ["salton-07", "salton-01", "salton-04",
                "salton-03", "salton-05", "salton-06"]},
    # long-exposure light-trail portraits, most abstract to least
    {"slug": "blur", "title": "Blur",
     "date": "2026-08-29", "cover": "blur-06",
     "images": ["blur-01", "blur-02", "blur-03",
                "blur-04", "blur-05", "blur-06"]},
    {"slug": "asia", "title": "Asia",
     "date": "2024-12-13", "cover": "asia-09",
     "images": ["asia-02", "asia-01", "asia-06", "asia-09", "asia-03", "asia-12",
                "asia-04", "asia-10", "asia-07", "asia-08", "asia-11", "asia-05"]},
    {"slug": "iceland", "title": "Iceland",
     "date": "2022-07-31", "cover": "iceland-16",
     "images": ["iceland-11", "iceland-01", "iceland-06", "iceland-05", "iceland-02",
                "iceland-16", "iceland-07", "iceland-13", "iceland-03", "iceland-12",
                "iceland-08", "iceland-19", "iceland-04", "iceland-18", "iceland-09",
                "iceland-14", "iceland-10", "iceland-17", "iceland-15", "iceland-20"]},
    {"slug": "xinjiang", "title": "Xinjiang",
     "date": "2026-06-20", "cover": "xinjiang-01",
     # town and its people -> roadside edge (19 echoes the camera in 08) -> open desert
     # -> the mountain park (12 echoes the camera again) -> two figures on the lakebed
     "images": [f"xinjiang-{i:02d}" for i in
                (1, 2, 3, 4, 5, 6, 7, 8, 19, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)]},
    # high desert -> abandonment -> the river
    {"slug": "boise", "title": "Boise",
     "date": "2024-07-06", "cover": "boise-07",
     "images": ["boise-01", "boise-07", "boise-02", "boise-03",
                "boise-04", "boise-05", "boise-06"]},
    # black-and-white city breaking into warm color
    {"slug": "seattle", "title": "Seattle",
     "date": "2023-12-01", "cover": "seattle-07",
     "images": ["seattle-04", "seattle-01", "seattle-02", "seattle-05",
                "seattle-03", "seattle-06", "seattle-07"]},
    {"slug": "home", "title": "Home",
     "date": "2022-11-22", "cover": "home-08",
     "images": ["home-09", "home-01", "home-03", "home-02", "home-05", "home-07",
                "home-04", "home-06", "home-10", "home-08", "home-11", "home-12", "home-13"]},
    {"slug": "lighthouse-bell-works", "title": "Lighthouse & Bell Works",
     "date": "2025-08-06", "cover": "lighthouse-09",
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

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'"
           "%3E%3Crect width='32' height='32' fill='%231c1a17'/%3E%3Ccircle cx='16' cy='16' r='8'"
           " fill='none' stroke='%23f6f3ee' stroke-width='1.5'/%3E%3Cline x1='16' y1='8' x2='16'"
           " y2='24' stroke='%23f6f3ee' stroke-width='1.5'/%3E%3Cline x1='8' y1='16' x2='24' y2='16'"
           " stroke='%23f6f3ee' stroke-width='1.5' transform='rotate(45 16 16)'/%3E%3C/svg%3E")

# ------------------------------------------------------------------ helpers
def shoots_by_year():
    """{year: [shoots]} — newest year first, newest shoot first within a year."""
    years = {}
    for p in sorted(PROJECTS, key=lambda p: p["date"], reverse=True):
        years.setdefault(p["date"][:4], []).append(p)
    return years

def jpeg_size(path):
    """(width, height) from a JPEG's header, so every <img> can reserve its space."""
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i < len(data) - 9:
        marker = data[i + 1]
        if data[i] != 0xFF or marker == 0xFF:
            i += 1
        elif marker in (0xC0, 0xC1, 0xC2):
            return (int.from_bytes(data[i + 7:i + 9], "big"),
                    int.from_bytes(data[i + 5:i + 7], "big"))
        elif marker == 0x01 or 0xD0 <= marker <= 0xD9:
            i += 2
        else:
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    raise ValueError(f"no size found in {path}")

SERIF_FONT = ('\n  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
              'family=Libre+Baskerville&display=swap" />')

def head(title, desc, body_class=""):
    cls = f' class="{body_class}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}" />
  <link rel="icon" href="{FAVICON}" />
  <link rel="stylesheet" href="styles.css" />{SERIF_FONT}
</head>
<body{cls}>"""

def header():
    return f"""
  <header class="site-header" id="top">
    <a class="wordmark" href="index.html" aria-label="{BRAND} — home">{BRAND}</a>
    <nav class="nav" aria-label="Primary">
      <a class="nav__link" href="index.html" aria-current="true">Photography</a>
      <a class="nav__link" href="#contact">Contact</a>
    </nav>
  </header>"""

def sidebar(current=None):
    """The navigation on every page: two words, and everything folds out of them.
    `current` is the slug of the project or shoot on screen; its branch starts open."""
    def opened(on):
        return " open" if on else ""

    def link(slug, title, peek=None):
        here = ' aria-current="page"' if slug == current else ""
        data = f' data-peek="assets/full/{peek}.jpg"' if peek else ""
        return (f'<li><a class="side__name serif" href="{slug}.html"{data}{here}>'
                f'{html.escape(title)}</a></li>')

    # the section you're in is black: Works on a shoot page, otherwise Projects
    in_works = any(p['slug'] == current for p in PROJECTS)
    def active(on):
        return " is-active" if on else ""

    projects = "".join(f"\n            {link(z['slug'], z['title'])}" for z in ZINES)
    years = []
    for year, shoots in shoots_by_year().items():
        items = "".join(f"\n                {link(p['slug'], p['title'], p['images'][0])}"
                        for p in shoots)
        # ids are prefixed so that index.html#2024 opens the year without scrolling to it
        years.append(f"""
            <details class="year" id="year-{year}" name="year"{opened(any(p['slug'] == current for p in shoots))}>
              <summary>{year}</summary>
              <ul>{items}
              </ul>
            </details>""")
    return f"""
    <nav class="side" aria-label="Photography">
      <details class="side__group side__group--projects{active(not in_works)}" id="side-projects"{opened(any(z['slug'] == current for z in ZINES))}>
        <summary class="side__label">Projects</summary>
        <ul>{projects}
        </ul>
      </details>
      <details class="side__group side__group--works{active(in_works)}" id="side-works"{opened(any(p['slug'] == current for p in PROJECTS))}>
        <summary class="side__label">Works</summary>
        <div class="side__years">{''.join(years)}
        </div>
      </details>
    </nav>"""

def contact():
    return """
  <section class="contact" id="contact">
    <p class="eyebrow">Contact</p>
    <a class="contact__email" href="mailto:shawn.wang.1667@gmail.com">shawn.wang.1667@gmail.com</a>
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
  </div>"""

def page(title, desc, main, current=None, body_class="", viewer=False):
    """Header, the sidebar beside the page's content, then contact and footer."""
    return "".join([
        head(title, desc, body_class), header(),
        '\n  <div class="shell">', sidebar(current),
        f'\n    <main class="content">{main}\n    </main>\n  </div>',
        contact(), footer(), lightbox() if viewer else "",
        '\n\n  <script src="script.js"></script>\n</body>\n</html>\n'])

# ------------------------------------------------------------------ pages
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
    """Home = the projects side by side, every cover cropped to the same 4:5."""
    covers = []
    for z in ZINES:
        img, *box = z["spreads"][0][0]
        picture = plate_img(img, box, "(max-width: 720px) 45vw, (max-width: 1099px) 30vw, 18vw",
                            "", lazy=False)
        covers.append(f"""
          <a class="cover" href="{z['slug']}.html">
            {picture}
            <span class="serif cover__title">{html.escape(z['title'])}</span>
          </a>""")
    main = f"""
      <h1 class="sr-only">{BRAND} — Photography</h1>
      <div class="landing" id="landing">
        <div class="covers">{''.join(covers)}
        </div>
        <img class="landing__peek" id="peek" alt="" />
      </div>"""
    return page(f"{BRAND} — Photography", f"Photography by {BRAND}.", main, body_class="home")

def render_zine(z):
    title = html.escape(z["title"])
    spreads, n = [], 0
    for s, spread in enumerate(z["spreads"]):
        plates = []
        for img, *box in spread:
            n += 1
            x, y, w, h = box
            picture = plate_img(img, box, f"(max-width: 720px) 90vw, {round(w * 0.8)}vw",
                                f"{title} — {n}", lazy=s > 0)
            plates.append(f"""
          <a class="plate" href="assets/full/{img}.jpg" data-full="assets/full/{img}.jpg"
             style="--x:{x}%;--y:{y}%;--w:{w}%;--h:{h}%">
            {picture}
          </a>""")
        spreads.append(f"""
        <div class="spread">{''.join(plates)}
        </div>""")
    main = f"""
      <h1 class="page-title serif">{title}</h1>
      <div class="zine">{''.join(spreads)}
      </div>"""
    return page(f"{z['title']} — {BRAND}", f"{z['title']} — a photography project by {BRAND}.",
                main, current=z["slug"], viewer=True)

def render_project(p):
    """One shoot: every photo whole, in a single column, in `images` order."""
    title = html.escape(p["title"])
    shots = []
    for i, img in enumerate(p["images"]):
        width, height = jpeg_size(f"assets/full/{img}.jpg")
        small, _ = jpeg_size(f"assets/thumb/{img}.jpg")
        load = "" if i == 0 else ' loading="lazy"'
        sizes = f"(max-width: 720px) 90vw, {70 if width > height else 40}vw"
        shots.append(f"""
        <a class="shot" href="assets/full/{img}.jpg" data-full="assets/full/{img}.jpg" style="--ar:{width / height:.4f}">
          <img src="assets/full/{img}.jpg" srcset="assets/thumb/{img}.jpg {small}w, assets/full/{img}.jpg {width}w"
               sizes="{sizes}" width="{width}" height="{height}" alt="{title} — {i + 1}"{load} />
        </a>""")
    main = f"""
      <h1 class="page-title serif">{title} <span>{p['date'][:4]}</span></h1>
      <div class="shots">{''.join(shots)}
      </div>"""
    return page(f"{p['title']} — {BRAND}", f"{p['title']} — photography by {BRAND}.",
                main, current=p["slug"], viewer=True)

def render_redirect():
    """A page that used to exist (Works, Archive, Portraits, Travel, Misc). The list it held is
    now in the sidebar, so send people home with Works open (works.html#2024 keeps its year)."""
    to = "index.html#works"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>{BRAND}</title>
  <meta name="robots" content="noindex" />
  <link rel="canonical" href="index.html" />
  <meta http-equiv="refresh" content="0; url={to}" />
  <script>location.replace("index.html" + (location.hash || "#works"));</script>
</head>
<body><a href="{to}">{BRAND}</a></body>
</html>
"""

def main():
    pages = {"index.html": render_home()}
    for old in ("works", "archive", "portraits", "travel", "misc"):
        pages[f"{old}.html"] = render_redirect()
    for z in ZINES:
        pages[f"{z['slug']}.html"] = render_zine(z)
    for p in PROJECTS:
        pages[f"{p['slug']}.html"] = render_project(p)
    for name, text in pages.items():
        with open(name, "w") as f:
            f.write(text)
    print(f"Generated {len(pages)} pages:")
    for name in pages:
        print("  " + name)

if __name__ == "__main__":
    main()
