import streamlit as st

from utils.i18n import t

st.title("ML Visualizer")

st.markdown(t("home_intro"))

# Fixed mid tones that read on both the light and the dark surface.
ORANGE, TEAL, GREY = "#e0601f", "#1f9e95", "#8a93a6"


def figure(body: str) -> str:
    return f'<svg class="module-figure" viewBox="0 0 240 96" aria-hidden="true">{body}</svg>'


def path(d: str, color: str) -> str:
    return f'<path class="draw" pathLength="1" d="{d}" stroke="{color}"/>'


def dot(x: int, y: int, color: str, i: int = 0, r: int = 5) -> str:
    return f'<circle class="dot" style="--i:{i}" cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


AXIS = '<path class="axis" d="M8 88H232"/>'

MODULES = [
    (
        "views/gradient-descent.py",
        t("nav_gradient"),
        t("home_gradient"),
        AXIS
        + path("M20 10Q120 160 220 10", GREY)
        + "".join(
            dot(x, y, ORANGE, i)
            for i, (x, y) in enumerate([(44, 43), (70, 68), (96, 82), (114, 85)])
        ),
    ),
    (
        "views/perceptron.py",
        t("nav_perceptron"),
        t("home_perceptron"),
        AXIS
        + path("M96 8L200 82", GREY)
        + dot(60, 70, TEAL, 0)
        + dot(60, 26, TEAL, 1)
        + dot(150, 70, TEAL, 2)
        + dot(178, 28, ORANGE, 3, 7),
    ),
    (
        "views/knn-visualize.py",
        t("knn_title"),
        t("home_knn"),
        path("M120 48L92 36M120 48L140 70M120 48L152 34", GREY)
        + dot(120, 48, GREY, 0, 7)
        + dot(92, 36, ORANGE, 1)
        + dot(140, 70, TEAL, 2)
        + dot(152, 34, TEAL, 3)
        + dot(48, 62, ORANGE, 4)
        + dot(58, 24, ORANGE, 5)
        + dot(196, 58, TEAL, 6),
    ),
    (
        "views/neuronal-net.py",
        t("nav_network"),
        t("home_network"),
        path("M40 26L120 20L200 48L120 76L40 70L120 20M40 26L120 76", GREY)
        + dot(40, 26, TEAL, 0, 8)
        + dot(40, 70, TEAL, 1, 8)
        + dot(120, 20, TEAL, 2, 8)
        + dot(120, 76, TEAL, 3, 8)
        + dot(200, 48, ORANGE, 4, 10),
    ),
]

# Row by row, so the order survives when a phone stacks the columns.
for row in range(0, len(MODULES), 2):
    for column, (page, title, text, body) in zip(
        st.columns(2), MODULES[row : row + 2], strict=True
    ):
        with column, st.container(border=True):
            st.markdown(figure(body), unsafe_allow_html=True)
            st.subheader(title, anchor=False)
            st.write(text)
            st.page_link(page, label=t("open", title=title), icon=":material/arrow_forward:")
