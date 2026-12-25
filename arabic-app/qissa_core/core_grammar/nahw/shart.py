"""The conditional frame read off a sentence — ``ShartEngine.read`` of prototype/reader.html, and ``Murib._shart`` over it (v372-OOP).

``ShartReader(tables).read(rows, oracle)`` answers what the page's ``ShartEngine.read(rows)`` answers: one :class:`ShartFrame` per
conditional tool — its key (``in`` إِنْ، ``idha`` إِذَا، ``law`` لَوْ، ``lawla`` لَوْلَا، ``kullama`` كُلَّمَا، ``lain`` لَئِنْ; a jussive condition
noun reads as ``in``), the condition (``shart``: the first verb after it; the first noun after لَوْلَا), the answer (``jawab``: the next verb,
or the word that opens with the fāʾ) and how the answer is joined (``mark``: ``lam`` / ``fa`` / ``bare``), and the nukta of a tense
against the tool's aṣl (a muḍāriʿ after لَوْ, a māḍī after إِنْ — never an error).

Exact where the surface is exact, silent where it is not: إِذْ narrates and conditions nothing; the surprise إِذَا (its note says
فُجَائِيَّة) opens a nominal sentence; لَوْ of the wish (``InshaEngine.lawTamanni``) is no conditional; لَوْلَا right before a verb is its
taḥḍīḍ face.

(v373-HAD) The lām of the answer is a letter ADDED to the verb: an answer verb whose own root opens on lām («لَقِيتُهُ», ل ق ي) used to pass
the second test (``/^ل[^ا]/`` on the bare word) and was marked ``lam``; it is ``bare`` now unless a second lām stands before the radical
(«لَلَبِسَ»). ``ShartReader(rad_l=False)`` is the page's ``ShartEngine.offRadL373`` (the old reading). (v372-OOP's note here said «a verb
with no segment list» — measured on the page, an empty first segment does not pass ``/^لَ?$/``; the radical lām was the case.)

``ShartReader.murib_shart(rows, oracle)`` is ``Murib._shart``: the same frames, and none where the reader throws (the page's catch).

**What it consults** (through :class:`~.oracle.GateOracle`): ``InshaEngine.lawTamanni`` and the tense of ``RootFinder.fromCorpus`` on the
condition verb. ``ShartEngine.ADAT`` / ``DOC`` are tables (``gate_tables.py``, generated from the page).
"""

from __future__ import annotations

import re

from dataclasses import dataclass
from typing import Any, List, Mapping, Optional, Sequence

from . import gate_tables as GT
from .oracle import EngineError, GateOracle
from .text import letters, nfc, strip_ar, sub1, t, ti

Row = Mapping[str, Any]


@dataclass(frozen=True)
class ShartFrame:
    key: str
    i: int
    shart: int
    jawab: int
    mark: str
    nukta: Optional[str]   # "law-mudari" | "in-mazi" | None
    ar: str

    @property
    def doctrine(self) -> Mapping[str, Any]:
        return GT.SHART_DOC[self.key]

    def as_page(self) -> Mapping[str, Any]:
        return {"key": self.key, "ar": self.ar, "doc": self.key, "i": self.i, "shart": self.shart, "jawab": self.jawab, "mark": self.mark,
                "nukta": self.nukta}


class ShartReader:
    def __init__(self, adat: Optional[Mapping[str, str]] = None, doc: Optional[Mapping[str, Any]] = None, *, rad_l: bool = True) -> None:
        self.adat = GT.SHART_ADAT if adat is None else adat
        self.doc = GT.SHART_DOC if doc is None else doc
        self.rad_l = rad_l   # (v373-HAD) False = the page's ShartEngine.offRadL373

    @staticmethod
    def _bare(w: Any) -> str:
        return sub1("^[وف]", "", letters(w or ""))

    def read(self, rows: Sequence[Row], oracle: GateOracle) -> List[ShartFrame]:
        """``ShartEngine.read(rows)``."""
        out: List[ShartFrame] = []
        n = len(rows)
        for i in range(n):
            r = rows[i]
            if not r or r.get("pk") not in ("shart", "shart-jazim", "zarf-idh"):
                continue
            if r.get("pk") == "zarf-idh":   # إذ narrates; it conditions nothing
                continue
            # the adat may hide behind its own peels (أَوَكُلَّمَا): the analyzer's LAST segment is the adat itself
            seg = r.get("seg") or []
            core = letters(strip_ar((seg[max(0, len(seg) - 1)] if seg else None) or r.get("w") or ""))
            key = self.adat.get(core) or self.adat.get(self._bare(r.get("w"))) or ("in" if r.get("pk") == "shart-jazim" else None)
            if not key:
                continue
            # (v489) «فَإِنْ كُنْتُ لَآتِي»: a verb of kāna's house and a verb under the separating lām — the lightened إِنَّ, no condition (ShartEngine.off489)
            if (key == "in" and i + 2 < n and t("^[وف]?(كان|كانت|كنا|كنتم|كنت|كانوا)$", letters(strip_ar(rows[i + 1].get("w") or "")))
                    and str(rows[i + 2].get("kind") or "").startswith("verb") and t("^لَ", nfc(str(rows[i + 2].get("w") or "")))
                    and not t("^ل(م|ن|ا|ما|يس|يست|ست|سنا)$", letters(strip_ar(rows[i + 2].get("w") or "")))):
                continue
            if key == "idha" and any(ti("فُجَائِيَّة|SURPRISE", nt or "") for nt in (r.get("notes") or [])):   # the surprise idha
                continue
            if key == "law" and oracle.law_tamanni(i):   # لَوْ التَّمَنِّي: the InshaEngine reads the wish-frame instead
                continue
            nx = rows[i + 1] if i + 1 < n else None
            if key == "lawla" and nx and str(nx.get("kind") or "").startswith("verb"):   # لَوْلَا before a VERB: taḥḍīḍ / tandīm
                continue
            shart, jawab, mark = -1, -1, "bare"
            for j in range(i + 1, n):
                if rows[j].get("kind") == "verb":
                    shart = j
                    break
            if key == "lawla":
                for j in range(i + 1, n):
                    if rows[j].get("kind") == "noun":
                        shart = j
                        break
            j = shart + 1
            while 0 < j < n:
                b0 = letters(rows[j].get("w") or "")
                seg0 = (rows[j].get("seg") or [None])[0] or ""
                # (v373-HAD) the lām of the answer is ADDED: a root on lām (لَقِيتُهُ) opens on its own radical — the page's ShartEngine.offRadL373
                rad_l = self.rad_l and t("^ل", re.sub(r"\s+", "", str(rows[j].get("root") or ""))) and not t("^لل", b0)
                if rows[j].get("kind") == "verb" and (t("^لَ?$", strip_ar(seg0)) or (t("^ل[^ا]", b0) and not rad_l)):
                    jawab, mark = j, "lam"
                    break
                if t("^فَ?$", strip_ar(seg0)) and seg0:
                    jawab, mark = j, "fa"
                    break
                if rows[j].get("kind") == "verb":
                    jawab = j
                    break
                j += 1
            # the TENSE against the adat's aṣl is the nukta, never an error
            nukta = None
            tense: Any = None
            if shart >= 0:
                found, tn = oracle.corpus_tense(str(rows[shart].get("w") or ""))
                tense = (tn or "") if found and tn is not None else None
            if key == "law" and isinstance(tense, str) and t("mudari|mansub|majzum|majhulMudari", tense):
                nukta = "law-mudari"
            if key == "in" and isinstance(tense, str) and t("mazi|majhulMazi", tense):
                nukta = "in-mazi"
            out.append(ShartFrame(key, i, shart, jawab, mark, nukta, self.doc[key]["ar"]))
        return out

    def murib_shart(self, rows: Sequence[Row], oracle: GateOracle) -> List[ShartFrame]:
        """``Murib._shart``: the frames, or none where the reader throws."""
        try:
            return self.read(rows, oracle)
        except EngineError:
            return []
