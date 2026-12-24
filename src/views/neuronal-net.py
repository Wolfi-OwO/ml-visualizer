import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from utils import viewport
from utils.neural_network import (
    create_network_params,
    evaluate_and_truth_table,
    forward_pass,
    params_from_dict,
    params_to_dict,
    snapshot_to_params,
    train_and_network,
)
from utils.theme import palette, with_alpha

COLORS = palette()
CANVAS, CONTRAST, HIGHLIGHT = COLORS.CANVAS, COLORS.CONTRAST, COLORS.HIGHLIGHT
INK, MUTED, NEGATIVE = COLORS.INK, COLORS.MUTED, COLORS.NEGATIVE
PANEL, POSITIVE, RULE, SIGNAL = COLORS.PANEL, COLORS.POSITIVE, COLORS.RULE, COLORS.SIGNAL

DEFAULT_TRAINING_CONFIG = {
    "learning_rate": 0.3,
    "epochs": 300,
    "seed": 1,
}

st.title("Neuronales Netz – Binäres AND")
st.caption(
    "Ein 2-2-1-Netz lernt die AND-Funktion. Trainieren, frühere Snapshots laden "
    "oder einzelne Gewichte von Hand setzen."
)


def store_params(params) -> None:
    st.session_state.nn_params = params_to_dict(params)


def load_params():
    return params_from_dict(st.session_state.nn_params)


def reset_network(seed: int) -> None:
    params = create_network_params(seed=seed)
    evaluation = evaluate_and_truth_table(params)
    store_params(params)
    st.session_state.nn_history = [
        {
            **params_to_dict(params),
            "epoch": 0,
            "loss": evaluation["loss"],
            "accuracy": evaluation["accuracy"],
        }
    ]
    st.session_state.nn_snapshot_index = 0
    st.session_state.nn_loaded_snapshot = 0


if "nn_params" not in st.session_state or "nn_history" not in st.session_state:
    reset_network(seed=1)
if "nn_manual_mode" not in st.session_state:
    st.session_state.nn_manual_mode = False
if "nn_sim_step" not in st.session_state:
    st.session_state.nn_sim_step = 0
if "nn_training_config" not in st.session_state:
    st.session_state.nn_training_config = DEFAULT_TRAINING_CONFIG.copy()

# The network column comes first so phones show it above the settings.
view_col, control_col = st.columns([3, 1], gap="large")

with control_col, st.container(border=True, key="controls"):
    st.subheader("Eingaben", anchor=False)
    st.caption("Gelernt wird AND: Der Ausgang ist nur dann 1, wenn beide Eingänge 1 sind.")
    input1 = st.slider("Input 1", 0, 1, 0, step=1)
    input2 = st.slider("Input 2", 0, 1, 0, step=1)
    sim_step = st.slider("Signalfluss", 0, 4, st.session_state.nn_sim_step)
    st.session_state.nn_sim_step = sim_step

    st.subheader("Training", anchor=False)
    with st.form("nn_training_controls", border=False):
        learning_rate = st.slider(
            "Lernrate",
            0.05,
            1.0,
            float(st.session_state.nn_training_config["learning_rate"]),
            0.05,
        )
        epochs = st.slider(
            "Epochen",
            50,
            600,
            int(st.session_state.nn_training_config["epochs"]),
            25,
        )
        seed = st.number_input(
            "Seed",
            min_value=0,
            max_value=9999,
            value=int(st.session_state.nn_training_config["seed"]),
            step=1,
        )
        train_button = st.form_submit_button("Netz trainieren", type="primary", width="stretch")
        reset_button = st.form_submit_button("Neu initialisieren", width="stretch")
    st.caption("Das Training startet immer mit den aktuellen Gewichten.")

    if train_button or reset_button:
        st.session_state.nn_training_config = {
            "learning_rate": float(learning_rate),
            "epochs": int(epochs),
            "seed": int(seed),
        }

    if reset_button:
        reset_network(int(seed))

    if train_button:
        trained_params, history = train_and_network(
            initial_params=load_params(),
            learning_rate=learning_rate,
            epochs=epochs,
            seed=int(seed),
        )
        store_params(trained_params)
        st.session_state.nn_history = history
        st.session_state.nn_snapshot_index = len(history) - 1
        st.session_state.nn_loaded_snapshot = len(history) - 1

    history = st.session_state.nn_history
    max_snapshot = len(history) - 1
    snapshot_default = min(st.session_state.nn_snapshot_index, max_snapshot)
    if max_snapshot > 0:
        snapshot_index = st.slider("Trainings-Snapshot", 0, max_snapshot, snapshot_default)
    else:
        snapshot_index = 0
        st.caption(
            "Noch kein Trainingsverlauf vorhanden. Trainiere das Netz, um Snapshots zu sehen."
        )
    st.session_state.nn_snapshot_index = snapshot_index

    manual_mode = st.checkbox(
        "Gewichte manuell anpassen",
        value=st.session_state.nn_manual_mode,
    )
    st.session_state.nn_manual_mode = manual_mode

    if not manual_mode and st.session_state.nn_loaded_snapshot != snapshot_index:
        store_params(snapshot_to_params(history[snapshot_index]))
        st.session_state.nn_loaded_snapshot = snapshot_index

    params = load_params()

    if manual_mode:
        st.subheader("Gewichte", anchor=False)
        with st.form("nn_manual_weights", border=False):
            weight_h1_i1 = st.slider("W1->H1", -4.0, 4.0, float(params.weights_hidden[0, 0]), 0.1)
            weight_h1_i2 = st.slider("W2->H1", -4.0, 4.0, float(params.weights_hidden[0, 1]), 0.1)
            weight_h2_i1 = st.slider("W1->H2", -4.0, 4.0, float(params.weights_hidden[1, 0]), 0.1)
            weight_h2_i2 = st.slider("W2->H2", -4.0, 4.0, float(params.weights_hidden[1, 1]), 0.1)
            bias_h1 = st.slider("Bias H1", -3.0, 3.0, float(params.bias_hidden[0]), 0.1)
            bias_h2 = st.slider("Bias H2", -3.0, 3.0, float(params.bias_hidden[1]), 0.1)
            weight_out_h1 = st.slider("H1->Out", -4.0, 4.0, float(params.weights_output[0]), 0.1)
            weight_out_h2 = st.slider("H2->Out", -4.0, 4.0, float(params.weights_output[1]), 0.1)
            bias_out = st.slider("Bias Out", -3.0, 3.0, float(params.bias_output), 0.1)
            apply_manual_weights = st.form_submit_button("Gewichte anwenden", width="stretch")

        if apply_manual_weights:
            params.weights_hidden[0, 0] = weight_h1_i1
            params.weights_hidden[0, 1] = weight_h1_i2
            params.weights_hidden[1, 0] = weight_h2_i1
            params.weights_hidden[1, 1] = weight_h2_i2
            params.bias_hidden[0] = bias_h1
            params.bias_hidden[1] = bias_h2
            params.weights_output[0] = weight_out_h1
            params.weights_output[1] = weight_out_h2
            params.bias_output = bias_out
            store_params(params)
            st.session_state.nn_loaded_snapshot = -1

params = load_params()
inputs = np.array([input1, input2], dtype=float)
forward = forward_pass(inputs, params)
hidden_raw = np.asarray(forward["hidden_raw"], dtype=float)
hidden_activation = np.asarray(forward["hidden_activation"], dtype=float)
output_raw = float(forward["output_raw"])
output_activation = float(forward["output_activation"])
expected_output = input1 & input2
predicted_output = int(output_activation >= 0.5)
truth_table = evaluate_and_truth_table(params)


def activation_color(value: float) -> str:
    """Muted below 0.3, teal below 0.7, orange above."""
    if value < 0.3:
        return MUTED
    return CONTRAST if value < 0.7 else SIGNAL


def edge_color(weight: float, highlighted: bool) -> str:
    if highlighted:
        return HIGHLIGHT
    return POSITIVE if weight >= 0 else NEGATIVE


def build_network_figure() -> go.Figure:
    fig = go.Figure()
    x_positions = [0.0, 1.0, 2.0]
    input_y = [0.8, 0.2]
    hidden_y = [0.85, 0.15]
    output_y = [0.5]

    for input_index, start_y in enumerate(input_y):
        for hidden_index, end_y in enumerate(hidden_y):
            weight = float(params.weights_hidden[hidden_index, input_index])
            contribution = weight * inputs[input_index]
            highlighted = sim_step == 1
            fig.add_trace(
                go.Scatter(
                    x=[x_positions[0], x_positions[1]],
                    y=[start_y, end_y],
                    mode="lines",
                    line={
                        "color": edge_color(weight, highlighted),
                        "width": max(2.0, 2.5 + abs(weight) * 1.6),
                    },
                    hoverinfo="skip",
                    showlegend=False,
                )
            )
            fig.add_annotation(
                # A third along the edge: the two crossing edges share their midpoint.
                x=x_positions[0] + (x_positions[1] - x_positions[0]) * 0.3,
                y=start_y + (end_y - start_y) * 0.3,
                text=f"{contribution:.2f}" if highlighted else f"{weight:.2f}",
                showarrow=False,
                font={"size": 12},
                bgcolor=with_alpha(PANEL, 0.9),
                bordercolor=with_alpha(MUTED, 0.7),
                borderwidth=1,
            )

    for hidden_index, start_y in enumerate(hidden_y):
        weight = float(params.weights_output[hidden_index])
        contribution = weight * hidden_activation[hidden_index]
        highlighted = sim_step == 3
        fig.add_trace(
            go.Scatter(
                x=[x_positions[1], x_positions[2]],
                y=[start_y, output_y[0]],
                mode="lines",
                line={
                    "color": edge_color(weight, highlighted),
                    "width": max(2.0, 2.5 + abs(weight) * 1.8),
                },
                hoverinfo="skip",
                showlegend=False,
            )
        )
        fig.add_annotation(
            x=(x_positions[1] + x_positions[2]) / 2,
            y=(start_y + output_y[0]) / 2,
            text=f"{contribution:.2f}" if highlighted else f"{weight:.2f}",
            showarrow=False,
            font={"size": 12},
            bgcolor=with_alpha(PANEL, 0.9),
            bordercolor=with_alpha(MUTED, 0.7),
            borderwidth=1,
        )

    for y_value, node_value in zip(input_y, inputs, strict=False):
        fig.add_trace(
            go.Scatter(
                x=[x_positions[0]],
                y=[y_value],
                mode="markers+text",
                marker={
                    "size": 40 if sim_step == 0 else 34,
                    "color": activation_color(float(node_value)),
                    "line": {"color": HIGHLIGHT if sim_step == 0 else CANVAS, "width": 3},
                },
                text=[f"{int(node_value)}"],
                textposition="middle center",
                # CANVAS, not INK: node fill is MUTED/CONTRAST/SIGNAL (from
                # activation_color()), and INK-on-those measured 1.25-2.57:1 --
                # under the 3:1 WCAG floor. CANVAS clears 6.2:1+ on all of them.
                textfont={"color": CANVAS, "size": 13},
                hoverinfo="skip",
                showlegend=False,
            )
        )

    for node_index, (y_value, node_value) in enumerate(
        zip(hidden_y, hidden_activation, strict=False)
    ):
        fig.add_trace(
            go.Scatter(
                x=[x_positions[1]],
                y=[y_value],
                mode="markers+text",
                marker={
                    "size": 42 if sim_step == 2 else 36,
                    "color": activation_color(float(node_value)),
                    "line": {"color": HIGHLIGHT if sim_step == 2 else CANVAS, "width": 3},
                },
                text=[f"H{node_index + 1}<br>{node_value:.2f}"],
                textposition="middle center",
                textfont={"color": CANVAS, "size": 12},
                hoverinfo="skip",
                showlegend=False,
            )
        )

    fig.add_trace(
        go.Scatter(
            x=[x_positions[2]],
            y=output_y,
            mode="markers+text",
            marker={
                "size": 50 if sim_step == 4 else 40,
                "color": activation_color(output_activation),
                "line": {"color": HIGHLIGHT if sim_step == 4 else CANVAS, "width": 3},
            },
            text=[f"Out<br>{output_activation:.2f}"],
            textposition="middle center",
            textfont={"color": CANVAS, "size": 12},
            hoverinfo="skip",
            showlegend=False,
        )
    )

    fig.add_annotation(x=0.0, y=1.05, text="Input", showarrow=False, font={"size": 13})
    fig.add_annotation(x=1.0, y=1.05, text="Hidden", showarrow=False, font={"size": 13})
    fig.add_annotation(x=2.0, y=1.05, text="Output", showarrow=False, font={"size": 13})
    fig.add_annotation(
        x=1.0,
        y=-0.06,
        text=f"Bias H: {params.bias_hidden[0]:.2f}, {params.bias_hidden[1]:.2f}",
        showarrow=False,
        font={"size": 12},
    )
    fig.add_annotation(
        x=2.0,
        y=-0.06,
        text=f"Bias Out: {params.bias_output:.2f}",
        showarrow=False,
        font={"size": 12},
    )

    fig.update_layout(
        dragmode=False,  # dragging zoomed the chart instead of scrolling the page
        font={"color": INK},
        height=440,
        margin={"l": 20, "r": 20, "t": 30, "b": 20},
        autosize=True,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis={
            "showgrid": False,
            "showticklabels": False,
            "zeroline": False,
            "range": [-0.3, 2.3],
            "fixedrange": True,
        },
        yaxis={
            "showgrid": False,
            "showticklabels": False,
            "zeroline": False,
            "range": [-0.15, 1.15],
            "fixedrange": True,
        },
    )
    return fig


def build_training_figure(history_rows: list[dict[str, object]]) -> go.Figure:
    history_df = pd.DataFrame(
        {
            "epoch": [row["epoch"] for row in history_rows],
            "loss": [row["loss"] for row in history_rows],
            "accuracy": [row["accuracy"] for row in history_rows],
        }
    )

    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=history_df["epoch"],
            y=history_df["loss"],
            mode="lines",
            name="Loss",
            line={"color": SIGNAL, "width": 3},
        )
    )
    figure.add_trace(
        go.Scatter(
            x=history_df["epoch"],
            y=history_df["accuracy"],
            mode="lines",
            name="Accuracy",
            line={"color": CONTRAST, "width": 3},
            yaxis="y2",
        )
    )

    if st.session_state.nn_loaded_snapshot >= 0:
        marker_epoch = history[snapshot_index]["epoch"]
        figure.add_vline(x=marker_epoch, line_dash="dash", line_color=MUTED)

    figure.update_layout(
        dragmode=False,
        height=320,
        margin={"l": 20, "r": 20, "t": 20, "b": 20},
        autosize=True,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": INK},
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.02, "x": 0.0},
        xaxis={"title": "Epoche", "gridcolor": RULE, "fixedrange": True},
        yaxis={"title": "Loss", "gridcolor": RULE, "fixedrange": True},
        yaxis2={
            "title": "Accuracy",
            "overlaying": "y",
            "side": "right",
            "range": [0, 1.05],
            "fixedrange": True,
        },
    )
    return figure


step_texts = {
    0: "Inputs setzen",
    1: "Input → Hidden: Gewichte und Beiträge",
    2: "Hidden Layer aktiviert sich",
    3: "Hidden → Output: Beiträge werden aufsummiert",
    4: "Output und finale Vorhersage",
}

current_snapshot_label = (
    f"Epoche {history[snapshot_index]['epoch']}"
    if st.session_state.nn_loaded_snapshot >= 0
    else "Manuelle Gewichte"
)

with view_col:
    st.subheader("Das Netz", anchor=False)
    st.plotly_chart(
        viewport.plotly(build_network_figure()), width="stretch", config={"displayModeBar": False}
    )
    st.info(step_texts[sim_step])
    st.caption(
        "Türkise Kanten sind positive Gewichte, rote negative, und je dicker die Kante, "
        "desto größer der Betrag. Die Farbe eines Knotens zeigt, wie stark er feuert."
    )

    st.subheader("Aktueller Durchlauf", anchor=False)
    st.write(f"**Snapshot:** {current_snapshot_label}")
    with st.container(horizontal=True, key="metrics"):
        st.metric("Vorhergesagt", predicted_output, border=True)
        st.metric("Erwartet", expected_output, border=True)
        st.metric("Loss", f"{truth_table['loss']:.4f}", border=True)
        st.metric("Accuracy", f"{truth_table['accuracy'] * 100:.0f}%", border=True)

    # Tabs keep the page short enough that the settings stay reachable on phones.
    layer_tab, curve_tab = st.tabs(["Schichten", "Trainingsverlauf"])
    with layer_tab:
        hidden_df = pd.DataFrame(
            {
                "Neuron": ["H1", "H2"],
                "z": hidden_raw.round(4),
                "Aktivierung": hidden_activation.round(4),
            }
        )
        st.write("**Hidden Layer**")
        st.table(hidden_df)

        st.write("**Output Layer**")
        st.latex(
            rf"\begin{{aligned}} z_{{out}} = {params.weights_output[0]:.2f} &\cdot {hidden_activation[0]:.3f} \\ "
            rf"{params.weights_output[1]:+.2f} &\cdot {hidden_activation[1]:.3f} \\ "
            rf"{params.bias_output:+.2f} & \end{{aligned}}"
        )
        st.latex(rf"\sigma(z_{{out}}) = {output_activation:.4f}")
        st.write(f"AND({input1}, {input2}) = {expected_output} | Modell = {predicted_output}")
    with curve_tab:
        if len(history) > 1:
            st.plotly_chart(
                viewport.plotly(build_training_figure(history)),
                width="stretch",
                config={"displayModeBar": False},
            )
        else:
            st.caption("Noch kein Verlauf. Trainiere das Netz, um Loss und Accuracy zu sehen.")

# Short headings so all five columns fit a 320px phone.
TRUTH_HEADINGS = {
    "Input 1": "x₁",
    "Input 2": "x₂",
    "Probability": "p",
    "Prediction": "Netz",
    "Expected": "Soll",
}

st.divider()
st.subheader("Wahrheitstabelle", anchor=False)
truth_col, expected_col = st.columns(2, gap="large")
with truth_col:
    st.write("**Was das Netz ausgibt**")
    st.table(pd.DataFrame(truth_table["rows"]).rename(columns=TRUTH_HEADINGS))
with expected_col:
    st.write("**Was herauskommen sollte**")
    expected_rows = [
        {"Input 1": 0, "Input 2": 0, "Expected": 0},
        {"Input 1": 0, "Input 2": 1, "Expected": 0},
        {"Input 1": 1, "Input 2": 0, "Expected": 0},
        {"Input 1": 1, "Input 2": 1, "Expected": 1},
    ]
    st.table(pd.DataFrame(expected_rows).rename(columns=TRUTH_HEADINGS))

with st.expander("Wie das Training funktioniert", expanded=False):
    st.markdown(
        """
Das Netz hat zwei Eingänge, zwei versteckte Neuronen und einen Ausgang, alle mit
Sigmoid-Aktivierung. Trainiert wird auf der kompletten AND-Wahrheitstabelle, also
auf ganzen vier Beispielen; ein Datensatz, der in eine Zeile passt.

Ein Durchgang läuft immer gleich: Die vier Beispiele werden vorwärts durchs Netz
geschickt, Binary Cross Entropy misst, wie weit die Ausgaben danebenliegen, und
Backpropagation schiebt jedes Gewicht ein Stück in die Richtung, die den Fehler
verkleinert. Das Ganze mal Epochen, und die Fehlerkurve fällt.

Interessant ist, dass die Accuracy dabei viel früher auf 100 % springt als der Loss
gegen null geht. Sobald alle vier Ausgaben auf der richtigen Seite von 0,5 liegen,
ist die Wahrheitstabelle korrekt – ob das Netz dabei 0,51 oder 0,99 ausgibt, merkt
nur noch der Loss. Genau deshalb trainiert man weiter, obwohl scheinbar schon alles
stimmt.

Ein Snapshot wird pro Epoche mitgeschrieben, du kannst also im Verlauf zurückspringen,
und der Signalfluss-Regler blendet einzeln ein, was gerade wohin fließt. Wer sehen will,
was das Training eigentlich gefunden hat, setzt die Gewichte im manuellen Modus selbst
und vergleicht.
        """
    )
