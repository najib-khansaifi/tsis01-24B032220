"""Builds docs/traceability.md from docs/test-results.json (so the results column is never typed by hand)."""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parent
res = json.loads((R / "test-results.json").read_text(encoding="utf-8"))
by = {r["id"]: r for r in res["results"]}
req = (R / "requirements.md").read_text(encoding="utf-8")
ac = {}
for line in req.splitlines():
    parts = re.split(r"(\*\*AC-\d\d\*\*)", line)
    for i in range(1, len(parts) - 1, 2):
        ac[parts[i].strip("*")] = parts[i + 1].strip(" ;,.")
MAP = {
 "AC-01": ["T01", "T23"], "AC-02": ["T23"], "AC-03": ["T05", "T06", "T23"], "AC-04": ["T03"],
 "AC-05": ["T02", "T22"], "AC-06": ["T06", "T22"], "AC-07": ["T07", "T26"], "AC-08": ["T08"],
 "AC-09": ["T11"], "AC-10": ["T11"], "AC-11": ["T17"], "AC-12": ["T12"], "AC-13": ["T13"],
 "AC-14": ["T17"], "AC-15": ["T18", "T19"], "AC-16": ["T16"], "AC-17": ["T15"], "AC-18": ["T21"],
 "AC-19": ["T20"], "AC-20": ["T14"], "AC-21": ["T04", "T23"],
}
lines = ["# Requirements traceability (Task 6)", "",
 f"Automated run: {res['executed']} (Asia/Almaty), {res['browser']}, against a local copy of `dist/`. Result: **{res['passed']}/{res['total']} passed.** Raw data: `docs/test-results.json`. Regenerate this file with `python3 docs/make_traceability.py`.", "",
 "| Acceptance criterion | Test(s) | Result |", "|---|---|---|"]
for k in sorted(ac):
    ids = MAP[k]
    ok = all(by[i]["result"] == "PASS" for i in ids)
    short = ac[k].strip()
    short = short if len(short) < 140 else short[:137] + "..."
    lines.append(f"| **{k}** {short} | {', '.join(ids)} | {'PASS' if ok else 'FAIL'} |")
lines += ["", "AC-06 (Arabic-script shaping) is also judged by eye on the screenshots in `evidence/screens/`; the container used fallback fonts, so it must be re-checked on the live site.", "",
 "## All executed tests", "", "| ID | Test | Result |", "|---|---|---|"]
lines += [f"| {r['id']} | {r['name']} | {r['result']} |" for r in res["results"]]
lines += ["", "## Not covered by automation", "- Deployed-site checks (HTTPS, hosted `.htaccess`, real 404 handling): to be done on the live URL and recorded in the report.",
 "- Manual test by another person: see `docs/manual-testing.md` (status shown there).",
 "- Browser compatibility: Chromium only in automation; Firefox and Safari were not tested.",
 "- Quality of Kazakh, Russian and Pashto wording: needs a human reader."]
(R / "traceability.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("written", len(ac), "criteria")
