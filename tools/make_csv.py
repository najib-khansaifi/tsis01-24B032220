"""Builds docs/requirements.csv (from docs/01_requirements.md) and docs/tests.csv (from docs/evidence/test-results.json).
Run from anywhere:  python3 tools/make_csv.py
Test text is written once here; the PASS/FAIL result and date always come from the last real test run."""
import csv, json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
doc = (R / "docs" / "01_requirements.md").read_text(encoding="utf-8")
clean = lambda t: re.sub(r"[*`]", "", t).strip()
rows = []
for m in re.finditer(r"^\| (FR-\d\d) \| (.+?) \| (Must|Should) \|", doc, re.M):
    rows.append([m[1], "FR", "", clean(m[2]), "high" if m[3] == "Must" else "medium", 2 if m[1] in ("FR-12",) else 1])
for m in re.finditer(r"^\| (NFR-\d\d) \| (.+?) \| (.+) \|$", doc, re.M):
    rows.append([m[1], "NFR", "", clean(m[2]) + ": " + clean(m[3]), "medium" if m[1] in ("NFR-08", "NFR-09") else "high", 2 if m[1] in ("NFR-03", "NFR-05") else 1])
US_ITER2 = {"US06"}
cur = None
for line in doc.splitlines():
    u = re.match(r"\*\*(US\d\d) – (.+?)\*\*\s*\((.+?)\)", line)
    if u:
        cur = f"US-{u[1][2:]}"
        rows.append([cur, "US", u[3].split(",")[0].strip(), clean(u[2]), "high", 2 if u[1] in US_ITER2 else 1])
        continue
    a = re.match(r"- \*\*(AC-\d\d)\*\* (.+)", line)
    if a and cur:
        rows.append([a[1], "AC", cur, clean(a[2]), "high", 2 if a[1] in ("AC-12", "AC-13", "AC-15") else 1])
# extra criteria listed on one line (no story of their own): attach to the closest story
extra = {"AC-17": "US-06", "AC-18": "US-06", "AC-19": "US-02", "AC-20": "US-01", "AC-21": "US-02", "AC-22": "US-02"}
tail = [l for l in doc.splitlines() if l.startswith("Additional criteria")][0]
for part in re.split(r"(\*\*AC-\d\d\*\*)", tail)[1:]:
    pass
parts = re.split(r"(\*\*AC-\d\d\*\*)", tail)
for i in range(1, len(parts) - 1, 2):
    rows.append([parts[i].strip("*"), "AC", extra[parts[i].strip("*")], clean(parts[i + 1]).strip(" ;,."), "medium", 2])
order = {"FR": 0, "NFR": 1, "US": 2, "AC": 3}
rows.sort(key=lambda r: (order[r[1]], r[0]))
with open(R / "docs" / "requirements.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["id", "type", "parent", "text", "priority", "iteration"]); w.writerows(rows)
print("requirements.csv:", {t: sum(r[1] == t for r in rows) for t in order})

res = json.loads((R / "docs" / "evidence" / "test-results.json").read_text(encoding="utf-8"))
date = res["executed"][:10]
# id: (ac, category, steps, expected, fix recorded in git history, or "")
T = {
"T01": ("AC-01", "navigation", "Open all 20 pages, the chooser, 404 page and assets", "HTTP 200 for each", ""),
"T02": ("AC-05", "language", "Read <html lang>, dir and charset of every page", "lang=en/kk/ru/ps, dir=rtl for ps, UTF-8", ""),
"T03": ("AC-04", "language", "On every page click each other language", "Same page opens in that language", ""),
"T04": ("AC-21", "language", "Compare the four dictionaries and check the script of every string", "Same 115 keys, none empty, right script", "A first stricter check wrongly rejected 5 short Pashto strings; threshold set to 60 characters (commit 13fd2ca)"),
"T05": ("AC-03", "language", "Compare kk, ru and ps strings with English", "No string left in English except names and technology terms", ""),
"T06": ("AC-06", "language", "Look for Kazakh letters, Cyrillic and Arabic-script text in rendered pages", "Characters present and drawn", ""),
"T07": ("AC-07", "responsive", "Open 20 pages at 320, 375, 768 and 1440 px", "No horizontal scroll; margins intact", "Cards touched the screen edge at 320 px; grid minimum width reduced (commit 13fd2ca)"),
"T08": ("AC-08", "navigation", "On a phone width press Menu, then Escape", "aria-expanded true, then menu closes", ""),
"T09": ("AC-12", "accessibility", "Check every image for alt text and loading", "Non-empty translated alt; image loads", ""),
"T10": ("", "links", "Follow every internal link and #anchor", "No broken links", ""),
"T11": ("AC-09", "forms", "Submit the contact form empty, with 9 characters, bad email, over-long message", "Translated error, focus on first wrong field, announced in live region", "Over-long Cyrillic message was not refused; limit of 2000 encoded characters added (commit 13fd2ca)"),
"T12": ("AC-12", "accessibility", "Check h1, heading order, landmarks, labels; Tab to skip link", "One h1, no jumps, labelled landmarks, skip link works", ""),
"T13": ("AC-13", "accessibility", "Read colours from style.css and compute contrast", "Text >= 4.5:1; input border and focus >= 3:1", "Muted text was 4.15:1 and input border 2.11:1; colours darkened (commits 5b75973, 13fd2ca)"),
"T14": ("AC-20", "content", "Read title and meta description of each page", "Own translated title and description", ""),
"T15": ("AC-17", "compatibility", "Load pages with JavaScript disabled", "Text, navigation and language links work; form shows fallback", ""),
"T16": ("AC-16", "error handling", "Open the 404 page", "Friendly page with way home in four languages", ""),
"T17": ("AC-14", "privacy", "Scan all files for phone, student ID, address; inspect photo EXIF", "None found; no EXIF/GPS", ""),
"T31": ("AC-11", "privacy", "Search every published file for the full email address", "Not present as one string", ""),
"T18": ("AC-15", "security", "Check CSP, inline scripts/styles, secrets, redirect rule", "CSP on every page; no inline code; no secrets", ""),
"T19": ("AC-15", "performance", "Record network requests and page weights", "No third-party request; every page < 300 KB", ""),
"T20": ("AC-19", "language", "Choose a language on the chooser, return to /, then use ?choose", "Choice remembered; ?choose shows cards", ""),
"T21": ("AC-18", "accessibility", "Load with and without prefers-reduced-motion", "Animation off when reduced motion is set; opacity never animated", "Scroll-reveal animation removed after flicker found (commit 13fd2ca)"),
"T22": ("AC-05", "language", "Open Pashto pages and read computed direction and layout", "rtl, brand on the right, switcher on the left", ""),
"T23": ("AC-21", "content", "Check required content is visible on its page in each language", "All required content present", ""),
"T24": ("AC-02", "navigation", "Click 'Read more' (#teaching) on phone, laptop, desktop in 4 languages", "Heading visible below the header", "Anchor landed under sticky header; scroll-padding added (commit 13fd2ca)"),
"T25": ("AC-18", "visual", "Load pages and read opacity of blocks on screen and in print", "Fully opaque immediately", "Content hidden in print by scroll-reveal; animation removed (commits 13fd2ca, cb17f37)"),
"T26": ("AC-07", "responsive", "Open at 320x256 (about 400% zoom) and use the menu", "Header not sticky; last menu item reachable", "Sticky header filled the screen; sticky only on large screens (commit 13fd2ca)"),
"T27": ("", "security", "Statically inspect .htaccess", "Loop-safe HTTPS redirect, 404 page, UTF-8, no listing (not run on the real host)", "Redirect rule replaced by loop-safe version (commit 13fd2ca)"),
"T28": ("", "quality", "Paste Russian into kk, Dari into ps, a Kazakh letter into ru and run the build check", "Check rejects all three", ""),
"T29": ("AC-22", "language", "Check lang-kk/ru/en buttons, html lang after click, data-section values, meta tags, http://", "All markers present; no http://", ""),
"T30": ("AC-10", "forms", "Fill the form with valid input and submit", "mailto to the owner with translated subject and UTF-8 body", ""),
}
with open(R / "docs" / "tests.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["test_id", "ac_id", "category", "steps", "expected", "actual", "result", "date", "evidence", "fix"])
    for r in res["results"]:
        ac, cat, steps, exp, fix = T[r["id"]]
        actual = "As expected" if r["result"] == "PASS" else "Failed: " + r["detail"][:150]
        w.writerow([f"T-{r['id'][1:]}", ac, cat, steps, exp, actual, r["result"], date, "docs/evidence/test-results.json", fix])
print("tests.csv:", len(res["results"]), "tests;", "ACs covered:", len({T[r['id']][0] for r in res['results']} - {''}))
