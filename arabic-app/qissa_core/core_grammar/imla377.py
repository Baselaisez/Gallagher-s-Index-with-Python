# -*- coding: utf-8 -*-
"""(v377-QWD) The owner's four spelling rules (2026-12-23) for a word the ENGINE vowelled: twin of the page's Imla377.

  wasl      the connecting alif carries no vowel, the sentence's first word included        اِسْمٌ → اسْمٌ
  sukun     no sukun on a long-vowel letter, none on the article's lam before a sun letter   الْشَّمْسُ → الشَّمْسُ
  fathatan  fathatan sits on the letter before alif / alif maqsura                           كِتَاباً → كِتَابًا
  dagger    no dagger alif                                                                   هٰذَا → هَذَا

Display only: authored stories, the glossary and quoted sources never pass through it.
"""
import re
import unicodedata
from dataclasses import dataclass
from typing import Callable

SUN = "تثدذرزسشصضطظلن"


@dataclass(frozen=True)
class ImlaQaida:
    id: str
    put: Callable[[str], str]


RULES = (
    ImlaQaida("wasl", lambda w: re.sub("(ا)[َُِ](?=[ء-ي](?:[َُِ]?ّ|ّ|ْ)|ل[%s][َُِ]?ّ)" % SUN, r"\1", w)),
    ImlaQaida("sukun", lambda w: re.sub("(^(?:[وف]َ?)?(?:[بك][َِ]?)?ا[َُِ]?ل|^(?:[وف]َ?)?لِل)ْ(?=[%s](?:[َُِ]?ّ|ّ))" % SUN, r"\1",
                                        re.sub("(ُو|ِ[يى]|ا|َى)ْ", r"\1", w), count=1)),
    ImlaQaida("fathatan", lambda w: re.sub("([اى])ً", "ً\\1", w)),
    ImlaQaida("dagger", lambda w: re.sub("َ?(ّ?)َ?ٰ", "َ\\1", re.sub("([اى])ٰ", r"\1", w))),
)


def word(w: str) -> str:
    v = unicodedata.normalize("NFC", w)
    for q in RULES:
        v = unicodedata.normalize("NFC", q.put(v))
    return v


def text(t: str) -> str:
    return "".join(word(x) if re.search("[ً-ْٰ]", x) else x for x in re.split(r"(\s+)", t))
