# Requirements baseline and Agile plan (Task 1)

**Product:** personal portfolio website of Saifi Najibullah (KBTU, Information Systems, 3rd year).
**Course:** Software Engineering, TSIS #01 (vibe-coded personal website). **AI tool used:** Claude (claude.ai, model Claude Sonnet 5.5).

## 1. Audience, goals, scope, constraints, risks, exclusions

| Item | Decision |
|---|---|
| Target audience | (1) KBTU teachers and the course assessor; (2) future employers and internship recruiters; (3) classmates and friends who read Kazakh, Russian, English or Pashto. |
| User goals | Learn quickly who Saifi is, what he studies, what he has achieved, which languages he speaks, and how to contact him safely. |
| In scope | Five pages (Home, Education, Projects, About me, Contact + privacy) in four languages (English, Kazakh, Russian, Pashto/RTL); responsive layout; contact form that opens the visitor's own email app; deployment on InfinityFree with HTTPS. |
| Constraints | Free hosting and free subdomain only; no paid tools; static files (HTML/CSS/JS), no database; colours limited to Claude's own interface palette; individual work; deadline 6 Dec 2026 23:59. |
| Risks | Over-sharing personal data; machine-translation errors (Kazakh, Pashto); copyright of photo/fonts; hosting limitations of the free plan; running out of time. See `docs/content-privacy.md`. |
| Exclusions | Login/authentication (optional in the brief, not needed because nothing private is published), blog, comments, analytics, cookies, server-side form storage, grades or documents. |

## 2. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The home page shows the owner's name, photo (with alt text), role, a short introduction and links to Education and Contact. | Must |
| FR-02 | The Education page presents KBTU, the major (Information Systems), the study year, and the previous high school (Ariana Boys High School, Afghan Turk Maarif Schools). | Must |
| FR-03 | The Education page shows teaching experience as a timeline. | Should |
| FR-04 | The Education page lists selected subjects with accurate one-sentence descriptions. | Must |
| FR-05 | The Projects page describes projects and links only to material that is safe to publish. | Must |
| FR-06 | The About page lists achievements, interests, activities, spoken languages and future plans. | Must |
| FR-07 | The Contact page offers the email address and a form (name, email, message) that validates input and opens the visitor's own email app with the message prepared. | Must |
| FR-08 | A privacy statement explains what is and is not published. | Must |
| FR-09 | All essential content, navigation labels, buttons, validation messages and page metadata exist in English, Kazakh, Russian and Pashto. | Must |
| FR-10 | A language switcher is available on every page and keeps the visitor on the same page; the choice is remembered in the browser. | Must |
| FR-11 | Pashto pages are displayed right-to-left. | Must |
| FR-12 | A friendly 404 page links back to the site in every language. | Should |

## 3. Non-functional requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Responsiveness | Pages work without horizontal scrolling from 320 px (phone) to 1440 px (desktop); navigation collapses into a menu on phones. |
| NFR-02 | Usability | Every page is reachable in at most one click from the header; the current page and current language are marked. |
| NFR-03 | Accessibility | Semantic HTML, one h1 per page, labelled landmarks and form fields, alt text, skip link, visible keyboard focus, text contrast of at least 4.5:1 (WCAG 2.1 AA), reduced-motion support. |
| NFR-04 | Privacy | No phone number, home address, grades, documents or student ID on the pages; photo without EXIF/GPS; no cookies, analytics or third-party requests. |
| NFR-05 | Security | HTTPS only; Content-Security-Policy on every page with no inline scripts or styles; input validation in the form; email address not written in full in the HTML; no secrets in the repository. |
| NFR-06 | Performance | Each page below 300 KB in total; no external libraries or fonts. |
| NFR-07 | Maintainability | Content separated from presentation (JSON dictionaries + templates); the build fails when any translation is missing; repository documents commands and conventions (README.md, AGENTS.md). |
| NFR-08 | Compatibility | Current Chrome, Edge, Firefox and Safari; the site stays readable and navigable with JavaScript disabled. |
| NFR-09 | Visual identity | Only colours used in Claude's own interface (ivory, slate, clay orange, plus its blue and green accents). |

## 4. User stories with acceptance criteria

IDs are stable. "Test" columns in `docs/traceability.md` map each AC to executed tests.

**US01 – As a recruiter I want to see who Saifi is within seconds so that I can decide whether to read more.** (FR-01, NFR-02)
- **AC-01** Given I open the English home page, When it loads, Then I see his name, role, introduction, a photo with alt text, and buttons to Education and Contact.
- **AC-02** Given I open the Education page, When it loads, Then I see KBTU with the major and study year, the high school, the teaching timeline and five subjects with descriptions.

**US02 – As a Kazakh- or Russian-speaking visitor I want to read everything in my language.** (FR-09, FR-10)
- **AC-03** Given I choose Қазақша or Русский, When any page loads, Then all visible text, the page title and the description are in that language and no English sentence remains (except names and technology terms).
- **AC-04** Given I am on any page, When I click another language, Then I land on the same page in that language.

**US03 – As a Pashto reader I want the site laid out right-to-left.** (FR-11)
- **AC-05** Given I open a Pashto page, Then `lang="ps"` and `dir="rtl"` are declared and the layout is mirrored.
- **AC-06** Given I open a Pashto page, Then Arabic-script text is shaped and readable (checked visually in screenshots).

**US04 – As a phone user I want to navigate comfortably.** (NFR-01, NFR-02)
- **AC-07** Given a 375 px wide screen, When any page loads, Then there is no horizontal scrolling.
- **AC-08** Given a phone screen, When I press Menu, Then the navigation opens and `aria-expanded` is true; When I press Escape, Then it closes.

**US05 – As a visitor I want to contact Saifi without exposing my data to a third-party service.** (FR-07, NFR-05)
- **AC-09** Given I submit the form empty, with a 9-character message or with an invalid email, Then I see an error in my language and focus moves to the first wrong field.
- **AC-10** Given valid input, When I press the button, Then my email app opens with the recipient, subject and UTF-8 message prepared.
- **AC-11** Given I read the HTML source, Then the full email address does not appear as one string (it is split and joined by JavaScript; this is basic scraper resistance, not strong protection).

**US06 – As a keyboard or screen-reader user I want an accessible site.** (NFR-03)
- **AC-12** Given I press Tab on a page, Then the first stop is a "skip to content" link that moves focus to the main content; each page has one h1, labelled navigation landmarks and labelled form fields.
- **AC-13** Given any text/background colour pair in the design, Then the contrast ratio is at least 4.5:1.

**US07 – As the owner I want to be sure nothing private is published.** (NFR-04, NFR-05)
- **AC-14** Given all published files, When scanned, Then no phone number, student ID or address is found and the photo has no EXIF/GPS data.
- **AC-15** Given any page loads, Then no request goes to a third-party domain, no inline script/style exists and a Content-Security-Policy is present.

**US08 – As a visitor who mistyped a URL I want to find my way back.** (FR-12)
- **AC-16** Given I open a missing URL on the live site, Then I see the 404 page with links to all four languages.

Additional criteria for non-functional behaviour: **AC-17** the site stays usable without JavaScript; **AC-18** reduced-motion preference disables animations; **AC-19** the chosen language is remembered; **AC-20** every page has a unique translated title and description; **AC-21** all required content is present on each page in each language.

## 5. Prioritised backlog and iterations

| Rank | Item | Requirement | Iteration |
|---|---|---|---|
| 1 | Content and privacy decisions (what is public) | FR-08, NFR-04 | 1 |
| 2 | Pre-rendered four-language pages and build script | FR-09, FR-10, NFR-07 | 1 |
| 3 | Home, Education, About pages | FR-01–FR-06 | 1 |
| 4 | Responsive layout, menu, Claude palette | NFR-01, NFR-09 | 1 |
| 5 | Pashto right-to-left layout | FR-11 | 1 |
| 6 | Contact form with validation and mailto | FR-07 | 1 |
| 7 | Automated tests, defect fixing | all | 2 |
| 8 | Accessibility and contrast fixes | NFR-03 | 2 |
| 9 | Independent AI code review and corrections | NFR-05, NFR-07 | 2 |
| 10 | Deployment on InfinityFree, live-site tests | NFR-05 | 2 |
| 11 (later) | Dark mode, GitHub link for the portfolio source, more projects | – | backlog |

**Iteration 1 (first working version):** items 1–6 were generated by Claude from the requirements and design, then inspected.
**Iteration 2 (hardening):** items 7–10. What changed: a contrast defect found by test T13 was fixed (muted text 4.15:1 → 10.3:1); a content-presence test (T23) was added; review findings were applied (see `docs/ai-review-log.md`).

### Teacher supervision checkpoints
The assignment defines five checkpoints. Teacher feedback is recorded here by the student; entries marked "none recorded" mean no feedback was supplied to the author of this document.

| Checkpoint | Teacher feedback | Change made |
|---|---|---|
| #01 Requirements approval | none recorded | – |
| #02 Design approval | none recorded | – |
| #03 Prototype review | none recorded | – |
| #04 Quality review | none recorded | – |
| #05 Launch review | none recorded | – |
