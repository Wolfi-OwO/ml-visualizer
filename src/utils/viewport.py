"""Tells Python about two things only the browser knows.

Streamlit repaints its own widgets when the system theme flips, but does not rerun
the script, so charts kept the old colours until the next click. Charts also draw
in fixed pixels and stayed tiny on 4K while the rest of the page grew.
"""

import streamlit as st

_JS = """
export default function ({ data, setStateValue, setTriggerValue }) {
  const app = document.querySelector('.stApp');
  let timer;
  const report = () => {
    const rgb = getComputedStyle(app).backgroundColor.match(/[0-9.]+/g).map(Number);
    const theme = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2] < 128 ? 'dark' : 'light';
    const scale = parseFloat(getComputedStyle(document.documentElement).fontSize) / 16;
    /* `data` stays as it was at mount, so compare with what was last sent.
       Without this a large screen reported its scale, reran, and reported again. */
    const sent = (window.viewportSent ??= { theme: data.theme, scale: data.scale });
    if (theme !== sent.theme) setTriggerValue('theme', (sent.theme = theme));
    if (Math.abs(scale - sent.scale) > 0.01) setStateValue('scale', (sent.scale = scale));
  };
  /* Streamlit swaps its styles a moment after the media query fires. */
  const later = () => { clearTimeout(timer); timer = setTimeout(report, 250); };
  const observer = new MutationObserver(later);
  observer.observe(document.head, { childList: true, subtree: true, characterData: true });
  const media = matchMedia('(prefers-color-scheme: dark)');
  media.addEventListener('change', later);
  addEventListener('resize', later);
  later();
  return () => {
    clearTimeout(timer);
    observer.disconnect();
    media.removeEventListener('change', later);
    removeEventListener('resize', later);
  };
}
"""

_watcher = st.components.v2.component("viewport_watch", js=_JS)


def scale() -> float:
    """Root font size relative to 16px; 1.0 until the browser has reported."""
    return st.session_state.get("viewport", {}).get("scale") or 1.0


def watch() -> None:
    with st.container(key="viewport_watch"):
        _watcher(
            key="viewport",
            data={"scale": scale(), "theme": st.context.theme.type or "light"},
            on_scale_change=lambda: None,
            on_theme_change=lambda: None,
        )


def plotly(fig):
    """Grow a Plotly figure's text, marks and height with the page."""
    s = scale()
    if s == 1.0:
        return fig
    fig.update_layout(
        height=round(fig.layout.height * s),
        font_size=round(12 * s),
        margin={k: round(v * s) for k, v in fig.layout.margin.to_plotly_json().items() if v},
    )
    for note in fig.layout.annotations:
        note.font.size = round((note.font.size or 12) * s)
    for trace in fig.data:
        if getattr(trace, "textfont", None) and trace.textfont.size:
            trace.textfont.size = round(trace.textfont.size * s)
        if getattr(trace, "marker", None) and isinstance(trace.marker.size, int | float):
            trace.marker.size = trace.marker.size * s
        if getattr(trace, "line", None) and trace.line.width:
            trace.line.width = trace.line.width * s
    return fig


def altair(chart, height: int):
    """Same for an Altair chart."""
    s = scale()
    if s == 1.0:
        return chart
    return chart.properties(height=round(height * s)).configure_axis(
        labelFontSize=round(12 * s), titleFontSize=round(13 * s)
    )
