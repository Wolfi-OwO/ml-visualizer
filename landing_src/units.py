"""Finds the translatable strings in a German page template.

A string is addressed by a hash of its German text, so editing one sentence
only invalidates that sentence's translations.
"""

import hashlib
import json
import re

BLOCK = r"title|h1|h2|h3|p|li|th|td|figcaption"
INLINE = r"a|span|strong|button|abbr|label|output"
META = r"description|og:title|og:description|og:image:alt|twitter:title|twitter:description"
LD_KEYS = {"headline", "description", "name"}
# Names that read the same in every language.
KEEP = {
    "ML Visualizer",
    "woofi-developments",
    "woofi-developments.at",
    "Phillip Kofler",
    "Perceptron",
    "Gradient Descent",
    "Repository",
    "AND",
    "fit()",
    "src/views/perceptron.py",
}
# Paths and bare source code read the same in every language.
KEEP_PATTERN = r"/[a-z-]+/|error = y\[.*"


def key(text):
    return hashlib.sha1(text.encode()).hexdigest()[:8]


def wordy(text):
    bare = re.sub(r"<[^>]*>|&\w+;|https?://\S+|\S+@\S+", " ", text)
    return (
        bool(re.search(r"[A-Za-zÄÖÜäöüß]{2,}", bare))
        and text.strip() not in KEEP
        and not re.fullmatch(KEEP_PATTERN, text.strip(), re.S)
    )


def spans(html):
    """Returns non-overlapping (start, end) ranges of translatable text."""
    hidden = [m.span() for m in re.finditer(r"<(script|style|svg)\b.*?</\1>", html, re.S)]
    taken = []

    def free(a, b):
        return not any(a < y and x < b for x, y in hidden + taken)

    def add(a, b):
        while a < b and html[a].isspace():
            a += 1
        while b > a and html[b - 1].isspace():
            b -= 1
        if a < b and free(a, b) and wordy(html[a:b]):
            taken.append((a, b))

    for m in re.finditer(rf'<meta (?:name|property)="(?:{META})" content="([^"]*)"', html):
        add(*m.span(1))
    # A list item or cell that only wraps other blocks is left to its children.
    for m in re.finditer(
        rf"<({BLOCK})\b[^>]*>((?:(?!<(?:{BLOCK}|div|ul|ol|pre)\b).)*?)</\1>", html, re.S
    ):
        add(*m.span(2))
    # Formula blocks, after the sentences so inline <code> stays inside them.
    for m in re.finditer(r"<pre[^>]*><code>(.*?)</code></pre>", html, re.S):
        add(*m.span(1))
    for m in re.finditer(r'\b(?:alt|aria-label|title)="([^"]*)"', html):
        add(*m.span(1))
    for m in re.finditer(rf"<({INLINE})\b[^>]*>([^<]*)</\1>", html):
        add(*m.span(2))
    for m in re.finditer(r">([^<>]+)<", html):
        add(*m.span(1))
    return sorted(taken)


def ld_blocks(html):
    return re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S)


def walk_ld(node, fn):
    if isinstance(node, dict):
        return {
            k: fn(v) if k in LD_KEYS and isinstance(v, str) and wordy(v) else walk_ld(v, fn)
            for k, v in node.items()
        }
    if isinstance(node, list):
        return [walk_ld(v, fn) for v in node]
    return node


def units(html):
    found = [html[a:b] for a, b in spans(html)]
    for m in ld_blocks(html):
        walk_ld(json.loads(m.group(2)), lambda v: found.append(v) or v)
    return found
