#!/usr/bin/env python3
"""Static site generator for the portfolio.

Reads page templates (src/templates) and one JSON dictionary per language (src/content),
and writes a ready-to-upload site into dist/ :

    dist/index.html          language chooser
    dist/<lang>/<page>.html  five pages x four languages (en, kk, ru, ps)
    dist/404.html, css/, js/, assets/, .htaccess, robots.txt, favicon.svg

The build FAILS (exit code 1) if a dictionary has missing/extra/empty keys or a template
placeholder cannot be resolved, so an untranslated string can never reach the live site.
Standard library only.
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
DIST = ROOT / "dist"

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
            items.append(f'        <li><a href="../{code}/{current_file}.html" lang="{code}" hreflang="{code}" aria-current="true">{name}</a></li>')
        else:
            items.append(f'        <li><a href="../{code}/{current_file}.html" lang="{code}" hreflang="{code}">{name}</a></li>')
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

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    partials = {p.stem: p.read_text(encoding="utf-8") for p in (SRC / "templates" / "partials").glob("*.html")}
    written = 0

    for code, direction in LANGS.items():
        t = data[code]
        out_dir = DIST / code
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
                return 1
            (out_dir / f"{file_name}.html").write_text(page, encoding="utf-8")
            written += 1

    # Pages that are not translated through dictionaries
    shutil.copy(SRC / "templates" / "root.html", DIST / "index.html")
    shutil.copy(SRC / "templates" / "404.html", DIST / "404.html")
    shutil.copytree(SRC / "css", DIST / "css")
    shutil.copytree(SRC / "js", DIST / "js")
    shutil.copytree(SRC / "assets", DIST / "assets")
    for name in ("favicon.svg", ".htaccess", "robots.txt"):
        shutil.copy(SRC / name, DIST / name)

    leftovers = [p for p in DIST.rglob("*.html") if "{{" in p.read_text(encoding="utf-8")]
    if leftovers:
        print("Unresolved '{{' left in:", [str(p) for p in leftovers])
        return 1

    print(f"OK: {written} translated pages ({len(LANGS)} languages x {len(PAGES)} pages) + chooser + 404 -> {DIST}")
    print(f"    {len(data['en'])} dictionary keys, identical in all {len(LANGS)} languages")
    return 0


if __name__ == "__main__":
    sys.exit(build())
