#!/usr/bin/env python3
"""v365-A (alf365) — APPEND the chapters built from src_bina.txt to content/samples/shudhur-al-dhahab, touching nothing that exists.
    python3 tools/authoring/shudhur/merge_bina.py <built-pkg-dir> <chapter n> [<n> …]
The built package comes from engine_author.js (src_bina.txt) + pkg_from_engine.py with lex.json+lex_bina.json, trans_bina.json, fixes_bina.json.
Chapters 1–7, every existing glossary entry and every existing paradigm are kept byte-for-byte; only NEW keys / verbs / chapters are added."""
import json, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
PKG = os.path.join(ROOT, "content/samples/shudhur-al-dhahab")
TITLES = {8: {"en": "Bināʾ: built on sukūn or what stands in for it", "tr": "Binâ: sükûn veya onun yerine geçen üzere mebnî"},
          9: {"en": "Built on fatḥa", "tr": "Fetha üzere mebnî"},
          10: {"en": "The noun of «lā» that denies the genus", "tr": "Cinsi nefyeden «lâ»nın ismi"},
          11: {"en": "Built on kasra", "tr": "Kesre üzere mebnî"},
          12: {"en": "Built on ḍamma", "tr": "Damme üzere mebnî"},
          13: {"en": "The single definite vocative (built on ḍamma or what stands in for it)", "tr": "Müfred marife münâdâ (damme veya onun yerine geçen üzere mebnî)"},
          14: {"en": "No one ending holds: the particles and the nouns not fully declinable", "tr": "Belli bir sonun sabit olmadığı: harfler ve mütemekkin olmayan isimler"},
          15: {"en": "The indefinite noun", "tr": "Nekre"},
          16: {"en": "The definite noun: the pronoun", "tr": "Marife: zamir"},
          17: {"en": "The proper name", "tr": "Alem"},
          18: {"en": "The demonstrative", "tr": "İşaret ismi"},
          19: {"en": "The relative", "tr": "Mevsûl"},
          # (v368-Sh) chapters 20+: the received file's bābs 20–50, then the web-only end of the matn
          20: {"en": "The noun with «al»", "tr": "«El» takılı isim"},
          21: {"en": "The noun annexed to a definite", "tr": "Marifeye muzâf olan isim"},
          22: {"en": "The nouns in rafʿ: the doer", "tr": "Merfûlar: fâil"},
          23: {"en": "The deputy doer", "tr": "Nâib-i fâil"},
          24: {"en": "The mubtadaʾ", "tr": "Mübtedâ"},
          25: {"en": "The khabar of the mubtadaʾ", "tr": "Mübtedânın haberi"},
          26: {"en": "The noun of «kāna» and its sisters", "tr": "«Kâne» ve kardeşlerinin ismi"},
          27: {"en": "The noun of the verbs of nearness", "tr": "Mukârebe fiillerinin ismi"},
          28: {"en": "The noun of the particles that work like «laysa»", "tr": "«Leyse» gibi amel eden harflerin ismi"},
          29: {"en": "The khabar of «inna» and its sisters", "tr": "«İnne» ve kardeşlerinin haberi"},
          30: {"en": "The khabar of the «lā» that denies the genus", "tr": "Cinsi nefyeden «lâ»nın haberi"},
          31: {"en": "The present verb with no particle of naṣb or jazm before it", "tr": "Kendisinden önce nâsıb ve câzim bulunmayan muzâri"},
          32: {"en": "The nouns in naṣb: the object", "tr": "Mansûbât: mef'ûlün bih"},
          33: {"en": "The vocative, the specified noun, and warning and urging", "tr": "Münâdâ, ihtisâs, tahzîr ve iğrâ"},
          34: {"en": "The absolute object", "tr": "Mef'ûl-i mutlak"},
          35: {"en": "The object of purpose", "tr": "Mef'ûlün leh"},
          36: {"en": "The object of time and place", "tr": "Mef'ûlün fîh"},
          37: {"en": "The object of accompaniment", "tr": "Mef'ûlün maah"},
          38: {"en": "What is likened to the object", "tr": "Mef'ûlün bihe benzetilen"},
          39: {"en": "The ḥāl", "tr": "Hâl"},
          40: {"en": "The tamyīz", "tr": "Temyiz"},
          41: {"en": "The excepted noun", "tr": "Müstesnâ"},
          42: {"en": "The khabar of «kāna», of «kāda», and of what is treated like «laysa»", "tr": "«Kâne»nin, «kâde»nin ve «leyse»ye hamledilenlerin haberi"},
          43: {"en": "The noun of «inna» and its sisters: with «mā», and lightened", "tr": "«İnne» ve kardeşlerinin ismi: «mâ» ile ve tahfîf hâlinde"},
          44: {"en": "The noun of the genus-denying «lā», in naṣb", "tr": "Cinsi nefyeden «lâ»nın mansûb ismi"},
          45: {"en": "The present verb after a particle of naṣb", "tr": "Nâsıbdan sonra gelen muzâri"},
          46: {"en": "The nouns in jarr: by a particle", "tr": "Mecrûrât: harf ile mecrûr"},
          47: {"en": "In jarr by annexation", "tr": "İzâfetle mecrûr"},
          48: {"en": "In jarr by neighbourhood", "tr": "Mücâveretle mecrûr"},
          49: {"en": "The verbs in jazm: the particles, the condition and the answer", "tr": "Meczûmât: câzimler, şart ve cevap"},
          50: {"en": "Dropping the condition and the answer", "tr": "Şartın ve cevabın hazfi"},
          51: {"en": "The work of the verb: intransitive, and transitive to one object", "tr": "Fiilin ameli: lâzım ve tek mef'ûle müteaddî"},
          52: {"en": "Transitive to two and to three objects", "tr": "İki ve üç mef'ûle müteaddî"},
          53: {"en": "Dropping an object; «saying» treated as «supposing»", "tr": "Mef'ûlün hazfi; kavlin zan yerine kullanılması"},
          54: {"en": "The nouns that work as the verb does: the maṣdar", "tr": "Fiil gibi amel eden isimler: masdar"},
          55: {"en": "The active participle, the intensive forms and the passive participle", "tr": "İsm-i fâil, mübâlağa sîgaları ve ism-i mef'ûl"},
          56: {"en": "The adjective likened to the participle", "tr": "Sıfat-ı müşebbehe"},
          57: {"en": "The verbal noun (ism al-fiʿl)", "tr": "İsm-i fiil"},
          58: {"en": "The adverb and the jarr-phrase that lean on something; the noun of the maṣdar", "tr": "Mu'temid zarf ve câr-mecrûr; ism-i masdar"},
          59: {"en": "The elative, and the verbs of wonder", "tr": "İsm-i tafdîl ve taaccüb fiilleri"},
          60: {"en": "Tanāzuʿ: two governors contending for one word", "tr": "Tenâzu"},
          61: {"en": "Ishtighāl: the verb busied with a pronoun", "tr": "İştigâl"},
          62: {"en": "The followers: the emphasis (tawkīd)", "tr": "Tevâbi: te'kîd"},
          63: {"en": "The adjective (naʿt)", "tr": "Na't"},
          64: {"en": "The explanatory apposition (ʿaṭf al-bayān)", "tr": "Atf-ı beyân"},
          65: {"en": "The substitute (badal)", "tr": "Bedel"},
          66: {"en": "Conjunction (ʿaṭf al-nasaq)", "tr": "Atf-ı nesak"},
          67: {"en": "Section: what follows a vocative", "tr": "Fasıl: münâdânın tâbii"},
          68: {"en": "What bars a noun from tanwīn (the diptotes)", "tr": "Gayr-i munsarif sebepleri"},
          69: {"en": "The numerals", "tr": "Aded"}}   # (v366-Sh, agent 5) chapters 15+ from src_bina.txt ## 15+ (engine pass: scratch eng2.json)   # (v366-Sh) chapter 12   # (alf365, agent 3) chapter 9
src, ns = sys.argv[1], [int(x) for x in sys.argv[2:]]
J = lambda p: json.load(open(p, encoding="utf-8"))
def W(p, d): open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
man, bman = J(f"{PKG}/manifest.json"), J(f"{src}/manifest.json")
have = {c["n"] for c in man["chapters"]}
for n in ns:
    if n in have: print("chapter", n, "already in the package — left"); continue
    assert n == max(have) + 1, f"chapter {n} would leave a gap"
    c = next(c for c in bman["chapters"] if c["n"] == n); c = {"n": n, "title": {"ar": c["title"]["ar"], **TITLES[n]}}
    man["chapters"].append(c); have.add(n)
    os.system(f"cp {src}/chapters/{n}.json {PKG}/chapters/{n}.json")
    # (v366-Sh) segfix_bina.json: a token whose segments the builder wrote with the particle's key while the authored key differs
    #           (its particle path ignores a fix's segments) — {"<n>:<sId>:<i>": [segments]}; applied to the NEW chapter only
    SF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "segfix_bina.json")
    SF = {k: v for k, v in (J(SF).items() if os.path.exists(SF) else []) if k.startswith(f"{n}:")}
    if SF:
        C = J(f"{PKG}/chapters/{n}.json")
        for s_ in C["sentences"]:
            for i_, t_ in enumerate(s_["tokens"]):
                w_ = f"{n}:{s_['id']}:{i_}"
                if w_ in SF and isinstance(SF[w_], dict):   # (v366-Sh, agent 5) {"pos"?: …, "segments"?: […]} — the builder keeps the engine's part of speech on a re-keyed word
                    if "pos" in SF[w_]: t_["pos"] = SF[w_]["pos"]
                    if "lex" in SF[w_]: t_["lex"] = SF[w_]["lex"]   # a key the builder's quoted-word path would not take (19:s2:23 «مَنْ» the interrogative)
                    if "segments" in SF[w_]: assert "".join(x["form"] for x in SF[w_]["segments"]) == t_["surface"]["full"], w_; t_["segments"] = SF[w_]["segments"]
                elif w_ in SF: assert "".join(x["form"] for x in SF[w_]) == t_["surface"]["full"], w_; t_["segments"] = SF[w_]
        W(f"{PKG}/chapters/{n}.json", C)
W(f"{PKG}/manifest.json", man)
g, bg = J(f"{PKG}/glossary.json"), J(f"{src}/glossary.json")
used = {t.get("lex") for n in ns for s in J(f"{PKG}/chapters/{n}.json")["sentences"] for t in s["tokens"]}
used |= {sg.get("lex") for n in ns for s in J(f"{PKG}/chapters/{n}.json")["sentences"] for t in s["tokens"] for sg in (t.get("segments") or [])}   # (v372-OPS) a segment's key too: segfix_bina set pron-2fs on 14:s2:9 and the glossary never got it
add = [k for k in bg["entries"] if k not in g["entries"] and k in used]
GL = J(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gloss_bina.json")) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gloss_bina.json")) else {}
for k in add: g["entries"][k] = dict(bg["entries"][k], **GL.get(k, {}))
# (v366-Sh, agent 5) a key set by segfix_bina's "lex" and absent from the built glossary: the shelf's entry (the first package that owns it, as the builder does)
import glob as _glob
for k in sorted(x for x in used if x and x not in g["entries"]):
    for f_ in sorted(_glob.glob(os.path.join(ROOT, "content/samples/*/glossary.json"))):
        e_ = J(f_)["entries"].get(k)
        if e_: g["entries"][k] = dict(e_, **GL.get(k, {})); add.append(k); break   # (alf365, agent 3) a NEW entry whose shelf gloss names another story's sense («man; (here) sons») takes the kit's plain gloss
    else:   # (v368-Sh) a key no package owns yet, set by segfix_bina's "lex" (a NEW particle: the builder's particle path keeps the engine's key): the kit's own lexicon entry
        e_ = next((v_ for v_ in J(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lex_bina.json")).values() if isinstance(v_, dict) and v_.get("key") == k), None)
        if e_: g["entries"][k] = dict({x_: y_ for x_, y_ in e_.items() if x_ != "key"}, **GL.get(k, {})); add.append(k)
for k in add:   # (v368-Sh) gloss_bina {"root": ""}: the entry carries NO root field (a verb whose root in the reader's root index would turn an ishtiqāq probe of another book — «qala-nap», chapter 36)
    if "root" in g["entries"][k] and not g["entries"][k]["root"]: del g["entries"][k]["root"]
W(f"{PKG}/glossary.json", g)
m, bm = J(f"{PKG}/morphology.json"), J(f"{src}/morphology.json")
addv = [k for k in bm["verbs"] if k not in m["verbs"] and k in used]
for k in addv: m["verbs"][k] = bm["verbs"][k]
W(f"{PKG}/morphology.json", m)
print("glossary +", add, "| paradigms +", addv)
# (v372-OPS) the derived layers of what was appended, by the validator's own rules (bare = strip_diacritics(full); a segment
# without a form takes its segfix_bina chain) — tools/authoring/shudhur/fix_derived372.py; existing chapters are not touched
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import fix_derived372
for line in fix_derived372.fix([n for n in ns]): print("derived:", line)
