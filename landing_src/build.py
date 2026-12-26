#!/usr/bin/env python3
"""Builds the landing site in every language into a target folder.

German templates live in pages/, one translation table per other language in
i18n/. English is served at /, every other language under /<code>/, so each
has its own indexable URL. A missing translation stops the build.

Usage: python3 landing_src/build.py public
"""

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

from units import key, ld_blocks, spans, walk_ld

SRC = Path(__file__).resolve().parent
STATIC = SRC.parent / "landing"

CHARSET = '<meta charset="utf-8">\n'
# GitLab Pages cannot send our own response headers, so the policy travels inside the page.
SECURITY = (
    '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; '
    "style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; "
    "base-uri 'self'; form-action 'self'\">\n"
    '<meta name="referrer" content="strict-origin-when-cross-origin">\n'
)
SITE = "https://ml-visualizer.at"
APP = "https://app.ml-visualizer.at"
DEFAULT = "en"
LANGS = {
    "en": ("English", "en_US", "Language"),
    "de": ("Deutsch", "de_AT", "Sprache"),
    "fr": ("Français", "fr_FR", "Langue"),
    "es": ("Español", "es_ES", "Idioma"),
    "it": ("Italiano", "it_IT", "Lingua"),
}
# template name -> path below the language root
PAGES = {
    "index": "",
    "gradient-descent": "gradient-descent/",
    "perceptron": "perceptron/",
    "k-nearest-neighbors": "k-nearest-neighbors/",
    "neural-network": "neural-network/",
}


def prefix(lang):
    return "/" if lang == DEFAULT else f"/{lang}/"


def url(lang, path):
    return SITE + prefix(lang) + path


def table(lang):
    """Reads hash<TAB>text rows; a line without a hash continues the row above."""
    rows, last = {}, None
    for line in (SRC / "i18n" / f"{lang}.tsv").read_text(encoding="utf-8").splitlines():
        m = re.match(r"([0-9a-f]{8})\t(.*)", line)
        if m:
            last = m.group(1)
            rows[last] = m.group(2)
        elif last:
            rows[last] += "\n" + line
    return rows


def translate(html, lang):
    if lang == "de":
        return html
    rows = table(lang)

    def look(text):
        return rows[key(text)]

    for m in reversed(list(ld_blocks(html))):
        data = walk_ld(json.loads(m.group(2)), look)
        body = "\n" + json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        html = html[: m.start(2)] + body + html[m.end(2) :]
    for a, b in reversed(spans(html)):
        html = html[:a] + look(html[a:b]) + html[b:]
    if lang == "en":
        # Numbers that are not part of a sentence still carry a decimal comma.
        html = re.sub(r"<td>[^<]*</td>", lambda m: re.sub(r"(\d),(\d)", r"\1.\2", m.group()), html)
    return html


def switcher(lang, path):
    links = "".join(
        f'<a href="{prefix(code)}{path}" hreflang="{code}" lang="{code}"'
        f"{' aria-current=true' if code == lang else ''}>{name}</a>"
        for code, (name, _, _) in LANGS.items()
    )
    name, _, label = LANGS[lang]
    return (
        f'<details class="lang"><summary aria-label="{label}: {name}">{lang.upper()}</summary>'
        f"<div>{links}</div></details>\n      "
    )


def localise(html, lang, path, version):
    html = html.replace("/neuronales-netz/", "/neural-network/")
    html = html.replace('<html lang="de">', f'<html lang="{lang}">')
    html = html.replace('"inLanguage": "de-AT"', f'"inLanguage": "{lang}"')
    html = html.replace('content="de_AT"', f'content="{LANGS[lang][1]}"')
    # Screenshots show the app's own words: German on the German pages, English
    # everywhere else. Thumbnails have none and stay shared.
    if lang != "de":
        html = re.sub(r"/assets/(?!thumb-)([\w-]+\.webp)", r"/assets/en/\1", html)
    # Page links move into the language folder; assets stay shared.
    pages = "|".join(p for p in PAGES.values() if p)
    html = re.sub(
        rf'href="/((?:{pages})?(?:#[\w-]*)?)"', lambda m: f'href="{prefix(lang)}{m[1]}"', html
    )
    html = re.sub(rf'{re.escape(SITE)}/((?:{pages})?)(?=")', lambda m: url(lang, m[1]), html)
    html = re.sub(
        rf'href="{re.escape(APP)}(/[\w-]*)?"',
        lambda m: f'href="{APP}{m[1] or "/"}?lang={lang}"',
        html,
    )
    html = re.sub(r"\?v=[0-9a-f]{8}", f"?v={version}", html)
    alternates = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{url(code, path)}">\n' for code in LANGS
    )
    alternates += f'<link rel="alternate" hreflang="x-default" href="{url(DEFAULT, path)}">\n'
    html = html.replace("</head>", alternates + "</head>", 1)
    assert CHARSET in html, f"no charset tag on {path}"
    html = html.replace(CHARSET, CHARSET + SECURITY, 1)
    html, found = re.subn(
        r'(?=<a class="btn btn-ghost")', lambda _: switcher(lang, path), html, count=1
    )
    assert found, f"no header button on {path}"
    return html


def sitemap(lastmod):
    entries = []
    for path in PAGES.values():
        links = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{url(code, path)}"/>'
            for code in LANGS
        )
        links += (
            f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url(DEFAULT, path)}"/>'
        )
        entries += [
            f"  <url>\n    <loc>{url(lang, path)}</loc>\n    <lastmod>{lastmod}</lastmod>{links}\n  </url>"
            for lang in LANGS
        ]
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entries) + "\n</urlset>\n"
    )


def build(out):
    shutil.copytree(STATIC, out, dirs_exist_ok=True)
    version = hashlib.sha1(
        b"".join((STATIC / f).read_bytes() for f in ("styles.css", "script.js", "theme.js"))
    ).hexdigest()[:8]
    for name, path in PAGES.items():
        source = (SRC / "pages" / f"{name}.html").read_text(encoding="utf-8")
        for lang in LANGS:
            target = out / prefix(lang).strip("/") / path / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            html = localise(translate(source, lang), lang, path, version)
            target.write_text(html, encoding="utf-8")
    (out / "sitemap.xml").write_text(sitemap("2026-12-26"), encoding="utf-8")
    # The German-only slug that Google already knows.
    (out / "_redirects").write_text("/neuronales-netz/ /de/neural-network/ 301\n", encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1] if len(sys.argv) > 1 else "public"))
