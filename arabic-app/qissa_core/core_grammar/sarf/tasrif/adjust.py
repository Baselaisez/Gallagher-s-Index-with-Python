"""The rules that run over a whole built paradigm (v371-P, round 2).

* :class:`NunOfVII` — the page's ``sarfDerive1``: Form VII of a nūn-initial root is a drill form whose two nūns are written apart
  (bablara-nakil-tablosu.txt L6 «اِنْنَصَرَ»).
* :class:`DoubledJussive` — the page's ``sjGemJazm334``: the doubled verb in jazm and amr (ʿIzzī L146–L152: fatḥa or kasra with idghām,
  ḍamma only behind a ḍamma, and the fakk; Marāḥ L530–L531 «وَمِنْ ثَمَّ لَا يَجُوزُ فِرُّ لِعَدَمِ الِاتِّبَاعِ»).
* :class:`LafifMafruq` — the page's ``sjLafifMafruq`` (ʿIzzī L276–L282: وَقَى يَقِي قِ؛ وَجِيَ يَوْجَى اِيجَ).
* :class:`HamzatedAndLafif` — the page's ``sarfDeriveX``: the hamzated verb as the sound one with its seat written afterwards (ʿIzzī L289–L290),
  رَأَى's dropped hamza (L312–L319), the heard imperatives (خُذْ، كُلْ، مُرْ — L293), the final alif behind a yāʾ (يَحْيَا — L268), the one-letter amr's
  hāʾ of waqf (قِهْ — L278).
"""

from __future__ import annotations

import re
from typing import Any, Callable, Dict, Optional

from ..bab import BAB_VOWELS, nfc
from .augmented import mithal_weak_head
from .cells import Endings
from .classify import RootClass
from .form1 import Paradigm, no
from .hamza import HamzaSeat, TwoHamzas
from .heard import HEARD_X

E = Endings


def each(d: Paradigm, fn: Callable[[str, str], str]) -> None:
    """Apply ``fn`` to every string cell (not the wazn or the note), in place — the page's ``each``."""
    for k in list(d.keys()):
        if k in ("wazn", "note"):
            continue
        v = d[k]
        if isinstance(v, list):
            d[k] = [fn(x, k) if isinstance(x, str) else x for x in v]
        elif isinstance(v, str):
            d[k] = fn(v, k)


class NunOfVII:
    NOTE = "صِيغَةُ تَمْرِينٍ: تُكْتَبُ النُّونَانِ مَفْكُوكَتَيْنِ كَمَا فِي جَدْوَلِ النَّقْلِ (اِنْنَصَرَ)."

    def apply(self, r: Paradigm, cls: RootClass, form: str) -> Paradigm:
        if r.get("ok") and form == "VII" and cls.rs[0] == "ن":
            each(r, lambda s, k: s.replace("", "ن"))
            for k in ("wazn", "note"):
                if isinstance(r.get(k), str):
                    r[k] = r[k].replace("", "ن")
            r["note"] = nfc((r["note"] + " " if r.get("note") else "") + self.NOTE)
        return r


class DoubledJussive:
    REFUSED = "Marāḥ L531 «وَمِنْ ثَمَّ لَا يَجُوزُ فِرُّ لِعَدَمِ الِاتِّبَاعِ»"
    NOTE_DAMMA = "وَيَجُوزُ فِي الْمَجْزُومِ وَالْأَمْرِ الْحَرَكَاتُ الثَّلَاثُ مَعَ الْإِدْغَامِ — الْفَتْحُ لِلْخِفَّةِ، وَالْكَسْرُ لِأَنَّهُ أَصْلٌ فِي تَحْرِيكِ السَّاكِنِ، وَالضَّمُّ لِلْإِتْبَاعِ — وَالْفَكُّ"
    NOTE_NO_DAMMA = "وَيَجُوزُ فِي الْمَجْزُومِ وَالْأَمْرِ الْفَتْحُ وَالْكَسْرُ مَعَ الْإِدْغَامِ، وَالْفَكُّ؛ وَلَا يَجُوزُ الضَّمُّ لِعَدَمِ الْإِتْبَاعِ"
    _CELL = re.compile("^(.*?)([ً-ْ]?)([ء-ي])َّ\\Z")

    def __init__(self, template: Callable[[str], Paradigm]) -> None:
        self.template = template   # form → the sound ف ع ل paradigm of that form (bāb fixed by the caller)

    def apply(self, d: Paradigm, cls: RootClass, form: str, bab: int) -> Paradigm:
        if not d or not d.get("ok") or cls.rs[1] != cls.rs[2] or not isinstance(d.get("majzum"), str):
            return d
        mj = nfc(d["majzum"])
        m = self._CELL.match(mj)
        if not m:
            return d
        damma = bool(re.search("ُ\\Z", m.group(1) + m.group(2))) and not re.search("[اوي]\\Z", m.group(1))

        def vow(w: str, v: str) -> str:
            return nfc(re.sub("َّ\\Z", v + "ّ", nfc(w)))

        try:
            tm: Optional[Paradigm] = self.template(form)
        except Exception:   # the page swallows a failure of its template the same way
            tm = None
        R = {"ف": cls.rs[0], "ع": cls.rs[1], "ل": cls.rs[2]}

        def sub(t: Any) -> str:
            s = re.sub("[فعل]", lambda x: R[x.group(0)], nfc(str(t or "")))
            return nfc(re.sub("ِ[وي]ْ", "ِي", re.sub("ُ[وي]ْ", "ُو", s)))

        fakk_j = sub(tm["majzum"]) if tm and tm.get("ok") and tm.get("majzum") else None
        fakk_a = sub(tm["amr"][0]) if tm and tm.get("ok") and tm.get("amr") and tm["amr"][0] else None
        a0 = nfc(d["amr"][0]) if d.get("amr") and d["amr"][0] and re.search("َّ\\Z", nfc(d["amr"][0])) else None
        out = dict(d)
        out["majzumAlt"] = [vow(mj, "ِ")] + ([vow(mj, "ُ")] if damma else []) + ([fakk_j] if fakk_j and fakk_j != mj else [])
        if a0:
            out["amrIdghamAlt"] = [vow(a0, "ِ")] + ([vow(a0, "ُ")] if damma else []) + ([fakk_a] if fakk_a and fakk_a != a0 else [])
            if not damma:
                out["amrRefused"] = {"w": vow(a0, "ُ"), "why": self.REFUSED}
        out["jazmVowels"] = ["fatha", "kasra", "damma"] if damma else ["fatha", "kasra"]
        out["note"] = nfc((d["note"] + " " if d.get("note") else "") + (self.NOTE_DAMMA if damma else self.NOTE_NO_DAMMA)
                          + ": لَمْ " + "، لَمْ ".join([mj] + out["majzumAlt"]) + ".")
        return out


class LafifMafruq:
    NOTE_DROPS = "لَفِيفٌ مَفْرُوقٌ: تَسْقُطُ الْوَاوُ كَمَا فِي الْمِثَالِ، وَتُعَلُّ اللَّامُ كَمَا فِي النَّاقِصِ (وَقَى يَقِي قِ)، وَيَلْزَمُ الْأَمْرَ الْهَاءُ فِي الْوَقْفِ (قِهْ)."
    NOTE_KEEPS = "لَفِيفٌ مَفْرُوقٌ مِنْ بَابِ سَمِعَ: تَثْبُتُ الْوَاوُ (وَجِيَ يَوْجَى كَرَضِيَ يَرْضَى، وَالْأَمْرُ: اِيجَ)."

    def derive(self, rs: tuple, bab: int) -> Paradigm:
        f, a = rs[0], rs[1]
        if bab not in (2, 4, 6):
            return no("lafif-bab")
        typ = "a" if bab == 4 else "i"
        drops = bab != 4
        bb = a if drops else f + "ْ" + a
        mazi = E.mazi_naqis(f + "َ" + a + "َ", "ي") if bab == 2 else E.mazi_kasra(f + "َ" + a + "ِ", f + "َ" + a + "ُوا")
        v1 = BAB_VOWELS[bab][0]
        return {"ok": True, "wazn": nfc(f"فَع{v1}لَ {'يَعِلُ' if drops else 'يَفْعَلُ'} — لَفِيفٌ مَفْرُوقٌ"), "mazi": mazi,
                "mudari": E.mudari_naqis("َ", bb, typ), "amr": E.amr_naqis(a if drops else "اِي" + a, typ), **E.gov_naqis("َ", bb, typ),
                "fail": nfc(f + "َا" + a + "ٍ"), "maful": nfc("مَ" + f + "ْ" + a + "ِيّ"), "note": self.NOTE_DROPS if drops else self.NOTE_KEEPS}


class HamzatedAndLafif:
    """The page's ``sarfDeriveX`` for a root classified by the extended classifier."""

    NOTE_HAMZA = "مَهْمُوزٌ: حُكْمُهُ حُكْمُ الصَّحِيحِ، وَإِذَا الْتَقَتْ هَمْزَتَانِ وَالثَّانِيَةُ سَاكِنَةٌ قُلِبَتْ بِجِنْسِ حَرَكَةِ مَا قَبْلَهَا."

    def __init__(self, derive0: Callable[[RootClass, str, int], Paradigm], doubled: DoubledJussive) -> None:
        self.derive0 = derive0
        self.doubled = doubled
        self.seat = HamzaSeat()
        self.lafif = LafifMafruq()

    def _seat(self, s: str) -> str:
        return self.seat.write(TwoHamzas.write(s))

    def derive(self, cls: RootClass, form: str, bab: int) -> Paradigm:
        if cls.refuse:
            return no(cls.refuse)
        key = "".join(cls.rs)
        H = HEARD_X.get(key, {})
        if cls.base == "lafif-mafruq":
            d = self.lafif.derive(cls.rs, bab) if form == "I" else self.derive0(RootClass(cls.rs, "naqis"), form, bab)
        else:
            d = self.derive0(RootClass(cls.rs, "naqis" if cls.base == "lafif-maqrun" else cls.base), form, bab)
        if not d or not d.get("ok"):
            return d or no("class")
        d = dict(d)
        if cls.base == "lafif-mafruq" and form != "I":
            d = mithal_weak_head(d)
        if H.get("raa") and form in ("I", "IV"):
            def raa(x: str, k: str) -> str:
                if form == "IV" or k in ("mudari", "amr", "mansub", "majzum", "majzum2"):
                    x = re.sub("رْء([َُِ]|[ًٌٍ])", r"ر\1", x)
                    x = re.sub("^ا[ُِ](?=ر[َُِ])", "", x)
                return x
            each(d, raa)
        if H.get("viii") and form == "VIII":
            pat, rep = H["viii"]
            each(d, lambda x, k: x.replace(pat, rep))
        if cls.rs[1] == cls.rs[2]:
            d = self.doubled.apply(d, cls, form, bab)
        if cls.hamza:
            rf = d.get("amrRefused")
            d = {k: (v if k in ("wazn", "note") else self._seat(v) if isinstance(v, str) else [self._seat(x) if isinstance(x, str) else x for x in v]
                     if isinstance(v, list) else v) for k, v in d.items()}
            if rf:
                d["amrRefused"] = {**rf, "w": self._seat(rf["w"])}
            if d.get("note"):
                d["note"] = re.sub("[^\\s،.:«»]*ء[^\\s،.:«»]*", lambda m: self._seat(m.group(0)), d["note"])
        if cls.hamza == "a" and re.search("naqis|lafif", cls.base or ""):
            # (v495-AD) the last letter falls for the jazm: the hamza keeps the seat of its own vowel (لَمْ يَنْأَ، اِنْأَ، لَمْ يُنْئِ)
            each(d, lambda x, k: re.sub("ْءِ\\Z", "ْئِ", re.sub("ْءَ\\Z", "ْأَ", x)))
        each(d, lambda x, k: re.sub("يَّى\\Z", "يَّا", re.sub("يَ(ّ?)ى\\Z", r"يَ\1ا", x)))
        if form == "I" and H.get("amr"):
            st = re.sub("ْ\\Z", "", H["amr"])
            d["amr"] = [nfc(x) for x in (st + "ْ", st + "َا", st + "ُوا", st + "ِي", st + "َا", st + "ْنَ")]
        if form == "I" and (H.get("alt") or H.get("wasl")):
            d["amrAlt"] = [nfc(x) for x in H.get("alt", [])]
            if H.get("rasm"):
                d["amrRasm"] = [nfc(x) for x in H["rasm"]]
            if H.get("wasl"):
                d["amrWasl"] = nfc(H["wasl"])
        if form == "I" and cls.hamza == "f" and not d.get("amrWasl") and re.match("^ا[ُِ][وي]", d["amr"][0]):
            d["amrWasl"] = nfc("أْ" + re.sub("^ا[ُِ][وي]", "", d["amr"][0], count=1))
        if form == "I" and H.get("maziAlt"):
            d["maziAlt"] = [nfc(x) for x in H["maziAlt"]]
        if form == "I" and H.get("mudariAlt"):
            d["mudariAlt"] = [nfc(x) for x in H["mudariAlt"]]
        if form == "I" and H.get("sifa"):
            d["sifa"] = nfc(H["sifa"])
        if form == "I" and cls.base == "ajwaf" and cls.hamza == "l" and d.get("fail"):
            d["fail"] = nfc(cls.rs[0] + "َاءٍ")   # «فَهُوَ سَاءٍ وَجَاءٍ» (ʿIzzī L304)
        if d.get("amr") and d["amr"][0] and len(re.sub("[^ء-ي]", "", d["amr"][0])) == 1:
            d["amrWaqf"] = nfc(d["amr"][0] + "هْ")
        if H.get("line"):
            d["heard"] = H["line"]
        d["note"] = nfc(" ".join(x for x in (d.get("note"), self.NOTE_HAMZA if cls.hamza else None) if x))
        return d


__all__ = ["DoubledJussive", "HamzatedAndLafif", "LafifMafruq", "NunOfVII", "each"]
