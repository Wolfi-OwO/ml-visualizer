"""Step-by-step playback that redraws only the visualisation.

A timed `st.fragment` replaces the old sleep-and-rerun loop, which redrew the
whole page for every step and made it flicker.
"""

from collections.abc import Callable

import streamlit as st


def start(name: str) -> None:
    st.session_state[f"{name}_animating"] = True
    st.session_state[f"{name}_fresh"] = True  # show the first frame before advancing


def stop(name: str) -> None:
    st.session_state[f"{name}_animating"] = False


def is_running(name: str) -> bool:
    return st.session_state.get(f"{name}_animating", False)


def due(name: str) -> bool:
    """True when this run should advance by one frame."""
    if not is_running(name):
        return False
    return not st.session_state.pop(f"{name}_fresh", False)


def render(view: Callable[[], None], name: str, interval: float) -> None:
    """Run `view` as a fragment that ticks while the playback is running.

    The timer is armed on a full run, so starting and finishing a playback
    must each end in `st.rerun()`.
    """
    st.fragment(view, run_every=interval if is_running(name) else None)()
