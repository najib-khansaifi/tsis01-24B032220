"""Builds docs/04_testing.md: the traceability table comes from the two CSV files, so it cannot disagree with them.
Manual-test results and live-site results are read from docs/evidence/manual-test.json and docs/evidence/live-checks.json if they exist."""
import csv, json
from pathlib import Path
R = Path(__file__).resolve().parent.parent
req = list(csv.DictReader(open(R/"docs"/"requirements.csv", encoding="utf-8")))
tests = list(csv.DictReader(open(R/"docs"/"tests.csv", encoding="utf-8")))
res = json.loads((R/"docs"/"evidence"/"test-results.json").read_text(encoding="utf-8"))
def ev(name):
    f = R/"docs"/"evidence"/name
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
manual = ev("manual-test.json")
launch = json.loads((R/"docs"/"evidence"/"launch.json").read_text(encoding="utf-8"))
live = bool(launch.get("site_url"))
L = ["# Testing, security and quality", "",
 "## Automated checks", "",
 f"Run: {res['executed']} (Asia/Almaty), {res['browser']}, against a local copy of `src/`. **{res['passed']}/{res['total']} tests passed.** Command: `python3 -I tools/tests/run_tests.py` (site served on port 8765). Raw results: `docs/evidence/test-results.json`; one row per test in `docs/tests.csv`.", "",
 "Requirements traceability (every acceptance criterion maps to at least one test and its result):", "",
 "| Acceptance criterion | Test(s) | Result |", "|---|---|---|"]
for a in [r for r in req if r["type"] == "AC"]:
    ts = [t for t in tests if t["ac_id"] == a["id"]]
    ok = "PASS" if ts and all(t["result"] == "PASS" for t in ts) else "FAIL"
    txt = a["text"] if len(a["text"]) < 130 else a["text"][:127] + "..."
    L.append(f"| **{a['id']}** {txt} | {', '.join(t['test_id'] for t in ts)} | {ok} |")
L += ["", "Extra tests without an acceptance criterion: " + ", ".join(t["test_id"] for t in tests if not t["ac_id"]) + ".",
 "AC-06 (Arabic-script shaping) was also judged by eye on the screenshots in `docs/evidence/screens/`; the build container used fallback fonts, so Pashto was re-checked on the live site (docs/evidence/live/live-ps-education.png).",
 "Browser compatibility: automation ran in Chromium only. Firefox and Safari were not tested.", "",
 "## Manual user testing", ""]
if manual:
    L += [f"Tester: {manual['tester']} · date {manual['date']} · device/browser: {manual['device']}", "", "| Task | Result | Problem seen | Correction |", "|---|---|---|---|"]
    L += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |" for r in manual["rows"]]
    L += ["", "Tester comment: " + manual.get("comment", "")]
else:
    L += ["**Status: not yet performed.** A manual test with at least one other person on the live site is still required. Tasks for the tester:", "",
          "| # | Task | Result | Problem seen | Correction made |", "|---|---|---|---|---|"]
    for i, t in enumerate(["Open the site, choose Қазақша; read the home page", "Switch to Русский, then English, from the Education page", "Switch to پښتو; text reads right to left", "Find the high school and the five subjects", "Open Contact, press the send button empty; read the error", "Type a valid message; the email app should open", "Open a wrong address (/nothing) and use the way home", "Use the phone menu"], 1):
        L.append(f"| {i} | {t} | | | |")
if live:
    L += ["", f"## Checks on the live site ({launch['site_url']}, {launch['date']})", "", "Done by the owner in a browser and on a phone; screenshots in `docs/evidence/live/`.", "", "| Check | Result | Evidence |", "|---|---|---|"]
    L += [f"| {a} | {b} | {c} |" for a, b, c in launch["live_rows"]]
L += ["", "## Defects and corrections", "", "| Defect | Found by | Correction | Commit |", "|---|---|---|---|",
 "| Muted text contrast 4.15:1 (below 4.5:1) | test T-13 | text colour darkened | 5b75973 |",
 "| Input border contrast 2.11:1 (below 3:1) | AI review, then T-13 extended | border uses the darker muted colour | 13fd2ca |",
 "| Over-long encoded mailto link for Cyrillic/Pashto | AI review, T-11 extended | refuse links over 2000 characters, translated error | 13fd2ca |",
 "| Anchor links hidden under sticky header | AI review, new T-24 | scroll-padding | 13fd2ca |",
 "| Sticky header filled a 320x256 screen | AI review, new T-26 | sticky only on large screens | 13fd2ca |",
 "| Scroll-reveal animation flickered and hid content in print | T-25 | animation removed, transform-only entrance added | 13fd2ca, cb17f37 |",
 "| Build accepted wrong-language text | AI review, new T-28 | per-string script check | 13fd2ca |",
 "| First check wrongly rejected 5 short Pashto strings | build run | 60-character threshold for the Pashto-letter rule | 13fd2ca |",
 "| `__pycache__` committed by mistake | author inspection | removed, `.gitignore` added | 5b0ca0a |",
 "| Course checker markers missing | submission guide | added `data-testid`, `data-section`, favicon changed from SVG (contains an `http://` namespace) to PNG, test T-29 | see git log |", "",
 "## HTTPS, input validation, secrets, authentication, failure handling, backup", "",
 "| Area | What was done | Evidence |", "|---|---|---|",
 "| HTTPS | `.htaccess` redirects to https only when the proxy reports plain http (cannot loop); no `http://` text anywhere in the site | T-27 (static), T-29; live check " + ("in `docs/06_deployment.md`" if live else "pending") + " |",
 "| Input validation | name, email and message checked in the browser; message length limited; encoded link length limited to 2000; all dictionary text is HTML-escaped by the build | T-11, T-30 |",
 "| Secrets | no passwords, keys, tokens or logins in the repository or the site; no login exists | T-18 |",
 "| Authentication | not implemented; nothing private is published | `docs/03_design.md` D4 |",
 "| Browser-side hardening | Content-Security-Policy meta tag, no inline scripts or styles, no third-party requests | T-18, T-19 |",
 "| Graceful failure | friendly 404 in four languages; usable without JavaScript; form shows a translated error and a fallback address | T-15, T-16, T-11 |",
 "| Backup of source files | git repository on GitHub with tag v1.0; zip of the repository kept by the owner | git log |"]
(R/"docs"/"04_testing.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("ok", len(L))
