#!/usr/bin/env python3
"""Static site generator for the portfolio.

Reads page templates (tools/source/templates) and one JSON dictionary per language (tools/source/content),
and writes a ready-to-upload site into src/ :

    src/index.html          language chooser
    src/<lang>/<page>.html  five pages x four languages (en, kk, ru, ps)
    src/404.html, css/, js/, assets/, .htaccess, robots.txt, favicon.svg

The build FAILS (exit code 1) if a dictionary has missing/extra/empty keys, if a string is written in
the wrong script for its language (for example Russian pasted into the Kazakh file), or if a template
placeholder cannot be resolved. It builds into a temporary folder and replaces src/ only on success.
It cannot judge translation QUALITY: kk/ru/ps text still needs a human reader.
Standard library only.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ROOT = REPO
SRC = REPO / "tools" / "source"      # generator input: templates, dictionaries, css, js, assets
DIST = REPO / "src"                  # generator output = the website exactly as uploaded to htdocs

LANGS = {"en": "ltr", "kk": "ltr", "ru": "ltr", "ps": "rtl"}   # language code -> text direction
# (output file name, template name, dictionary prefix for <title>/<meta description>, nav key)
PAGES = [
    ("index", "home", "home", "nav.home"),
    ("education", "education", "edu", "nav.education"),
    ("portfolio", "portfolio", "port", "nav.portfolio"),
    ("about", "about", "about", "nav.about"),
    ("contact", "contact", "contact", "nav.contact"),
]

PLACEHOLDER = re.compile(r"\{\{([^{}]+)\}\}")

CYRILLIC = re.compile(r"[\u0400-\u04FF]")
ARABIC = re.compile(r"[\u0600-\u06FF]")
KAZAKH_ONLY = set("әғқңөұүһі" + "ӘҒҚҢӨҰҮҺІ")      # letters that exist in Kazakh but not in Russian
PASHTO_ONLY = set("ټډړښڼځڅږګېۍ")                  # letters used in Pashto but not in Dari/Arabic/Persian
# Keys whose value may legitimately be Latin-only in every language (names, years, technology terms).
LATIN_OK = {"site.name", "footer.copy", "edu.t1.when", "edu.t2.when", "port.p1.h", "port.p1.tech", "port.p2.tech"}


def load_dictionaries():
    data = {}
    for code in LANGS:
        with open(SRC / "content" / f"{code}.json", encoding="utf-8") as fh:
            data[code] = json.load(fh)
    return data


def check_dictionaries(data):
    errors = []
    base = set(data["en"])
    for code, d in data.items():
        missing, extra = base - set(d), set(d) - base
        if missing:
            errors.append(f"{code}: missing keys {sorted(missing)}")
        if extra:
            errors.append(f"{code}: unexpected keys {sorted(extra)}")
        for key, value in d.items():
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{code}: empty value for {key}")
                continue
            if key in LATIN_OK:
                continue
            if code == "en" and (CYRILLIC.search(value) or ARABIC.search(value)):
                errors.append(f"en: {key} contains non-English script")
            if code in ("kk", "ru") and not CYRILLIC.search(value):
                errors.append(f"{code}: {key} has no Cyrillic letters (wrong language?)")
            if code == "ps" and not ARABIC.search(value):
                errors.append(f"ps: {key} has no Arabic-script letters (wrong language?)")
            if code == "ru" and any(ch in KAZAKH_ONLY for ch in value):
                errors.append(f"ru: {key} contains Kazakh-only letters (Kazakh pasted into Russian?)")
            if code == "kk" and len(value) >= 30 and not any(ch in KAZAKH_ONLY for ch in value):
                errors.append(f"kk: {key} is long but has no Kazakh-only letters (Russian pasted into Kazakh?)")
            if code == "ps" and len(value) >= 60 and not any(ch in PASHTO_ONLY for ch in value):   # short names/phrases may have none
                errors.append(f"ps: {key} is long but has no Pashto-only letters (Dari/Arabic pasted into Pashto?)")
    return errors


def nav_html(lang, current_file, t):
    items = []
    for file_name, _tpl, _prefix, nav_key in PAGES:
        attr = ' aria-current="page"' if file_name == current_file else ""
        items.append(f'        <li><a href="{file_name}.html"{attr}>{html.escape(t[nav_key])}</a></li>')
    return "      <ul>\n" + "\n".join(items) + "\n      </ul>"


def switcher_html(current_lang, current_file, data):
    items = []
    for code in LANGS:
        name = html.escape(data[code]["lang.name"])
        if code == current_lang:
            items.append(f'        <li><a href="../{code}/{current_file}.html" lang="{code}" hreflang="{code}" data-testid="lang-{code}" aria-current="true">{name}</a></li>')
        else:
            items.append(f'        <li><a href="../{code}/{current_file}.html" lang="{code}" hreflang="{code}" data-testid="lang-{code}">{name}</a></li>')
    return "      <ul>\n" + "\n".join(items) + "\n      </ul>"


def render(template, ctx, partials):
    # 1. include partials ({{>name}})
    template = re.sub(r"\{\{>(\w+)\}\}", lambda m: partials[m.group(1)], template)

    # 2. substitute placeholders
    def sub(match):
        key = match.group(1).strip()
        if key.startswith("@"):
            return ctx["special"][key[1:]]            # trusted HTML built by this script
        if key in ctx["t"]:
            return html.escape(ctx["t"][key], quote=True)
        raise KeyError(key)
    return PLACEHOLDER.sub(sub, template)


def build():
    data = load_dictionaries()
    errors = check_dictionaries(data)
    if errors:
        print("DICTIONARY ERRORS:\n  " + "\n  ".join(errors))
        return 1

    out_root = REPO / ".src-build"
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir()

    partials = {p.stem: p.read_text(encoding="utf-8") for p in (SRC / "templates" / "partials").glob("*.html")}
    written = 0

    for code, direction in LANGS.items():
        t = data[code]
        out_dir = out_root / code
        out_dir.mkdir()
        for file_name, tpl_name, prefix, _nav in PAGES:
            template = (SRC / "templates" / f"{tpl_name}.html").read_text(encoding="utf-8")
            ctx = {
                "t": t,
                "special": {
                    "lang": code,
                    "dir": direction,
                    "page_title": html.escape(t[f"{prefix}.title"], quote=True),
                    "page_desc": html.escape(t[f"{prefix}.desc"], quote=True),
                    "nav": nav_html(code, file_name, t),
                    "switcher": switcher_html(code, file_name, data),
                },
            }
            try:
                page = render(template, ctx, partials)
            except KeyError as err:
                print(f"UNRESOLVED PLACEHOLDER {err} in template {tpl_name}.html ({code})")
                shutil.rmtree(out_root)
                return 1
            (out_dir / f"{file_name}.html").write_text(page, encoding="utf-8")
            written += 1

    # Pages that are not translated through dictionaries
    shutil.copy(SRC / "templates" / "root.html", out_root / "index.html")
    shutil.copy(SRC / "templates" / "404.html", out_root / "404.html")
    shutil.copytree(SRC / "css", out_root / "css")
    shutil.copytree(SRC / "js", out_root / "js")
    shutil.copytree(SRC / "assets", out_root / "assets")
    for name in ("favicon.png", ".htaccess", "robots.txt"):
        shutil.copy(SRC / name, out_root / name)

    leftovers = [p for p in out_root.rglob("*.html") if "{{" in p.read_text(encoding="utf-8")]
    if leftovers:
        print("Unresolved '{{' left in:", [str(p) for p in leftovers])
        shutil.rmtree(out_root)
        return 1

    # Success: replace src/ with the finished build in one step.
    if DIST.exists():
        shutil.rmtree(DIST)
    out_root.rename(DIST)

    print(f"OK: {written} translated pages ({len(LANGS)} languages x {len(PAGES)} pages) + chooser + 404 -> {DIST}")
    print(f"    {len(data['en'])} dictionary keys, identical in all {len(LANGS)} languages")
    return 0


if __name__ == "__main__":
    sys.exit(build())
