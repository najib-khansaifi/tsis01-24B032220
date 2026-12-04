# AGENTS.md — instructions for AI coding assistants

## Scope
Personal portfolio of Saifi Najibullah (KBTU, Information Systems). Static website in four languages: English (en), Kazakh (kk), Russian (ru), Pashto (ps, right-to-left). Course project for Software Engineering TSIS #01. Requirements: `docs/requirements.md`. Privacy rules: `docs/content-privacy.md`. Design: `docs/design.md`.

## Repository map
- `src/content/{en,kk,ru,ps}.json` — all visible text. Every file must have the same keys.
- `src/templates/` — page templates and `partials/` (`{{key}}` = escaped text, `{{@name}}` = HTML built by build.py).
- `src/css/style.css`, `src/js/main.js`, `src/js/chooser.js`, `src/.htaccess`, `src/assets/`
- `build.py` — generates `dist/` (upload `dist/` contents to InfinityFree `htdocs/`).
- `tests/run_tests.py` — 28 automated browser tests. `docs/test-results.json` — last results.

## Commands
- Build: `python3 build.py` (fails with exit code 1 on missing keys or wrong-script text)
- Serve: `python3 -m http.server 8765 --directory dist`
- Test: `python3 -I tests/run_tests.py` (needs Python Playwright with Chromium or Chrome; set `CHROME_PATH` if needed)

## Conventions
- Never put text in templates; add a key to all four JSON files.
- No inline scripts, inline styles or inline event handlers (CSP forbids them). No third-party requests, fonts or analytics.
- Use CSS logical properties (`inline-start/end`) so Pashto RTL keeps working.
- Do not edit `dist/` by hand; rebuild.
- Animations must not change opacity of content, and must be disabled under `prefers-reduced-motion`.
- Standard library only for `build.py`; add no packages without a reason written in the commit message.

## Privacy rules (hard limits)
Publish only: name, photo, education, interests, achievements, one email address. Never publish phone number, home address, grades, documents, date of birth or other people's data. Never store passwords or tokens in the repository.

## Acceptance criteria
AC-01 to AC-21 in `docs/requirements.md`; each must map to a passing test in `docs/traceability.md` before release.

## Review rule
Verify AI-generated claims and translations yourself. Kazakh, Russian and Pashto text needs a human reader; the build only checks script, not quality.
