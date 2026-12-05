# Content inventory, privacy and ethics 

## Content inventory (kk, ru, en)
The inventory covers the three required languages and the extra Pashto version.

| Item | EN | KK | RU | PS | Source / owner / licence |
|---|---|---|---|---|---|
| Page text (5 pages, 115 strings) | yes | yes | yes | yes (Pashto as extra language) | Drafted by Claude from facts given by the owner; English original; kk/ru/ps translations drafted by Claude and to be reviewed by the owner. |
| Portrait photo `najib.jpg` | – | – | – | – | Owner's own photo (original file IMG_0816.jpeg). All rights reserved by the owner. |
| Logo mark "SN" and favicon | – | – | – | – | Created for this project (text on a circle), MIT. |
| Icons | – | – | – | – | None used; bullets and timeline dots are drawn with CSS. |
| Fonts | – | – | – | – | System fonts only (Georgia/Iowan, system-ui, Segoe UI/Tahoma for Arabic script). Nothing downloaded. |
| Colours | – | – | – | – | Taken from Claude's interface palette (ivory #FAF9F5, slate #141413, clay #D97757 and neighbours). |
| Diagrams and wireframes | – | – | – | – | Created for this project (Mermaid sources and SVG), MIT. |
| Libraries | – | – | – | – | None. No third-party code is reused, so there is nothing to attribute. Tools used only in development: Python, Playwright, Mermaid CLI (all open source). |


## Public / private / omitted

| Detail | Class | Where / why |
|---|---|---|
| Name (Saifi Najibullah) | Public | Home, header, footer. Needed to identify the portfolio. |
| Own photo | Public | Home page. Supplied by the owner; EXIF/GPS removed; cropped to the face and background. |
| University, major, study year | Public | Education. Required content. |
| Previous high school | Public | Education, About. Required content. |
| Teaching history (Sahel Academy 2022–2024, online tutoring 2024–2025) | Public | Education timeline. Employer is an organisation, not a private person. |
| Achievements (math olympiad medal, two grants) | Public | About. Owner chose to publish. |
| Hobbies, activities, spoken languages | Public | About. |
| Future plans | Public | About. |
| Email address | Public (protected) | Contact. The address is split into pieces in the HTML and joined by JavaScript, so the full string is not written in the source. This stops only the simplest scrapers; the HTML still contains the pieces. A separate project mailbox would be safer if spam appears. |
| Student ID | Private | Not on any page. It is only part of the hosting sub-domain, as the assignment instructions suggest. |
| Phone number, home address | Omitted | Never published. |
| Grades, transcripts, certificates, documents | Omitted | Never published. |
| Date of birth, family, exact graduation dates | Omitted | Not needed. |
| Other people's names or photos | Omitted | No third-party personal data is published, so no permissions were needed. |
| Social media accounts | Omitted | Not supplied. |


## Permissions
No photograph, name or information about another person is published, so no third-party permission was needed. The only photograph is the owner's own (original file IMG_0816.jpeg, supplied by the owner). If a future version names a teacher, classmate or employer, written permission must be obtained first. The employer named in the education timeline (Sahel Academy) is an organisation, and the owner gave the information himself.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Likelihood / impact | Mitigation |
|---|---|---|
| **Oversharing** (address, phone, ID, grades) | Low / High | Classification table above; automated privacy scan (test T17); privacy statement on the Contact page. |
| **Copyright** (photos, fonts, code, text) | Low / Medium | Own photo, system fonts, no third-party code, original text; every asset listed in the inventory. The Claude colour palette is used only as colours, not logos or trademarks. |
| **False claims** (AI may invent achievements) | Medium / High | Every statement on the site comes from the owner's own message; subjects were described generically; claims about unknown details (graduation year, project details) were left out. The owner must read every page before submission. |
| **Bias / errors in generated and translated text** | Medium / Medium | Translations kept short and literal; a second independent AI review of kk/ru/ps (see `docs/05_ai_review.md`); the owner (native Pashto, fluent Dari, studying Kazakh and Russian) reviews them; mistakes count as defects. |
| **Account security** (hosting, GitHub, email) | Medium / High | No passwords in any submitted file; two-factor authentication recommended for GitHub and InfinityFree; FTP/File Manager passwords never stored in the repository. |
| **Email spam / scraping** | Medium / Low | Address assembled by JavaScript; form uses the visitor's own email app so no server stores messages. |
| **Photo location leakage** | Low / Medium | EXIF removed and verified; the background is not described in the alt text. |
| **Misleading AI authorship** | Medium / Medium | Footer and privacy statement say that Claude helped; the report and `03_AI_Evidence.pdf` document every AI exchange. |


## Contact method
The email address is the only contact channel and the form never sends data to a server: it prepares a message in the visitor's email app (`mailto:`). This exposes no phone number or address and stores nothing.
