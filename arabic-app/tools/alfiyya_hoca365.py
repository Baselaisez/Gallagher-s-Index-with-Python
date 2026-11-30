#!/usr/bin/env python3
"""v365-A (alf365) — the Alfiyya course's rulings against the newer ledgers: a LIST for the hoca, nothing rewritten.
For every row of the Sharḥ Shudhūr sibling ledger (content/rules/coverage_shudhur_sharh.json) that the engines prove (applied) or that
is still open, on a bāb the course teaches (its `aqil_bab` = a bāb title of content/rules/alfiyya_course.json), the row is listed under
the unit when NONE of its printed examples (letters only) stands in the unit's rulings, examples or shāhids — i.e. the unit's text, as
cut from Ibn ʿAqīl, does not carry that ruling. Ibn ʿAqīl's own ledger (coverage_ibn_aqil.json) has ⚠ 0, so its rows are the units'.
Out: research/alfiyya-course-hoca-alf365.md (+ .json). The course's text is not changed: a book's words are never rewritten."""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "ledger"))
from shudhur2_common import key
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(f"{ROOT}/content/rules/alfiyya_course.json")); S = json.load(open(f"{ROOT}/content/rules/coverage_shudhur_sharh.json"))
nb = lambda s: re.sub(r"\s+", " ", key(s or "")).strip()
unit_of = {}
for u in C["units"]:
    for b in u["b"]: unit_of.setdefault(nb(C["babs"][b]), []).append(u)
out = []
for e in S["entries"]:
    if e["status"] not in ("applied", "open"): continue
    us = unit_of.get(nb(e["aqil_bab"]), [])
    if not us: continue
    for u in us:
        text = nb(" ".join([r.get("ar", "") for r in u["rul"]] + [x.get("s", "") for x in u["ex"]] + [x.get("ar", "") for x in u.get("sh", [])] + [g.get("r") or "" for g in u["vg"]]))
        exs = [x for x in (e.get("ex") or []) if nb(x)]
        if exs and any(nb(x) in text for x in exs): break
    else:
        out.append({"unit": us[0]["id"], "bab": e["aqil_bab"], "sh": e["id"], "status": e["status"], "matn": e["matn"], "web_page": e["web_page"], "ex": e.get("ex") or [], "ar": e["ar"][:300]})
json.dump(out, open(f"{ROOT}/research/alfiyya-course-hoca-alf365.json", "w"), ensure_ascii=False, indent=1)
L = ["# The Alfiyya course against Sharḥ Shudhūr — for the hoca (v365-A, alf365)", "",
     "Rulings Ibn Hishām states in Sharḥ Shudhūr al-Dhahab (al-Daqr's edition, the web text; pages are its pages) on a bāb the course teaches,",
     "whose printed examples do NOT stand in that unit's text (verses, Ibn ʿAqīl's rulings, examples, shāhids). Each may show the unit's",
     "ruling to be incomplete — or may simply be a point Ibn ʿAqīl makes elsewhere. Nothing in the course was rewritten: the hoca decides.",
     "Built by `python3 tools/alfiyya_hoca365.py`. «applied» = the engines prove the row; «open» = not yet.", ""]
for u in C["units"]:
    rows = [o for o in out if o["unit"] == u["id"]]
    if not rows: continue
    L.append(f"## {u['id']} — " + " · ".join(C["babs"][b] for b in u["b"]))
    for o in rows: L.append(f"- **{o['sh']}** (p. {o['web_page']}, {'matn' if o['matn'] else 'sharḥ'}, {o['status']}) — examples: {' / '.join(o['ex']) or '—'} — «{o['ar'][:160]}…»")
    L.append("")
open(f"{ROOT}/research/alfiyya-course-hoca-alf365.md", "w").write("\n".join(L) + "\n")
print(len(out), "rows in", len({o['unit'] for o in out}), "units")
