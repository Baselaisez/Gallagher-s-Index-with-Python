#!/usr/bin/env python3
"""v492-KAY — a hoca reads a story: the sheet he reads from, and the place his answer is kept.

    python3 tools/hoca492.py sheet ID [ID …] --out DIR     a printable sheet for each story: every sentence, every word with its iʿrāb, a box to tick, room to write
    python3 tools/hoca492.py enter ID --hash H --name NAME --date YYYY-MM-DD [--hide-name]     his answer, from the signed sheet (H stands on it)
    python3 tools/hoca492.py check          every entry: does it still hold?
    python3 tools/hoca492.py neden          (v494-KAV) the chains of «Neden» he has judged one by one (content/hoca494_neden.json): is each entry in order?
    python3 tools/hoca492.py cevap         (v494-HCV-M) his answers about texts, glosses, lines, lessons and terms (content/hoca494_cevap.json): is each entry in order?

An entry says «read», never an ijāza. It holds the fingerprint of the chapters, the glossary, the verb tables and the title; `sealed()` gives an entry only while the
fingerprint is still the same, so one letter changed takes the seal away until the hoca has read again. The build asks `sealed()`.
"""
import argparse, datetime, hashlib, html, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "content" / "hoca492.json"


def folder(sid):
    for base in ("content/samples", "content/user-uploads"):
        for m in (ROOT / base).glob("*/manifest.json"):
            if m.parent.name == sid or json.loads(m.read_text(encoding="utf-8")).get("id") == sid:
                return m.parent
    raise SystemExit(f"hoca492: no story «{sid}»")


_TR = None


def irab_tr(t):
    """The Turkish iʿrāb line the page shows: the token's own, else the shared translation of its English (content/i18n/irab-tr.json)."""
    global _TR
    if _TR is None:
        f = ROOT / "content/i18n/irab-tr.json"; _TR = json.loads(f.read_text(encoding="utf-8")).get("entries", {}) if f.is_file() else {}
    ir = t.get("irab") or {}
    return ir.get("tr") or _TR.get(ir.get("en") or "", "")


def chapters(pkg):
    fs = sorted(pkg.glob("chapters/*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0))
    return [json.loads(f.read_text(encoding="utf-8")) for f in fs]


def fingerprint(pkg):
    h = hashlib.sha256()
    h.update("\n".join(irab_tr(t) for c in chapters(pkg) for s in c["sentences"] for t in s["tokens"]).encode())
    man = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
    h.update(json.dumps(man.get("title"), ensure_ascii=False, sort_keys=True).encode())
    for f in sorted([*pkg.glob("chapters/*.json"), *(p for p in pkg.glob("*.json") if p.name != "manifest.json")]):
        h.update(f.relative_to(pkg).as_posix().encode() + b"\0")
        h.update(json.dumps(json.loads(f.read_text(encoding="utf-8")), ensure_ascii=False, sort_keys=True).encode())
    return h.hexdigest()[:16]


def entries():
    return json.loads(FILE.read_text(encoding="utf-8"))["entries"]


def good(e):
    try: day = datetime.date.fromisoformat(e.get("date", ""))
    except ValueError: return "the date is not a date"
    if day > datetime.date.today(): return "the date has not come yet"
    if len(str(e.get("name", "")).strip()) < 3: return "no name"
    return "" if re.fullmatch(r"[0-9a-f]{16}", e.get("hash", "")) else "no fingerprint"


_SEALS = None


def sealed(sid, pkg):
    """The entry of a story whose text and analysis are still the ones the hoca read; else None."""
    global _SEALS
    if _SEALS is None:
        _SEALS = {}
        for e in entries():
            why = good(e)
            if why: raise ValueError(f"content/hoca492.json, {e.get('id')}: {why}")
            _SEALS.setdefault(e["id"], []).append(e)
    mine = _SEALS.get(sid)
    if not mine: return None
    fp = fingerprint(pkg)
    return next((e for e in reversed(mine) if e["hash"] == fp), None)


NEDEN = ROOT / "content" / "hoca494_neden.json"


def fp494(lines):
    """The page's own short fingerprint of a chain (Kav494.hash): two 32-bit sums over the UTF-16 units of the Turkish sentences."""
    a, b, raw = 2166136261, 5381, "\n".join(lines).encode("utf-16-le")
    for i in range(0, len(raw), 2):
        c = raw[i] | raw[i + 1] << 8; a = ((a ^ c) * 16777619) & 0xFFFFFFFF; b = (b * 33 + c) & 0xFFFFFFFF
    return f"{a:08x}{b:08x}"


def neden_bad(e):
    """What is wrong with one judged chain; «» when it is in order. Whether the page still shows that text is asked in the page itself (smoke, v494-KAV)."""
    try: day = datetime.date.fromisoformat(e.get("date", ""))
    except ValueError: return "the date is not a date"
    if day > datetime.date.today(): return "the date has not come yet"
    if e.get("verdict") not in ("dogru", "yanlis", "iki-vecih"): return "no verdict"
    if not str(e.get("words", "")).strip(): return "his words are missing"
    if hashlib.sha256("\n".join(e.get("read", [])).encode()).hexdigest() != e.get("sha256"): return "the text he read was changed after the entry was made"
    if "now" in e and not [x for x in e["now"] if x not in e["read"]]: return "«now» holds no sentence that he has not read"
    if not e.get("ar"): return "the sentence he judged it in is missing"
    toks = token_at(e); return "" if toks and toks["surface"]["full"] == e["word"] else "that word does not stand there"


def answer_bad(a):
    """(v494-HCV-N) What is wrong with one of his answers in the ledger; «» when it is in order."""
    if not re.fullmatch(r"ned-\d{3}", a.get("id", "")): return "no number"
    try: day = datetime.date.fromisoformat(a.get("date", ""))
    except ValueError: return "the date is not a date"
    if day > datetime.date.today(): return "the date has not come yet"
    if a.get("verdict") not in ("dogru", "yanlis", "a", "b", "c", "not"): return "no verdict"
    if a["verdict"] == "not" and not a.get("words"): return "only a note, and the note is missing"
    if a.get("state") not in ("applied", "partly", "not applied"): return "it does not say whether it was applied"
    return "" if a.get("asked") and a.get("done") and a.get("at") else "what was asked, what was done or where is missing"


def sentence_at(e):
    """The Arabic sentence of an entry as it stands today, word by word, without its stops, as it was shown to him: what the page fingerprints too (Kav494.same)."""
    f = folder(e["story"]) / "chapters" / f"{e['chapter']}.json"
    s = next((x for x in json.loads(f.read_text(encoding="utf-8"))["sentences"] if x["id"] == e["sentence"]), None) if f.is_file() else None
    return unicodedata.normalize("NFC", " ".join(t["surface"]["full"] for t in s["tokens"])) if s else ""


def token_at(e):
    f = folder(e["story"]) / "chapters" / f"{e['chapter']}.json"
    s = next((x for x in json.loads(f.read_text(encoding="utf-8"))["sentences"] if x["id"] == e["sentence"]), None) if f.is_file() else None
    return s["tokens"][e["token"]] if s and e["token"] < len(s["tokens"]) else None


def neden_page():
    """The little the page needs: per judged chain the fingerprint of what he read (and of what was added since, with that sentence's number), and the second wajhs."""
    d = json.loads(NEDEN.read_text(encoding="utf-8")); key = lambda e: "|".join(str(e[k]) for k in ("story", "chapter", "sentence", "token")); read, wajh = {}, {}
    for e in d["entries"]:
        why = neden_bad(e)
        if why: raise ValueError(f"content/hoca494_neden.json, {key(e)}: {why}")
        if e["verdict"] != "yanlis": read[key(e)] = {"s": fp494([e["ar"]]), "h": fp494(e["read"]), **({"now": fp494(e["now"]), "n": [i for i, x in enumerate(e["now"]) if x not in e["read"]]} if "now" in e else {})}
    for w in d["wajh"]:
        if (token_at(w) or {"surface": {"full": ""}})["surface"]["full"] != w["word"]: raise ValueError(f"content/hoca494_neden.json, wajh {key(w)}: that word does not stand there")
        wajh[key(w)] = {"s": fp494([w["ar"]]), "w": w["word"], "on": w["on"], "tr": w["tr"], "en": w["en"]}
    for a in d["answers"]:
        why = answer_bad(a)
        if why: raise ValueError(f"content/hoca494_neden.json, {a.get('id')}: {why}")
    return {"st": sorted({k.split("|")[0] for k in [*read, *wajh]}), "read": read, "wajh": wajh, "ok": [fp494([x]) for x in d["kalip"]["tr"]]}


CEVAP = ROOT / "content" / "hoca494_cevap.json"
CEVAP_N = 56   # 27 of v494-HCV, 29 of v495-HCV


def fnv344(s):
    """The page's Review344.hash of a line: FNV-1a over the UTF-16 units."""
    a, raw = 0x811C9DC5, s.encode("utf-16-le")
    for i in range(0, len(raw), 2): a = ((a ^ (raw[i] | raw[i + 1] << 8)) * 0x01000193) & 0xFFFFFFFF
    return f"{a:08x}"


_CH = {}


def place_bad(q):
    """«» when the place an answer names is there: story:chapter:sentence[:word], or a file with the entry in it"""
    if "/" in q.split(":")[0]:
        f, _, k = q.partition(":"); p = ROOT / f if (ROOT / f).is_file() else ROOT / "content/samples" / f
        if not p.is_file(): return "no such file"
        if f.endswith("glossary.json"): d = json.loads(p.read_text(encoding="utf-8")); return "" if k in d.get("entries", d) else "no such entry"
        return "" if not k or k.split("/")[-1] in p.read_text(encoding="utf-8") else "no such entry"
    a = q.split(":")
    if len(a) not in (3, 4): return "no place"
    if (a[0], a[1]) not in _CH: f = ROOT / "content/samples" / a[0] / "chapters" / f"{a[1]}.json"; _CH[a[0], a[1]] = {x["id"]: x["tokens"] for x in json.loads(f.read_text(encoding="utf-8"))["sentences"]} if f.is_file() else {}
    t = _CH[a[0], a[1]].get(a[2]); return "no such sentence" if t is None else "" if len(a) == 3 or int(a[3]) < len(t) else "no such word"


def sitting_hash(s):
    # (v493 merge) what he read: the day of the road and the last screen «Hikâyede bul» came into the lesson afterwards (v493-EMS) and are not under his word; the page says so
    s = {k: v for k, v in s.items() if k not in ("day", "find")}
    return hashlib.sha256(json.dumps(s, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def cevap_bad(e):
    try: day = datetime.date.fromisoformat(e.get("date", ""))
    except ValueError: return "the date is not a date"
    if day > datetime.date.today(): return "the date has not come yet"
    if not re.fullmatch("(?:hat|met|ogr)-\\d{3}", e.get("id", "")): return "no answer of that name"
    if e.get("verdict") not in ("a", "b", "c", "dogru", "yanlis", "soz") or (e["verdict"] == "soz" and not e.get("words")): return "no verdict"   # soz: no letter, his own words
    if (e["verdict"] in "abc") != bool(e.get("chose")): return "what he chose is not written"
    if not e.get("question") or "words" not in e or not e.get("how"): return "the question, his words or what was done is missing"
    if e.get("state") not in ("applied", "partly", "not applied") or (e["state"] != "applied" and not e.get("why")): return "applied or not, and why not?"
    if e.get("n") != len(e.get("places") or []) or len(set(e["places"])) != e["n"]: return "the places are not counted right"
    b = next(((q, w) for q in e["places"] for w in [place_bad(q)] if w), None)
    if b: return f"{b[0]}: {b[1]}"
    r = e.get("read")
    if r:
        a = r["at"].split(":"); t = token_at({"story": a[0], "chapter": a[1], "sentence": a[2], "token": int(a[3])})
        if not t or t["surface"]["full"] != r["word"] or t["irab"]["ar"] != r["ar"]: return "the line he read has changed since: his word no longer holds there"
    if e.get("terms"):
        T = {t["id"]: t["plain_tr"] for t in json.loads((ROOT / "content/i18n/plain_terms.json").read_text(encoding="utf-8"))["terms"]}
        if any(T.get(k) != v for k, v in e["terms"].items()): return "a term he approved has changed since"
    if e.get("lesson"):
        s = next((s for u in json.loads((ROOT / "content/lessons491.json").read_text(encoding="utf-8"))["units"] for s in u["sittings"] if s["id"] == e["lesson"]["id"]), None)
        if not s or sitting_hash(s) != e["lesson"]["sha256"]: return "the lesson he read has changed since"
    return ""


def cevap():
    """What the page may call read by the hoca because of these answers: {irab: {place: the line's own hash}, terms: ids, lessons: ids}. A faulty entry stops the build."""
    o = {"irab": {}, "terms": [], "lessons": []}
    for e in json.loads(CEVAP.read_text(encoding="utf-8"))["entries"]:
        why = cevap_bad(e)
        if why: raise ValueError(f"content/hoca494_cevap.json, {e.get('id')}: {why}")
        if e.get("read"): o["irab"][e["read"]["at"]] = fnv344(e["read"]["ar"] + "\x01" + e["read"]["word"])
        o["terms"] += list(e.get("terms") or {}); o["lessons"] += [e["lesson"]["id"]] if e.get("lesson") else []
    return o


CSS = """@page{size:A4;margin:14mm}*{box-sizing:border-box}body{font:13px/1.45 system-ui,sans-serif;color:#111;margin:0 auto;max-width:182mm}
h1{font-size:19px;margin:0}h1 b{font:700 26px/1.7 'Amiri','Noto Naskh Arabic','Scheherazade New',serif;display:block;text-align:right}p{margin:.3em 0}.how{border:1px solid #888;padding:6px 10px;margin:8px 0}
.s>p{break-after:avoid}.s{border-top:1.5px solid #333;margin-top:12px;padding-top:4px}.s>.ar{font:23px/1.9 'Amiri','Noto Naskh Arabic','Scheherazade New',serif;text-align:right;margin:0}.s>.t{margin:0 0 4px;color:#333}
table{border-collapse:collapse;width:100%}tr{break-inside:avoid}td{border:1px solid #bbb;padding:3px 6px;vertical-align:top}td.w{font:20px/1.6 'Amiri','Noto Naskh Arabic','Scheherazade New',serif;text-align:right;white-space:nowrap;width:1%}td.k{width:20mm;white-space:nowrap}
td.n{width:36mm}td.g{width:24mm}td p{margin:0}td .a{font:16px/1.5 'Amiri','Noto Naskh Arabic','Scheherazade New',serif;text-align:right}.sign{margin-top:18px;break-inside:avoid}.sign span{display:inline-block;border-bottom:1px solid #333;min-width:60mm;height:9mm}code{font-size:15px;letter-spacing:.05em}"""


def sheet(sid, out):
    from kunye492 import about, data
    pkg = folder(sid); man = json.loads((pkg / "manifest.json").read_text(encoding="utf-8")); E = lambda s: html.escape(str(s or "")); fp = fingerprint(pkg)
    line = about(man["id"], man["attribution"], data())["k"]
    rows, n, words = [], 0, 0; G = json.loads((pkg / "glossary.json").read_text(encoding="utf-8")); G = G.get("entries", G)
    for ch in chapters(pkg):
        for s in ch["sentences"]:
            n += 1; cells = []; text = []
            for t in s["tokens"]:
                ir, w = t.get("irab") or {}, t["surface"]["full"]; words += 1; text.append((t.get("quoteBefore") or "") + w + (t.get("punctAfter") or "") + (t.get("quoteAfter") or ""))
                cells.append(f'<tr><td class="k">□ doğru<br>□ yanlış</td><td class="n"></td><td><p>{E(irab_tr(t))}</p><p class="a" lang="ar" dir="rtl">{E(ir.get("ar"))}</p></td><td class="w" lang="ar" dir="rtl">{E(w)}</td><td class="g">{E(((G.get(t.get("lex")) or {}).get("gloss") or {}).get("tr"))}</td></tr>')
            rows.append(f'<section class="s"><p class="ar" lang="ar" dir="rtl">{E(" ".join(text))}</p><p class="t">{n}. {E((s.get("translation") or {}).get("tr"))}</p><p class="t">Hareke: □ doğru □ yanlış &nbsp;&nbsp; Çeviri: □ doğru □ yanlış</p><table>{"".join(cells)}</table></section>')
    page = f"""<!doctype html><html lang="tr"><meta charset="utf-8"><title>Hoca için: {E(man['title'].get('tr'))}</title><style>{CSS}</style>
<h1>Hoca için okuma kâğıdı<b lang="ar" dir="rtl">{E(man['title']['ar'])}</b></h1><p>{E(man['title'].get('tr'))} · {man.get('level')}. seviye · {n} cümle, {words} kelime</p>
<p>{E(line['l']['tr'])}</p>
<div class="how"><p>Her cümlenin harekesine ve çevirisine, her kelimenin i'râbına ve en sağdaki anlamına bakınız. Doğruysa «doğru»yu, değilse «yanlış»ı işaretleyip doğrusunu yanındaki boşluğa yazınız. Emin olmadığınız yeri boş bırakınız.</p>
<p>Bu kâğıt bir icâzet değildir. İmzanız yalnızca «bu metni ve i'râbını okudum» demektir. Yanlış çıkan yerler düzeltilir ve kâğıt yeniden basılır; uygulamada «Hoca okudu» ancak yanlışsız kâğıttan sonra yazar.</p></div>
{''.join(rows)}
<div class="sign"><p>Tamamını okudum, yanlış kalmadı: □ evet &nbsp; □ hayır</p><p>Uygulamada adım yazılsın: □ evet &nbsp; □ hayır</p><p>Ad soyad <span></span> &nbsp; Tarih <span style="min-width:36mm"></span></p><p>İmza <span></span></p><p>Metnin parmak izi: <code>{fp}</code></p></div></html>"""
    out.mkdir(parents=True, exist_ok=True); f = out / f"{man['id']}.html"; f.write_text(page, encoding="utf-8")
    print(f"{f}  {n} sentences, {words} words, {fp}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="do", required=True)
    a = sub.add_parser("sheet"); a.add_argument("id", nargs="+"); a.add_argument("--out", required=True)
    b = sub.add_parser("enter"); b.add_argument("id"); [b.add_argument(x, required=True) for x in ("--hash", "--name", "--date")]
    b.add_argument("--hide-name", action="store_true", help="he ticked «hayır» at «Uygulamada adım yazılsın»: the app says only that a hoca has read it")
    sub.add_parser("check"); sub.add_parser("neden"); sub.add_parser("cevap"); o = ap.parse_args()
    if o.do == "sheet":
        for i in o.id: sheet(i, Path(o.out))
    elif o.do == "enter":
        pkg = folder(o.id); fp = fingerprint(pkg); e = {"id": json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))["id"], "hash": o.hash.strip().lower(), "name": o.name.strip(), "date": o.date, **({"show": False} if o.hide_name else {})}
        why = good(e) or ("" if e["hash"] == fp else f"the sheet was printed from another text (it says {e['hash']}, the text is {fp} now): print a new sheet")
        if why: sys.exit(f"hoca492: not entered: {why}")
        d = json.loads(FILE.read_text(encoding="utf-8")); d["entries"] = [x for x in d["entries"] if not (x["id"] == e["id"] and x["hash"] == fp)] + [e]
        FILE.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(f"entered: {e['id']}, {e['name']}, {e['date']}. Build the page again.")
    elif o.do == "neden":
        d, bad = json.loads(NEDEN.read_text(encoding="utf-8")), 0
        for e in d["entries"]:
            why = neden_bad(e); bad += bool(why); print(f"{e['story']} {e['chapter']} {e['sentence']} {e['word']}: {why or ('FALLEN: the sentence has changed since; ' if sentence_at(e) != e['ar'] else '') + e['verdict'] + (f", {len([x for x in e['now'] if x not in e['read']])} written since at his word" if 'now' in e else '')}")
        for a in d["answers"]: why = answer_bad(a); bad += bool(why); print(f"{a.get('id')} {a.get('word')}: {why or a['verdict'] + ', ' + a['state'] + ', ' + a['at']}")
        print(f"{len(d['answers'])} answers, {len(d['entries'])} judged chains, {len(d['wajh'])} second wajh, {bad} faults"); bad or neden_page(); sys.exit(1 if bad else 0)
    elif o.do == "cevap":
        L, bad = json.loads(CEVAP.read_text(encoding="utf-8"))["entries"], 0
        for e in L: why = cevap_bad(e); bad += bool(why); print(f"{e.get('id')} {e.get('verdict')}: {why or e['state'] + ', ' + str(e['n']) + ' places'}")
        if len({e["id"] for e in L}) != len(L) or len(L) != CEVAP_N: bad += 1; print(f"{len(L)} entries, {CEVAP_N} answers")
        print(f"{len(L)} answers, {sum(e['n'] for e in L)} places, {bad} faults"); sys.exit(1 if bad else 0)
    else:
        bad = 0
        for e in entries():
            why = good(e); held = not why and fingerprint(folder(e["id"])) == e["hash"]; bad += bool(why)
            print(f"{e.get('id')}: {why or ('holds' if held else 'FALLEN: the text or its analysis has changed since')}")
        print(f"{len(entries())} entries, {bad} faults"); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
