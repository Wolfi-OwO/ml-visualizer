from datetime import datetime
from pathlib import Path

import streamlit as st

from utils import get_config, get_version, viewport
from utils.i18n import switcher, t

SRC_DIR = Path(__file__).resolve().parent


def load_stylesheet(path: Path) -> str:
    return path.read_text(encoding="utf-8")


# --- CONFIG ---
st.set_page_config(
    page_title="ML Visualizer - Interactive Machine Learning Diagrams",
    page_icon=str(SRC_DIR / "assets" / "favicon.png"),
    layout="wide",
)

styles_dir = SRC_DIR / "styles"
st.markdown(f"<style>{load_stylesheet(styles_dir / 'index.css')}</style>", unsafe_allow_html=True)


# Get application version
APP_VERSION = get_version()
ENVIRONMENT = get_config("ENVIRONMENT_NAME", "development")

pages_dir = SRC_DIR / "views"
# Not "pages": Streamlit serves that folder by itself on a direct link after a restart,
# which skips app.py and with it the styles, the navigation and the footer.

# Picked before the pages are defined, their titles are translated.
switcher()

# Define pages
pages = [
    st.Page(str(pages_dir / "homepage.py"), title=t("nav_home")),
    st.Page(str(pages_dir / "gradient-descent.py"), title=t("nav_gradient")),
    st.Page(str(pages_dir / "perceptron.py"), title=t("nav_perceptron")),
    st.Page(str(pages_dir / "knn-visualize.py"), title=t("nav_knn")),
    st.Page(str(pages_dir / "neuronal-net.py"), title=t("nav_network")),
]


# Navigation (homepage first)
# On top, not in a sidebar: the settings sit next to their chart, and on phones
# Streamlit turns this into a menu that starts closed.
pg = st.navigation(pages, position="top")
viewport.watch()
pg.run()


# --- Footer ---
st.markdown("---")

# Footer
footer_text = (
    f"<span>Copyright © {datetime.now().year} "
    f'<a href="mailto:koflerphillip@outlook.com">Kofler Phillip</a>, '
    f"HTL Villach - Informatik ({APP_VERSION})"
)
if ENVIRONMENT != "production":
    footer_text += f" - {ENVIRONMENT.upper()}"
footer_text += "</span>"

st.markdown(
    f"""
    <div class="footer">
        {footer_text}
    </div>
    """,
    unsafe_allow_html=True,
)
