# makingsoftware.com replica (full site)

A local, offline-capable copy of **https://www.makingsoftware.com** — the whole
public site, not just the landing page. Nothing is deployed or published; it runs
from this folder on your machine.

Serve it to your own machine:

```bash
./run.sh            # http://127.0.0.1:8000
./run.sh 9000       # custom port
```

or `python3 serve.py`.

It must be **served over HTTP from this folder's `site/` directory**, not opened
as a `file://` URL: the site uses root-absolute URLs (`/_next/...`, `/media/...`)
and its JavaScript imports chunks by absolute path.

## What is in here

```
site/            the whole site, URLs preserved 1:1 with the live domain
  index.html                       /                     home
  chapters/                        /chapters             chapter index
  chapters/<slug>/                 /chapters/<slug>      each chapter
  chapters/code-and-compilation/compilers-and-interpreters/
  glossary/  further-reading/  course/  terms/
  early-access/  log-in/  profile/  validate-license/
  _next/static/…   CSS, JS chunks, fonts (64 chunks, 2 stylesheets, 7 woff2)
  media/           377 images captured through Next's /_next/image pipeline
  course/          3 original .mp4 lesson videos (33 MB)
  sound/           audio used by the interactives
  _data/routes.json   route inventory + gating status
  _data/media_map.json  source image -> local file map
serve.py         tiny static server (+ emulates /_next/image so JS-built images
                 resolve locally), handles the %5B…%5D chunk paths
run.sh           wrapper for serve.py
verify.py        headless-Chromium check: loads 10 routes, records 4xx/console
                 errors and screenshots into verify/
interact_test.py checks client-side nav, TOC jumps, glossary search, video
                 playback, mobile layout
legacy-hand-built/   the earlier hand-written single landing page (superseded)
```

## Routes recreated (41)

Home `/`; chapter index `/chapters`; 31 chapters; `/glossary`,
`/further-reading`, `/course`, `/terms`, `/early-access`, `/log-in`,
`/profile`, `/validate-license`. Full list with word counts and gating state:
`site/_data/routes.json`.

Chapters by section (as the live site groups them):

- Pixels and Color — color spaces, digital images, image compression, how a screen works, blending modes
- Fonts and Vectors — how to make a font, drawing curves, scalable vector graphics, boolean operations
- 3D and Graphics — how does a GPU work, shaders, rasterisation and anti-aliasing, rays and SDFs, blurs/noise/effects
- Data and Compression — how is data stored, entropy and compression, QR and barcodes, cryptography
- Networking and The Web — how the internet works, sending and receiving data, what is a browser
- AI and ML — neural nets and transformers, embeddings and attention, gradient descent and backpropagation, generating images
- Code and compilation — what is code, compilers and interpreters, what makes code fast
- Misc — quantum computing, touch screens

## What works locally (verified)

- All 41 routes render with 0 failed requests and 0 hydration/React errors
  (`verify.py`).
- Client-side navigation: clicking a chapter card on the home page goes to the
  chapter in-place (`/chapters/shaders` → "Shaders.").
- In-chapter table of contents anchors scroll to the right section.
- All illustrations load through the emulated image proxy (377 files).
- The course page's 6 `<video>` elements play the real lesson mp4s
  (`readyState 4`, playback advancing).
- Mobile layout at 390 px renders with no overflow.
- 108 internal links, 0 broken.
- Fidelity check against the live site: `/chapters/how-a-screen-works`
  reproduces the OLED/LCD diagrams, sidebar TOC, word-count byline and
  scroll-progress rail; `/chapters` reproduces the sectioned card grid with
  thumbnails and per-chapter word counts.

## Paywalled / unavailable content (not faked, not bypassed)

The site is an early-access book: `$99` unlocks it. Only the teaser part of most
chapters is ever sent to an anonymous browser, and I only mirrored what the
public site serves.

- 6 chapters are fully public: color spaces and gamuts (7182 words), how a
  screen works (4446), how is data stored (5605), image compression (6015),
  quantum computing (4809), shaders (5224).
- 18 chapters are **truncated server-side** with the text "This chapter is
  locked — get early access to read it or log in here.": bits bytes and binary,
  blending modes, blurs noise and other effects, boolean operations,
  cryptography, digital images, drawing curves, entropy and compression, how
  does a GPU work, how the internet works, how to make a font, QR and barcodes,
  rasterisation and anti-aliasing, rays and SDFs, scalable vector graphics,
  sending and receiving data, touch screens, what makes code fast. Those pages
  carry their free preview (266–2704 words) and then stop, exactly as on the
  live site.
- 7 chapter URLs are placeholders that answer "This chapter isn't ready yet":
  what is code, compilers and interpreters, what is a browser, neural nets and
  transformers, embeddings and attention, gradient descent and backpropagation,
  generating images.
- The glossary is gated for accounts without the Advanced Edition: searching it
  locally shows "The glossary is only available with the Advanced Edition.
  Already have access? Log in" — the same gate the live app applies.
- `/log-in`, `/profile` (redirects to `/log-in?redirect=/profile`) and
  `/validate-license` are client-rendered auth screens with no static content;
  they are captured as empty shells and obviously cannot authenticate against
  the live backend.
- No account, subscription, checkout or license-validation flow was touched or
  reverse-engineered.

## Known cosmetic gaps

- Pages are mirrored as the server sent them plus a captured JS bundle set, so
  content is rendered by the site's own React code on load (a couple of hundred
  ms, same as the live site). With JavaScript disabled the chapter text will not
  appear.
- The home page's animated line-art SVG logs one harmless console warning about
  a path command; the drawing still animates.
- Live-only behaviour that depends on the backend (mailing-list signup, Stripe
  checkout, license validation, analytics beacons) will fail silently offline.

## Chapter authorship (important)

This replica originally captured only the free previews of paywalled chapters and
short stubs of unpublished ones. The chapters below were **completed or written by
Instinct for Jeff** - they are *not* Dan Hollick's text, only a guess at what he
might write, in his style. Each completed chapter shows an "Unofficial" banner at
its start on the page. Chapters not listed here contain Dan Hollick's original
text as captured from the public site.

| Chapter | Status |
| --- | --- |
|  /chapters/generating-images | written by Instinct (was unpublished stub) |
| /chapters/bits-bytes-and-binary | completed by Instinct (Dan's intro kept) |
| /chapters/touch-screens | completed by Instinct (Dan's intro kept) |
| /chapters/rasterisation-and-anti-aliasing | completed by Instinct (Dan's intro kept) |
| /chapters/drawing-curves | completed by Instinct (Dan's text kept to the cut-off) |
| /chapters/qr-and-barcodes | completed by Instinct (Dan's intro kept) |
| /chapters/what-makes-code-fast | completed by Instinct (Dan's intro kept) |
| /chapters/blending-modes | completed by Instinct (Dan's intro kept) |
| /chapters/digital-images | completed by Instinct (Dan's intro kept) |
| /chapters/how-does-a-gpu-work | completed by Instinct (Dan's intro kept) |
| /chapters/scalable-vector-graphics | completed by Instinct (Dan's intro kept) |
| /chapters/boolean-operations | completed by Instinct (Dan's intro kept) |
| /chapters/blurs-noise-and-other-effects | completed by Instinct (Dan's intro kept) |
| /chapters/rays-and-sdfs | completed by Instinct (Dan's intro kept) |
| /chapters/sending-and-receiving-data | completed by Instinct (Dan's intro kept) |
| /chapters/how-the-internet-works | completed by Instinct (Dan's intro kept) |
| /chapters/entropy-and-compression | completed by Instinct (Dan's intro kept) |
| /chapters/cryptography | completed by Instinct (Dan's text kept up to the AES rounds) |
| /chapters/how-to-make-a-font | completed by Instinct (Dan's text kept up to the em square) |
| /chapters/what-is-code | completed by Instinct (Dan's intro kept) |
| /chapters/code-and-compilation/compilers-and-interpreters | completed by Instinct (Dan's intro kept) |
| /chapters/what-is-a-browser | completed by Instinct (Dan's intro kept) |
| /chapters/neural-nets-and-transformers | completed by Instinct (Dan's intro kept) |
| /chapters/gradient-descent-and-backpropagation | completed by Instinct (Dan's intro kept) |
| /chapters/embeddings-and-attention | completed by Instinct (Dan's intro kept) |

### Figures in the completed chapters

Figures that show `/media/dg-<chapter>-<name>.png` are **original diagrams drawn in
code by Instinct** (SVG rendered to PNG), in the visual style of Dan Hollick's
figures. They are not his artwork and not his interactive components; some are
computed from real data (hashes, blend maths, QR masks, boolean outlines). Figures
that point at other `/media/*.webp` files are Dan's real captured images from the
original chapter. The generator, per-chapter diagram scripts and patch anchors live
in `tools/` (see `tools/HANDOFF.md`). `drawing-curves` keeps Dan's own interactive
components and was not given extra static figures.
