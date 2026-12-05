# Deployment and launch

## Hosting platforms (all must use HTTPS)
- InfinityFree free hosting with a free subdomain (https). No domain or hosting was bought.
- GitHub (public repository, https).
- Vibe-coding tool: Claude (claude.ai, https).

## Public URL
**Not yet published.** Add the HTTPS address to `docs/evidence/launch.json` and run `python3 tools/finalize.py`.

## Release tag
`v1.0`; final commit: `f38a053` (the full 40-character SHA of the tag is given in the submission form: `git rev-parse v1.0`).

## Launch date
**Not yet launched.**

## Screenshots
No live-site screenshots yet.

## Checks on hosted site
**Not yet performed.** After upload, check on the live HTTPS address: all three languages (and Pashto), every page, navigation, images, the contact form, the 404 page (`/nothing`), http:// redirecting to https://, desktop and phone. Record the results here.

## Hosting limitations
Free plan: limited control of HTTP headers, no uptime guarantee, possible provider banner. The `.htaccess` HTTPS redirect could not be tested before upload; if the live site shows "too many redirects", remove the four redirect lines.

## How to deploy (steps)
1. Create a free InfinityFree account (never put its password in the repository or any submitted file) and a free subdomain.
2. Open the Online File Manager (or FTP) and the `htdocs` folder; delete the default `index2.html`.
3. Upload **the contents** of the repository folder `src/` (not the folder itself) including the hidden `.htaccess`.
4. Open the `https://` address and test both `http://` and `https://`.
5. Test every language, page, the form and the 404 page on desktop and phone; fill in this document.
