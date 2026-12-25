"""Forms II–X (v371-P, round 2): the twin of ``sarfDerive0``'s derived bābs (II III IV V VI VII VIII X, the corpus's working set).

The weak-letter changes, with the page's citations:
* the iʿlāl of the hollow happens only in إِفْعَال، اِنْفِعَال، اِفْتِعَال، اِسْتِفْعَال (the hollow note; Marāḥ ch. al-ajwaf); the maṣdar of IV
  and X compensates with ة (إِقَامَة، اِسْتِقَامَة);
* the derived nāqiṣ: its ism mafʿūl ends in the alif its lām became (ʿIzzī L222 «كَالْمُعْطَى وَالْمُشْتَرَى وَالْمُسْتَقْصَى»);
* the participles cross the seam as the verb does (ʿIzzī L175 «فَهُوَ مُتَّعِدٌ، وَذَاكَ مُتَّعَدٌ»), and the PARTICIPLE stem of V / VI is not the
  conjugating stem (مُتَعَلِّم، مُتَفَاعِل);
* the tāʾ of اِفْتَعَلَ: after ط ظ د ذ it runs together, after ص ض it becomes ط, after ز it becomes د (the ibdāl note; ʿIzzī L107 «قُلِبَتِ
  الْوَاوُ وَالْيَاءُ وَالثَّاءُ تَاءً … اتَّقَى وَاتَّسَرَ»); اِفْتَعَلَ in the sense of تَفَاعَلَ keeps its ʿayn (Marāḥ L774: اِجْتَوَرَ، اِعْتَوَرَ، اِزْدَوَجَ);
* the mithāl through أَفْعَلَ / اِسْتَفْعَلَ: the quiescent weak fāʾ takes the vowel before it (يُوجِبُ، إِيجَاب، اِسْتِيقَاف — Maqṣūd L832, ʿIzzī L173);
* the received sound hollows: أَحْوَجَ (by samāʿ), أَغْيَلَتِ الْمَرْأَةُ and اِسْتَحْوَذَ «حَتَّى يَدْلُلْنَ عَلَى الْأَصْلِ» (Marāḥ L821).
"""

from __future__ import annotations

import re
from typing import Any, Dict, Mapping, Optional

from ..bab import nfc
from .cells import Endings
from .classify import RootClass
from .form1 import Paradigm, no

E = Endings
#: the page's ``SOUND_HOLLOW_IV`` and ``IlalEngine.KEPT`` (the rows with a form)
SOUND_HOLLOW_IV = frozenset({"حوج"})
KEPT: Mapping[tuple, Mapping[str, str]] = {
    ("غيل", "IV"): {"src": "Marāḥ L821", "book": "وَلَا يُعَلُّ مِثْلُ «مَا أَقْوَلَهُ» وَ «أَغْيَلَتِ الْمَرْأَةُ» وَ «اسْتَحْوَذَ» حَتَّى يَدْلُلْنَ عَلَى الْأَصْلِ."},
    ("حوذ", "X"): {"src": "Marāḥ L821", "book": "وَلَا يُعَلُّ مِثْلُ «مَا أَقْوَلَهُ» وَ «أَغْيَلَتِ الْمَرْأَةُ» وَ «اسْتَحْوَذَ» حَتَّى يَدْلُلْنَ عَلَى الْأَصْلِ."},
}
#: Marāḥ L774 — the page's ``SOUND_HOLLOW_VIII``
SOUND_HOLLOW_VIII: Mapping[str, str] = {"جور": "تَجَاوَرَ", "عور": "تَعَاوَرَ", "زوج": "تَزَاوَجَ"}
_PREFIX = {"II": "ُ", "III": "ُ", "IV": "ُ", "V": "َ", "VI": "َ", "VII": "َ", "VIII": "َ", "X": "َ"}


def ifta(f: str) -> str:
    """The page's ``nakilT``: اِفْتَ with the ibdāl applied to the fāʾ."""
    if f in "طظ":
        return f"اِ{f}َّ"
    if f in "صض":
        return f"اِ{f}ْطَ"
    if f == "ز":
        return "اِزْدَ"
    if f in "دذ":
        return f"اِ{f}َّ"
    return f"اِ{f}ْتَ"


def mithal_weak_head(r: Paradigm) -> Paradigm:
    """The page's ``sjMithalWeakHead``: a quiescent weak letter after a ḍamma is a wāw, after a kasra a yāʾ."""
    def fix(s: Any) -> Any:
        if not isinstance(s, str):
            return s
        s = nfc(s)
        return re.sub("ِ[وي]ْ", "ِي", re.sub("ُ[وي]ْ", "ُو", s))
    return {k: [fix(x) for x in v] if isinstance(v, list) else fix(v) for k, v in r.items()}


class AugmentedConjugator:
    """``derive(cls, form)`` for form in II … X (IX is not built here; nor in the page)."""

    def derive(self, cls: RootClass, form: str) -> Paradigm:
        if form not in _PREFIX:
            return no("form")
        f, a, l = cls.rs
        t = cls.type
        yv = _PREFIX[form]
        key = "".join(cls.rs).replace("ى", "ي")

        def asm(v: str, core: str, A: str, extra: Mapping[str, Any]) -> Paradigm:
            return {"ok": True, "mazi": E.mazi14(v), "mudari": E.mudari14(yv, core), "amr": E.amr(A), **E.gov(yv, core), **extra}

        def asm_naq(bb: str, amr_bb: str, typ: str, extra: Mapping[str, Any]) -> Paradigm:
            return {"ok": True, "mazi": E.mazi_naqis(bb + "َ", "ي"), "mudari": E.mudari_naqis(yv, bb, typ), "amr": E.amr_naqis(amr_bb, typ),
                    **E.gov_naqis(yv, bb, typ), **extra}

        def P(c: str, x: Optional[str] = None) -> Dict[str, Any]:
            out: Dict[str, Any] = {"fail": nfc(E.idgham("مُ" + c))}
            if x:
                out["maful"] = nfc(E.idgham("مُ" + x))
            return out

        def PN(stem: str) -> Dict[str, Any]:
            return {"maful": nfc("مُ" + stem + "ًى")}

        def gem_amr(head: str, G: str, S: str) -> list:
            return [nfc(E.idgham(s)) for s in (head + G + "َ", head + G + "َا", head + G + "ُوا", head + G + "ِي", head + G + "َا", head + S + "ْنَ")]

        if form in ("II", "V"):
            p = "تَ" if form == "V" else ""
            wazn = "تَفَعَّلَ يَتَفَعَّلُ" if form == "V" else "فَعَّلَ يُفَعِّلُ"
            if t == "naqis":
                return asm_naq(p + f + "َ" + a + "ّ", p + f + "َ" + a + "ّ", "a" if form == "V" else "i",
                               {"wazn": nfc(wazn + " — نَاقِصٌ"), "masdar": nfc("تَ" + f + "َ" + a + "ٍّ" if form == "V" else "تَ" + f + "ْ" + a + "ِيَة"),
                                **P(p + f + "َ" + a + "ٍّ"), **PN(p + f + "َ" + a + "ّ")})
            v = p + f + "َ" + a + "َّ" + l
            core = v if form == "V" else p + f + "َ" + a + "ِّ" + l
            return asm(v, core, core, {"wazn": nfc(wazn), "masdar": nfc("تَ" + f + "َ" + a + "ُّ" + l if form == "V" else "تَ" + f + "ْ" + a + "ِي" + l),
                                       **P(p + f + "َ" + a + "ِّ" + l, p + f + "َ" + a + "َّ" + l)})
        if form in ("III", "VI"):
            p = "تَ" if form == "VI" else ""
            wazn = "تَفَاعَلَ يَتَفَاعَلُ" if form == "VI" else "فَاعَلَ يُفَاعِلُ"
            if t == "naqis":
                return asm_naq(p + f + "َا" + a, p + f + "َا" + a, "a" if form == "VI" else "i",
                               {"wazn": nfc(wazn + " — نَاقِصٌ"), "masdar": nfc("تَ" + f + "َا" + a + "ٍ" if form == "VI" else "مُ" + f + "َا" + a + "َاة"),
                                **P(p + f + "َا" + a + "ٍ"), **PN(p + f + "َا" + a)})
            if t == "gem" and form == "III":
                return {"ok": True, "wazn": nfc("فَاعَلَ يُفَاعِلُ — مُضَاعَفٌ"), "mazi": E.mazi14(f + "َا" + a + "ّ", f + "َا" + a + "َ" + l),
                        "mudari": E.mudari14(yv, f + "َا" + a + "ّ", f + "َا" + a + "ِ" + l),
                        "amr": [nfc(E.idgham(s)) for s in (f + "َا" + a + "َّ", f + "َا" + a + "َّا", f + "َا" + a + "ُّوا", f + "َا" + a + "ِّي",
                                                            f + "َا" + a + "َّا", f + "َا" + a + "ِ" + l + "ْنَ")],
                        **E.gov_gem(yv, f + "َا" + a + "ّ"), "masdar": nfc("مُ" + f + "َا" + a + "َّة"), **P(f + "َا" + a + "ّ")}
            if t == "gem" and form == "VI":   # (wave 165) «الْإِدْغَامُ وَاجِبٌ فِي … تَمَادَّ يَتَمَادُّ»
                c6, full6 = "تَ" + f + "َا" + a + "ّ", "تَ" + f + "َا" + a + "َ" + l
                return {"ok": True, "wazn": nfc("تَفَاعَلَ يَتَفَاعَلُ — مُضَاعَفٌ"), "mazi": E.mazi14(c6, full6), "mudari": E.mudari14(yv, c6, full6),
                        "amr": [nfc(E.idgham(s)) for s in (c6 + "َ", c6 + "َا", c6 + "ُوا", c6 + "ِي", c6 + "َا", full6 + "ْنَ")],
                        **E.gov_gem(yv, c6), "masdar": nfc(c6), **P(c6)}
            v = p + f + "َا" + a + "َ" + l
            core = v if form == "VI" else p + f + "َا" + a + "ِ" + l
            return asm(v, core, core, {"wazn": nfc(wazn), "masdar": nfc("تَ" + f + "َا" + a + "ُ" + l if form == "VI" else "مُ" + f + "َا" + a + "َ" + l + "َة"),
                                       **P(p + f + "َا" + a + "ِ" + l, p + f + "َا" + a + "َ" + l)})
        if form == "IV":
            if t == "gem":
                G, S = f + "ِ" + a + "ّ", f + "ْ" + a + "ِ" + l
                return {"ok": True, "wazn": nfc("أَفْعَلَ يُفْعِلُ — مُضَاعَفٌ"), "mazi": E.mazi14("أَ" + f + "َ" + a + "ّ", "أَ" + f + "ْ" + a + "َ" + l),
                        "mudari": E.mudari14(yv, G, S), "amr": gem_amr("أَ", G, S), **E.gov_gem(yv, G), "masdar": nfc("إِ" + f + "ْ" + a + "َا" + l),
                        "fail": nfc("مُ" + f + "ِ" + a + "ّ"), "maful": nfc("مُ" + f + "َ" + a + "ّ"),
                        "note": "مُضَاعَفٌ مِنَ الْإِفْعَالِ: الْجَزْمُ بِالْفَتْحِ — لَمْ يُحِلَّ وَنَحْوُهُ."}
            kept4 = KEPT.get((key, "IV")) if t == "ajwaf" else None
            if t == "ajwaf" and (key in SOUND_HOLLOW_IV or kept4):
                v, core = "أَ" + f + "ْ" + a + "َ" + l, f + "ْ" + a + "ِ" + l
                extra: Dict[str, Any] = {"wazn": nfc("أَفْعَلَ يُفْعِلُ — أَجْوَفُ لَا يُعَلُّ"), "masdar": nfc("إِ" + f + "ْ" + a + "َا" + l), **P(core, f + "ْ" + a + "َ" + l),
                                         "note": kept4["book"] if kept4 else "أَجْوَفُ صَحَّحُوهُ سَمَاعًا فِي هٰذَا الْبَابِ: أَحْوَجَ يُحْوِجُ إِحْوَاجًا."}
                if kept4:
                    extra["kept"] = kept4["src"]
                return asm(v, core, "أَ" + core, extra)
            if t == "ajwaf":
                return {"ok": True, "wazn": nfc("أَفْعَلَ يُفْعِلُ — أَجْوَفُ"), "mazi": E.mazi14("أَ" + f + "َا" + l, "أَ" + f + "َ" + l),
                        "mudari": E.mudari14(yv, f + "ِي" + l, f + "ِ" + l), "amr": E.amr("أَ" + f + "ِي" + l, "أَ" + f + "ِ" + l),
                        "mansub": nfc("يُ" + f + "ِي" + l + "َ"), "majzum": nfc("يُ" + f + "ِ" + l + "ْ"), "majzum2": nfc("تُ" + f + "ِ" + l + "ْ"),
                        "masdar": nfc("إِ" + f + "َا" + l + "َة"), **P(f + "ِي" + l, f + "َا" + l)}
            if t == "naqis":
                r4 = asm_naq(f + "ْ" + a, "أَ" + f + "ْ" + a, "i", {"wazn": nfc("أَفْعَلَ يُفْعِلُ — نَاقِصٌ"), "masdar": nfc("إِ" + f + "ْ" + a + "َاء"),
                                                                 **P(f + "ْ" + a + "ٍ"), **PN(f + "ْ" + a)})
                r4["mazi"] = E.mazi_naqis("أَ" + f + "ْ" + a + "َ", "ي")
                return r4
            v, core = "أَ" + f + "ْ" + a + "َ" + l, f + "ْ" + a + "ِ" + l
            r4s = asm(v, core, "أَ" + core, {"wazn": nfc("أَفْعَلَ يُفْعِلُ"), "masdar": nfc("إِ" + f + "ْ" + a + "َا" + l), **P(core, f + "ْ" + a + "َ" + l)})
            return mithal_weak_head(r4s) if f in ("و", "ي") else r4s
        if form == "VII":
            n7 = "" if f == "ن" else "ن"   # (v333 · A50) the scale's nūn before a radical nūn rides a placeholder; restored after
            if t == "ajwaf":
                return {"ok": True, "wazn": nfc("اِنْفَعَلَ يَنْفَعِلُ — أَجْوَفُ"), "mazi": E.mazi14("اِ" + n7 + "ْ" + f + "َا" + l, "اِ" + n7 + "ْ" + f + "َ" + l),
                        "mudari": E.mudari14(yv, n7 + "ْ" + f + "َا" + l, n7 + "ْ" + f + "َ" + l),
                        "amr": E.amr("اِ" + n7 + "ْ" + f + "َا" + l, "اِ" + n7 + "ْ" + f + "َ" + l),
                        **E.gov(yv, n7 + "ْ" + f + "َا" + l, n7 + "ْ" + f + "َ" + l), "masdar": nfc("اِ" + n7 + "ْ" + f + "ِيَا" + l), **P(n7 + "ْ" + f + "َا" + l)}
            if t == "gem":
                G, S = n7 + "ْ" + f + "َ" + a + "ّ", n7 + "ْ" + f + "َ" + a + "ِ" + l
                return {"ok": True, "wazn": nfc("اِنْفَعَلَ يَنْفَعِلُ — مُضَاعَفٌ"), "mazi": E.mazi14("اِ" + n7 + "ْ" + f + "َ" + a + "ّ", "اِ" + n7 + "ْ" + f + "َ" + a + "َ" + l),
                        "mudari": E.mudari14(yv, G, S), "amr": gem_amr("اِ", G, S), **E.gov_gem(yv, G),
                        "masdar": nfc("اِ" + n7 + "ْ" + f + "ِ" + a + "َا" + l), **P(G), "note": "مُضَاعَفٌ مِنَ الِانْفِعَالِ: الْجَزْمُ بِالْفَتْحِ، وَيَجُوزُ الْفَكُّ."}
            if t == "naqis":
                r7 = asm_naq(n7 + "ْ" + f + "َ" + a, "اِ" + n7 + "ْ" + f + "َ" + a, "i",
                             {"wazn": nfc("اِنْفَعَلَ يَنْفَعِلُ — نَاقِصٌ"), "masdar": nfc("اِ" + n7 + "ْ" + f + "ِ" + a + "َاء"), **P(n7 + "ْ" + f + "َ" + a + "ٍ")})
                r7["mazi"] = E.mazi_naqis("اِ" + n7 + "ْ" + f + "َ" + a + "َ", "ي")
                return r7
            v, core = "اِ" + n7 + "ْ" + f + "َ" + a + "َ" + l, n7 + "ْ" + f + "َ" + a + "ِ" + l
            return asm(v, core, "اِ" + core, {"wazn": nfc("اِنْفَعَلَ يَنْفَعِلُ"), "masdar": nfc("اِ" + n7 + "ْ" + f + "ِ" + a + "َا" + l), **P(core)})
        if form == "VIII":
            tp = ifta(f)
            tk = "اِتِّ" if f == "ت" else re.sub("َ$", "ِ", re.sub("َّ$", "ِّ", tp))
            sh8 = SOUND_HOLLOW_VIII.get(key) if t == "ajwaf" else None
            if sh8:
                v, core = tp + a + "َ" + l, tp[2:] + a + "ِ" + l
                return asm(v, core, "اِ" + core, {"wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ — أَجْوَفُ لَا يُعَلُّ"), "masdar": nfc(tk + a + "َا" + l), **P(core, tp[2:] + a + "َ" + l),
                                                   "note": nfc("اِفْتَعَلَ بِمَعْنَى تَفَاعَلَ لَا يُعَلُّ: " + v + " بِمَعْنَى " + sh8 + "، لِأَنَّ حَرَكَةَ الْعَيْنِ فِي حُكْمِ السُّكُونِ، أَيْ فِي حُكْمِ أَلِفِ تَجَاوَرَ.")})
            if t == "ajwaf":
                return {"ok": True, "wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ — أَجْوَفُ"), "mazi": E.mazi14(tp + "ا" + l, tp + l),
                        "mudari": E.mudari14(yv, tp[2:] + "ا" + l, tp[2:] + l), "amr": E.amr(tp + "ا" + l, tp + l),
                        **E.gov(yv, tp[2:] + "ا" + l, tp[2:] + l), "masdar": nfc(tk + "يَا" + l), **P(tp[2:] + "ا" + l)}
            if t == "naqis":
                r8 = asm_naq(tp[2:] + a, tp + a, "i", {"wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ — نَاقِصٌ"), "masdar": nfc(tk + a + "َاء"),
                                                     **P(tp[2:] + a + "ٍ"), **PN(tp[2:] + a)})
                r8["mazi"] = E.mazi_naqis(tp + a + "َ", "ي")
                return r8
            if t == "gem":
                G, S = tp[2:] + a + "ّ", tp[2:] + a + "ِ" + l
                return {"ok": True, "wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ — مُضَاعَفٌ"), "mazi": E.mazi14(tp + a + "ّ", tp + a + "َ" + l),
                        "mudari": E.mudari14(yv, G, S), "amr": gem_amr("اِ", G, S), **E.gov_gem(yv, G), "masdar": nfc(tk + a + "َا" + l), **P(G),
                        "note": "مُضَاعَفٌ: الْجَزْمُ بِالْفَتْحِ."}
            if t == "mithal":
                v, core = "اِتَّ" + a + "َ" + l, "تَّ" + a + "ِ" + l
                return asm(v, core, "اِ" + core, {"wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ — مِثَالٌ"), "masdar": nfc("اِتِّ" + a + "َا" + l), **P(core, "تَّ" + a + "َ" + l),
                                                   "note": "قُلِبَتِ الْيَاءُ تَاءً وَأُدْغِمَتْ فِي تَاءِ افْتَعَلَ." if f == "ي" else "قُلِبَتِ الْوَاوُ تَاءً وَأُدْغِمَتْ."})
            v, core = tp + a + "َ" + l, tp[2:] + a + "ِ" + l
            return asm(v, core, "اِ" + core, {"wazn": nfc("اِفْتَعَلَ يَفْتَعِلُ"), "masdar": nfc(tk + a + "َا" + l), **P(core, tp[2:] + a + "َ" + l)})
        # form == "X"
        kept10 = KEPT.get((key, "X")) if t == "ajwaf" else None
        if kept10:
            v, core = "اِسْتَ" + f + "ْ" + a + "َ" + l, "سْتَ" + f + "ْ" + a + "ِ" + l
            return asm(v, core, "اِ" + core, {"wazn": nfc("اِسْتَفْعَلَ يَسْتَفْعِلُ — أَجْوَفُ لَا يُعَلُّ"), "masdar": nfc("اِسْتِ" + f + "ْ" + a + "َا" + l),
                                               **P(core, "سْتَ" + f + "ْ" + a + "َ" + l), "note": kept10["book"], "kept": kept10["src"]})
        if t == "ajwaf":
            return {"ok": True, "wazn": nfc("اِسْتَفْعَلَ يَسْتَفْعِلُ — أَجْوَفُ"), "mazi": E.mazi14("اِسْتَ" + f + "َا" + l, "اِسْتَ" + f + "َ" + l),
                    "mudari": E.mudari14(yv, "سْتَ" + f + "ِي" + l, "سْتَ" + f + "ِ" + l), "amr": E.amr("اِسْتَ" + f + "ِي" + l, "اِسْتَ" + f + "ِ" + l),
                    **E.gov(yv, "سْتَ" + f + "ِي" + l, "سْتَ" + f + "ِ" + l), "masdar": nfc("اِسْتِ" + f + "َا" + l + "َة"),
                    **P("سْتَ" + f + "ِي" + l, "سْتَ" + f + "َا" + l)}
        if t == "naqis":
            rX = asm_naq("سْتَ" + f + "ْ" + a, "اِسْتَ" + f + "ْ" + a, "i", {"wazn": nfc("اِسْتَفْعَلَ يَسْتَفْعِلُ — نَاقِصٌ"), "masdar": nfc("اِسْتِ" + f + "ْ" + a + "َاء"),
                                                                          **P("سْتَ" + f + "ْ" + a + "ٍ"), **PN("سْتَ" + f + "ْ" + a)})
            rX["mazi"] = E.mazi_naqis("اِسْتَ" + f + "ْ" + a + "َ", "ي")
            return rX
        if t == "gem":
            G, S = "سْتَ" + f + "ِ" + a + "ّ", "سْتَ" + f + "ْ" + a + "ِ" + l
            return {"ok": True, "wazn": nfc("اِسْتَفْعَلَ يَسْتَفْعِلُ — مُضَاعَفٌ"), "mazi": E.mazi14("اِسْتَ" + f + "َ" + a + "ّ", "اِسْتَ" + f + "ْ" + a + "َ" + l),
                    "mudari": E.mudari14(yv, G, S), "amr": gem_amr("اِ", G, S), **E.gov_gem(yv, G), "masdar": nfc("اِسْتِ" + f + "ْ" + a + "َا" + l),
                    **P(G, "سْتَ" + f + "َ" + a + "ّ"), "note": "مُضَاعَفٌ: الْجَزْمُ بِالْفَتْحِ."}
        v, core = "اِسْتَ" + f + "ْ" + a + "َ" + l, "سْتَ" + f + "ْ" + a + "ِ" + l
        rXs = asm(v, core, "اِ" + core, {"wazn": nfc("اِسْتَفْعَلَ يَسْتَفْعِلُ"), "masdar": nfc("اِسْتِ" + f + "ْ" + a + "َا" + l), **P(core, "سْتَ" + f + "ْ" + a + "َ" + l)})
        return mithal_weak_head(rXs) if f in ("و", "ي") else rXs


__all__ = ["AugmentedConjugator", "KEPT", "SOUND_HOLLOW_IV", "SOUND_HOLLOW_VIII", "ifta", "mithal_weak_head"]
