# Deployment and launch

## Hosting platforms (all must use HTTPS)
- InfinityFree free hosting with a free subdomain (https). No domain or hosting was bought.
- GitHub (public repository, https).
- Vibe-coding tool: Claude (claude.ai, https).

## Public URL
https://najibullah-portfolio.gt.tc

## Release tag
`v1.0`; final commit: `f716860` (the full 40-character SHA of the tag is given in the submission form: `git rev-parse v1.0`).

## Launch date
2026-12-05

## Screenshots
![docs/evidence/live/live-en-home.png](docs/evidence/live/live-en-home.png)
![docs/evidence/live/live-ru-home.png](docs/evidence/live/live-ru-home.png)
![docs/evidence/live/live-kk-home.png](docs/evidence/live/live-kk-home.png)
![docs/evidence/live/live-kk-education.png](docs/evidence/live/live-kk-education.png)
![docs/evidence/live/live-ps-education.png](docs/evidence/live/live-ps-education.png)
![docs/evidence/live/live-en-contact-errors.png](docs/evidence/live/live-en-contact-errors.png)
![docs/evidence/live/live-ru-contact-errors.png](docs/evidence/live/live-ru-contact-errors.png)
![docs/evidence/live/live-404.png](docs/evidence/live/live-404.png)

## Checks on hosted site
On the live site I opened the English, Russian, Kazakh and Pashto pages. The Kazakh and Russian letters displayed correctly and Pashto ran right to left. I tested the empty contact form (translated error messages in English and Russian), a wrong address (the four-language 404 page), the phone layout, and the http:// address, which went to the https:// address. I did not test on the live site whether the mail application opens, nor Firefox or Safari. A friend also tested the live site on an iPhone 14 and reported that all pages worked and that the Kazakh and Pashto translations read well.

## Hosting limitations
Free InfinityFree plan with a free subdomain (najibullah-portfolio.gt.tc): limited control of HTTP headers (so the Content-Security-Policy is a meta tag), no uptime guarantee, a new address can take time to become reachable everywhere (InfinityFree warns of up to 72 hours of DNS caching).

## How to deploy (steps)
1. Create a free InfinityFree account (never put its password in the repository or any submitted file) and a free subdomain.
2. Open the Online File Manager (or FTP) and the `htdocs` folder; delete the default `index2.html`.
3. Upload **the contents** of the repository folder `src/` (not the folder itself) including the hidden `.htaccess`.
4. Open the `https://` address and test both `http://` and `https://`.
5. Test every language, page, the form and the 404 page on desktop and phone; fill in this document.
