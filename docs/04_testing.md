# Testing, security and quality

## Automated checks

Run: 2026-12-06 04:35 (Asia/Almaty), Chromium (Google Chrome, headless) via Playwright, against a local copy of `src/`. **31/31 tests passed.** Command: `python3 -I tools/tests/run_tests.py` (site served on port 8765). Raw results: `docs/evidence/test-results.json`; one row per test in `docs/tests.csv`.

Requirements traceability (every acceptance criterion maps to at least one test and its result):

| Acceptance criterion | Test(s) | Result |
|---|---|---|
| **AC-01** Given I open the English home page, When it loads, Then I see his name, role, introduction, a photo with alt text, and buttons ... | T-01 | PASS |
| **AC-02** Given I open the Education page, When it loads, Then I see KBTU with the major and study year, the high school, the teaching ti... | T-24 | PASS |
| **AC-03** Given I choose Қазақша or Русский, When any page loads, Then all visible text, the page title and the description are in that l... | T-05 | PASS |
| **AC-04** Given I am on any page, When I click another language, Then I land on the same page in that language. | T-03 | PASS |
| **AC-05** Given I open a Pashto page, Then lang="ps" and dir="rtl" are declared and the layout is mirrored. | T-02, T-22 | PASS |
| **AC-06** Given I open a Pashto page, Then Arabic-script text is shaped and readable (checked visually in screenshots). | T-06 | PASS |
| **AC-07** Given a 375 px wide screen, When any page loads, Then there is no horizontal scrolling. | T-07, T-26 | PASS |
| **AC-08** Given a phone screen, When I press Menu, Then the navigation opens and aria-expanded is true; When I press Escape, Then it clos... | T-08 | PASS |
| **AC-09** Given I submit the form empty, with a 9-character message or with an invalid email, Then I see an error in my language and focu... | T-11 | PASS |
| **AC-10** Given valid input, When I press the button, Then my email app opens with the recipient, subject and UTF-8 message prepared. | T-30 | PASS |
| **AC-11** Given I read the HTML source, Then the full email address does not appear as one string (it is split and joined by JavaScript; ... | T-31 | PASS |
| **AC-12** Given I press Tab on a page, Then the first stop is a "skip to content" link that moves focus to the main content; each page ha... | T-09, T-12 | PASS |
| **AC-13** Given any text/background colour pair in the design, Then the contrast ratio is at least 4.5:1. | T-13 | PASS |
| **AC-14** Given all published files, When scanned, Then no phone number, student ID or address is found and the photo has no EXIF/GPS data. | T-17 | PASS |
| **AC-15** Given any page loads, Then no request goes to a third-party domain, no inline script/style exists and a Content-Security-Policy... | T-18, T-19 | PASS |
| **AC-16** Given I open a missing URL on the live site, Then I see the 404 page with links to all four languages. | T-16 | PASS |
| **AC-17** the site stays usable without JavaScript | T-15 | PASS |
| **AC-18** reduced-motion preference disables animations | T-21, T-25 | PASS |
| **AC-19** the chosen language is remembered | T-20 | PASS |
| **AC-20** every page has a unique translated title and description | T-14 | PASS |
| **AC-21** all required content is present on each page in each language | T-04, T-23 | PASS |
| **AC-22** every page has language buttons data-testid="lang-kk", lang-ru, lang-en that change <html lang>, and content blocks are marked ... | T-29 | PASS |

Extra tests without an acceptance criterion: T-10, T-27, T-28.
AC-06 (Arabic-script shaping) was also judged by eye on the screenshots in `docs/evidence/screens/`; the build container used fallback fonts, so Pashto was re-checked on the live site (docs/evidence/live/live-ps-education.png).
Browser compatibility: automation ran in Chromium only. Firefox and Safari were not tested.

## Manual user testing

Tester: Khan I. (a friend; surname shortened for privacy) · date 2026-12-06 · device/browser: iPhone 14; browser not recorded

| Task | Result | Problem seen | Correction |
|---|---|---|---|
| Open the live site and browse all pages | PASS (reported verbally) | none reported | none needed |
| Read the Kazakh and Pashto versions | PASS (reported verbally) | none reported; tester said the translations read well | none needed (a formal native proofread is still recommended) |

Tester comment: All pages are working; the Kazakh and Pashto translations are very good. (Summary given to the owner verbally and written down by the owner; individual tasks such as the menu, the contact form and the 404 page were not recorded separately.)

## Checks on the live site (https://najibullah-portfolio.gt.tc, 2026-12-05)

Done by the owner in a browser and on a phone; screenshots in `docs/evidence/live/`.

| Check | Result | Evidence |
|---|---|---|
| Open the HTTPS address and the language chooser | PASS | live-en-home.png |
| Russian home page: Cyrillic displays correctly | PASS | live-ru-home.png |
| Kazakh home and education pages: Kazakh letters display correctly | PASS | live-kk-home.png, live-kk-education.png |
| Pashto education page: text and menu run right to left | PASS | live-ps-education.png |
| Contact form, empty submit: translated errors (English, Russian) | PASS | live-en-contact-errors.png, live-ru-contact-errors.png |
| Wrong address shows the four-language 404 page | PASS | live-404.png |
| Phone layout works | PASS | reported by the owner, no screenshot |
| http:// address redirects to https:// | PASS | reported by the owner, no screenshot |
| Contact form opens the mail application | NOT TESTED | - |
| Firefox and Safari compatibility; all 20 pages one by one | NOT TESTED | - |

## Defects and corrections

| Defect | Found by | Correction | Commit |
|---|---|---|---|
| Muted text contrast 4.15:1 (below 4.5:1) | test T-13 | text colour darkened | 5b75973 |
| Input border contrast 2.11:1 (below 3:1) | AI review, then T-13 extended | border uses the darker muted colour | 13fd2ca |
| Over-long encoded mailto link for Cyrillic/Pashto | AI review, T-11 extended | refuse links over 2000 characters, translated error | 13fd2ca |
| Anchor links hidden under sticky header | AI review, new T-24 | scroll-padding | 13fd2ca |
| Sticky header filled a 320x256 screen | AI review, new T-26 | sticky only on large screens | 13fd2ca |
| Scroll-reveal animation flickered and hid content in print | T-25 | animation removed, transform-only entrance added | 13fd2ca, cb17f37 |
| Build accepted wrong-language text | AI review, new T-28 | per-string script check | 13fd2ca |
| First check wrongly rejected 5 short Pashto strings | build run | 60-character threshold for the Pashto-letter rule | 13fd2ca |
| `__pycache__` committed by mistake | author inspection | removed, `.gitignore` added | 5b0ca0a |
| Course checker markers missing | submission guide | added `data-testid`, `data-section`, favicon changed from SVG (contains an `http://` namespace) to PNG, test T-29 | see git log |

## HTTPS, input validation, secrets, authentication, failure handling, backup

| Area | What was done | Evidence |
|---|---|---|
| HTTPS | `.htaccess` redirects to https only when the proxy reports plain http (cannot loop); no `http://` text anywhere in the site | T-27 (static), T-29; live check in `docs/06_deployment.md` |
| Input validation | name, email and message checked in the browser; message length limited; encoded link length limited to 2000; all dictionary text is HTML-escaped by the build | T-11, T-30 |
| Secrets | no passwords, keys, tokens or logins in the repository or the site; no login exists | T-18 |
| Authentication | not implemented; nothing private is published | `docs/03_design.md` D4 |
| Browser-side hardening | Content-Security-Policy meta tag, no inline scripts or styles, no third-party requests | T-18, T-19 |
| Graceful failure | friendly 404 in four languages; usable without JavaScript; form shows a translated error and a fallback address | T-15, T-16, T-11 |
| Backup of source files | git repository on GitHub with tag v1.0; zip of the repository kept by the owner | git log |
