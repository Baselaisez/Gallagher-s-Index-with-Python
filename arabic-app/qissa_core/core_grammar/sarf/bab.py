"""The bāb lookup: which of the six doors of the bare verb the SHELF recites a root in (v371-P).

The Form I bāb — which vowel the ʿayn takes in the māḍī and in the muḍāriʿ — is heard, not derived (Marāḥ al-Arwāḥ; the
ʿIzzī's six bābs: نَصَرَ يَنْصُرُ، ضَرَبَ يَضْرِبُ، فَتَحَ يَفْتَحُ، سَمِعَ يَسْمَعُ، حَسُنَ يَحْسُنُ، حَسِبَ يَحْسِبُ).  So the engine READS it off
the story packages' morphology, never guesses it.  This module is the Python twin of three pieces of prototype/reader.html:

* :class:`ShelfIndex`   ``RootFinder.corpusIndex()`` — every verb paradigm of the shelf, one per lexicon key, in the page's order
                        (content/samples, then content/user-uploads, each sorted; the morphology's own order inside a package);
* :func:`attested`      ``sjAttested(m)`` — the form (I … X) and, for Form I, the bāb a paradigm recites, from its «bab» line
                        (the model verb named) or, failing that, the two ʿayn vowels of its «wazn» (wave 129);
* :class:`BabLookup`    ``IlalEngine.babOf(root)`` — the Form I bābs the shelf recites a root in (a paradigm stored in the
                        passive names none of its own).

The smoke check «v371-P — the OOP core's twins agree» compares :class:`BabLookup` with ``IlalEngine.babOf`` for every root of the
shelf (tools/lamiyya_agree.py).  No state is global: an index is built from a content directory and handed to its lookup.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from functools import cmp_to_key
from pathlib import Path
from typing import Any, Dict, Iterator, List, Mapping, Optional, Tuple

from .shelf_age import by_arrival, told, vote

#: the page's ``SJ_BAB1``: the bāb number → the ʿayn's vowel in the māḍī (v1) and in the muḍāriʿ (v2)
BAB_VOWELS: Mapping[int, Tuple[str, str]] = {
    1: ("َ", "ُ"),   # نَصَرَ يَنْصُرُ
    2: ("َ", "ِ"),   # ضَرَبَ يَضْرِبُ
    3: ("َ", "َ"),   # فَتَحَ يَفْتَحُ
    4: ("ِ", "َ"),   # سَمِعَ يَسْمَعُ
    5: ("ُ", "ُ"),   # حَسُنَ يَحْسُنُ
    6: ("ِ", "ِ"),   # حَسِبَ يَحْسِبُ
}
#: the page's ``SJ_BAB1_OF_MODEL``: a model verb named in a paradigm's «bab» line → its bāb (tried in this order)
MODEL_BAB: Tuple[Tuple[str, int], ...] = (("نَصَرَ", 1), ("ضَرَبَ", 2), ("فَتَحَ", 3), ("سَمِعَ", 4), ("حَسُنَ", 5), ("حَسِبَ", 6))
#: the page's ``SJ_FORM_OF_HEAD``: the māḍī template of an augmented form → its number
FORM_OF_HEAD: Mapping[str, str] = {
    "أَفْعَلَ": "IV", "فَعَّلَ": "II", "فَاعَلَ": "III", "تَفَعَّلَ": "V", "تَفَاعَلَ": "VI", "اِنْفَعَلَ": "VII",
    "اِفْتَعَلَ": "VIII", "اِسْتَفْعَلَ": "X", "اسْتَفْعَلَ": "X",
}
_MARKS = re.compile("[ً-ْٰ]")
_PASSIVE_MAZI = re.compile("^[ء-ي]ُ[ء-ي]ِ")


def nfc(text: Any) -> str:
    """The page's ``sjN``: a string in Unicode NFC (the order the page compares marks in)."""
    return unicodedata.normalize("NFC", text) if isinstance(text, str) else ""


def root_key(root: Any) -> str:
    """The page's ``IlalEngine.rootKey``: the letters of a written root, the final yāʾ written ي, every hamza seat «ء»."""
    s = re.sub("[^ء-ي]", "", nfc(str(root or "")))
    return re.sub("[أإؤئآ]", "ء", s.replace("ى", "ي"))


@dataclass(frozen=True)
class Attestation:
    """What one paradigm recites: its form (``"I"`` … ``"X"``) and, for Form I, its bāb (1–6), else ``None``."""

    form: str
    bab: Optional[int]


def attested(morph: Mapping[str, Any]) -> Optional[Attestation]:
    """The page's ``sjAttested``: the form and bāb a stored paradigm recites, or ``None`` when it names neither."""
    wazn = nfc(morph.get("wazn") or "")
    head = re.split(r"\s+", wazn)[0]
    form = FORM_OF_HEAD.get(head)
    if form:
        return Attestation(form, None)
    bab_line = nfc(morph.get("bab") or "")
    for model, bab in MODEL_BAB:
        if model in bab_line:
            return Attestation("I", bab)
    # (wave 129) a bāb written with another model verb is still a bāb: read the two ʿayn vowels of the wazn's own words
    parts = re.split(r"\s+", wazn)
    if len(parts) >= 2 and parts[0].startswith("ف") and parts[1].startswith("ي") and _MARKS.sub("", parts[0]) == "فعل":
        def ayn(word: str) -> str:
            k = word.find("ع")
            return word[k + 1] if 0 <= k < len(word) - 1 else ""
        v1, v2 = ayn(parts[0]), ayn(parts[1])
        for bab, (a, b) in BAB_VOWELS.items():
            if a == v1 and b == v2:
                return Attestation("I", bab)
    return None


@dataclass(frozen=True)
class ShelfVerb:
    """One paradigm of the shelf: its lexicon key, the glossary's root and lemma, and the morphology as the page holds it."""

    lex: str
    root: str
    lemma: str
    morph: Mapping[str, Any]
    story: str

    @property
    def jamid(self) -> bool:
        return bool(self.morph.get("jamid"))

    @property
    def transitive(self) -> bool:
        """The page's reading of transitivity (``Lamiyya371.shelf``): the paradigm recites an ism mafʿūl."""
        return bool(self.morph.get("ismMaful") or self.morph.get("maful"))

    def first(self, tense: str) -> str:
        cells = self.morph.get(tense) or []
        return nfc(cells[0] if isinstance(cells, list) and cells else "")


@dataclass
class ShelfIndex:
    """The twin of ``RootFinder.corpusIndex()``: every verb paradigm of the shelf, one per lexicon key (the first seen)."""

    verbs: List[ShelfVerb] = field(default_factory=list)

    def __iter__(self) -> Iterator[ShelfVerb]:
        return iter(self.verbs)

    def __len__(self) -> int:
        return len(self.verbs)

    @staticmethod
    def packages(content_dir: Path) -> List[Path]:
        """The page's build order (tools/build_prototype.py ``discover``)."""
        out: List[Path] = []
        for coll in (content_dir / "samples", content_dir / "user-uploads"):
            if coll.is_dir():
                out += sorted(d for d in coll.iterdir() if (d / "manifest.json").is_file())
        return out

    @classmethod
    def in_order_of_arrival(cls, content_dir: Path) -> List[Path]:
        """(v489) the packages as the page's ``ShelfAge`` walks them: a story of a later day behind the older ones."""
        def published(pkg: Path) -> str:
            m = pkg / "manifest.json"
            return str(json.loads(m.read_text(encoding="utf-8")).get("published") or "") if m.is_file() else ""
        return [s["pkg"] for s in by_arrival([{"pkg": p, "published": published(p)} for p in cls.packages(content_dir)])]

    @classmethod
    def from_content(cls, content_dir: Path) -> "ShelfIndex":
        idx = cls()
        seen: Dict[str, float] = {}
        forms: Dict[str, str] = {}
        for pkg in cls.in_order_of_arrival(content_dir):
            mpath, gpath = pkg / "morphology.json", pkg / "glossary.json"
            weight = vote(json.loads((pkg / "manifest.json").read_text(encoding="utf-8")))   # (v493) a later story hardly counts, as on the page
            if not mpath.is_file() or not gpath.is_file():
                continue
            glossary = json.loads(gpath.read_text(encoding="utf-8")).get("entries", {})
            for lex, m in json.loads(mpath.read_text(encoding="utf-8")).get("verbs", {}).items():
                known = lex in seen
                seen[lex] = seen.get(lex, 0) + weight
                if known:
                    continue
                e = glossary.get(lex)
                if not isinstance(e, dict) or not e.get("root"):
                    continue
                idx.verbs.append(ShelfVerb(lex, str(e["root"]), str(e.get("lemma", "")), m, pkg.name))
                form = e.get("form")
                if not form:
                    at = attested(m)
                    form = at.form if at else None
                forms[lex] = str(form)
        idx.order_senses({lex: told(n) for lex, n in seen.items()}, forms)
        return idx

    def order_senses(self, stories: Dict[str, float], forms: Dict[str, str]) -> None:
        """The twin of ``RootFinder.order378``: the senses of one verb (one lemma, root and form) stand by how many stories recite them,
        of equals the plain name before the one made from it (ada, ada-visit), the others in the shelf's order; every other entry keeps its place."""
        at: Dict[tuple, List[int]] = {}
        for i, v in enumerate(self.verbs):
            at.setdefault((v.lemma, v.root, forms[v.lex]), []).append(i)
        for places in at.values():
            if len(places) > 1:
                for i, v in zip(places, self._sorted([self.verbs[i] for i in places], stories)):
                    self.verbs[i] = v


    @staticmethod
    def _sorted(vs: List[ShelfVerb], stories: Dict[str, float]) -> List[ShelfVerb]:
        def cmp(p: ShelfVerb, q: ShelfVerb) -> int:
            d = stories[q.lex] - stories[p.lex]
            return (1 if d > 0 else -1) if d else (-1 if q.lex.startswith(p.lex + "-") else 1 if p.lex.startswith(q.lex + "-") else 0)
        return sorted(vs, key=cmp_to_key(cmp))


@dataclass(frozen=True)
class BabEntry:
    """One Form I bāb the shelf recites a root in, with the paradigm's first māḍī and muḍāriʿ (the page's babOf rows)."""

    bab: int
    mazi: str
    mudari: str


class BabLookup:
    """The twin of ``IlalEngine.babOf``: the Form I bābs the shelf recites a root in, in the shelf's order."""

    def __init__(self, index: ShelfIndex) -> None:
        self.index = index
        self._memo: Dict[str, List[BabEntry]] = {}

    def of(self, root: str) -> List[BabEntry]:
        key = root_key(root)
        if key in self._memo:
            return self._memo[key]
        out: List[BabEntry] = []
        for v in self.index:
            if v.jamid or root_key(v.root) != key:
                continue
            at = attested(v.morph)
            if not at or at.form != "I" or not at.bab or any(x.bab == at.bab for x in out):
                continue
            mazi = v.first("mazi")
            if _PASSIVE_MAZI.match(mazi):   # a paradigm stored in the passive (رُوِيَ) names no bāb of its own
                continue
            out.append(BabEntry(at.bab, mazi, v.first("mudari")))
        self._memo[key] = out
        return out

    def roots(self) -> List[str]:
        """Every root key the shelf's paradigms name, in first-seen order."""
        seen: Dict[str, None] = {}
        for v in self.index:
            seen.setdefault(root_key(v.root), None)
        return list(seen)


__all__ = ["Attestation", "BabEntry", "BabLookup", "ShelfIndex", "ShelfVerb", "attested", "nfc", "root_key"]
