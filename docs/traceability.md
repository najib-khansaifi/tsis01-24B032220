# Requirements traceability (Task 6)

Automated run: 2026-12-04 17:24 (Asia/Almaty), Chromium (Google Chrome, headless) via Playwright, against a local copy of `dist/`. Result: **28/28 passed.** Raw data: `docs/test-results.json`. Regenerate this file with `python3 docs/make_traceability.py`.

| Acceptance criterion | Test(s) | Result |
|---|---|---|
| **AC-01** Given I open the English home page, When it loads, Then I see his name, role, introduction, a photo with alt text, and buttons to Educati... | T01, T23 | PASS |
| **AC-02** Given I open the Education page, When it loads, Then I see KBTU with the major and study year, the high school, the teaching timeline and... | T23 | PASS |
| **AC-03** Given I choose Қазақша or Русский, When any page loads, Then all visible text, the page title and the description are in that language an... | T05, T06, T23 | PASS |
| **AC-04** Given I am on any page, When I click another language, Then I land on the same page in that language | T03 | PASS |
| **AC-05** Given I open a Pashto page, Then `lang="ps"` and `dir="rtl"` are declared and the layout is mirrored | T02, T22 | PASS |
| **AC-06** Given I open a Pashto page, Then Arabic-script text is shaped and readable (checked visually in screenshots) | T06, T22 | PASS |
| **AC-07** Given a 375 px wide screen, When any page loads, Then there is no horizontal scrolling | T07, T26 | PASS |
| **AC-08** Given a phone screen, When I press Menu, Then the navigation opens and `aria-expanded` is true; When I press Escape, Then it closes | T08 | PASS |
| **AC-09** Given I submit the form empty, with a 9-character message or with an invalid email, Then I see an error in my language and focus moves to... | T11 | PASS |
| **AC-10** Given valid input, When I press the button, Then my email app opens with the recipient, subject and UTF-8 message prepared | T11 | PASS |
| **AC-11** Given I read the HTML source, Then the full email address does not appear as one string (it is split and joined by JavaScript; this is ba... | T17 | PASS |
| **AC-12** Given I press Tab on a page, Then the first stop is a "skip to content" link that moves focus to the main content; each page has one h1, ... | T12 | PASS |
| **AC-13** Given any text/background colour pair in the design, Then the contrast ratio is at least 4.5:1 | T13 | PASS |
| **AC-14** Given all published files, When scanned, Then no phone number, student ID or address is found and the photo has no EXIF/GPS data | T17 | PASS |
| **AC-15** Given any page loads, Then no request goes to a third-party domain, no inline script/style exists and a Content-Security-Policy is present | T18, T19 | PASS |
| **AC-16** Given I open a missing URL on the live site, Then I see the 404 page with links to all four languages | T16 | PASS |
| **AC-17** the site stays usable without JavaScript | T15 | PASS |
| **AC-18** reduced-motion preference disables animations | T21 | PASS |
| **AC-19** the chosen language is remembered | T20 | PASS |
| **AC-20** every page has a unique translated title and description | T14 | PASS |
| **AC-21** all required content is present on each page in each language | T04, T23 | PASS |

AC-06 (Arabic-script shaping) is also judged by eye on the screenshots in `evidence/screens/`; the container used fallback fonts, so it must be re-checked on the live site.

## All executed tests

| ID | Test | Result |
|---|---|---|
| T01 | All 20 pages, chooser, 404 and assets return HTTP 200 | PASS |
| T02 | <html lang>, dir (rtl for Pashto) and UTF-8 are correct on every page | PASS |
| T03 | Language switcher is on all 20 pages, keeps the current page, and works by click | PASS |
| T04 | All 4 dictionaries have the same 115 keys, none empty, each string in the right script; no placeholders left in HTML | PASS |
| T05 | No kk/ru/ps string is left identical to English (except names, years, tech terms) | PASS |
| T06 | Kazakh-specific letters, Cyrillic and Arabic-script text are present and rendered | PASS |
| T07 | No horizontal scrolling and intact side margins on 20 pages at 320, 375, 768 and 1440 px wide | PASS |
| T08 | Mobile menu opens, sets aria-expanded and closes with Escape | PASS |
| T09 | Every image has non-empty translated alt text and loads | PASS |
| T10 | All internal links and #anchors resolve (no broken links) | PASS |
| T11 | Contact form validates (empty, short, bad email, too long once encoded), shows and announces translated errors, prepares a UTF-8 mailto with translated subject in all 4 languages | PASS |
| T12 | Accessibility: one h1, no heading jumps, labeled landmarks and inputs, skip link works by keyboard | PASS |
| T13 | WCAG AA contrast from the real CSS: text >= 4.5:1, input borders and focus outline >= 3:1, and the input border really uses that colour | PASS |
| T14 | Every page has its own translated <title> and meta description | PASS |
| T15 | With JavaScript disabled: text, navigation and language links work; form hidden with a fallback message | PASS |
| T16 | 404 page is friendly and shows a way home in all four languages | PASS |
| T17 | Privacy: no phone, student ID or address published; photo has no EXIF/GPS; the full email address is not written in any script | PASS |
| T18 | Security: CSP on every page, no inline scripts/styles/handlers, no secrets, HTTPS redirect rule present | PASS |
| T19 | Performance/privacy: no third-party requests and every page weighs under 300 KB | PASS |
| T20 | Chooser shows 4 language cards, remembers the choice, and ?choose shows the cards again | PASS |
| T21 | Animations: hero entrance + smooth scrolling for everyone; both switched off under prefers-reduced-motion; the animation never changes opacity | PASS |
| T22 | Pashto pages are laid out right-to-left (text direction rtl, brand on the right, language switcher on the left) | PASS |
| T23 | All required website content (education, subjects, achievements, hobbies, activities, plans, projects, privacy) is visible on its page in all 4 languages | PASS |
| T24 | Anchor link 'Read more' -> #teaching lands with the heading visible (phone, small laptop, desktop; 4 languages) | PASS |
| T25 | Every card and text block is fully opaque immediately after load, on screen and in print (6 fresh loads) | PASS |
| T26 | At 320x256 (about 400% zoom) the header is not sticky and the last menu item can be scrolled into view | PASS |
| T27 | .htaccess: loop-safe HTTPS redirect with query string kept, 404 page exists, UTF-8 and no folder listing (static check only) | PASS |
| T28 | Negative test: the build rejects Russian in the Kazakh file, Dari in the Pashto file and Kazakh letters in the Russian file | PASS |

## Not covered by automation
- Deployed-site checks (HTTPS, hosted `.htaccess`, real 404 handling): to be done on the live URL and recorded in the report.
- Manual test by another person: see `docs/manual-testing.md` (status shown there).
- Browser compatibility: Chromium only in automation; Firefox and Safari were not tested.
- Quality of Kazakh, Russian and Pashto wording: needs a human reader.
