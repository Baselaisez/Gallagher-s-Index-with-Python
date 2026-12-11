"""(v365 merge, 2026-11-30) Paradigms for the seven verbs chapters 9–11 of Shudhūr (alf365) brought to the glossary without a
taṣrīf table (the smoke check «every verb in every glossary owns a paradigm» found them): built by the project's sarf generator,
APPENDED to content/samples/shudhur-al-dhahab/morphology.json as NEW keys only — every existing paradigm is kept byte-for-byte
(the v365-A check pins the first 53 by hash). Our tables, pending review like the rest of the package.
usage: python3 tools/authoring/shudhur/sarf_bina.py   (run from arabic-app; re-runnable: it owns exactly these keys — seven, + damma-vowel since v366-Sh)"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path("tools/authoring").resolve()))
import sarf_gen as g
from sarf_gen import sound1, derived, derived_hollow, derived_naqis, B3, B4, B5, B7, B10, W3, W5, W7, W10
W4 = "أَفْعَلَ يُفْعِلُ"
V = {}
V["tarabbasa"] = derived(B5, W5, "َ", "تَرَبَّص", "تَرَبَّص", "تَرَبَّص", "تَرَبُّص", "مُتَرَبِّص", "مُتَرَبَّص", "تُرُبِّصَ", "يُتَرَبَّصُ",
                     "تَرَبَّصَ بِهِ يَتَرَبَّصُ تَرَبُّصًا: انْتَظَرَ بِهِ — بَابُ التَّفَعُّلِ، صَحِيحٌ سَالِمٌ؛ يُبْنَى لِلْمَجْهُولِ مَعَ الْجَارِّ: تُرُبِّصَ بِهِ.")
V["ataba"] = derived(B3, W3, "ُ", "عَاتَب", "عَاتِب", "عَاتِب", "مُعَاتَبَة (عِتَاب)", "مُعَاتِب", "مُعَاتَب", "عُوتِبَ", "يُعَاتَبُ",
                     "عَاتَبَهُ يُعَاتِبُهُ مُعَاتَبَةً وَعِتَابًا: لَامَهُ لَوْمَ الْمُدِلِّ — بَابُ الْمُفَاعَلَةِ.")
V["istasba"] = derived_naqis(B10 + " — نَاقِصٌ", W10, "َ", "اِسْتَصْبَ", "سْتَصْب", "i", "اِسْتَصْب", "اِسْتِصْبَاء", "مُسْتَصْبٍ", "مُسْتَصْبًى", "اُسْتُصْبِيَ", "يُسْتَصْبَى",
                     "اسْتَصْبَى يَسْتَصْبِي: دَعَا إِلَى الصِّبَا — نَاقِصٌ مِنْ بَابِ الِاسْتِفْعَالِ، لَامُهُ وَاوٌ (ص ب و) قُلِبَتْ يَاءً؛ يَسْتَصْبِينَ لِجَمَاعَةِ النِّسْوَةِ.")
V["nabadha"] = sound1("daraba", "نَبَذ", "نْبِذ", "اِنْبِذ", "نَبْذ", "نَابِذ", "مَنْبُوذ", "نُبِذَ", "يُنْبَذُ",
                     "نَبَذَهُ يَنْبِذُهُ نَبْذًا: طَرَحَهُ وَأَلْقَاهُ.")
V["sajana"] = sound1("nasara", "سَجَن", "سْجُن", "اُسْجُن", "سَجْن", "سَاجِن", "مَسْجُون", "سُجِنَ", "يُسْجَنُ",
                     "سَجَنَهُ يَسْجُنُهُ سَجْنًا: حَبَسَهُ.")
V["ajaza-permit"] = derived_hollow(B4 + " — أَجْوَفُ", W4, "ُ", "أَجَاز", "أَجَز", "جِيز", "جِز", "أَجِيز", "أَجِز", "إِجَازَة", "مُجِيز", "مُجَاز", "أُجِيزَ", "يُجَازُ",
                     "أَجَازَ الشَّيْءَ يُجِيزُهُ إِجَازَةً: جَعَلَهُ جَائِزًا — أَجْوَفُ مِنَ الْإِفْعَالِ: يُجِيزُ ← لَمْ يُجِزْ.")
V["inqasa"] = derived_hollow(B7 + " — أَجْوَفُ", W7, "َ", "اِنْقَاس", "اِنْقَس", "نْقَاس", "نْقَس", "اِنْقَاس", "اِنْقَس", "اِنْقِيَاس", "مُنْقَاس", None, None, None,
                     "انْقَاسَ يَنْقَاسُ انْقِيَاسًا: جَرَى عَلَى الْقِيَاسِ — أَجْوَفُ مِنْ بَابِ الِانْفِعَالِ، لَازِمٌ.")
# (v366-Sh) chapter 12: ضَمَّ in «فِيمَنْ ضَمَّ» = to give the ḍamma — a new key (the shelf's damma-verb is «to gather in»); the same verb, so the
#           generator's own table of ضَمَّ يَضُمُّ (SAMTI["damma-verb"], sense-free) under the new key
V["damma-vowel"] = g.SAMTI["damma-verb"]
# (v366-Sh, agent 5) chapter 16: أَوْجَسَ in «فَأَوْجَسَ فِي نَفْسِهِ خِيفَةً مُوسَى» — Form IV, mithāl wāwī (يُوجِسُ، إِيجَاسٌ: the wāw after a kasra turns yāʾ)
V["awjasa"] = derived(B4 + " — مِثَالٌ وَاوِيٌّ", W4, "ُ", "أَوْجَس", "وجِس", "أَوْجِس", "إِيجَاس", "مُوجِس", "مُوجَس", "أُوجِسَ", "يُوجَسُ",
                     "أَوْجَسَ فِي نَفْسِهِ خِيفَةً يُوجِسُ إِيجَاسًا: أَضْمَرَهَا وَأَحَسَّ بِهَا — مِنَ الْإِفْعَالِ، مِثَالٌ وَاوِيٌّ: تَسْكُنُ وَاوُهُ بَعْدَ ضَمَّةٍ فِي الْمُضَارِعِ، وَتُقْلَبُ يَاءً فِي الْمَصْدَرِ بَعْدَ كَسْرَةٍ.")
# (v366-Sh, agent 5) chapter 19: «مَا افْتَقَرَ إِلَى الْوَصْلِ» — a new key for the sense «to need» (the shelf's iftaqara is «to become poor»); the same verb,
#           so al-Kāfiya's own table of اِفْتَقَرَ يَفْتَقِرُ under the new key
V["iftaqara-need"] = json.loads(pathlib.Path("content/samples/al-kafiya/morphology.json").read_text(encoding="utf-8"))["verbs"]["iftaqara"]
# (v368-Sh) chapters 20+: sarf_extra.json beside this script — {"<key>": {a whole paradigm}} or {"<key>": {"copy": ["<package>", "<key>"], "note": "…"}}
#           (the same verb under a new key for another sense: the shelf's own table, with this sense's note)
_X = pathlib.Path("tools/authoring/shudhur/sarf_extra.json")
if _X.exists():
    for _k, _e in json.loads(_X.read_text(encoding="utf-8")).items():
        if "copy" in _e:
            _t = dict(json.loads(pathlib.Path(f"content/samples/{_e['copy'][0]}/morphology.json").read_text(encoding="utf-8"))["verbs"][_e["copy"][1]])
            if _e.get("map"):   # (v368-Sh) another verb of the very same shape: the model's table with its radicals exchanged letter for letter (ذَلَّ from حَلَّ, شَحَا from دَعَا)
                _tb = str.maketrans({a_: b_ for a_, b_ in _e["map"]}); _tr = lambda x_: x_.translate(_tb) if isinstance(x_, str) else [y_.translate(_tb) for y_ in x_] if isinstance(x_, list) else x_
                _t = {k_: (_tr(v_) if k_ not in ("bab", "wazn", "note") else v_) for k_, v_ in _t.items()}; _t.pop("note", None); _t.update(_e.get("set", {}))
            if _e.get("note"): _t["note"] = _e["note"]
            V[_k] = _t
        elif "gen" in _e: V[_k] = getattr(g, _e["gen"][0])(*[getattr(g, _a[1:]) if isinstance(_a, str) and _a.startswith("@") else _a for _a in _e["gen"][1:]])   # "@B5" = the generator's own constant
        else: V[_k] = _e
P = pathlib.Path("content/samples/shudhur-al-dhahab/morphology.json")
m = json.loads(P.read_text(encoding="utf-8")); add = list(V)   # the seven keys are this script's own (none existed before it); re-running rewrites them in place
for k in add: m["verbs"][k] = g.nfc(V[k])
P.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("paradigms +", len(add), add)
