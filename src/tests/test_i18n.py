"""Every text exists in every language, with the same placeholders."""

import re

from utils.i18n import EXPLANATIONS, LANGS, STRINGS


def test_every_string_has_all_languages_and_same_placeholders():
    for key, texts in STRINGS.items():
        assert len(texts) == len(LANGS), key
        assert all(texts), key
        fields = sorted(re.findall(r"\{[^}]*\}", texts[0]))
        for text in texts[1:]:
            assert sorted(re.findall(r"\{[^}]*\}", text)) == fields, key


def test_every_explanation_exists_in_all_languages():
    for name in ("gradient", "perceptron", "knn", "network"):
        for lang in LANGS:
            assert (EXPLANATIONS / f"{name}.{lang}.md").read_text(encoding="utf-8").strip()
