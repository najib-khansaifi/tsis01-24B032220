# Design

Editable sources: Mermaid files `docs/diagrams/*.mmd` (PNG renders next to them); wireframe generator `docs/diagrams/wireframes/make_wireframes.py` (SVG and PNG output).

## Sitemap and wireframes
Sitemap source: `docs/diagrams/sitemap.mmd`. Low-fidelity wireframes for desktop and mobile (home and contact): `docs/diagrams/wireframes/desktop-home.svg`, `mobile-home.svg`, `desktop-contact.svg`, `mobile-contact.svg`.

![sitemap](diagrams/sitemap.png)
![desktop home](diagrams/wireframes/desktop-home.png)
![mobile home](diagrams/wireframes/mobile-home.png)

## UML diagrams
| Diagram | Source |
|---|---|
| Sequence diagram: language switching | `docs/diagrams/sequence-language-switch.mmd` |
| Component diagram | `docs/diagrams/component-architecture.mmd` |
| Class diagram of the build script | `docs/diagrams/class-build.mmd` |

![sequence](diagrams/sequence-language-switch.png)
![component](diagrams/component-architecture.png)

## Architecture and page structure
The site is **static**. A Python script (`tools/build.py`, standard library only) combines HTML templates (`tools/source/templates`) with one JSON dictionary per language (`tools/source/content/{en,kk,ru,ps}.json`, 115 keys each) and writes 20 finished pages (4 languages x 5 pages) plus a language chooser and a 404 page into `src/`. The folder `src/` is uploaded unchanged to InfinityFree `htdocs`. The browser needs no server code, no database and no third-party service.

- Content is separated from presentation: text only in JSON; layout in templates; look in one CSS file; behaviour in `js/main.js`.
- Pages: Home (`data-section="intro"`), Education (`education`, `subjects`), Projects (`projects`), About (`activities`, `plans`), Contact (`contact`, `privacy`), plus a chooser at `/` and a 404 page.
- Colours: palette approximated from Claude's own interface (ivory, slate, clay orange); no logos or brand assets are used. Text pairs are checked for WCAG AA by test T-13, which reads the real CSS.
- Right-to-left Pashto uses CSS logical properties so one stylesheet serves all languages.

## Navigation
One header on every page with five links; the current page is marked `aria-current="page"`. On phones the links collapse behind a Menu button (`data-testid="menu"`, `aria-expanded`, Escape closes). A skip link is the first Tab stop.

## Language switching
Every page has a switcher with links to the same page in the other languages (`data-testid="lang-kk"`, `lang-ru`, `lang-en`, plus `lang-ps`). They are plain HTML links, so switching works without JavaScript, and each target page declares `<html lang>` and `dir`. The chosen language is remembered in `localStorage` and the chooser page at `/` redirects to it; `/?choose` shows the chooser again.

## Storage
Nothing is stored on a server. The only browser storage is the two-letter language code. The contact form opens the visitor's own mail application (`mailto:`); no message is sent to or kept by the site.

## Design decisions and trade-offs
**D1. Pre-rendered pages per language instead of loading translations in the browser.**
- Why: correct `lang`, `<title>` and description in the HTML itself; works with JavaScript off; no flash of untranslated text; good for screen readers.
- Cost: 20 files instead of 5; every change needs a rebuild. The build checks that dictionaries stay in sync (same keys, right script per string).

**D2. `mailto:` form instead of a PHP or third-party form backend.**
- Why: nothing is stored (best privacy), no secrets, no spam endpoint, nothing to attack on a free host.
- Cost: depends on the visitor having a mail app; long Cyrillic/Pashto messages become very long links (the form refuses encoded links over 2000 characters and says so); no delivery confirmation.

**D3. Plain HTML/CSS/JS without a framework or CSS library.**
- Why: tiny pages (under 300 KB each, test T-19), no dependencies to patch, simple to explain.
- Cost: more hand-written CSS than with Bootstrap or Tailwind; less reuse.

**D4. No login or private area.**
- Why: the assignment gives no credit for a cosmetic login and nothing private is published.

## Reused components
| Component | Use | Source / owner | Licence |
|---|---|---|---|
| Python 3 standard library | `tools/build.py` | Python Software Foundation | PSF licence |
| Playwright for Python and Chromium | tests only | Microsoft / Google | Apache-2.0 / BSD |
| Mermaid CLI | renders diagram PNGs (development) | Mermaid contributors | MIT |
| System fonts (nothing downloaded) | text | installed on the visitor's device | – |
| Portrait photograph | Home page | the owner | all rights reserved by the owner |
| CSS, JS, logo "SN", favicon, wireframes, text | whole site | written for this project with Claude | MIT (`LICENSES.md`) |

The published site loads no third-party code, fonts, images or analytics.
