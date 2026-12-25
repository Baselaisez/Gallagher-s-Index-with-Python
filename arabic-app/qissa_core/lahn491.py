"""A mistake quoted on purpose (v491-STA), the Python twin of ``Lahn491`` in prototype/reader.html.

The grammarians' jokes turn on one wrong ending: «بكم البطنان؟ … بدرهمان». The word stands in the package as it was said; its token carries ``"lahn": true`` and
``"lahnNote": {ar, en, tr}`` with the right form. Whatever learns from the shelf, or asks about it, must pass such a word by: a training export leaves the whole
sentence out (its vowels would teach the mistake), an audit of cases or signs leaves the word out. A glossary entry with ``"lahn": true`` is a word made up for a joke.
"""
from typing import Any, Mapping


def quoted(tok: Any) -> bool:
    """Is this token (or glossary entry) a mistake that is only quoted?"""
    return isinstance(tok, Mapping) and bool(tok.get("lahn"))


def any_in(sentence: Any) -> bool:
    """Does this sentence (or this list of tokens) hold one?"""
    toks = sentence.get("tokens") or [] if isinstance(sentence, Mapping) else sentence or []
    return any(quoted(t) for t in toks)
