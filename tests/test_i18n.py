import string

import pytest
import requests

import i18n
import llm
from diff import group_changes
from history import format_menu_label


def _changes(parts):
    return [p for p in parts if p["op"] == "change"]


class TestI18n:
    def teardown_method(self):
        i18n.set_language("en")

    def test_both_languages_have_the_same_keys(self):
        assert i18n.STRINGS["en"].keys() == i18n.STRINGS["fr"].keys()

    def test_both_languages_use_the_same_placeholders(self):
        def fields(s):
            return {name for _, name, _, _ in string.Formatter().parse(s) if name}
        for key, text in i18n.STRINGS["en"].items():
            assert fields(text) == fields(i18n.STRINGS["fr"][key]), key

    def test_errors_follow_the_interface_language(self, monkeypatch):
        def down(*args, **kwargs):
            raise requests.ConnectionError
        monkeypatch.setattr(llm.requests, "post", down)
        i18n.set_language("fr")
        with pytest.raises(RuntimeError, match="Connexion à Ollama impossible"):
            llm.polish_text("bonjour")
        with pytest.raises(RuntimeError, match="Texte trop long"):
            llm.polish_text("a" * (llm.MAX_INPUT_CHARS + 1))

    def test_switching_language_relabels_fixes_and_history(self):
        entry = {"original": "hello", "corrected": "x", "mode": "custom", "ts": "10:00"}
        i18n.set_language("fr")
        assert _changes(group_changes("Les enfant", "Les enfants"))[0]["label"] == "Accord"
        assert "Sur mesure" in format_menu_label(entry)
        i18n.set_language("en")
        assert _changes(group_changes("Les enfant", "Les enfants"))[0]["label"] == "Agreement"
        assert "Custom" in format_menu_label(entry)

    def test_unknown_language_is_ignored(self):
        i18n.set_language("de")
        assert i18n.LANG == "en"
