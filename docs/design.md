# Software design (Task 3)

Diagram sources (editable Mermaid) are in `docs/diagrams/*.mmd`; rendered PNGs sit next to them. Wireframe sources are `docs/wireframes/make_wireframes.py` (outputs SVG and PNG).

| Item | File |
|---|---|
| Sitemap | `docs/diagrams/sitemap.mmd` |
| Sequence diagram (language switch) | `docs/diagrams/sequence-language-switch.mmd` |
| Component diagram | `docs/diagrams/component-architecture.mmd` |
| Class diagram (build script) | `docs/diagrams/class-build.mmd` |
| Wireframes (desktop and mobile, home and contact) | `docs/wireframes/*.svg` |

## Architecture
The site is **static**. A Python script (`build.py`, standard library only) combines HTML templates (`src/templates`) with one JSON dictionary per language (`src/content/{en,kk,ru,ps}.json`, 115 keys each) and writes 20 finished pages (4 languages x 5 pages) to `dist/`. `dist/` is uploaded unchanged to InfinityFree. The browser needs no server code, no database and no third-party service.

- **Content is separated from presentation:** text lives only in the JSON files; layout in templates; look in `src/css/style.css`; behaviour in `src/js/main.js`.
- **Pages:** Home, Education, Projects (`portfolio`), About, Contact, plus a language chooser at `/` and a 404 page.
- **Navigation:** one header on every page with five links, the current page marked `aria-current="page"`; on phones the links collapse behind a Menu button (`aria-expanded`, Escape closes). A skip link is the first Tab stop.
- **Language switching:** every page has a switcher with four links to *the same page* in the other languages (`../kk/education.html`). It is plain HTML links, so it works without JavaScript. Each page declares `lang` and `dir` (`rtl` for Pashto). The chosen language is remembered in `localStorage` (key holds only `en|kk|ru|ps`); the chooser page at `/` redirects to the saved language, and `/?choose` shows the cards again.
- **Storage approach:** nothing is stored on a server. The only browser storage is the language code. The contact form opens the visitor's own mail application (`mailto:`); no message is sent to or kept by the site.
- **Right-to-left:** CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`) so one stylesheet serves all four languages.
- **Colours:** palette approximated from Claude's own interface (ivory, slate, clay orange); no logos or brand assets are used. Text pairs are checked for WCAG AA by test T13, which reads the real CSS.

## Design decisions and trade-offs

**D1. Pre-rendered pages per language instead of loading translations in the browser.**
- Chosen: build step produces separate HTML files.
- Why: correct `lang`, `<title>` and meta description in the HTML itself; works with JavaScript off; no flash of untranslated text; easy for search engines and screen readers.
- Cost: 20 files instead of 5; every change needs a rebuild; a new page means touching the PAGES list. The build checks that dictionaries stay in sync (same keys, right script per string).

**D2. `mailto:` form instead of a PHP or third-party form backend.**
- Chosen: validate in JavaScript, then open the visitor's mail app.
- Why: nothing is stored (best privacy), no secrets, no spam endpoint, no external service, and nothing to attack on a free host.
- Cost: depends on the visitor having a mail app; long Cyrillic/Pashto messages become very long URLs (the form refuses messages whose encoded link exceeds 2000 characters and says so); no delivery confirmation.

**D3. Plain HTML/CSS/JS without a framework or CSS library.**
- Why: tiny pages (under 300 KB each, test T19), no dependencies to patch, simple to explain at the demonstration.
- Cost: more hand-written CSS than with Bootstrap or Tailwind; components are not reusable outside this site.

**D4. No login or private area.**
- Why: the assignment says a cosmetic login earns no credit and none is needed; the site publishes only information the owner chose to make public.

## Reused components and licences
| Component | Use | Licence |
|---|---|---|
| Python 3 standard library | `build.py` | PSF licence |
| Playwright for Python and Chromium | tests only (development) | Apache-2.0 |
| Mermaid CLI | renders diagram PNGs (development) | MIT |
| System fonts (no web fonts downloaded) | text | installed on the visitor's device |
| Owner's photograph | Home page | owner's own work, all rights reserved |
| Everything else (CSS, JS, logo "SN", favicon, wireframes) | – | written for this project, MIT (see `LICENSE`) |

The published site loads no third-party code, fonts, images or analytics.
