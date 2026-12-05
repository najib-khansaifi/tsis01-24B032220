# AI workflow and agentic review

## Context given to the agent
The reviewer was a separate Claude agent (Claude Sonnet 5.5, claude.ai agent mode) started without knowledge of how the code was written. It received: the project description and stack, the hosting target (InfinityFree, Apache, free plan, HTTPS), the list of files to read (build script, JavaScript, CSS, templates, `.htaccess`, dictionaries, tests), the requirement and privacy documents, the areas to check (correctness, security, privacy, accessibility, i18n, responsive layout, deployment risks, weak tests), and rules: read only, at most 12 findings ranked by severity, file and line, a concrete failure scenario and a suggested fix, and a statement of confidence. The exact prompt and complete response are in `ai/exchange-06.md`. The author checked every finding by reading the code or reproducing it in headless Chrome before acting. The reviewer's line numbers were partly wrong, so each finding was re-located by hand.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Refuse mailto links that are too long for Cyrillic/Pashto messages (1000 Cyrillic letters become about 6000 characters) | accepted | Reproduced the arithmetic; many mail apps fail above about 2000 characters | commit 13fd2ca, `tools/source/js/main.js`, tests T-11, T-30 |
| R-02 | Anchor links land under the sticky header | accepted | Reproduced in Chrome at 375 and 1280 px: heading hidden behind header | commit 13fd2ca, `tools/source/css/style.css` (scroll-padding), test T-24 |
| R-03 | Header fills a 320x256 screen (400% zoom) and the open menu cannot be scrolled | accepted | Measured 206 px closed and 439 px open in a 256 px viewport | commit 13fd2ca, CSS, test T-26 |
| R-04 | Form borders fail the 3:1 non-text contrast (2.11:1) | accepted | Computed from the colours | commit 13fd2ca, test T-13 (reads the real CSS) |
| R-05 | Printing hides cards that fade in on scroll: force opacity in the print styles | corrected | A print-only fix would leave a flicker bug on screen that test T-25 exposed, so the scroll-reveal animation was removed entirely and a transform-only entrance kept | commits 13fd2ca and cb17f37, tests T-21, T-25 |
| R-06 | The build check can pass wrong-language text; add a per-string script check | corrected | The first version wrongly rejected 5 short correct Pashto strings, so the Pashto-letter rule was limited to strings of 60+ characters and a negative test was added | commit 13fd2ca, `tools/build.py`, test T-28 |
| R-07 | Change the Russian greeting "Привет, я" to a formal form | rejected | Correct and friendly Russian for a student portfolio; style judgement kept as the owner's decision | `tools/source/content/ru.json` key `home.hello` unchanged |
| R-08 | Add a Content-Security-Policy HTTP header with `frame-ancestors` | rejected | The free host gives limited control over headers and `mod_headers` may be missing; the CSP stays as a meta tag and the limitation is documented | `docs/06_deployment.md`, `src/.htaccess` |
| R-09 | Reword "Қызмет" heading and the Russian privacy heading | accepted | More natural wording | commit 13fd2ca, `kk.json`, `ru.json` |
| R-10 | Privacy document overstates email protection | accepted | The HTML still contains the split pieces | `docs/02_content_privacy.md`, test T-31 |

Left open and disclosed: Pashto grammar (gender agreement in "یوه ... مرکز") and Kazakh/Pashto wording need a native proofreader; the owner must confirm the claim about teaching at a learning center; the HTTPS redirect cannot be tested before upload (fallback in `docs/06_deployment.md`).
