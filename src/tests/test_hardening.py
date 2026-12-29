"""Settings that keep the public deployment closed. A silent revert would not break any page."""

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_visitors_never_see_tracebacks():
    config = tomllib.loads((ROOT / ".streamlit" / "config.toml").read_text())
    assert config["client"]["showErrorDetails"] == "none"


def test_production_containers_run_without_privileges():
    compose = (ROOT / "infrastructure" / "vps" / "docker-compose.prod.yml").read_text()
    assert "cap_drop: [ALL]" in compose
    assert "no-new-privileges:true" in compose
