# Vibe-coded implementation and multilingual experience (Tasks 4 and 5)

## Task 4. How the code was produced
- **Tool:** Claude (claude.ai, model Claude Sonnet 5.5), used as an agent that wrote files, ran the build and ran tests in its own Linux workspace. No other vibe-coding platform was used; Bolt.new was considered at the start and dropped by the owner's decision.
- **First prompt and first usable output:** the owner's request and answers are saved word for word in `03_AI_Evidence.pdf`. The first usable output is git commit `19365e2` ("Add first generated version") — build script, templates, four dictionaries, CSS, JavaScript.
- **Context given to the AI:** the assignment PDF, the owner's facts (education, subjects, achievements, activities, contact, future plan), the privacy rules, the language list and the colour rule, then `docs/requirements.md` and `docs/content-privacy.md` before code was written.
- **Structure:** semantic HTML (`header`, `nav`, `main`, `section`, `footer`, one `h1` per page); text only in `src/content/*.json`; one CSS file with design tokens; one small JavaScript file (language memory, menu, form checks); build script in the Python standard library.
- **Repository:** git, 7+ meaningful commits (`git log --oneline`), `README.md`, `AGENTS.md`, `LICENSE`, release tag `v1.0`.
- **Inspection and clean-up of the generated output:**
  - Dependencies: none in the site; `build.py` imports only the standard library; tests use Playwright (development only).
  - Removed or changed after inspection: the scroll-reveal animation (flicker, hidden content in print); `__pycache__` committed by mistake (now in `.gitignore`); an overstated claim that the build "can never let untranslated text through" (reworded); an overstated claim that the email address is "not in the HTML source" (reworded: it is split into pieces and joined by JavaScript).
  - No placeholder (lorem ipsum) text, no external scripts, fonts or analytics, no secrets or passwords anywhere in the repository (test T18 scans for these).
  - Fabrication check: every fact on the site comes from the owner's own messages; an independent review agent also compared dates, school names and study year across all four languages and found them consistent.

## Task 5. Multilingual and accessible experience
- **Languages:** English, Kazakh, Russian (required) and Pashto, the owner's mother tongue, which is right-to-left. Dari and Turkish are mentioned only as spoken languages.
- **Completeness:** navigation, buttons, form labels, validation messages, privacy statement, alt text, `<title>` and meta description exist in all four languages (115 keys each; the build stops if a key is missing or empty).
- **Switching:** a switcher on every page and on the chooser keeps the same page; the language is remembered (test T03, T20).
- **Declaring language:** `<html lang>` and `dir` on every page, UTF-8 meta tag and `AddDefaultCharset UTF-8` in `.htaccess` (test T02).
- **Accuracy checks:** automatic script checks per string (T04, T28); a check that nothing was left in English (T05); Kazakh-specific letters present (T06). These cannot judge wording quality. Kazakh, Russian and Pashto were drafted by Claude and have not yet been proofread by a native speaker; Pashto is the owner's native language, so he is the right person to proofread it. Remaining wording doubts are listed in `docs/ai-review-log.md`.
- **Accessibility:** skip link, landmarks with labels, visible focus outline, labelled form fields, errors announced through a live region, alt text translated, colour contrast checked (T12, T13), zoom to 400% (T26), reduced-motion support (T21).
