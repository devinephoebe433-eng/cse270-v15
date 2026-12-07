import json

import pytest

import build_sentences


def test_get_seven_letter_word(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "testing")

    assert build_sentences.get_seven_letter_word() == "TESTING"

    monkeypatch.setattr("builtins.input", lambda prompt: "short")
    with pytest.raises(ValueError):
        build_sentences.get_seven_letter_word()


def test_parse_json_from_file(tmp_path):
    valid_file = tmp_path / "valid.json"
    valid_file.write_text('{"message": "hello"}', encoding="utf-8")
    assert build_sentences.parse_json_from_file(valid_file) == {"message": "hello"}

    with pytest.raises(FileNotFoundError):
        build_sentences.parse_json_from_file(tmp_path / "missing.json")

    invalid_file = tmp_path / "invalid.json"
    invalid_file.write_text("{", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        build_sentences.parse_json_from_file(invalid_file)


def test_choose_sentence_structure(monkeypatch):
    expected = build_sentences.structures[0]
    monkeypatch.setattr(
        build_sentences.random,
        "choice",
        lambda choices: expected if choices is build_sentences.structures else None,
    )

    assert build_sentences.choose_sentence_structure() is expected


def test_get_pronoun(monkeypatch):
    expected = "they"
    monkeypatch.setattr(
        build_sentences.random,
        "choice",
        lambda choices: expected if choices is build_sentences.pronouns else None,
    )

    assert build_sentences.get_pronoun() == expected


def test_get_article(monkeypatch):
    expected = "the"
    monkeypatch.setattr(
        build_sentences.random,
        "choice",
        lambda choices: expected if choices is build_sentences.articles else None,
    )

    assert build_sentences.get_article() == expected


def test_get_word():
    words = ["alpha", "bravo", "charlie"]

    assert build_sentences.get_word("A", words) == "alpha"
    assert build_sentences.get_word("C", words) == "charlie"


def test_fix_agreement():
    sentence = [
        "he", "quickly", "run",
        "she", "slowly", "walk",
        "a", "bright", "apple",
        "a", "small", "boat",
        "the",
    ]

    assert build_sentences.fix_agreement(sentence) is None
    assert sentence == [
        "he", "quickly", "runs",
        "she", "slowly", "walks",
        "an", "bright", "apple",
        "a", "small", "boat",
        "the",
    ]

    sentence_starting_with_the = ["the", "quickly", "cat", "will", "sleep"]
    build_sentences.fix_agreement(sentence_starting_with_the)
    assert sentence_starting_with_the == ["the", "quickly", "cat", "will", "sleeps"]


def test_build_sentence(monkeypatch):
    def choose_deterministically(choices):
        assert choices is build_sentences.articles or choices is build_sentences.pronouns
        return "a" if choices is build_sentences.articles else "they"

    monkeypatch.setattr(build_sentences.random, "choice", choose_deterministically)

    data = {
        "adjectives": ["amber"],
        "nouns": ["unused", "owl"],
        "adverbs": ["unused", "unused", "eagerly"],
        "verbs": ["unused", "unused", "unused", "dance"],
        "prepositions": ["unused", "unused", "unused", "unused", "near"],
    }
    structure = ["ART", "ADJ", "NOUN", "ADV", "VERB", "PREP", "PRO"]

    assert build_sentences.build_sentence("ABCDE", structure, data) == (
        "An amber owl eagerly dance near they"
    )
