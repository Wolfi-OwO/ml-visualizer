"""Entrypoint: what has to happen before Streamlit answers a page request.

It makes the landing page's /de/... style addresses work, because Streamlit reads "/de" as
an unknown page and on "/de/gradient-descent" does not find its own files. It also adds
each page's title and meta tags to the HTML.
"""

import re

import streamlit as st
from starlette.middleware import Middleware
from starlette.responses import RedirectResponse

from utils.i18n import LANGS
from utils.seo import PAGES, add_meta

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


class PageMeta:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "GET" or scope["path"] not in PAGES:
            await self.app(scope, receive, send)
            return
        # A compressed or "not modified" answer could not be rewritten.
        dropped = {b"accept-encoding", b"if-none-match", b"if-modified-since"}
        scope = {**scope, "headers": [h for h in scope["headers"] if h[0] not in dropped]}
        start, body = {}, bytearray()

        async def rewrite(message):
            if message["type"] == "http.response.start":
                start.update(message)
                return
            body.extend(message.get("body", b""))
            if message.get("more_body"):
                return
            headers = dict(start["headers"])
            content = bytes(body)
            if start["status"] == 200 and headers.get(b"content-type", b"").startswith(
                b"text/html"
            ):
                query = scope["query_string"].decode("latin-1")
                content = add_meta(content.decode(), scope["path"], query).encode()
                headers.pop(b"etag", None)
                headers.pop(b"last-modified", None)
                headers[b"content-length"] = str(len(content)).encode()
            await send({**start, "headers": list(headers.items())})
            await send({"type": "http.response.body", "body": content})

        await self.app(scope, receive, rewrite)


app = st.App("app.py", middleware=[Middleware(LanguagePaths), Middleware(PageMeta)])
