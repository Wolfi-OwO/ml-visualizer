"""Zentrale Farbpalette für alle Visualisierungen.

Spiegelt die Design-Tokens der Landing Page (landing/styles.css) wider, damit
App und Website als ein Produkt wirken. Die App folgt Hell/Dunkel des Systems,
deshalb liefert `palette()` die Werte passend zum aktiven Theme.
"""

from types import SimpleNamespace

import streamlit as st

LIGHT = SimpleNamespace(
    dark=False,
    HIGHLIGHT_NAME="blue",
    CANVAS="#f4f5f7",
    PANEL="#ffffff",
    RULE="#d6dae1",
    INK="#161b24",
    MUTED="#586172",
    SIGNAL="#c8440c",  # Orange: erste Serie, Klasse A, aktueller Punkt
    CONTRAST="#13817a",  # Teal: zweite Serie, Klasse B, Accuracy
    HIGHLIGHT="#2f5bd0",  # aktives Element; Gelb wäre auf Weiss unlesbar
    POSITIVE="#13817a",
    NEGATIVE="#b8323f",
)

DARK = SimpleNamespace(
    dark=True,
    HIGHLIGHT_NAME="yellow",
    CANVAS="#12161d",
    PANEL="#1a1f29",
    RULE="#2b3240",
    INK="#e9ecf2",
    MUTED="#9aa3b5",
    SIGNAL="#ff8f4d",
    CONTRAST="#46c9c0",
    HIGHLIGHT="#ffd166",
    POSITIVE="#46c9c0",
    NEGATIVE="#e5646e",
)


def palette() -> SimpleNamespace:
    """Palette for the theme the browser is showing; light while unknown."""
    try:
        theme_type = st.context.theme.type
    except Exception:  # no script context, e.g. imported by a test
        theme_type = None
    return DARK if theme_type == "dark" else LIGHT


def with_alpha(hex_color: str, alpha: float) -> str:
    """Convert a `#rrggbb` token to `rgba(...)` at the given alpha.

    Lets Plotly annotation backgrounds (which need CSS-style rgba, not hex)
    stay tied to the palette instead of hardcoding a separate literal.
    """
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i : i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{alpha})"
