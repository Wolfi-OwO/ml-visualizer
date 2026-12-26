import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

from utils import playback, viewport
from utils.i18n import explanation, t
from utils.theme import palette

COLORS = palette()
CONTRAST, HIGHLIGHT, INK = COLORS.CONTRAST, COLORS.HIGHLIGHT, COLORS.INK
MUTED, SIGNAL = COLORS.MUTED, COLORS.SIGNAL

DEFAULT_KNN_SETTINGS = {
    "k": 3,
    "animate": False,
}

st.title(t("knn_title"))
st.caption(t("knn_intro"))


def seeded_points() -> tuple[list[tuple[float, float, str]], list[tuple[float, float]]]:
    rng = np.random.default_rng(42)
    class_a = rng.multivariate_normal([0.3, 0.3], [[0.01, 0], [0, 0.01]], 5)
    class_b = rng.multivariate_normal([0.7, 0.7], [[0.01, 0], [0, 0.01]], 5)
    points = [(float(x), float(y), "A") for x, y in class_a]
    points += [(float(x), float(y), "B") for x, y in class_b]
    return points, []


def ensure_state() -> None:
    if "knn_points" not in st.session_state:
        reset_points()
    if "knn_animation_queue" not in st.session_state:
        st.session_state.knn_animation_queue = []
    if "knn_animation_neighbor_count" not in st.session_state:
        st.session_state.knn_animation_neighbor_count = 0
    if "knn_animation_k" not in st.session_state:
        st.session_state.knn_animation_k = DEFAULT_KNN_SETTINGS["k"]
    if "knn_settings" not in st.session_state:
        st.session_state.knn_settings = DEFAULT_KNN_SETTINGS.copy()
    if "knn_last_results" not in st.session_state:
        st.session_state.knn_last_results = []


def reset_points() -> None:
    points, unclassified = seeded_points()
    st.session_state.knn_points = points
    st.session_state.knn_unclassified_points = unclassified
    playback.stop("knn")
    st.session_state.knn_animation_queue = []
    st.session_state.knn_animation_neighbor_count = 0
    st.session_state.knn_last_results = []


def build_knn_chart(
    points: list[tuple[float, float, str]],
    unclassified_points: list[tuple[float, float]],
    neighbors: list[tuple[float, float, str]] | None = None,
    highlight_point: tuple[float, float, str] | None = None,
) -> alt.Chart:
    rows: list[dict[str, object]] = []

    for x_value, y_value, label in points:
        rows.append(
            {
                "x": x_value,
                "y": y_value,
                "label": label,
                "color": SIGNAL if label == "A" else CONTRAST,
                "shape": "circle",
                "size": 140,
                "tooltip": t("class_x", label=label),
            }
        )

    for x_value, y_value in unclassified_points:
        rows.append(
            {
                "x": x_value,
                "y": y_value,
                "label": "?",
                "color": MUTED,
                "shape": "triangle-up",
                "size": 180,
                "tooltip": t("unclassified"),
            }
        )

    for x_value, y_value, label in neighbors or []:
        rows.append(
            {
                "x": x_value,
                "y": y_value,
                "label": label,
                "color": HIGHLIGHT,
                "shape": "diamond",
                "size": 230,
                "tooltip": t("neighbor_x", label=label),
            }
        )

    if highlight_point is not None:
        rows.append(
            {
                "x": highlight_point[0],
                "y": highlight_point[1],
                "label": highlight_point[2],
                "color": INK,
                "shape": "triangle-up",
                "size": 260,
                "tooltip": t("current_point"),
            }
        )

    plot_df = pd.DataFrame(rows)
    if plot_df.empty:
        plot_df = pd.DataFrame(
            [
                {
                    "x": 0.0,
                    "y": 0.0,
                    "label": "",
                    "color": "#000000",
                    "shape": "circle",
                    "size": 0,
                    "tooltip": "",
                }
            ]
        ).iloc[0:0]
    plot_df["size"] *= viewport.scale() ** 2  # size is an area

    return (
        alt.Chart(plot_df)
        .mark_point(filled=True)
        .encode(
            x=alt.X("x:Q", scale=alt.Scale(domain=[0, 1]), title="x"),
            y=alt.Y("y:Q", scale=alt.Scale(domain=[0, 1]), title="y"),
            color=alt.Color("color:N", scale=None, legend=None),
            shape=alt.Shape("shape:N", scale=None, legend=None),
            size=alt.Size("size:Q", scale=None, legend=None),
            tooltip=["tooltip:N", "x:Q", "y:Q"],
        )
        .properties(height=380, padding={"left": 5, "right": 18, "top": 5, "bottom": 5})
    )


def resolve_point(
    x_value: float, y_value: float, k_neighbors: int
) -> tuple[str, list[tuple[float, float, str]]]:
    distances = [
        (np.hypot(px - x_value, py - y_value), label, px, py)
        for px, py, label in st.session_state.knn_points
    ]
    distances.sort(key=lambda item: item[0])
    nearest_neighbors = [(px, py, label) for _, label, px, py in distances[:k_neighbors]]
    nearest_labels = [label for _, _, label in nearest_neighbors]
    unique_labels, counts = np.unique(nearest_labels, return_counts=True)
    predicted_label = str(unique_labels[counts.argmax()])
    return predicted_label, nearest_neighbors


def classify_points(k_neighbors: int) -> list[tuple[float, float, str]]:
    pending_points = list(st.session_state.knn_unclassified_points)
    resolved_points: list[tuple[float, float, str]] = []

    for x_value, y_value in pending_points:
        predicted_label, _ = resolve_point(x_value, y_value, k_neighbors)
        st.session_state.knn_points.append((x_value, y_value, predicted_label))
        resolved_points.append((x_value, y_value, predicted_label))

    st.session_state.knn_unclassified_points = []
    st.session_state.knn_last_results = resolved_points
    return resolved_points


def start_animation(k_neighbors: int) -> None:
    playback.start("knn")
    st.session_state.knn_animation_k = k_neighbors
    st.session_state.knn_animation_queue = list(st.session_state.knn_unclassified_points)
    st.session_state.knn_unclassified_points = []
    st.session_state.knn_animation_neighbor_count = 1
    st.session_state.knn_last_results = []


ensure_state()

# The chart column comes first so phones show it above the settings.
view_col, control_col = st.columns([3, 1], gap="large")

with control_col, st.container(border=True, key="controls"):
    st.subheader(t("settings"), anchor=False)
    with st.form("knn_controls", border=False):
        k = st.slider(t("k_neighbors"), 1, 15, int(st.session_state.knn_settings["k"]))
        animate = st.checkbox(
            t("animate_classification"),
            value=bool(st.session_state.knn_settings["animate"]),
        )
        classify_button = st.form_submit_button(
            t("start_classification"), type="primary", width="stretch"
        )
    reset_button = st.button(t("reset_points"), width="stretch")
    stop_animation = playback.is_running("knn") and st.button(
        t("stop_animation"), icon=":material/stop:", width="stretch"
    )

    st.subheader(t("add_point"), anchor=False)
    with st.form("add_point_form", border=False):
        x_input = st.number_input(
            t("x_coordinate"), min_value=0.0, max_value=1.0, value=0.5, step=0.01
        )
        y_input = st.number_input(
            t("y_coordinate"), min_value=0.0, max_value=1.0, value=0.5, step=0.01
        )
        class_input = st.selectbox(
            t("class"),
            options=["Unclassified", "A", "B"],
            index=0,
            format_func=lambda option: t("open_point") if option == "Unclassified" else option,
        )
        add_point_button = st.form_submit_button(t("add_point"), width="stretch")
    messages = st.container()

if reset_button:
    reset_points()

if stop_animation:
    st.session_state.knn_unclassified_points = list(st.session_state.knn_animation_queue)
    playback.stop("knn")
    st.session_state.knn_animation_queue = []
    st.session_state.knn_animation_neighbor_count = 0
    st.rerun()

if add_point_button and not playback.is_running("knn"):
    x_value = float(x_input)
    y_value = float(y_input)
    point_exists = any(
        abs(px - x_value) < 0.01 and abs(py - y_value) < 0.01
        for px, py, _ in st.session_state.knn_points
    )
    unclassified_exists = any(
        abs(px - x_value) < 0.01 and abs(py - y_value) < 0.01
        for px, py in st.session_state.knn_unclassified_points
    )

    if point_exists or unclassified_exists:
        messages.warning(t("point_exists"))
    elif class_input == "Unclassified":
        st.session_state.knn_unclassified_points.append((x_value, y_value))
        messages.info(t("point_pending", x=x_value, y=y_value))
    else:
        st.session_state.knn_points.append((x_value, y_value, class_input))
        messages.success(t("point_saved", x=x_value, y=y_value, label=class_input))

if classify_button and not playback.is_running("knn"):
    st.session_state.knn_settings = {
        "k": int(k),
        "animate": bool(animate),
    }
    if not st.session_state.knn_unclassified_points:
        messages.info(t("no_new_points"))
    elif len(st.session_state.knn_points) < k:
        messages.warning(t("too_few_points", k=k, count=len(st.session_state.knn_points)))
    elif animate:
        start_animation(k)
        st.rerun()
    else:
        resolved_points = classify_points(k)
        for x_value, y_value, label in resolved_points:
            messages.success(t("point_result", x=x_value, y=y_value, label=label))


def advance():
    """Reveal one more neighbour, or commit the point and move to the next."""
    queue = st.session_state.knn_animation_queue
    point = queue[0]
    label, neighbors = resolve_point(point[0], point[1], st.session_state.knn_animation_k)
    if st.session_state.knn_animation_neighbor_count < len(neighbors):
        st.session_state.knn_animation_neighbor_count += 1
        return
    st.session_state.knn_points.append((point[0], point[1], label))
    st.session_state.knn_last_results.append((point[0], point[1], label))
    st.session_state.knn_animation_queue = queue[1:]
    st.session_state.knn_animation_neighbor_count = 1
    if not st.session_state.knn_animation_queue:
        st.session_state.knn_animation_neighbor_count = 0
        playback.stop("knn")
        st.rerun()


def view():
    if playback.due("knn") and st.session_state.knn_animation_queue:
        advance()

    queue = st.session_state.knn_animation_queue
    if playback.is_running("knn") and queue:
        current_point = queue[0]
        _, nearest_neighbors = resolve_point(
            current_point[0], current_point[1], st.session_state.knn_animation_k
        )
        chart = build_knn_chart(
            st.session_state.knn_points,
            list(queue[1:]),
            neighbors=nearest_neighbors[: st.session_state.knn_animation_neighbor_count],
            highlight_point=(current_point[0], current_point[1], "?"),
        )
    else:
        chart = build_knn_chart(
            st.session_state.knn_points, st.session_state.knn_unclassified_points
        )
    st.altair_chart(viewport.altair(chart, 380), width="stretch")
    st.caption(t("knn_legend", highlight=t(COLORS.HIGHLIGHT_NAME)))

    open_count = len(st.session_state.knn_unclassified_points) + (
        len(queue) if playback.is_running("knn") else 0
    )
    with st.container(horizontal=True, key="metrics"):
        st.metric(
            t("class_a"),
            sum(label == "A" for _, _, label in st.session_state.knn_points),
            border=True,
        )
        st.metric(
            t("class_b"),
            sum(label == "B" for _, _, label in st.session_state.knn_points),
            border=True,
        )
        st.metric(t("open_points"), open_count, border=True)

    if playback.is_running("knn"):
        st.info(t("knn_running"))
    elif st.session_state.knn_unclassified_points:
        st.info(t("points_waiting", count=len(st.session_state.knn_unclassified_points)))

    if st.session_state.knn_last_results:
        st.subheader(t("last_results"), anchor=False)
        st.table(
            pd.DataFrame(
                [
                    {"x": round(x_value, 3), "y": round(y_value, 3), t("class"): label}
                    for x_value, y_value, label in st.session_state.knn_last_results
                ]
            )
        )


with view_col:
    playback.render(view, "knn", 0.25)

with st.expander(t("explain_knn")):
    st.markdown(explanation("knn"))
