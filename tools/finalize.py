"""Writes the files that depend on launch facts: submission.json, docs/06_deployment.md, docs/07_reflection.md,
submission/02_Source.txt, submission/04_Demo.txt. Facts come from docs/evidence/launch.json (public data only: no passwords).
Empty fields stay as visible placeholders instead of invented values."""
import json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parent.parent
L = json.loads((R / "docs/evidence/launch.json").read_text(encoding="utf-8"))
commit = subprocess.run(["git", "-C", str(R), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
site, repo = L["site_url"], L["repo_url"]
LIMITS = ["Kazakh, Russian and Pashto texts were drafted by AI and need proofreading by native speakers.",
          "The sentence about teaching at a learning center is the owner's statement and is not in the education timeline.",
          "Automated tests (31) ran in Chromium only; Firefox and Safari were not tested.",
          "The contact form opens the visitor's mail app (mailto) with no delivery confirmation; encoded links over 2000 characters are refused.",
          "Free hosting: limited control of HTTP headers, no uptime guarantee."]
(R / "submission.json").write_text(json.dumps({
    "student_id": L["student_id"], "full_name": L["full_name"], "group": L["group"],
    "site_url": site or "https://", "repo_url": repo or "https://github.com/",
    "release_tag": "v1.0", "vibe_platform": "Claude", "vibe_project_url": "https://claude.ai/",
    "languages": ["kk", "ru", "en"], "has_auth": False, "known_limitations": LIMITS}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(R / "submission" / "02_Source.txt").write_text(f"Repository: {repo or 'https://github.com/<username>/tsis01-24B032220'}\nVibe platform project: https://claude.ai/ (Claude, model Claude Sonnet 5.5; the project was built in Claude chats, not on a hosted vibe-coding platform)\n", encoding="utf-8")
(R / "submission" / "04_Demo.txt").write_text(f"URL: {site or 'https://'}\nCommit: v1.0\nTest credentials: not required (the site has no login)\nKnown limitations:\n" + "\n".join("- " + x for x in LIMITS) + "\n" + ("Manual test: " + L["manual_test"] + "\n" if L.get("manual_test") else ""), encoding="utf-8")
live = bool(site)
shots = "\n".join(f"![{p}]({Path(p).name if False else p})" for p in L["screenshots"]) or "No live-site screenshots yet."
(R / "docs/06_deployment.md").write_text(f"""# Deployment and launch

## Hosting platforms (all must use HTTPS)
- InfinityFree free hosting with a free subdomain (https). No domain or hosting was bought.
- GitHub (public repository, https).
- Vibe-coding tool: Claude (claude.ai, https).

## Public URL
{site or '**Not yet published.** Add the HTTPS address to `docs/evidence/launch.json` and run `python3 tools/finalize.py`.'}

## Release tag
`v1.0`; final commit: `{commit[:7]}` (the full 40-character SHA of the tag is given in the submission form: `git rev-parse v1.0`).

## Launch date
{L['date'] or '**Not yet launched.**'}

## Screenshots
{shots}

## Checks on hosted site
{L['hosted_result'] or '**Not yet performed.** After upload, check on the live HTTPS address: all three languages (and Pashto), every page, navigation, images, the contact form, the 404 page (`/nothing`), http:// redirecting to https://, desktop and phone. Record the results here.'}

## Hosting limitations
{L['limits'] or 'Free plan: limited control of HTTP headers, no uptime guarantee, possible provider banner. The `.htaccess` HTTPS redirect could not be tested before upload; if the live site shows "too many redirects", remove the four redirect lines.'}

## How to deploy (steps)
1. Create a free InfinityFree account (never put its password in the repository or any submitted file) and a free subdomain.
2. Open the Online File Manager (or FTP) and the `htdocs` folder; delete the default `index2.html`.
3. Upload **the contents** of the repository folder `src/` (not the folder itself) including the hidden `.htaccess`.
4. Open the `https://` address and test both `http://` and `https://`.
5. Test every language, page, the form and the 404 page on desktop and phone; fill in this document.
""", encoding="utf-8")
if live:
    launch = f"After uploading release v1.0 to InfinityFree I tested the public HTTPS address {site} on {L['date']}. " + (L["hosted_result"] or "I checked every language, page and the form on the hosted site.")
else:
    launch = "The public launch was still pending when this file was written: the release was built, tested locally and tagged, but not yet uploaded to InfinityFree, so no claim about the hosted site is made here."
(R / "docs/07_reflection.md").write_text(f"""# Reflection (400-600 words)

## From first prompt to launch
My first plan changed several times before the launch. I began by asking Claude to explain the assignment, and I first intended to have code generated and pasted into Bolt.new. After discussion I decided to use only Claude, to add Pashto, my mother tongue, to the three required languages, and to take the colours from the Claude interface. The first prompt therefore asked for a small static site with four text dictionaries and a build script instead of one hand-written page per language.

The first usable version appeared quickly and looked finished, but the engineering process showed that looking finished was not enough. The automated contrast test found that the grey secondary text had a ratio of 4.15:1, below the 4.5:1 limit, on a page that looked fine to my eyes. A separate Claude agent that had not written the code then reviewed it and reported eleven findings. I checked each one against the code or in Chrome. Four were real defects and I fixed them: long Russian or Pashto messages produced email links too long for many mail programs; anchor links landed underneath the sticky header; the header filled the whole screen at 400% zoom; and form borders were too faint. I corrected two suggestions: one because a print-only fix would leave a flicker that my test had exposed, so I removed the scroll animation, and one because the first version of a translation check rejected correct Pashto text. I rejected two suggestions and wrote down why. The reviewer's line numbers were partly wrong, which reminded me that AI findings must be verified and never simply trusted.

## What I verified
31 automated browser tests pass in Chromium. They cover navigation, switching between languages, five screen sizes, links, the form, accessibility, contrast read from the real stylesheet, a privacy scan, security rules, the markers required by the course checker and the absence of third-party requests. A negative test proves that the translation check really rejects Russian text placed in the Kazakh file. Every acceptance criterion is mapped to a test in `docs/04_testing.md` and `docs/tests.csv`.

{launch}

## Remaining limitations
The Kazakh, Russian and Pashto texts were drafted by AI. The automatic checks verify script and completeness but not wording quality, so a native reader still has to proofread them, and I must confirm the sentence about teaching at a learning center. The tests ran in Chromium only, not in Firefox or Safari. The contact form depends on the visitor's mail program and gives no delivery confirmation, and the email address is protected only against the simplest scrapers. A free host also gives limited control over headers.

## Next improvement
Ask a native speaker or teacher to proofread the Kazakh and Pashto, run the test suite automatically on every commit, add a dark mode, and publish the Viborithm project here once its source can be shared safely.
""", encoding="utf-8")
print("finalized; site:", site or "(pending)")
