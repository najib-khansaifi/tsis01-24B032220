# Saifi Najibullah — personal portfolio

A four-language (English, Қазақша, Русский, پښتو right-to-left) static portfolio website, built with Claude (AI-assisted "vibe coding") for the KBTU Software Engineering course, TSIS #01.

- **Live site (HTTPS):** see `04_Demo.txt` / release notes
- **Vibe-coding tool:** Claude (Claude Sonnet 5.5). Bolt.new was not used.
- **Hosting:** InfinityFree free hosting with a free subdomain.

## What is inside
| Folder / file | Purpose |
|---|---|
| `src/content/*.json` | All text, one file per language (115 keys each) |
| `src/templates/` | HTML templates |
| `src/css`, `src/js`, `src/assets` | Styles, behaviour, photo |
| `src/.htaccess` | Apache settings for InfinityFree |
| `build.py` | Generates the site into `dist/` |
| `dist/` | Ready-to-upload site (20 pages + chooser + 404) |
| `tests/run_tests.py` | 28 automated browser tests |
| `docs/` | Requirements, privacy, design, diagrams (Mermaid), wireframes, traceability, AI review log, deployment, manual testing |
| `AGENTS.md` | Instructions for AI assistants |

## Run it
```
python3 build.py                                   # build into dist/
python3 -m http.server 8765 --directory dist       # open http://localhost:8765
python3 -I tests/run_tests.py                      # needs Playwright + Chromium
```
Python 3 standard library only for the build. No Node, no packages, no database.

## Features
Language chooser and a switcher on every page that keeps you on the same page; Pashto laid out right-to-left; responsive from 320 px; keyboard and screen-reader support (skip link, landmarks, live-region errors); WCAG AA colours; a contact form that opens your own email app and stores nothing; no cookies, analytics or third-party requests; entrance animation that respects "reduce motion".

## Privacy
Only name, photo, education, interests, achievements and one email address are published. No phone, address, grades or documents. See `docs/content-privacy.md`.

## Known limitations
Kazakh, Russian and Pashto text was drafted by an AI and needs native review; tested automatically in Chromium only; free-hosting limits apply. See `docs/traceability.md`.

## Licence
MIT for the code (see `LICENSE`); the portrait photograph is the owner's and is not licensed for reuse.
