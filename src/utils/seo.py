"""Title, description and canonical link for each app page, written into Streamlit's HTML.

Search engines and link previews read only that first response. The page content arrives
later over a WebSocket, which Googlebot does not use.
"""

from html import escape
from urllib.parse import parse_qs

from utils.i18n import LANGS, STRINGS

BASE = "https://app.ml-visualizer.at"
NAME = "ML Visualizer"
# path -> (key of the page name, key of the description)
PAGES = {
    "/": (None, "home_intro"),
    "/gradient-descent": ("nav_gradient", "home_gradient"),
    "/perceptron": ("nav_perceptron", "home_perceptron"),
    "/knn-visualize": ("knn_title", "home_knn"),
    "/neuronal-net": ("nav_network", "home_network"),
}


def add_meta(document: str, path: str, query: str) -> str:
    wanted = parse_qs(query).get("lang", [""])[0]
    lang = wanted if wanted in LANGS else "en"
    index = list(LANGS).index(lang)
    name_key, text_key = PAGES[path]
    title = f"{STRINGS[name_key][index]} · {NAME}" if name_key else NAME
    title, text = escape(title), escape(STRINGS[text_key][index])
    url = BASE + path + ("" if lang == "en" else f"?lang={lang}")
    head = (
        f"<title>{title}</title>\n"
        f'<meta name="description" content="{text}">\n'
        f'<link rel="canonical" href="{url}">\n'
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:title" content="{title}">\n'
        f'<meta property="og:description" content="{text}">\n'
        f'<meta property="og:url" content="{url}">'
    )
    document = document.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    return document.replace("<title>Streamlit</title>", head, 1)
