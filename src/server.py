"""Entrypoint: makes the landing page's /de/... style addresses work in the app.

This has to happen before Streamlit answers. It reads "/de" as an unknown page, and on
"/de/gradient-descent" its own files are not found, so the script never runs.
"""

import re

import streamlit as st
from starlette.middleware import Middleware
from starlette.responses import RedirectResponse

from utils.i18n import LANGS

# The landing page names some pages differently than the app does.
SLUGS = {
    "k-nearest-neighbors": "knn-visualize",
    "neural-network": "neuronal-net",
    "neuronales-netz": "neuronal-net",
}
# Only plain slugs are accepted: anything freer in a redirect target could send
# visitors to another website ("/de//example.com").
LANG_PATH = re.compile(rf"/({'|'.join(LANGS)})(?:/([a-z-]*))?/?")


def redirect_target(path: str, query: str) -> str | None:
    match = LANG_PATH.fullmatch(path)
    if not match:
        return None
    lang, slug = match.group(1), match.group(2) or ""
    # The language in the path wins over one already in the query.
    kept = [part for part in query.split("&") if part and not part.startswith("lang=")]
    return f"/{SLUGS.get(slug, slug)}?" + "&".join([f"lang={lang}", *kept])


class LanguagePaths:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            target = redirect_target(scope["path"], scope["query_string"].decode("latin-1"))
            if target:
                await RedirectResponse(target)(scope, receive, send)
                return
        await self.app(scope, receive, send)


app = st.App("app.py", middleware=[Middleware(LanguagePaths)])
