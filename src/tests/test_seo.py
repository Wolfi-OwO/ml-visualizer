import pytest

from utils.i18n import LANGS
from utils.seo import PAGES, add_meta

SHELL = '<html lang="en"><head><title>Streamlit</title></head></html>'


@pytest.mark.parametrize("path", PAGES)
@pytest.mark.parametrize("lang", LANGS)
def test_every_page_gets_meta_tags(path, lang):
    document = add_meta(SHELL, path, f"lang={lang}")
    assert f'<html lang="{lang}">' in document
    assert "Streamlit" not in document
    assert '<meta name="description" content="' in document
    suffix = "" if lang == "en" else f"?lang={lang}"
    assert f'<link rel="canonical" href="https://app.ml-visualizer.at{path}{suffix}">' in document


def test_unknown_language_is_english_and_never_echoed():
    document = add_meta(SHELL, "/perceptron", 'lang="><script>')
    assert '<html lang="en">' in document
    assert "<script>" not in document
