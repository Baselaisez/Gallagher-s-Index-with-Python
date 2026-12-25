"""Form I — the bare triliteral through its six bābs, class by class (v371-P, round 2): the twin of ``sarfDerive0``'s ``form === "I"`` half.

Each class's branch cites the book line the page's comment cites:
* sound — the six bābs (ʿIzzī L12–L16; Marāḥ L63); bāb فَعُلَ is intransitive, no ism mafʿūl (ʿIzzī L44, Marāḥ L408–L410: SJ_LAZIM5);
* doubled — «الْجَزْمُ بِالْفَتْحِ، وَيَجُوزُ الْفَكُّ»; the broken stem keeps the bāb's vowel (لَجِجْتُ); bābs 1, 2, 4, 5 only (wave 197:
  «وَلَا يَجِيءُ مِنْ فَعُلَ يَفْعُلُ إِلَّا قَلِيلًا: حَبَّ يَحُبُّ»); the doubled mithāl only in bāb سَمِعَ (وَدَّ يَوَدُّ);
* hollow — naql then qalb or ḥadhf (قَالَ يَقُولُ، بَاعَ يَبِيعُ، خَافَ يَخَافُ); the wāw hollow of فَعُلَ (طَالَ يَطُولُ: ʿIzzī L180); the defects and
  colours stay sound (SOUND_HOLLOW: عَوِرَ، حَوِلَ … «أَفْعَالُ الْعُيُوبِ وَالْأَلْوَانِ لَا تُعَلُّ»);
* defective — five bābs (ʿIzzī L312 «وَنَأَى يَنْأَى كَرَعَى يَرْعَى»; L226 سَرُوَ); a yāʾ root has no bāb فَعُلَ and none is recited on كَسْرَتَيْنِ;
* mithāl — the yāʾ stands in every state (ʿIzzī L173), the wāw before a ḍamma (L167 وَجُهَ يَوْجُهُ اُوجُهْ), falls before a kasra (يَعِدُ) and
  in the recited bāb-4 droppers (وَسِعَ يَسَعُ، وَطِئَ يَطَأُ، وَلِغَ يَلَغُ), stands in bāb سَمِعَ (وَجِلَ يَوْجَلُ اِيجَلْ).
"""

from __future__ import annotations

import re
from typing import Any, Dict, Mapping, Optional

from ..bab import BAB_VOWELS, nfc
from .cells import DAMMA, Endings
from .classify import RootClass

E = Endings
Paradigm = Dict[str, Any]

#: ʿIzzī L44 / Marāḥ L408–L410 — the page's ``SJ_LAZIM5``
LAZIM5: Mapping[str, Any] = {"fail": None, "maful": None,
                             "note": "بَابُ فَعُلَ لَازِمٌ: لَا اسْمَ مَفْعُولٍ لَهُ، وَوَصْفُهُ صِفَةٌ مُشَبَّهَةٌ سَمَاعِيَّةٌ (حَسَنٌ، كَرِيمٌ، شَرِيفٌ) لَا تُبْنَى بِقَاعِدَةٍ."}
#: the defects and colours that refuse the iʿlāl in bāb سَمِعَ — the page's ``SOUND_HOLLOW`` (the maṣdar named in the note)
SOUND_HOLLOW: Mapping[str, str] = {"عور": "الْعَوَر", "حول": "الْحَوَل", "صيد": "الصَّيَد", "غيد": "الْغَيَد", "هيف": "الْهَيَف", "حور": "الْحَوَر"}
#: wave 32q — the recited bāb-4 mithāl that drop their wāw
_DROPPERS4 = re.compile("^(وسع|وطئ|وطء|ولغ|وجع|وسق)$")


def no(reason: str) -> Paradigm:
    return {"ok": False, "reason": reason}


def sound_hollow_note(key: str) -> Optional[str]:
    e = SOUND_HOLLOW.get(key)
    if not e:
        return None
    return f"أَفْعَالُ الْعُيُوبِ وَالْأَلْوَانِ لَا تُعَلُّ: {e} مَصْدَرٌ صَحِيحٌ، وَاسْمُ الْفَاعِلِ عَلَى أَفْعَلَ لَا عَلَى فَاعِلٍ."


class FormIConjugator:
    """``derive(cls, bab)`` → the page-shaped paradigm of Form I, or ``{"ok": False, "reason": …}``."""

    def derive(self, cls: RootClass, bab: int) -> Paradigm:
        f, a, l = cls.rs
        t = cls.type
        glide = a if t == "ajwaf" else ("ي" if l == "ى" else l) if t == "naqis" else None
        v1, v2 = BAB_VOWELS.get(bab) or BAB_VOWELS[1]
        lazim5 = dict(LAZIM5)

        if t == "sound":
            v, core = f + "َ" + a + v1 + l, f + "ْ" + a + v2 + l
            A = E.wasl(v2) + core
            return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ"), "mazi": E.mazi14(v), "mudari": E.mudari14("َ", core), "amr": E.amr(A),
                    **E.gov("َ", core), **(lazim5 if bab == 5 else {"fail": nfc(f + "َا" + a + "ِ" + l), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l)})}
        if t == "mithal" and a == l:
            if bab != 4:
                return no("gem-mithal-bab")
            G, S = f + v2 + a + "ّ", f + "ْ" + a + v2 + l
            return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ — مُضَاعَفٌ مِثَالٌ"), "mazi": E.mazi14(f + "َ" + a + "ّ", f + "َ" + a + v1 + l),
                    "mudari": E.mudari14("َ", G, S),
                    "amr": [nfc(E.idgham(s)) for s in (G + "َ", G + "َا", G + "ُوا", G + "ِي", G + "َا", "اِي" + a + v2 + l + "ْنَ")],
                    **E.gov_gem("َ", G), "fail": nfc(f + "َا" + a + "ّ"), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l),
                    "note": "مُضَاعَفٌ مِثَالٌ: تَثْبُتُ الْوَاوُ فِي بَابِ سَمِعَ، وَالْجَزْمُ بِالْفَتْحِ، وَيَجُوزُ الْفَكُّ."}
        if t == "gem":
            if bab not in (1, 2, 4, 5):
                return no("gem-bab")
            G, S = f + v2 + a + "ّ", f + "ْ" + a + v2 + l
            return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ — مُضَاعَفٌ"), "mazi": E.mazi14(f + "َ" + a + "ّ", f + "َ" + a + v1 + l),
                    "mudari": E.mudari14("َ", G, S),
                    "amr": [nfc(E.idgham(s)) for s in (G + "َ", G + "َا", G + "ُوا", G + "ِي", G + "َا", E.wasl(v2) + S + "ْنَ")],
                    **E.gov_gem("َ", G), "fail": nfc(f + "َا" + a + "ّ"), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l),
                    "note": "مُضَاعَفٌ: الْجَزْمُ بِالْفَتْحِ، وَيَجُوزُ الْفَكُّ."}
        if t == "ajwaf":
            sh_key = "".join(cls.rs).replace("ى", "ي")
            if bab == 4 and sh_key in SOUND_HOLLOW:
                v, core = f + "َ" + a + "ِ" + l, f + "ْ" + a + "َ" + l
                return {"ok": True, "wazn": nfc("فَعِلَ يَفْعَلُ — أَجْوَفُ لَا يُعَلُّ"), "mazi": E.mazi14(v), "mudari": E.mudari14("َ", core),
                        "amr": E.amr("اِ" + core), **E.gov("َ", core), "fail": nfc("أَ" + f + "ْ" + a + "َ" + l), "maful": None,
                        "masdar": nfc(f + "َ" + a + "َ" + l), "note": sound_hollow_note(sh_key)}
            if bab in (1, 5) and glide != "و":
                return no("bab-glide")
            if bab == 2 and glide != "ي":
                return no("bab-glide")
            if bab not in (1, 2, 4, 5):
                return no("ajwaf-bab")
            b1 = bab in (1, 5)
            sv = "ُ" if b1 else "ِ"
            mid = "ُو" if b1 else "ِي" if bab == 2 else "َا"
            L, S = f + mid + l, f + ("َ" if bab == 4 else sv) + l
            return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ — أَجْوَفُ"), "mazi": E.mazi14(f + "َا" + l, f + ("ِ" if bab == 4 else sv) + l),
                    "mudari": E.mudari14("َ", L, S), "amr": E.amr(L, S), **E.gov("َ", L, S),
                    **(lazim5 if bab == 5 else {"fail": nfc(f + "َائِ" + l), "maful": nfc("مَ" + f + "ُو" + l if glide == "و" else "مَ" + f + "ِي" + l)})}
        if t == "naqis":
            if bab == 1 and glide != "و":
                return no("bab-glide")
            if bab == 2 and glide != "ي":
                return no("bab-glide")
            if bab == 5 and glide != "و":
                return no("bab-glide")
            if bab == 6:
                return no("naqis-bab")
            b, bb = f + "َ" + a, f + "ْ" + a
            typ = "u" if bab in (1, 5) else "i" if bab == 2 else "a"
            bu = f + "َ" + a + "ُ"
            if bab == 4:
                mazi = E.mazi_kasra(f + "َ" + a + "ِ", f + "َ" + a + "ُوا")
            elif bab == 5:
                mazi = [nfc(x) for x in (bu + "وَ", bu + "وَا", bu + "وا", bu + "وَتْ", bu + "وَتَا", bu + "ونَ", bu + "وتَ", bu + "وتُمَا",
                                         bu + "وتُمْ", bu + "وتِ", bu + "وتُمَا", bu + "وتُنَّ", bu + "وتُ", bu + "ونَا")]
            else:
                mazi = E.mazi_naqis(b + "َ", glide)
            maful_w = (glide == "و") if bab == 3 else (typ == "u")
            return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ — نَاقِصٌ"), "mazi": mazi, "mudari": E.mudari_naqis("َ", bb, typ),
                    "amr": E.amr_naqis(E.wasl(DAMMA if typ == "u" else "ِ") + bb, typ), **E.gov_naqis("َ", bb, typ),
                    **(lazim5 if bab == 5 else {"fail": nfc(f + "َا" + a + "ٍ"), "maful": nfc("مَ" + bb + "ُوّ" if maful_w else "مَ" + bb + "ِيّ")})}
        if t == "mithal":
            if f == "ي" or bab in (1, 5):
                v, core, w = f + "َ" + a + v1 + l, f + "ْ" + a + v2 + l, E.wasl(v2)
                head = "اُو" if w == "اُ" else "اِي"
                note = (("مِثَالٌ يَائِيٌّ: تَثْبُتُ الْيَاءُ عَلَى كُلِّ حَالٍ (يَسَرَ يَيْسِرُ)؛ وَفِي الْأَمْرِ تَسْكُنُ بَعْدَ هَمْزَةِ الْوَصْلِ: "
                         + ("اُيْ ← اُو لِانْضِمَامِ مَا قَبْلَهَا." if w == "اُ" else "اِيْ ← اِي."))
                        if f == "ي" else "مِثَالٌ وَاوِيٌّ: تَثْبُتُ الْوَاوُ فِي يَفْعُلُ بِالضَّمِّ (وَجُهَ يَوْجُهُ)، وَالْأَمْرُ: اُوجُهْ.") + (" " + LAZIM5["note"] if bab == 5 else "")
                return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَفْع{v2}لُ — مِثَالٌ"), "mazi": E.mazi14(v), "mudari": E.mudari14("َ", core),
                        "amr": E.amr(head + a + v2 + l), **E.gov("َ", core),
                        **(lazim5 if bab == 5 else {"fail": nfc(f + "َا" + a + "ِ" + l), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l)}), "note": note}
            if bab not in (2, 3, 4, 6):
                return no("mithal-bab")
            key = re.sub("ء$", "ء", re.sub("[أإآ]", "ء", "".join(cls.rs)))
            drops = bab != 4 or bool(_DROPPERS4.match(key))
            v = f + "َ" + a + v1 + l
            if drops:
                core = a + v2 + l
                return {"ok": True, "wazn": nfc(f"فَع{v1}لَ يَع{v2}لُ — مِثَالٌ تُحْذَفُ وَاوُهُ"), "mazi": E.mazi14(v), "mudari": E.mudari14("َ", core),
                        "amr": E.amr(core), **E.gov("َ", core), "fail": nfc(f + "َا" + a + "ِ" + l), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l),
                        "note": "مِثَالٌ وَاوِيٌّ: تَسْقُطُ الْوَاوُ فِي الْمُضَارِعِ وَالْأَمْرِ."}
            core = f + "ْ" + a + "َ" + l
            return {"ok": True, "wazn": nfc("فَعِلَ يَفْعَلُ — مِثَالٌ"), "mazi": E.mazi14(v), "mudari": E.mudari14("َ", core),
                    "amr": E.amr("اِي" + a + "َ" + l), **E.gov("َ", core), "fail": nfc(f + "َا" + a + "ِ" + l), "maful": nfc("مَ" + f + "ْ" + a + "ُو" + l),
                    "note": "مِثَالٌ يَبْقَى وَاوُهُ فِي الْمُضَارِعِ؛ وَفِي الْأَمْرِ اِوْ ← اِي."}
        return no("class")


__all__ = ["FormIConjugator", "LAZIM5", "SOUND_HOLLOW", "no", "sound_hollow_note"]
