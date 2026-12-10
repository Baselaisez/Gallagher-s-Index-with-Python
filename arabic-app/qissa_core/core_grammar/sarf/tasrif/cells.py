"""The fourteen ṣīghas and the governed cells: the endings every paradigm is assembled from (v371-P, round 2).

The twin of prototype/reader.html's cell builders (``sjMazi14``, ``sjMaziNaqis``, ``sjMaziKasra``, ``sjMudari14``, ``sjMudariNaqis``,
``sjAmr``, ``sjAmrNaqis``, ``sjGov``, ``sjGovNaqis``, ``sjGovGem``, ``sjIdgham``, ``sjWasl``).  The person order is the Emsile's:
he, they two (m), they (m), she, they two (f), they (f), you (m), you two, you (m pl), you (f), you two, you (f pl), I, we.

The one phonological act here is the seam idghām (``Endings.idgham``): two twin letters meeting across a seam contract only when the
first is sākin — كُنْنَ ← كُنَّ، مُتْتَ ← مُتَّ — while مَرَرْنَ keeps its fakk (ʿIzzī, the doubled verb; Marāḥ, al-muḍāʿaf).
"""

from __future__ import annotations

import re
from typing import Dict, List, Mapping, Optional

from ..bab import nfc

FATHA, DAMMA, KASRA, SUKUN, SHADDA = "َ", "ُ", "ِ", "ْ", "ّ"
_TWIN = re.compile("(.)ْ\\1")


class Endings:
    """Pure builders: a stem in, the cells out (NFC).  No state."""

    #: the nāqiṣ muḍāriʿ by its lām's vowel — the page's ``SJ_NAQ``
    NAQ: Mapping[str, Mapping[str, str]] = {
        "i": {"sg": "ِي", "du": "ِيَانِ", "pl": "ُونَ", "fpl": "ِينَ", "f2": "ِينَ", "man": "ِيَ", "maj": "ِ"},
        "u": {"sg": "ُو", "du": "ُوَانِ", "pl": "ُونَ", "fpl": "ُونَ", "f2": "ِينَ", "man": "ُوَ", "maj": "ُ"},
        "a": {"sg": "َى", "du": "َيَانِ", "pl": "َوْنَ", "fpl": "َيْنَ", "f2": "َيْنَ", "man": "َى", "maj": "َ"},
    }

    @staticmethod
    def idgham(s: str) -> str:
        return nfc(_TWIN.sub(lambda m: m.group(1) + SHADDA, s))

    @staticmethod
    def wasl(v: str) -> str:
        """The hamzat al-waṣl takes the ʿayn's ḍamma, else a kasra."""
        return "اُ" if v == DAMMA else "اِ"

    @classmethod
    def mazi14(cls, v: str, c: Optional[str] = None) -> List[str]:
        c = v if c is None else c
        return [cls.idgham(x) for x in (v + "َ", v + "َا", v + "ُوا", v + "َتْ", v + "َتَا", c + "ْنَ", c + "ْتَ", c + "ْتُمَا",
                                        c + "ْتُمْ", c + "ْتِ", c + "ْتُمَا", c + "ْتُنَّ", c + "ْتُ", c + "ْنَا")]

    @staticmethod
    def mazi_naqis(b: str, glide: Optional[str]) -> List[str]:
        w = glide == "و"
        third, du = (b + "ا", b + "وَا") if w else (b + "ى", b + "يَا")
        fpl, c = (b + "وْنَ", b + "وْ") if w else (b + "يْنَ", b + "يْ")
        return [nfc(x) for x in (third, du, b + "وْا", b + "تْ", b + "تَا", fpl, c + "تَ", c + "تُمَا", c + "تُمْ",
                                 c + "تِ", c + "تُمَا", c + "تُنَّ", c + "تُ", c + "نَا")]

    @staticmethod
    def mazi_kasra(b: str, pl3: str) -> List[str]:
        return [nfc(x) for x in (b + "يَ", b + "يَا", pl3, b + "يَتْ", b + "يَتَا", b + "ينَ", b + "يتَ", b + "يتُمَا",
                                 b + "يتُمْ", b + "يتِ", b + "يتُمَا", b + "يتُنَّ", b + "يتُ", b + "ينَا")]

    @classmethod
    def mudari14(cls, yv: str, L: str, S: Optional[str] = None) -> List[str]:
        S = L if S is None else S
        y, t, a1, n = "ي" + yv, "ت" + yv, "أ" + yv, "ن" + yv
        return [cls.idgham(x) for x in (y + L + "ُ", y + L + "َانِ", y + L + "ُونَ", t + L + "ُ", t + L + "َانِ", y + S + "ْنَ",
                                        t + L + "ُ", t + L + "َانِ", t + L + "ُونَ", t + L + "ِينَ", t + L + "َانِ", t + S + "ْنَ",
                                        a1 + L + "ُ", n + L + "ُ")]

    @classmethod
    def mudari_naqis(cls, yv: str, bb: str, typ: str) -> List[str]:
        e = cls.NAQ[typ]
        y, t, a1, n = "ي" + yv, "ت" + yv, "أ" + yv, "ن" + yv
        return [nfc(x) for x in (y + bb + e["sg"], y + bb + e["du"], y + bb + e["pl"], t + bb + e["sg"], t + bb + e["du"],
                                 y + bb + e["fpl"], t + bb + e["sg"], t + bb + e["du"], t + bb + e["pl"], t + bb + e["f2"],
                                 t + bb + e["du"], t + bb + e["fpl"], a1 + bb + e["sg"], n + bb + e["sg"])]

    @classmethod
    def amr(cls, L: str, S: Optional[str] = None) -> List[str]:
        S = L if S is None else S
        return [cls.idgham(x) for x in (S + "ْ", L + "َا", L + "ُوا", L + "ِي", L + "َا", S + "ْنَ")]

    @staticmethod
    def amr_naqis(bb: str, typ: str) -> List[str]:
        if typ == "i":
            xs = (bb + "ِ", bb + "ِيَا", bb + "ُوا", bb + "ِي", bb + "ِيَا", bb + "ِينَ")
        elif typ == "u":
            xs = (bb + "ُ", bb + "ُوَا", bb + "ُوا", bb + "ِي", bb + "ُوَا", bb + "ُونَ")
        else:
            xs = (bb + "َ", bb + "َيَا", bb + "َوْا", bb + "َيْ", bb + "َيَا", bb + "َيْنَ")
        return [nfc(x) for x in xs]

    @classmethod
    def gov(cls, yv: str, L: str, S: Optional[str] = None) -> Dict[str, str]:
        """The governed cells from a sound-style core; they contract their twin-seam as the tense lists do."""
        S = L if S is None else S
        return {"mansub": nfc(cls.idgham("ي" + yv + L + "َ")), "majzum": nfc(cls.idgham("ي" + yv + S + "ْ")),
                "majzum2": nfc(cls.idgham("ت" + yv + S + "ْ"))}

    @classmethod
    def gov_naqis(cls, yv: str, bb: str, typ: str) -> Dict[str, str]:
        e = cls.NAQ[typ]
        return {"mansub": nfc("ي" + yv + bb + e["man"]), "majzum": nfc("ي" + yv + bb + e["maj"]),
                "majzum2": nfc("ت" + yv + bb + e["maj"])}

    @staticmethod
    def gov_gem(yv: str, G: str) -> Dict[str, str]:
        return {"mansub": nfc("ي" + yv + G + "َ"), "majzum": nfc("ي" + yv + G + "َ"), "majzum2": nfc("ت" + yv + G + "َ")}


__all__ = ["DAMMA", "Endings", "FATHA", "KASRA", "SHADDA", "SUKUN"]
