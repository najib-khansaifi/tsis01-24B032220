---
id: 6
date: 2026-12-04
tool: Claude (claude.ai agent mode)
model: Claude Sonnet 5.5
stage: review
---
## Prompt summary
Independent agent reviews the code against requirements, security, accessibility, i18n, deployment and test quality (at most 12 findings).

## Exact prompt
~~~~text
You are an independent code reviewer. Review the static personal-portfolio website in /home/claude/portfolio. Do NOT modify any files; only read and report.

Context: a student's Software Engineering course project. Plain HTML/CSS/JS, pre-rendered by build.py from templates in src/templates and four JSON dictionaries in src/content (en, kk, ru, ps; Pashto is right-to-left). Output goes to dist/. It will be hosted on InfinityFree (Apache, free plan, HTTPS). Requirements are in docs/requirements.md and privacy rules in docs/content-privacy.md.

Files to read: build.py, src/js/main.js, src/js/chooser.js, src/css/style.css, src/templates/*.html and partials, src/.htaccess, src/content/*.json (spot-check translations), tests/run_tests.py.

Look for real defects in: correctness and bugs; security (CSP, XSS, mailto injection, open redirects, localStorage use); privacy leaks; accessibility (WCAG 2.1 AA, keyboard, screen reader, RTL); i18n problems (wrong or unnatural Kazakh, Russian or Pashto, untranslated strings, mistranslations of facts such as dates or school names); responsive layout; deployment risks on InfinityFree (paths, .htaccess, redirects, 404 page paths); and weaknesses in the tests (anything that passes but would not catch a real bug).

Rules: give at most 12 findings, ranked by severity. For each: file and line, what is wrong, a concrete failure scenario, and a suggested fix. Only report problems you verified by reading the code; say clearly when something is a judgement call or low confidence. If you want to check behaviour you may run read-only commands (for example python3 -I build.py is NOT allowed since it rewrites dist; use grep, cat, and python3 -I for parsing only). Finish with a one-paragraph overall verdict.
~~~~

## Complete response
~~~~text
I read every file you listed and found 11 defects, ranked below. I did not modify any files. For runtime checks I loaded the existing `dist/` pages in headless Chrome over `file://` and wrote only to the scratchpad. I did not run `build.py`, so `dist/` may differ from the current `src/` (I did not compare them).

I found no XSS, mailto-injection or open-redirect defect.
- **Template output:** `build.py` escapes every dictionary value, and the only unescaped HTML comes from the build script itself.
- **mailto:** the subject and body go through `encodeURIComponent`, and the recipient is a constant.
- **Chooser redirect:** the stored language is checked against `^(en|kk|ru|ps)$` before `location.replace`.
- **localStorage:** it holds only that two-letter language code, which the privacy page discloses.

## Findings (most severe first)

**1. A long non-Latin message makes the mailto link too long, so the email app may silently fail.** (Medium-high; the encoding arithmetic is verified, the client limits are from memory.)
- Where: `src/js/main.js:241-249`, with `maxlength="1000"` in `contact.html:36`.
- Problem: Cyrillic and Pashto characters take 2 bytes each, which becomes 6 characters when percent-encoded. A 1000-character Russian or Pashto message gives a URL of about 6000 characters. I confirmed that figure with `quote('Я'*1000)`.
- Failure: Outlook and the Windows mailto handler commonly fail or truncate somewhere around 2000 characters. A Russian or Pashto visitor typing about 350 characters gets a "Your email app should open…" message and then nothing opens, or the body is cut off.
- Fix: check `url.length` before navigating, around 1800. If it is too long, show a translated error asking the visitor to shorten the message or copy it, or lower the effective limit to what fits.
- Related: `form-ok` (`main.js:246`) is shown before anything is known to have worked.

**2. Anchor jumps land underneath the sticky header.** (Medium; verified in Chrome.)
- Where: `style.css:84` and `style.css:32`. There is no `scroll-padding-top` or `scroll-margin-top` anywhere in the file.
- Failure: "Read more" on the home page links to `education.html#teaching`. At 375 px wide the header bottom is at y=117 and the "Teaching experience" heading is at y=24, so it is hidden. At 1280 px the header is 67 px tall and the heading is at 48. "Back to top" (`#main`) has the same problem.
- Fix: `html { scroll-padding-top: 140px }`, or `scroll-margin-top` on `[id]`, and match it to the header height.

**3. The sticky header takes over the viewport on small or zoomed screens, and the open menu cannot be scrolled.** (Medium; verified.)
- Where: `style.css:84` and `style.css:118-122`.
- Problem: the header is sticky and has no `max-height` or `overflow`. At a 320x256 viewport, which is roughly 400% zoom or a landscape phone, it is 206 px tall closed and 439 px tall with the menu open. That is more than the 256 px viewport, and a sticky element cannot be scrolled out of the way.
- Failure: the lower menu items cannot be reached, and a closed header covers 80% of the screen. This affects WCAG 1.4.10 reflow and 1.4.4 resize.
- Fix: make the header `position: static` below about 780 px or when the viewport is short. Alternatively give the open nav `max-height: calc(100vh - …); overflow-y: auto`.

**4. Form field borders fail WCAG 1.4.11 non-text contrast.** (Medium; computed.)
- Where: `style.css:203`.
- Problem: the input border is `#B0AEA5` on a `#FAF9F5` field background, a ratio of 2.11:1. The required minimum is 3:1. The border is the only visual boundary for the fields.
- Why the tests miss it: T13 only checks text pairs, never UI-component boundaries.
- Fix: use a border of about `#8A887F` or darker, or the existing `--muted` (`#73726C`, 4.58:1).

**5. Form errors and the success message may not be announced by screen readers.** (Low-medium; a judgement call on assistive-technology behaviour.)
- Where: `main.js:236` and `main.js:246`, with `contact.html:27`, `contact.html:32`, `contact.html:37` and `contact.html:40`.
- Problem: the errors and the `role="status"` box are inside `hidden` elements that already hold their text. Un-hiding them is not a content change inside an existing live region, and NVDA and JAWS often stay silent.
- Effect: only the first invalid field is announced, through focus plus `aria-describedby`. The success message is probably not announced at all.
- Fix: keep an always-present, empty `role="status"` or `aria-live="polite"` container and write the text into it with JS. Alternatively add an error summary with `role="alert"`.

**6. Printing hides content that has not been scrolled into view.** (Low-medium; mechanism verified.)
- Where: `style.css:225` and the `@media print` block at `style.css:233`.
- Problem: the print block does not undo `.js .reveal { opacity: 0 }`. In Chrome print emulation of `about.html`, the last `.plan` element was at about 0.0006 opacity.
- Failure: anyone printing or saving a page to PDF for an assessor gets blank cards below the fold.
- Fix: add `.reveal { opacity: 1 !important; transform: none !important }` inside `@media print`.

**7. Deployment: the HTTPS rule is unverified on the host, and `.htaccess` is never exercised by any test.** (Low-medium; I cannot confirm InfinityFree's behaviour.)
- Where: `src/.htaccess:4-7`, `src/.htaccess:16-20` and `src/.htaccess:10`.
- Problem: the redirect happens only when `%{HTTPS}` is not "on" and `X-Forwarded-Proto` is not "https". If InfinityFree's proxy sets neither on HTTPS requests, every request redirects to itself and the whole site goes into a redirect loop.
- Smaller points:
  - `REQUEST_URI` drops the query string, so `/?choose` loses its parameter on the redirect.
  - The `<IfModule mod_headers.c>` wrapper skips the security headers silently if the module is missing.
  - The CSP exists only as a `<meta>` tag, so it cannot set `frame-ancestors`.
  - There are no cache-busting query strings and no compression or caching rules.
  - Test T16 loads `/404.html` directly, so it never checks that the `ErrorDocument` path works.
- Fix: after upload, test `http://` and `https://` immediately and keep a copy of the file without the redirect to fall back on. Use `%{REQUEST_URI}?%{QUERY_STRING}` handling (the `[QSA]` flag). Optionally add a CSP header.

**8. The translation checks would pass with the wrong language, and the build overclaims.** (Medium for test quality.)
- Where: `build.py:11-12`, `check_dictionaries` at `build.py:47-59`, and `run_tests.py` T05 and T06.
- Problem:
  - The `build.py` docstring says "an untranslated string can never reach the live site". The build only checks that keys exist and are non-empty.
  - T05 only compares each string against the English one.
  - T06 checks at least 6 of the 9 Kazakh letters in the whole of `kk.json` combined.
- Failure: a Russian sentence pasted into `kk.json`, or Dari text pasted into `ps.json`, passes the build and all 23 tests.
- Fix: per key, require the expected script. Cyrillic for `kk` and `ru`, Arabic-script for `ps`, with an allow-list for names and tech terms. Add per-string Kazakh-letter heuristics. Correct the docstring.

**9. Other tests that pass but would not catch a real bug.** (Medium-low.)
- **NFR-01 and T07:** requirement NFR-01 says the pages work from 320 px, but T07 tests 375, 768 and 1440 only.
- **Layout at 320 px:** at 320 px the `.cards-2` grid (`minmax(300px,…)`) inside a 280 px wrapper makes cards run flush to the right edge and break the 20 px gutter. No test sees it. I measured no overflow at 320 px.
- **T13:** it hard-codes the hex colours instead of reading `style.css`, so changing the CSS would not change the result. It also has no non-text checks.
- **T17:** the `emails` variable is computed and never asserted.
- **T21:** it tests only reduced motion. The normal reveal path, with cards hidden then revealed on scroll, is untested.
- **T11:** it uses a short message only (finding 1) and never checks the translated subject.
- **Chrome path:** `CHROME = "/usr/bin/google-chrome"` is hard-coded, so the suite fails on an assessor's machine.
- **Build failure:** on a template error, `build.py` has already deleted `dist/` and returns with a half-written one.

**10. The email obfuscation is weak, and the privacy doc overstates it.** (Low.)
- Where: `contact.html:16`, `docs/content-privacy.md` and test T18.
- Problem: the HTML contains `data-user="najeebsaifi5"`, `data-domain="gmail.com"` and the text `najeebsaifi5 [at] gmail [dot] com`.
- Effect: simple scrapers that recognise "[at]/[dot]" patterns, or join adjacent data attributes, get the address. The privacy doc's "so it is not in the HTML source" holds only for the exact string, which is all T18 searches for. The mitigation is fine for coursework, but the claim should be worded honestly.
- Fix: reword the claim in the privacy doc, or drop the `[at]` fallback and the attribute split in favour of splitting and reassembling in JS only.

**11. Content and translation points for the owner to review.** (Low confidence and judgement calls; native review is needed.)
- **Possibly stale present-tense claim:**
  - `home.c3.d` and `about.act2` say "I teach English and math at a learning center".
  - The education timeline stops at "2024–2025 Online SAT tutor" and mentions no learning center.
  - The profile in memory also lists no learning-center job.
  - The privacy doc says every claim comes from the owner's message, so the owner should confirm this one and add or remove it consistently.
- **Pashto:**
  - "په یوه … مرکز / شرکت" (`home.c3.d`, `about.act2`, `about.plan.d`) uses the feminine oblique "یوه" with masculine nouns (مرکز, شرکت). Pashto grammar suggests "په یو …", and "مخکښه ټکنالوژیکه شرکت" looks gender-mismatched too.
  - `home.hello` is just "سلام", so the "I am" before the name is lost.
- **Kazakh:** "Қызметім" for the Activities heading reads as "my job or service", so "Қызмет түрлері" or "Белсенділігім" is more natural. "Пушту" is understood, but "пушту тілі" or "пуштун тілі" would be more idiomatic.
- **Russian:** "Привет, я" is informal for a recruiter-facing page, and "Заявление о конфиденциальности" is usually "Политика конфиденциальности". Both are fine.
- **Facts:** the dates (2022–2024, 2024–2025), school names and "3rd year" match across all four languages.

## Overall verdict

The architecture is sound for a student project. Output is escaped, the CSP and inline-code rules are enforced, privacy handling is deliberate, the Pashto layout uses logical CSS properties, and the suite is broad. The real defects sit at the edges. Anchor links and the sticky header break at mobile and zoomed sizes (findings 2 and 3). Long Cyrillic or Pashto messages can silently fail in the mailto flow (finding 1). The form-border contrast fails AA (finding 4). Several tests give false confidence: the translation checks cannot detect a wrong language, T13 hard-codes its colours, and `.htaccess` and the 404 are never exercised (findings 8 and 9). Fix findings 1 to 4 and verify the HTTPS redirect right after upload, because a redirect loop on the free host would take the whole site down. The translations look natural at a spot-check level, but a native-speaker pass over the Pashto grammar and the learning-center claim is still needed.

Files reviewed (absolute paths): `/home/claude/portfolio/build.py`, `/home/claude/portfolio/src/js/main.js`, `/home/claude/portfolio/src/js/chooser.js`, `/home/claude/portfolio/src/css/style.css`, `/home/claude/portfolio/src/templates/` (all pages and partials), `/home/claude/portfolio/src/.htaccess`, `/home/claude/portfolio/src/content/*.json`, `/home/claude/portfolio/tests/run_tests.py`, `/home/claude/portfolio/docs/requirements.md`, `/home/claude/portfolio/docs/content-privacy.md`.

Memory note: the only fact from memory that I used is in finding 11. The user's profile lists SAT teaching 2022–2024 and online tutoring 2024–2025, and no learning-center job.
~~~~

## Output used
Findings 1, 2, 3, 4, 6, 8 and the wording points (see `docs/05_ai_review.md`, R-01 to R-10).

## Problems found
Reviewer's line numbers were partly wrong; the reviewer did not know the code had been rebuilt; wording advice needs a native speaker; a CSP header is not feasible on the free host.

## Changes made
See exchange 5 and `docs/05_ai_review.md`.

## Verification sources
Each finding checked by reading the code or reproducing it in headless Chrome.
