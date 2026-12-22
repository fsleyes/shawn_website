# Style note

Read this before changing the site, so new things look and behave like the old ones.
The values live in `styles.css`; the page structure lives in `generate.py`.

## The idea

White walls, one quiet column of navigation, and the photographs whole. The interface
should be barely noticeable. When in doubt, leave it out.

## Rules that don't bend

- **The sequence is the edit.** Photo order, spread pairings and spacing are set by the
  photographer. Never re-order, re-pair or re-space them unless asked.
- **Don't crop the work.** Project and shoot pages show every photo in its full frame.
  The one exception is the home covers, all centre-cropped to **4:5** so they match.
- **No words around the pictures.** No captions, introductions, About section, photo
  counts, "next project" links, or banner images.
- **Titles name a place or a theme**, never a person.

## Navigation

- Top bar: the name (goes home), **Photography**, **Contact**. Nothing else.
- Sidebar, on every page: two words, **Projects** and **Works**. Everything unfolds from them.
  - Projects → the project names.
  - Works → years (newest first) → shoot names. One year open at a time.
- The two words only fold and unfold; they never leave the page. The name and Photography
  are the way back to the covers.
- The section you're in is black and the other grey: home and project pages are Projects,
  shoot pages are Works, and unfolding the other word moves the black to it.
- On arrival both are folded. On a project or shoot page, its branch is open and its name
  is black (on phones the sidebar stays folded so the photos come first).
- A new *kind* of work (writing, film, code…) gets its own item in the top bar, with its
  own sidebar. Don't mix it into the photography lists.

## Type

| Used for | Face | Size | Treatment |
|---|---|---|---|
| Name, top left | Helvetica Neue | 13px | bold, uppercase, tracking .16em |
| Top bar links | Helvetica Neue | 12px | regular, uppercase, tracking .16em |
| Projects / Works | Helvetica Neue | 12px | bold, uppercase, tracking .16em |
| Years | Helvetica Neue | 12px | bold, tracking .14em, with + / − |
| Project and shoot names | Baskerville | 20–27px (follows window height) | regular, line height 1.65 |
| Cover titles | Baskerville | 17–23px | regular, centred |
| Page titles | Baskerville | 22px | regular, left; year beside it in grey |

Headers are Helvetica bold uppercase; names of work are Baskerville, the face the zines use.
No third typeface. Libre Baskerville loads only as a stand-in where Baskerville is missing.

## Colour

| Token | Value | Used for |
|---|---|---|
| `--bg` | `#fff` | every page |
| `--ink` | `#141414` | text, the current item |
| `--muted` | `#75756f` | small labels at rest |
| `--soft` | `#8a8a84` | large names at rest |
| `--line` | `#e8e8e4` | the few hairlines (contact, footer) |

No accent colour. The photographs are the colour. The full-screen viewer is near-black.

## Layout

- Page side padding `clamp(20px, 3.4vw, 48px)`; header 88px (64px on phones).
- Sidebar `clamp(250px, 20vw, 300px)`; 210px on tablets.
- Home: four covers in a row from 1100px wide, otherwise two by two. All four should be
  visible without scrolling.
- Shoot pages: one centred column, 110px between photos, each no taller than the window.
- Project pages: each spread keeps the zine's 5:3 page and placement; 72px between
  spreads. On phones the photos stack in reading order.
- Under 720px Projects and Works sit side by side above the page, and opening one closes the
  other.

## Behaviour

- State is shown by grey → black, not by boxes, underlines or colour.
- Fades are short (0.2–0.4s). No scroll animations, no parallax, no autoplay.
- Hovering a shoot name on the home page previews its opening photo where the covers are.
  Nothing should *depend* on hover: every name is also a plain link.
- Clicking a photo on a project or shoot page opens the viewer (arrows, swipe, Esc).
- Respect "reduce motion", keep keyboard focus visible, and give every image `alt`,
  `width` and `height`.

## Images

Export with Pillow into `assets/full` (1500px long edge, quality 70) and `assets/thumb`
(850px, quality 68), optimised and progressive. Apply the camera's rotation first; the
export then drops all metadata, including location.

```python
from PIL import Image, ImageOps
for kind, px, q in (("full", 1500, 70), ("thumb", 850, 68)):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((px, px), Image.LANCZOS)
    im.save(f"assets/{kind}/{name}.jpg", "JPEG", quality=q, optimize=True, progressive=True)
```

## Making a change

1. Edit `generate.py`, `styles.css` or `script.js`. Never edit the `.html` files by hand.
2. Run `python3 generate.py`.
3. Look at it at laptop size and phone size before publishing: nothing scrolls sideways,
   nothing is cropped or stretched, the menu still unfolds.
4. If the change breaks one of the rules above on purpose, update this note.
