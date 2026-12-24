import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from utils import playback, viewport
from utils.theme import palette

DEFAULT_CONFIG = {
    "x0": 8.0,
    "lr": 0.1,
    "iterations": 20,
}

COLORS = palette()

st.title("Gradient Descent Visualizer")


# FUNKTION
def f(x):
    return 0.5 * x**2


def df(x):
    return x


@st.cache_data(show_spinner=False)
def build_history(start_x, lr, iterations):
    x = float(start_x)
    xs = [x]

    for _ in range(iterations):
        x = x - lr * df(x)
        xs.append(x)

    x_min = min(xs)
    x_max = max(xs)
    margin = max(abs(x_max - x_min) * 0.2, 1.0)

    curve_x = np.linspace(x_min - margin, x_max + margin, 400)
    curve_df = pd.DataFrame({"x": curve_x, "y": f(curve_x)})

    history_df = pd.DataFrame(
        {
            "step": range(len(xs)),
            "x": xs,
            "y": [f(v) for v in xs],
            "gradient": [df(v) for v in xs],
        }
    )

    return curve_df, history_df


# STATE initialisieren
if "config" not in st.session_state:
    st.session_state.config = DEFAULT_CONFIG.copy()

if "step" not in st.session_state:
    st.session_state.step = 0

# The chart column comes first so phones show it above the settings.
view_col, control_col = st.columns([3, 1], gap="large")

# SETTINGS -- deliberately NOT a form, so changes take effect at once
with control_col, st.container(border=True, key="controls"):
    st.subheader("Einstellungen", anchor=False)
    x0 = st.slider("Startwert x₀", -15.0, 15.0, st.session_state.config["x0"], 0.5, key="slider_x0")
    lr = st.slider("Lernrate η", 0.01, 0.95, st.session_state.config["lr"], 0.01, key="slider_lr")
    iters = st.slider(
        "Iterationen", 1, 50, st.session_state.config["iterations"], 1, key="slider_iters"
    )

# Detect whether a parameter changed, and reset the state if so
new_config = {"x0": x0, "lr": lr, "iterations": iters}
if new_config != st.session_state.config:
    st.session_state.config = new_config
    st.session_state.step = 0
    playback.stop("gd")

# DATEN berechnen (mit aktuellen Parametern)
curve_df, history_df = build_history(x0, lr, iters)
max_step = len(history_df) - 1
st.session_state.step = min(st.session_state.step, max_step)


# CHART
def make_chart(step):
    vis = history_df.iloc[: step + 1]
    current = history_df.iloc[step]
    top = float(curve_df["y"].max()) * 1.05
    x = alt.X(
        "x:Q", title="x", scale=alt.Scale(domain=[curve_df.x.min(), curve_df.x.max()], nice=False)
    )
    y = alt.Y("y:Q", title="f(x)", scale=alt.Scale(domain=[0, top], nice=False))

    curve = alt.Chart(curve_df).mark_line(color=COLORS.MUTED, strokeWidth=2).encode(x=x, y=y)

    # The tangent is the gradient the next step follows.
    reach = (curve_df.x.max() - curve_df.x.min()) * 0.09
    tangent_x = np.array([current["x"] - reach, current["x"] + reach])
    tangent = (
        alt.Chart(
            pd.DataFrame(
                {
                    "x": tangent_x,
                    "y": current["y"] + current["gradient"] * (tangent_x - current["x"]),
                }
            )
        )
        .mark_line(color=COLORS.SIGNAL, strokeWidth=1.5, strokeDash=[5, 4], clip=True)
        .encode(x=x, y=y)
    )

    steps_taken = (
        alt.Chart(vis)
        .mark_line(color=COLORS.CONTRAST, strokeWidth=1.5, opacity=0.6)
        .encode(x=x, y=y, order="step:Q")
    )
    trail = (
        alt.Chart(vis)
        .mark_circle(size=70 * viewport.scale() ** 2, color=COLORS.CONTRAST, opacity=0.85)
        .encode(
            x=x,
            y=y,
            tooltip=[
                alt.Tooltip("step:Q", title="Schritt"),
                alt.Tooltip("x:Q", format=".4f"),
                alt.Tooltip("y:Q", title="f(x)", format=".4f"),
                alt.Tooltip("gradient:Q", title="f'(x)", format=".4f"),
            ],
        )
    )
    point = (
        alt.Chart(history_df.iloc[[step]])
        .mark_circle(size=260 * viewport.scale() ** 2, color=COLORS.SIGNAL, opacity=1)
        .encode(x=x, y=y)
    )

    # Not interactive(): wheel and touch zoom hijacked page scrolling.
    return (curve + steps_taken + tangent + trail + point).properties(height=360)


def on_scrub():
    st.session_state.step = st.session_state.step_widget


def view():
    if playback.due("gd"):
        st.session_state.step += 1
        if st.session_state.step >= max_step:
            st.session_state.step = max_step
            playback.stop("gd")
            st.rerun()

    step = st.session_state.step
    st.altair_chart(viewport.altair(make_chart(step), 360), width="stretch")

    with st.container(horizontal=True):
        if st.button("Start", icon=":material/play_arrow:", type="primary"):
            if step >= max_step:
                st.session_state.step = 0
            playback.start("gd")
            st.rerun()
        if st.button("Stop", icon=":material/stop:", disabled=not playback.is_running("gd")):
            playback.stop("gd")
            st.rerun()

    # A slider cannot run alongside the playback: it keeps sending its old value
    # back, so a progress bar takes its place until the run ends.
    if playback.is_running("gd"):
        st.progress(step / max_step, text=f"Schritt {step} / {max_step}")
    else:
        st.session_state.step_widget = step
        st.slider("Schritt", 0, max_step, key="step_widget", on_change=on_scrub)

    current = history_df.iloc[step]
    with st.container(horizontal=True, key="metrics"):
        st.metric("Schritt", f"{step} / {max_step}", border=True)
        st.metric("x", f"{current['x']:.4f}", border=True)
        st.metric("f(x)", f"{current['y']:.4f}", border=True)
        st.metric("f'(x)", f"{current['gradient']:.4f}", border=True)


with view_col:
    playback.render(view, "gd", 0.25)


with st.expander("Verlauf der Schritte"):
    st.dataframe(history_df.round(4), width="stretch", hide_index=True)

with st.expander("Erklärung zum Gradient Descent"):
    st.markdown(
        r"""
Gradientenabstieg sucht das Minimum einer Funktion, ohne es je auszurechnen. Statt
die Lösung zu bestimmen, tastet sich das Verfahren hin: Von einem Startpunkt $x_0$
aus schaut es sich die Steigung $f'(x)$ an und geht ein Stück in die Gegenrichtung,
also bergab. Dann noch einmal, und noch einmal.

$$x_{\text{neu}} = x - \eta \cdot f'(x)$$

Wie groß so ein Schritt ausfällt, hängt an der Lernrate $\eta$. Für unsere Parabel
ist $f'(x) = x$, die Iteration also schlicht $x_{\text{neu}} = (1 - \eta)\,x$: Jeder
Schritt schrumpft $x$ um denselben Faktor. Mit kleiner Lernrate kriecht der Punkt
dem Minimum entgegen und 20 Iterationen reichen nicht weit; je näher $\eta$ an 1
liegt, desto direkter ist er da. Der Regler geht bis 0,95, deshalb konvergiert das
Verfahren hier immer. Überschießen würde erst ab $\eta > 1$ passieren, und
divergieren, also mit jedem Schritt weiter wegfliegen, erst ab $\eta > 2$.

Im Diagramm ist die graue Kurve die Funktion selbst, die türkisen Punkte sind die
Schritte, die schon gelaufen sind, und der orange Punkt ist der aktuelle Stand.
Die gestrichelte Linie ist die Tangente, also die Steigung, der der nächste Schritt folgt.
Das Minimum liegt bei $x = 0$.
"""
    )
