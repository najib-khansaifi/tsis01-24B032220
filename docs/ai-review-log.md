# Agentic code review log (Task 7)

**Reviewer:** a separate Claude agent (Claude Sonnet 5.5) started with no knowledge of how the code was written, told to read only and not modify files, and asked to review against requirements, security, accessibility, i18n, deployment and test quality. The exact prompt and complete response are in `03_AI_Evidence.pdf` (exchange 6). The author checked every finding below against the code or by running it in Chrome before acting. The reviewer reported 11 findings; the first 8 are listed here with the action taken. Its line numbers were partly wrong, so each finding was re-located by hand.

## Accepted (3 or more)
| # | Finding | How verified | Change |
|---|---|---|---|
| 1 | Long Cyrillic/Pashto messages make a `mailto:` link of ~6000 characters; mail apps may fail silently | Computed `encodeURIComponent` length of 1000 Cyrillic letters (~6000 chars); test T11 now types 400 Cyrillic letters | `main.js` refuses links over 2000 characters and shows a translated error in a live region (`contact.err.long`) |
| 2 | Anchor links (e.g. "Read more" → `#teaching`) land under the sticky header | Opened in Chrome at 375 and 1280 px: heading at y=24 under a header ending at y=117 | `scroll-padding-top` on `html`; new test T24 for 3 screen sizes x 4 languages |
| 3 | Sticky header fills a 320x256 screen (400% zoom) and open menu cannot be scrolled | Measured header 206 px (closed) and 439 px (open) in a 256 px viewport | Header is sticky only on screens at least 780 px wide and 500 px tall; new test T26 |
| 4 | Input borders 2.11:1 contrast, below the 3:1 WCAG 1.4.11 minimum | Computed ratio from the CSS colours | Border uses the `--muted` colour (4.58:1); T13 now reads colours from the real CSS and checks the border really uses it |
| 11a | Heading "Политика конфиденциальности" wording and Kazakh heading "Қызмет түрлері" wording | Language judgement; matches usual site wording | Applied in `ru.json` and `kk.json` |

## Corrected (reviewer's fix changed)
| # | Finding | Why the suggested fix was not used as written | Final change |
|---|---|---|---|
| 6 | Cards faded in on scroll stay at opacity 0 when printed | The reviewer proposed forcing opacity in `@media print`. While testing, test T25 also exposed a visible flash and fade-out flicker on normal screens, so the print fix alone would leave a real defect | The scroll-reveal animation was removed completely; a transform-only entrance animation on the hero replaced it. T21 and T25 check that content is fully opaque on load and in print |
| 8 | Translation check overclaimed and would pass wrong-language text | The reviewer suggested a per-key script check. The first version of that check wrongly rejected 5 short, correct Pashto strings because they have no letters unique to Pashto | Per-key checks for Cyrillic/Arabic script and Kazakh-only letters; the Pashto-only-letter rule applies only to strings of 60 or more characters; the build docstring now says it cannot judge quality; negative test T28 proves the check rejects Russian in `kk.json` |

## Rejected
| # | Suggestion | Reason and evidence |
|---|---|---|
| 11b | Change Russian greeting "Привет, я" to a formal form | A personal student portfolio can use a friendly tone; the phrase is correct Russian and readable by recruiters. This is a style judgement, left as the owner's decision and flagged for review |
| 7b | Add a Content-Security-Policy HTTP header with `frame-ancestors` | InfinityFree free plan gives limited control of headers and `mod_headers` may be absent; the CSP is kept as a `<meta>` tag and the limitation is documented rather than adding a header that may silently fail |

## Left open (not fixed, disclosed)
- Pashto grammar (reviewer: gender agreement in "یوه ... مرکز") and Kazakh/Pashto wording need the owner or a native speaker. The owner's native language is Pashto.
- "Teaches English and math at a learning center" is the owner's statement; the education timeline lists SAT teaching only. The owner must confirm this claim.
- The HTTPS redirect cannot be tested before upload; a fallback is described in `docs/deployment.md`.
