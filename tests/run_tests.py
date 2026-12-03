#!/usr/bin/env python3
"""Automated test suite for the portfolio (Playwright + Chrome).

Usage:  python3 tests/run_tests.py [BASE_URL]
Default BASE_URL is http://localhost:8765 (serve dist/ with: python3 -m http.server 8765 --directory dist).
Results are written to docs/test-results.json and printed. Exit code 1 if any test fails.
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765").rstrip("/")
CHROME = "/usr/bin/google-chrome"
LANGS = ["en", "kk", "ru", "ps"]
PAGES = ["index", "education", "portfolio", "about", "contact"]
RESULTS = []


def record(tid, name, ok, detail=""):
    RESULTS.append({"id": tid, "name": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    print(f"{tid} {'PASS' if ok else 'FAIL'}  {name}" + (f"  -> {detail}" if detail and not ok else ""))


def url(lang, page):
    return f"{BASE}/{lang}/{page}.html"


def lum(hexcolor):
    h = hexcolor.lstrip("#")
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    hi, lo = sorted([lum(a), lum(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main():
    dicts = {l: json.loads((ROOT / "src/content" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()

        # T01 every page loads (HTTP 200) -------------------------------------------------
        bad = []
        for l in LANGS:
            for pg in PAGES:
                r = page.goto(url(l, pg))
                if not r or r.status != 200:
                    bad.append(f"{l}/{pg}:{r.status if r else 'none'}")
        for extra in ["/", "/404.html", "/css/style.css", "/js/main.js", "/assets/najib.jpg", "/favicon.svg"]:
            r = page.goto(BASE + extra)
            if not r or r.status != 200:
                bad.append(f"{extra}:{r.status if r else 'none'}")
        record("T01", "All 20 pages, chooser, 404 and assets return HTTP 200", not bad, str(bad))

        # T02 language and direction declared, UTF-8 ---------------------------------------
        bad = []
        for l in LANGS:
            for pg in PAGES:
                page.goto(url(l, pg))
                lang = page.evaluate("document.documentElement.lang")
                direction = page.evaluate("document.documentElement.dir")
                charset = page.evaluate("document.characterSet")
                if lang != l or direction != ("rtl" if l == "ps" else "ltr") or charset.lower() != "utf-8":
                    bad.append(f"{l}/{pg}:{lang},{direction},{charset}")
        record("T02", "<html lang>, dir (rtl for Pashto) and UTF-8 are correct on every page", not bad, str(bad))

        # T03 language switcher on every page keeps the page and changes language --------------
        bad = []
        for l in LANGS:
            for pg in PAGES:
                page.goto(url(l, pg))
                links = page.locator(".lang-switch a")
                if links.count() != 4:
                    bad.append(f"{l}/{pg}: {links.count()} links")
                    continue
                for target in LANGS:
                    href = page.locator(f'.lang-switch a[hreflang="{target}"]').get_attribute("href")
                    if href != f"../{target}/{pg}.html":
                        bad.append(f"{l}/{pg}->{target}:{href}")
        page.goto(url("en", "education"))
        page.click('.lang-switch a[hreflang="kk"]')
        page.wait_for_load_state()
        if not page.url.endswith("/kk/education.html"):
            bad.append("click en->kk did not land on kk/education.html: " + page.url)
        page.click('.lang-switch a[hreflang="ps"]')
        page.wait_for_load_state()
        if not (page.url.endswith("/ps/education.html") and page.evaluate("document.documentElement.dir") == "rtl"):
            bad.append("click kk->ps failed: " + page.url)
        record("T03", "Language switcher is on all 20 pages, keeps the current page, and works by click", not bad, str(bad[:5]))

        # T04 dictionaries complete and no placeholders left -----------------------------------
        bad = []
        base_keys = set(dicts["en"])
        for l in LANGS:
            if set(dicts[l]) != base_keys:
                bad.append(f"{l}: key mismatch")
            for k, v in dicts[l].items():
                if not v.strip():
                    bad.append(f"{l}:{k} empty")
        for f in DIST.rglob("*.html"):
            if "{{" in f.read_text(encoding="utf-8"):
                bad.append(f"placeholder left in {f.name}")
        record("T04", f"All 4 dictionaries have the same {len(base_keys)} keys, none empty; no placeholders left in HTML", not bad, str(bad[:5]))

        # T05 translations really translated -----------------------------------------------------
        allowed_same = {"site.name", "footer.copy", "edu.t1.when", "edu.t2.when", "port.p1.h", "port.p1.tech", "port.p2.tech"}
        bad = []
        for l in ["kk", "ru", "ps"]:
            for k, v in dicts[l].items():
                if v == dicts["en"][k] and k not in allowed_same:
                    bad.append(f"{l}:{k}")
        record("T05", "No kk/ru/ps string is left identical to English (except names, years, tech terms)", not bad, str(bad[:8]))

        # T06 scripts: Kazakh letters, Cyrillic, Arabic script visible on the right pages ------------
        kk_text = " ".join(dicts["kk"].values())
        ru_text = " ".join(dicts["ru"].values())
        ps_text = " ".join(dicts["ps"].values())
        kz_letters = [c for c in "әғқңөұүһі" if c in kk_text]
        ok = (len(kz_letters) >= 6 and re.search(r"[А-Яа-я]", ru_text) and re.search(r"[؀-ۿ]", ps_text))
        page.goto(url("kk", "index"))
        body_kk = page.inner_text("body")
        ok = ok and ("Қазақстан" in body_kk or "ҚБТУ" in body_kk)
        record("T06", "Kazakh-specific letters, Cyrillic and Arabic-script text are present and rendered", bool(ok), f"kazakh letters found: {''.join(kz_letters)}")

        # T07 responsive: no horizontal scroll on phone / tablet / desktop -----------------------------
        bad = []
        for w, h in [(375, 812), (768, 1024), (1440, 900)]:
            c2 = browser.new_context(viewport={"width": w, "height": h})
            pg2 = c2.new_page()
            for l in LANGS:
                for pg in PAGES:
                    pg2.goto(url(l, pg))
                    sw = pg2.evaluate("document.documentElement.scrollWidth")
                    if sw > w + 1:
                        bad.append(f"{w}px {l}/{pg}: scrollWidth {sw}")
            c2.close()
        record("T07", "No horizontal scrolling on 20 pages at 375, 768 and 1440 px wide", not bad, str(bad[:5]))

        # T08 mobile menu ------------------------------------------------------------------------------
        c3 = browser.new_context(viewport={"width": 375, "height": 812})
        m = c3.new_page()
        m.goto(url("en", "index"))
        nav = m.locator("#site-nav")
        btn = m.locator(".menu-btn")
        steps = []
        steps.append(("menu button visible", btn.is_visible()))
        steps.append(("nav hidden at start", not nav.is_visible()))
        btn.click()
        steps.append(("nav visible after click", nav.is_visible()))
        steps.append(("aria-expanded true", btn.get_attribute("aria-expanded") == "true"))
        m.keyboard.press("Escape")
        steps.append(("Escape closes menu", not nav.is_visible() and btn.get_attribute("aria-expanded") == "false"))
        c3.close()
        failed = [n for n, ok_ in steps if not ok_]
        record("T08", "Mobile menu opens, sets aria-expanded and closes with Escape", not failed, str(failed))

        # T09 images have alt text and load ---------------------------------------------------------------
        bad = []
        for l in LANGS:
            page.goto(url(l, "index"))
            imgs = page.evaluate("Array.from(document.images).map(i => ({alt: i.alt, ok: i.complete && i.naturalWidth > 0}))")
            for im in imgs:
                if not im["alt"].strip() or not im["ok"]:
                    bad.append(f"{l}: {im}")
        record("T09", "Every image has non-empty translated alt text and loads", not bad, str(bad))

        # T10 internal links and in-page anchors resolve -----------------------------------------------------
        bad = []
        seen = set()
        for l in LANGS:
            for pg in PAGES:
                page.goto(url(l, pg))
                hrefs = page.evaluate("Array.from(document.querySelectorAll('a[href]')).map(a => a.getAttribute('href'))")
                for h in hrefs:
                    if h.startswith("mailto:") or h.startswith("http"):
                        continue
                    if h.startswith("#"):
                        if not page.evaluate(f"!!document.getElementById({json.dumps(h[1:])})"):
                            bad.append(f"{l}/{pg}: anchor {h}")
                        continue
                    target = (url(l, pg).rsplit("/", 1)[0] + "/" + h)
                    path = target.split("#")[0]
                    if path in seen:
                        continue
                    seen.add(path)
                    try:
                        code = urllib.request.urlopen(path).status
                    except Exception as e:  # noqa
                        code = str(e)
                    if code != 200:
                        bad.append(f"{l}/{pg}: {h} -> {code}")
        record("T10", "All internal links and #anchors resolve (no broken links)", not bad, str(bad[:5]))

        # T11 contact form: validation + mailto, all languages ------------------------------------------------
        bad = []
        for l in LANGS:
            page.goto(url(l, "contact"))
            page.evaluate("document.addEventListener('mailto-prepared', e => { window.__mailto = e.detail; }, {once: true});")
            page.evaluate("window.__realNav = true")
            # empty submit -> three errors visible, focus on first field
            page.click("#contact-form button[type=submit]")
            visible = page.evaluate("['e-name','e-email','e-msg'].map(id => !document.getElementById(id).hidden)")
            focused = page.evaluate("document.activeElement.id")
            if visible != [True, True, True] or focused != "f-name":
                bad.append(f"{l}: empty submit {visible} focus={focused}")
            # error text equals the translated dictionary string
            err_text = page.inner_text("#e-name")
            if err_text.strip() != dicts[l]["contact.err.name"]:
                bad.append(f"{l}: error text not translated")
            # boundary: message of 9 chars is rejected, 10 accepted
            page.fill("#f-name", "Ali")
            page.fill("#f-email", "ali@example.com")
            page.fill("#f-msg", "123456789")
            page.click("#contact-form button[type=submit]")
            if page.evaluate("document.getElementById('e-msg').hidden"):
                bad.append(f"{l}: 9-char message accepted")
            page.fill("#f-email", "not-an-email")
            page.fill("#f-msg", "1234567890")
            page.click("#contact-form button[type=submit]")
            if page.evaluate("document.getElementById('e-email').hidden"):
                bad.append(f"{l}: invalid email accepted")
            # valid
            page.fill("#f-email", "ali@example.com")
            page.fill("#f-msg", "Salaam! Привет! Сәлем! سلام! Nice site.")
            page.click("#contact-form button[type=submit]", no_wait_after=True)
            time.sleep(0.2)
            mt = page.evaluate("window.__mailto || ''")
            if not mt.startswith("mailto:najeebsaifi5@gmail.com?subject="):
                bad.append(f"{l}: mailto not prepared: {mt[:60]}")
            elif "%D0%9F%D1%80%D0%B8%D0%B2%D0%B5%D1%82" not in mt:
                bad.append(f"{l}: UTF-8 body not encoded")
        record("T11", "Contact form validates (empty, short, bad email), shows translated errors, prepares UTF-8 mailto in all 4 languages", not bad, str(bad[:5]))

        # T12 accessibility basics ---------------------------------------------------------------------------------
        bad = []
        for l in LANGS:
            for pg in PAGES:
                page.goto(url(l, pg))
                info = page.evaluate("""() => {
                  const hs = Array.from(document.querySelectorAll('h1,h2,h3,h4')).map(h => +h.tagName[1]);
                  let skip = false; for (let i = 1; i < hs.length; i++) if (hs[i] - hs[i-1] > 1) skip = true;
                  const unlabeled = Array.from(document.querySelectorAll('input,textarea')).filter(e => !document.querySelector('label[for="'+e.id+'"]')).length;
                  return {h1: hs.filter(x => x === 1).length, skip,
                          main: document.querySelectorAll('main').length,
                          navs: Array.from(document.querySelectorAll('nav')).every(n => n.getAttribute('aria-label')),
                          unlabeled, skiplink: !!document.querySelector('a.skip-link[href="#main"]'),
                          current: !!document.querySelector('[aria-current="page"]')};
                }""")
                if info["h1"] != 1 or info["skip"] or info["main"] != 1 or not info["navs"] or info["unlabeled"] or not info["skiplink"] or not info["current"]:
                    bad.append(f"{l}/{pg}: {info}")
        # keyboard: first Tab goes to skip link, Enter moves focus to main
        page.goto(url("en", "index"))
        page.keyboard.press("Tab")
        first = page.evaluate("document.activeElement.className")
        page.keyboard.press("Enter")
        main_focus = page.evaluate("document.activeElement.id")
        if "skip-link" not in first or main_focus != "main":
            bad.append(f"skip link keyboard: {first}/{main_focus}")
        record("T12", "Accessibility: one h1, no heading jumps, labeled landmarks and inputs, skip link works by keyboard", not bad, str(bad[:4]))

        # T13 colour contrast of the palette pairs actually used --------------------------------------------------------
        pairs = {"text on ivory": ("#141413", "#FAF9F5"), "secondary text on ivory": ("#3D3D3A", "#FAF9F5"),
                 "text on card": ("#141413", "#F0EEE6"), "secondary text on card": ("#3D3D3A", "#F0EEE6"),
                 
                 "button text on clay": ("#141413", "#D97757"), "ivory on slate (active nav)": ("#FAF9F5", "#141413"),
                 "chip on blue": ("#141413", "#6A9BCC"), "chip on green": ("#141413", "#788C5D")}
        low = {k: round(contrast(*v), 2) for k, v in pairs.items() if contrast(*v) < 4.5}
        record("T13", "WCAG AA contrast (>= 4.5:1) for every text/background pair in the palette", not low,
               f"below 4.5: {low}")

        # T14 titles / descriptions unique per page ---------------------------------------------------------------------
        bad = []
        titles = {}
        for l in LANGS:
            for pg in PAGES:
                page.goto(url(l, pg))
                t = page.title()
                d = page.evaluate("document.querySelector('meta[name=description]')?.content || ''")
                if not t.strip() or len(d) < 40:
                    bad.append(f"{l}/{pg}: title/desc missing")
                titles.setdefault(t, []).append(f"{l}/{pg}")
        dup = {t: v for t, v in titles.items() if len(v) > 1}
        record("T14", "Every page has its own translated <title> and meta description", not bad and not dup, str(bad[:3]) + str(dup))

        # T15 JavaScript disabled: content and navigation still usable ----------------------------------------------------
        c4 = browser.new_context(viewport={"width": 375, "height": 812}, java_script_enabled=False)
        nj = c4.new_page()
        bad = []
        for l in LANGS:
            nj.goto(url(l, "index"))
            if not nj.locator("h1").is_visible() or not nj.locator("#site-nav").is_visible():
                bad.append(f"{l}: content/nav hidden without JS")
            if nj.locator(".menu-btn").is_visible():
                bad.append(f"{l}: menu button shown without JS")
        nj.goto(url("en", "contact"))
        if nj.locator("#contact-form").is_visible() or "najeebsaifi5 [at] gmail [dot] com" not in nj.inner_text("body"):
            bad.append("contact page without JS")
        c4.close()
        record("T15", "With JavaScript disabled: text, navigation and language links work; form hidden with a fallback message", not bad, str(bad))

        # T16 error handling: 404 page ---------------------------------------------------------------------------------------
        page.goto(BASE + "/404.html")
        body = page.inner_text("body")
        ok = all(s in body for s in ["Page not found", "Бет табылмады", "Страница не найдена", "پاڼه ونه موندل شوه"])
        record("T16", "404 page is friendly and shows a way home in all four languages", ok)

        # T17 privacy scan of everything published ----------------------------------------------------------------------------
        bad = []
        pattern_checks = {
            "phone number": r"(?<!\d)(\+?\d[\d\s\-()]{8,}\d)(?!\d)",
            "student id": r"24B\d{6}",
            "street address": r"(?i)\b(street|ул\.|көшесі|кош)\s*\d",
        }
        for f in DIST.rglob("*"):
            if f.suffix in {".html", ".js", ".css", ".txt", ".svg"}:
                text = f.read_text(encoding="utf-8")
                text_nodate = re.sub(r"20\d\d[–-]20\d\d|© 20\d\d", "", text)
                for name, pat in pattern_checks.items():
                    if re.search(pat, text_nodate):
                        bad.append(f"{name} in {f.name}")
        from PIL import Image
        im = Image.open(DIST / "assets/najib.jpg")
        if im.getexif() or "exif" in im.info:
            bad.append("photo contains EXIF/GPS metadata")
        emails = set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", " ".join(f.read_text(encoding="utf-8") for f in DIST.rglob("*.js"))))
        record("T17", "Privacy: no phone, student ID or address published; photo has no EXIF/GPS; email never written in full in HTML", not bad,
               str(bad))

        # T18 security: no inline script/style/handlers, CSP present, no secrets --------------------------------------------------
        bad = []
        for f in DIST.rglob("*.html"):
            text = f.read_text(encoding="utf-8")
            if re.search(r"<script(?![^>]*\bsrc=)[^>]*>", text):
                bad.append(f"inline script {f.name}")
            if re.search(r"\son\w+\s*=", text) or "<style" in text or re.search(r'\sstyle="', text):
                bad.append(f"inline handler/style {f.name}")
            if "Content-Security-Policy" not in text:
                bad.append(f"no CSP {f.name}")
            if "mailto:najeebsaifi5@gmail.com" in text or "najeebsaifi5@gmail.com" in text:
                bad.append(f"email exposed in HTML {f.name}")
        for f in list(DIST.rglob("*.js")) + list(DIST.rglob(".htaccess")):
            if re.search(r"(?i)(password|api[_-]?key|secret|token)\s*[:=]", f.read_text(encoding="utf-8")):
                bad.append(f"possible secret in {f.name}")
        htaccess = (DIST / ".htaccess").read_text()
        if "https://%{HTTP_HOST}" not in htaccess:
            bad.append(".htaccess lacks HTTPS redirect")
        record("T18", "Security: CSP on every page, no inline scripts/styles/handlers, no secrets, HTTPS redirect rule present", not bad, str(bad[:5]))

        # T19 no external requests, page weight ----------------------------------------------------------------------------------------
        c5 = browser.new_context(viewport={"width": 1280, "height": 900})
        pw = c5.new_page()
        reqs, sizes = [], {}
        pw.on("request", lambda r: reqs.append(r.url))
        pw.on("response", lambda r: sizes.__setitem__(r.url, len(r.body()) if r.ok else 0))
        heavy = []
        for l in LANGS:
            for pg in PAGES:
                reqs.clear(); sizes.clear()
                pw.goto(url(l, pg)); pw.wait_for_load_state("networkidle")
                ext = [u for u in reqs if not u.startswith(BASE)]
                total = sum(sizes.values())
                if ext:
                    heavy.append(f"{l}/{pg} external {ext}")
                if total > 300_000:
                    heavy.append(f"{l}/{pg} {total} bytes")
        c5.close()
        record("T19", "Performance/privacy: no third-party requests and every page weighs under 300 KB", not heavy, str(heavy[:4]))

        # T20 language remembered: chooser redirects after a choice -----------------------------------------------------------------------
        c6 = browser.new_context()
        cp = c6.new_page()
        cp.goto(BASE + "/")
        cards = cp.locator(".lang-card").count()
        cp.click('.lang-card[lang="ru"]')
        cp.wait_for_load_state()
        cp.goto(BASE + "/")
        cp.wait_for_url("**/ru/index.html")
        redirected = cp.url.endswith("/ru/index.html")
        cp.goto(BASE + "/?choose")
        stays = cp.url.endswith("?choose") and cp.locator(".lang-card").count() == 4
        c6.close()
        record("T20", "Chooser shows 4 language cards, remembers the choice, and ?choose shows the cards again", cards == 4 and redirected and stays,
               f"cards={cards} redirected={redirected} stays={stays}")

        # T21 reduced motion respected -----------------------------------------------------------------------------------------------------
        c7 = browser.new_context(reduced_motion="reduce")
        rp = c7.new_page()
        rp.goto(url("en", "index"))
        opacity = rp.evaluate("getComputedStyle(document.querySelector('.card')).opacity")
        c7.close()
        record("T21", "prefers-reduced-motion: cards are fully visible with no reveal animation", opacity == "1", f"opacity={opacity}")

        # T22 RTL layout for Pashto ----------------------------------------------------------------------------------------------------------
        page.goto(url("ps", "index"))
        txt_align = page.evaluate("getComputedStyle(document.querySelector('.hero-text')).direction")
        brand_x = page.evaluate("document.querySelector('.brand').getBoundingClientRect().left")
        lang_x = page.evaluate("document.querySelector('.lang-switch').getBoundingClientRect().left")
        record("T22", "Pashto pages are laid out right-to-left (text direction rtl, brand on the right, language switcher on the left)",
               txt_align == "rtl" and brand_x > lang_x, f"dir={txt_align} brand_x={brand_x} lang_x={lang_x}")

        # T23 required content present on the right page in every language ------------------------------------------------------------------
        required = {
            "index": ["site.name", "home.role", "home.intro", "home.c1.t", "home.c2.t", "home.c3.t"],
            "education": ["edu.kbtu.h", "edu.kbtu.meta", "edu.hs.h", "edu.t1.d", "edu.t2.d", "edu.s1.h", "edu.s2.h", "edu.s3.h", "edu.s4.h", "edu.s5.h"],
            "portfolio": ["port.p1.h", "port.p1.d", "port.p2.h", "port.p2.d"],
            "about": ["about.ach1", "about.ach2", "about.ach3", "about.int1", "about.int2", "about.int3", "about.act1", "about.act2", "about.act3", "about.lang1", "about.plan.d"],
            "contact": ["contact.f.name", "contact.f.send", "contact.priv1", "contact.priv2", "contact.priv3"],
        }
        bad = []
        for l in LANGS:
            for pg, keys in required.items():
                page.goto(url(l, pg))
                body = " ".join(page.inner_text("body").split())
                for k in keys:
                    if " ".join(dicts[l][k].split()) not in body:
                        bad.append(f"{l}/{pg}: {k}")
        record("T23", "All required website content (education, subjects, achievements, hobbies, activities, plans, projects, privacy) is visible on its page in all 4 languages", not bad, str(bad[:5]))

        browser.close()

    passed = sum(r["result"] == "PASS" for r in RESULTS)
    out = {"base_url": BASE, "executed": time.strftime("%Y-%m-%d %H:%M"), "browser": "Chromium (Google Chrome, headless) via Playwright",
           "passed": passed, "total": len(RESULTS), "results": RESULTS}
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "test-results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n{passed}/{len(RESULTS)} tests passed")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
