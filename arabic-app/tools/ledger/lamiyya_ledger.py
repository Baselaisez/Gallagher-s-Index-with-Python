#!/usr/bin/env python3
"""v371-S — the ledger of Ibn Mālik's Lāmiyyat al-Afʿāl with Baḥraq's «فتح الأقفال وحل الإشكال» (al-Sharḥ al-Kabīr, Shamela 133416,
ed. Muṣṭafā al-Naḥḥās, Kuwait 1993 — the Shamela e-text; its rights to be checked by the owner) → content/rules/coverage_lamiyya.json
and research/book-coverage-2026-12-10.lamiyya.md.

    python3 tools/ledger/lamiyya_ledger.py            # prove in the page first (node tools/ledger/lamiyya_prove.js), then write
    python3 tools/ledger/lamiyya_ledger.py --no-prove # reuse tools/ledger/.lamiyya-proof-cache.json

One entry per ANCHOR of the matn (tools/ledger/lamiyya_common.py: a verse or hemistich the commentary quotes, in book order, cut by script):
the verse verbatim, its page (printed = the print's own number, «ترقيم الكتاب موافق للمطبوع»), its bāb, whether it is Ibn Mālik's (matn) or
the commentator's own line (nazm), and the RULING — the commentary's first sentence after it, verbatim. Status, in this order:
  not-automatable — the khuṭba / khātima, or a ruling the letters cannot decide (a meaning, a dialect, a sound shade) — the reason is ours;
  ⚠               — a probe of the book's own example gets something else from an engine or from the shelf (`got` kept): for the hoca;
  applied         — a probe passes (the shelf's own bāb, a sarfDerive cell, IsmEngine's noun of place, MaqsudEngine's recitation, or one
                    of the Lāmiyya's own rules v371-S added to the engines — those are marked `rule: "v371"`);
  open            — no probe, or every probe silent (the shelf does not recite the root).
The probes are hand data (tools/ledger/lamiyya_probes.json, our vowels, never shown); the reasons below are ours; nothing else is typed."""
import json, os, re, subprocess, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lamiyya_common as C
ROOT = C.ROOT
OUT = os.path.join(ROOT, "content/rules/coverage_lamiyya.json")
MD = os.path.join(ROOT, "research/book-coverage-2026-12-10.lamiyya.md")
CACHE = os.path.join(HERE, ".lamiyya-proof-cache.json")
PROBES = os.path.join(HERE, "lamiyya_probes.json")
NEW = {"q", "ms", "mf"}   # probe kinds that run a rule v371-S added (Lamiyya371) — and cells of the R4 passive
R4 = {"lam:L776", "lam:L790"}
NA = {   # (ours) why the letters cannot decide the ruling
    "lam:L263": "a report of rarity (the doubled transitive with kasr, the lāzim with ḍamm) — what is heard is the shelf's, not a rule's",
    "lam:L416": "the mughālaba (فَاعَلَنِي فَفَعَلْتُهُ أَفْعُلُهُ) — the MEANING decides; Lamiyya371.qiyas names it in `unless`",
    "lam:L417": "the mughālaba — the MEANING decides; Lamiyya371.qiyas names it in `unless`",
    "lam:L747": "a dialect (the kasra of the muḍāriʿ's letter, taltala) — the engines build the standard form",
    "lam:L821": "ishmām — a sound shade the letters do not write",
    "lam:L975": "the verb of a VOICE takes فُعَال / فَعِيل — the meaning decides; Lamiyya371.masdar names it in `unless`",
    "lam:L997": "the verb of an ILLNESS takes فُعَال — the meaning decides; named in `unless`",
    "lam:L1000": "the verb of FLIGHT takes فِعَال — the meaning decides; named in `unless`",
    "lam:L1005": "a CRAFT or an OFFICE takes فِعَالَة, a QUALITY فَعَالَة — the meaning decides; named in `unless`",
    "lam:L1058": "heard maṣdars (تَفْعَال of كَثْرَة, فِعِّيلَى) — samāʿ, not qiyās",
    "lam:L1059": "heard maṣdars (فِعِّيلَى, a substitute of تَفَاعُل) — samāʿ",
    "lam:L1060": "heard (فَعْلَلَة's فِعْلِيلَة, «مستغنيا لا لزوما») — samāʿ",
}
def discourse(a):
    return a["bab"] == "intro" or a["line"] >= 1212
def main():
    if "--no-prove" not in sys.argv:
        subprocess.run(["node", os.path.join(HERE, "lamiyya_prove.js")], check=True)
    R = json.load(open(CACHE, encoding="utf-8")); res = R["out"]
    P = json.load(open(PROBES, encoding="utf-8"))["probes"]
    A = C.anchors(); L = C.lines(); E = []
    assert set(P) <= {a["id"] for a in A}, set(P) - {a["id"] for a in A}
    for a in A:
        rule, rl = C.ruling(a, L)
        e = {"id": a["id"], "line": a["line"], "ar": a["ar"], "page": a["page"], "printed": a["printed"], "section": a["section"], "bab": a["bab"],
             "by": a["by"], "rule": rule, "rule_line": rl, "to": a["to"], "carried_by": []}
        pr = res.get(a["id"], [])
        for x in pr:
            c = {"probe": x["id"], "t": x["t"], "v": x["v"]}
            if x["t"] in NEW or (a["id"] in R4 and x["t"] == "cells" and re.search(r'^(بِيعَ|اُخْتِيرَ|اُنْقِيدَ|قُوتِلَ)$', x.get("w", ""))): c["rule"] = "v371"
            if x["v"] != "pass": c["got"] = x.get("got")
            e["carried_by"].append(c)
        V = [x["v"] for x in pr]
        if discourse(a): e["status"], e["why"] = "not-automatable", "the khuṭba or the khātima — praise, prayer, the poet's purpose: no ruling"; e["carried_by"] = []
        elif "contra" in V: e["status"] = "warn"
        elif "pass" in V: e["status"] = "applied"
        elif a["id"] in NA: e["status"], e["why"] = "not-automatable", NA[a["id"]]
        else: e["status"] = "open"
        if e["status"] == "applied" and all(c.get("rule") == "v371" for c in e["carried_by"] if c["v"] == "pass"): e["by_new_rule"] = True
        E.append(e)
    cnt = Counter(e["status"] for e in E)
    sh = R.get("shelf") or {}
    doc = {"book": "lamiyya", "title": "لَامِيَّةُ الْأَفْعَالِ — فَتْحُ الْأَقْفَالِ وَحَلُّ الْإِشْكَالِ (الشَّرْحُ الْكَبِيرُ)", "source": "research/sources/lamiyyat-al-afal-bahraq-src.txt",
           "edition": "Shamela 133416 — ed. Muṣṭafā al-Naḥḥās (Kuwait University, Faculty of Arts, 1414/1993); the Shamela e-text («ترقيم الكتاب موافق للمطبوع»). Rights: to be checked by the owner.",
           "generated_by": "tools/ledger/lamiyya_ledger.py", "tag": "s371", "review": "pending-scholarly-review",
           "counts": {"entries": len(E), **{k: cnt.get(k, 0) for k in ("applied", "warn", "open", "not-automatable")},
                      "applied_by_new_rule": sum(1 for e in E if e.get("by_new_rule")), "matn": sum(1 for e in E if e["by"] == "matn"), "nazm": sum(1 for e in E if e["by"] == "nazm"),
                      "probes": sum(len(v) for v in res.values()), "probes_pass": sum(1 for v in res.values() for x in v if x["v"] == "pass"),
                      "probes_silent": sum(1 for v in res.values() for x in v if x["v"] == "silent"), "probes_contra": sum(1 for v in res.values() for x in v if x["v"] == "contra")},
           "by_bab": {b: dict(Counter(e["status"] for e in E if e["bab"] == b)) for b, _ in C.BABS},
           "shelf": {"r1": {"n": sh.get("r1", {}).get("n"), "agree": sh.get("r1", {}).get("agree"), "contra": sh.get("r1", {}).get("contra", [])},
                     "r2": {"n": sh.get("r2", {}).get("n"), "agree": sh.get("r2", {}).get("agree")}},
           "entries": E}
    json.dump(doc, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md(doc, sh)
    print(OUT, json.dumps(doc["counts"], ensure_ascii=False))
def md(doc, sh):
    E = doc["entries"]; c = doc["counts"]
    O = ["# Book coverage — Lāmiyyat al-Afʿāl with Baḥraq's al-Sharḥ al-Kabīr (v371-S, 2026-12-10)", "",
         "Source: `research/sources/lamiyyat-al-afal-bahraq-src.txt` — " + doc["edition"], "",
         "Cut BY SCRIPT (`tools/ledger/lamiyya_common.py`): one entry per quote of the matn (verse or hemistich) in book order, the commentary's first",
         "sentence after it as the RULING, the page as printed. Probes (`tools/ledger/lamiyya_probes.json`, our vowels, never shown) run the book's own",
         "examples through the engines; `rule v371` = one of the rules this wave added (Lamiyya371: R1 the muḍāriʿ's ʿayn by class, R2 the maṣdar's qiyās,",
         "R3 the مَفْعَلَة of abundance, R4 the past passive of the hollow verb and of فَاعَلَ).", "",
         f"**{c['entries']} entries** ({c['matn']} of the matn, {c['nazm']} the commentator's own lines): **applied {c['applied']}** (of them {c['applied_by_new_rule']} only by a v371 rule) · "
         f"**⚠ {c['warn']}** · **open {c['open']}** · not automatable {c['not-automatable']}. Probes {c['probes']}: pass {c['probes_pass']}, silent {c['probes_silent']} (the shelf does not recite the root), "
         f"contra {c['probes_contra']}.", "", "| bāb | applied | ⚠ | open | n/a |", "|---|---|---|---|---|"]
    for b, t in C.BABS:
        x = doc["by_bab"].get(b, {}); O.append(f"| {t} | {x.get('applied', 0)} | {x.get('warn', 0)} | {x.get('open', 0)} | {x.get('not-automatable', 0)} |")
    O += ["", "## ⚠ — the engine or the shelf says otherwise than the book", ""]
    for e in E:
        if e["status"] == "warn":
            for cb in e["carried_by"]:
                if cb["v"] == "contra": O.append(f"- `{e['id']}` (p. {e['printed']}) «{e['ar']}» — probe {cb['probe']} ({cb['t']}): engine «{cb.get('got')}»")
    O += ["", "## The shelf against R1 (the muḍāriʿ's ʿayn by the Lāmiyya's qiyās)", "",
          f"Every Form I verb the corpus recites: {sh.get('r1', {}).get('agree')} of {sh.get('r1', {}).get('n')} agree (the bāb is the qiyās's first or an allowed one). The rest, for the hoca:", ""]
    for x in sh.get("r1", {}).get("contra", []):
        O.append(f"- {x['root']} — the shelf recites {x['mazi']} {x['mudari']} (bāb {x['bab']}); the qiyās gives bāb {','.join(map(str, x['want']))} ({x['id']}, {x['rule']}; transitive on the shelf: {'no' if x['lazim'] else 'yes'})")
    O += ["", f"R2 (the maṣdar): {sh.get('r2', {}).get('agree')} of {sh.get('r2', {}).get('n')} recited Form I maṣdars have the qiyās's shape — the others are heard (the book itself: «وما سوى ذاك مسموع»), or",
          "the verb's transitivity is read wrongly (the shelf's entry names no ism mafʿūl), or its meaning moves it (a voice, an illness, a flight, a craft).", "",
          "## Open — by bāb", ""]
    for b, t in C.BABS:
        ids = [e["id"] for e in E if e["bab"] == b and e["status"] == "open"]
        if ids: O.append(f"- {t} ({len(ids)}): " + ", ".join(ids))
    O += ["", "## Not automatable", ""] + [f"- `{e['id']}` — {e['why']}" for e in E if e["status"] == "not-automatable" and e["bab"] != "intro" and e["line"] < 1212]
    open(MD, "w", encoding="utf-8").write("\n".join(O) + "\n")
if __name__ == "__main__": main()
