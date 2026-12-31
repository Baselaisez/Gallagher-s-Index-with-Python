#!/usr/bin/env python3
"""Regenerate the embedded data block in prototype/reader.html from content packages.

The prototype is a renderer; the content packages are the source of truth. This script
reads one or more story packages plus the global grammar registry, transforms them into
the JS constants the app shell expects (a STORIES array + shared GRAMMAR), and splices
them between the __DATA_START__ / __DATA_END__ markers.

Usage:
    python3 tools/build_prototype.py                       # discover all packages
    python3 tools/build_prototype.py --package <dir> --html <file>   # standalone build
    python3 tools/build_prototype.py --packages <dir> <dir> ...

Run tools/validate_content.py on each package first — this script refuses obviously
broken input but does not repeat full validation.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gloss_here   # (v491-ANL)
import hoca492, kunye492   # (v492-KAY)
import neden494   # (v494-HCV-N)

KUNYE492 = kunye492.data()
import yaninda495   # (v495-HCV) what stands beside a sentence
YANINDA495 = yaninda495.data()
import quote495   # (v495-ULA) a sentence of Abū Ghudda under a story
QUOTE495 = quote495.data()

START = "// __DATA_START__"
END = "// __DATA_END__"

ROOT = Path(__file__).resolve().parent.parent
COLLECTIONS = [ROOT / "content/samples", ROOT / "content/user-uploads"]
IRAB_TR = ROOT / "content/i18n/irab-tr.json"


def load_irab_tr():
    """Turkish translation memory for i'rab notes, keyed by the English string.

    Chapters author i'rab as {ar, en}; the Turkish comes from this shared file so
    a phrase repeated across stories is translated once. Missing keys simply fall
    back to English in the reader — run tools/check_irab_tr.py to find them.
    """
    if not IRAB_TR.is_file():
        return {}
    return json.loads(IRAB_TR.read_text(encoding="utf-8")).get("entries", {})


def bilingual(value):
    """Normalize plain strings and {en, tr} objects to {en, tr}."""
    if isinstance(value, dict):
        return {"en": value.get("en", ""), "tr": value.get("tr", value.get("en", ""))}
    return {"en": value or "", "tr": value or ""}


def discover():
    pkgs = []
    for coll in COLLECTIONS:
        if coll.is_dir():
            pkgs += sorted(d for d in coll.iterdir() if (d / "manifest.json").is_file())
    return pkgs


def build_story(pkg: Path, irab_tr=None):
    irab_tr = irab_tr or {}
    manifest = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
    glossary = json.loads((pkg / "glossary.json").read_text(encoding="utf-8"))["entries"]

    morph = {}
    mpath = pkg / "morphology.json"
    if mpath.exists():
        for lex, m in json.loads(mpath.read_text(encoding="utf-8"))["verbs"].items():
            if m.get("jamid"):
                # Incompletely conjugating verbs carry exactly the tenses that
                # exist: لَيْسَ is mazi-only, مَا زَالَ adds a mudari and governed
                # forms but has no amr. The reader renders what is present.
                entry = {"bab": m["bab"], "wazn": m["wazn"], "jamid": True,
                         "mazi": m["mazi"]}
                for key in ("mudari", "mansub", "majzum", "majzum2", "note"):
                    if m.get(key):
                        entry[key] = m[key]
                morph[lex] = entry
                continue
            entry = {"bab": m["bab"], "wazn": m["wazn"], "masdar": m["masdar"],
                     "fail": m["ismFail"], "mazi": m["mazi"], "mudari": m["mudari"],
                     "amr": m["amr"]}
            if m.get("ismMaful"):
                entry["maful"] = m["ismMaful"]
            # Governed mudari' forms feed the Emsile-i Muhtelife table. They are
            # stored, not derived: for hollow/defective verbs the jussive is not a
            # vowel swap (يَقُولُ -> لَمْ يَقُلْ, يَرْمِي -> لَمْ يَرْمِ).
            for key in ("mansub", "majzum", "majzum2",
                        "majhulMazi", "majhulMudari"):
                if m.get(key):
                    entry[key] = m[key]
            if m.get("note"):
                entry["note"] = m["note"]
            # (v333) a HEARD paradigm no rule builds (هَرَاقَ يُهَرِيقُ, تَحَيَّلَ): the
            # reader's sarfAudit lists it apart instead of regenerating it.
            if m.get("samai"):
                entry["samai"] = True
            morph[lex] = entry

    chapters = []
    for ch in manifest["chapters"]:
        data = json.loads((pkg / "chapters" / f"{ch['n']}.json").read_text(encoding="utf-8"))
        sentences = []
        for sen in data["sentences"]:
            tokens = []
            for tok in sen["tokens"]:
                # pos travels with the token: the reader needs to know whether a
                # word is a nominal before it can quiz its role in the sentence.
                t = {"s": tok["surface"], "lex": tok["lex"]}
                if tok.get("pos"):
                    t["pos"] = tok["pos"]
                for key in ("grammar", "punctAfter", "quoteBefore", "quoteAfter",
                            "irab", "phrase", "lahn", "lahnNote"):   # (v491-STA) lahn: a mistake the text quotes on purpose
                    if tok.get(key):
                        t[key] = tok[key]
                if t.get("irab") and t["irab"].get("en") and not t["irab"].get("tr"):
                    tr = irab_tr.get(t["irab"]["en"])
                    if tr:
                        t["irab"] = dict(t["irab"], tr=tr)
                if tok.get("segments"):
                    t["segments"] = [{"form": s["form"], "lex": s["lex"]}
                                     for s in tok["segments"]]
                tokens.append(t)
            sentence = {"id": sen["id"], "translation": sen["translation"],
                        "tokens": tokens}
            if sen.get("audio"):
                sentence["audio"] = sen["audio"]  # [startMs, endMs] — forward-prep for real narration
            if sen.get("jumal"):
                # Sentence-level i'rab (Qawa'id al-I'rab): each clause named and
                # given — or denied — its mahall. Authored trilingual in place.
                sentence["jumal"] = sen["jumal"]
            if sen.get("tashbih"):
                sentence["tashbih"] = sen["tashbih"]
            if sen.get("majaz"):
                # the authored majaz frame (wave 16): the word, its literal and intended
                # meanings, the qarina and the 'alaqa — the MajazEngine's answer key
                sentence["majaz"] = sen["majaz"]
            if sen.get("kinaya"):
                # the authored kinaya frame (wave 18): the span, its kind (sifa / mawsuf /
                # nisba), the lazim it stands for and the wasait — the KinayaEngine's answer key
                sentence["kinaya"] = sen["kinaya"]
            if sen.get("badi"):
                # the authored badi frame (wave 18): a tibaq pair with its sub-kind — the BadiEngine's key
                sentence["badi"] = sen["badi"]
            beside = YANINDA495.get(f"{manifest['id']}:{ch['n']}:{sen['id']}")   # (v495-HCV)
            if beside:
                sentence["yan495"] = beside
            sentences.append(sentence)
        chapter = {"n": ch["n"], "title": ch["title"], "sentences": sentences}
        if ch.get("audioFile"):
            # One recorded file per chapter; sentences carry their [startMs, endMs]
            # slice of it. The reader plays this instead of synthesis wherever
            # both halves exist.
            chapter["audioFile"] = ch["audioFile"]
        chapters.append(chapter)
    if manifest["id"] in QUOTE495 and chapters:   # (v495-ULA)
        chapters[-1]["quote495"] = QUOTE495[manifest["id"]]

    seal492 = hoca492.sealed(manifest["id"], pkg)   # (v492-KAY) a hoca has read this very text and analysis
    return {
        "id": manifest["id"],
        "group": manifest.get("storyGroup", manifest["id"]),
        "title": manifest["title"],
        "subtitle": manifest.get("subtitle", {}),
        "level": manifest.get("level", 1),
        "levelName": manifest.get("levelName", ""),
        # The day the story entered the library — the reader sorts and badges on it.
        "published": manifest.get("published", ""),
        "access": manifest.get("access", "free"),
        "review": manifest.get("attribution", {}).get("reviewStatus", ""),
        # Wave 77: the provenance note ships to the reader (the «About this text» sheet) — what is received text,
        # what is editorial, what is in copyright, what still awaits a scholar. Honesty is a feature of the page.
        "about": kunye492.about(manifest["id"], {k: v for k, v in manifest.get("attribution", {}).items() if k in ("ar", "en", "tr") and isinstance(v, str) and v.strip()}, KUNYE492, seal492),   # (v492-KAY) said to a reader; `k`: the line and the six lines
        **({"seal": {l: kunye492.seal_line(KUNYE492, seal492, l) for l in ("tr", "en")}} if seal492 else {}),   # (v492-KAY) only a story a hoca has read carries it
        "glossary": gloss_here.cut(pkg.name, glossary),   # (v491-ANL) an aside written for one story is not shown in the others
        "morph": morph,
        "chapters": chapters,
    }


def build_grammar(grammar_dir: Path):
    notes = {}
    for path in sorted(grammar_dir.glob("*.json")):
        g = json.loads(path.read_text(encoding="utf-8"))
        note = {"title": g["title"], "level": g.get("level"),
                "group": g.get("group", "nahw"),
                "explanation": bilingual(g.get("explanation"))}
        # The jargon-free lede the reader meets before the classical account.
        # Only when authored: bilingual(None) is {en:'',tr:''}, which is truthy
        # in JS and would render an empty styled paragraph above the fold.
        if g.get("plain"):
            note["plain"] = bilingual(g["plain"])
        # (v379-FED) the rule in the book's own words, with its book and printed page; id and source stay in the file (tools/eval/notes379.py --check)
        if g.get("statement"):
            note["statement"] = [{"ar": x["ar"], "gloss": bilingual({"en": x["en"], "tr": x["tr"]}), "book": x["book"], "page": x["page"]} for x in g["statement"]]
        if g.get("amil"):
            note["amil"] = g["amil"]
        if g.get("amilTr"):   # (v379-FED) the governor's line in Turkish, the Arabic in it letter by letter that of «amil»
            note["amilTr"] = g["amilTr"]
        if g.get("mamul"):
            note["mamul"] = g["mamul"]
        if g.get("classicalSources"):
            note["sources"] = g["classicalSources"]
        # The interrogative that identifies the role — the madrasah's own way of
        # answering "how do I know which i'rab this is?".
        if g.get("question"):
            note["question"] = g["question"]
        # The worked example carries a TRANSLATED explanation, not just Arabic:
        # under TR UI an English gloss here was the last place the app still
        # spoke English to a Turkish reader.
        # (v334) an example fed from a source book carries `source` — the file and line it was taken from (and the printed
        # page) — and reaches the reader as `cite`; an example anchored in a story carries sourceStory as before.
        note["examples"] = [dict({"ar": x["ar"],
                                  "gloss": bilingual({"en": x.get("en", ""),
                                                      "tr": x.get("tr", "")}),
                                  "src": x.get("sourceStory")},
                                 **({"cite": x["source"]} if x.get("source") else {}))
                            for x in g.get("examples", [])]
        note["mistakes"] = [{"wrong": m["wrong"], "right": m["right"], **{k: m[k] for k in ("wrongEn", "rightEn") if m.get(k)},   # (v379-FED) the English side
                             "why": bilingual(m.get("why"))}
                            for m in g.get("commonMistakes", [])]
        # The dependency links the atlas draws — ids only, resolved in the reader.
        if g.get("tales"):   # (v491-STA) the stories whose point is this rule
            note["tales"] = list(g["tales"])
        if g.get("relatedNotes"):
            note["related"] = list(g["relatedNotes"])
        # (v359-E) the Amthila notes' tables — engine-made cells, re-derived by the smoke check «v359»; pubsplit moves them to the grammar slice
        if g.get("emsile359"):
            note["emsile359"] = g["emsile359"]
        notes[g["id"]] = note
    return notes


def figure_shown379():
    """(v379-BAL) the page's own switch: `static SHOWN379 = true` in FigurePredictor puts the figure model's weight back into the build."""
    return "static SHOWN379 = true;" in (ROOT / "prototype/reader.html").read_text(encoding="utf-8")


def js(name, value, parse=False):
    """a JS constant. parse=True emits JSON.parse("…") instead of the literal. Node parses the JSON string about a third
    faster (529 vs 747 ms for the 24 MB STORIES), but the whole page in Chromium at 4x CPU throttling booted LATER with it
    (12.6 s vs 10.5 s) and held a larger heap (179 vs 111 MB): the script scanner still walks the 24 MB string and then
    JSON.parse walks it again. Wave 127 measured both and kept the literal; the option stays for a future re-measurement."""
    body = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    if not parse:
        return f"const {name} = {body};"
    lit = json.dumps(body, ensure_ascii=False).replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return f"const {name} = JSON.parse({lit});"


def lazy_bodies(stories):
    """(wave 148) the story BODIES — chapters and morph, 23 of the 26 MB — ride inside the literal as JSON STRINGS that the
    reader parses on a story's first use (hydrateStories148 installs the getters at boot). The shelf never needs the bodies:
    it reads the precomputed counts (stats) and the new-word key list (lexNew, the token lexes whose glossary level is ≥ 1,
    in first-seen order — exactly what storyNewWords used to walk the tokens for). Boot parses ~3 MB of literal, not 26."""
    for st in stories:
        chs = st.get("chapters") or []
        gl = st.get("glossary") or {}
        sent = toks = 0; seen = []; seenset = set()
        for c in chs:
            for sn in c.get("sentences") or []:
                sent += 1
                for t in sn.get("tokens") or []:
                    toks += 1
                    lx = t.get("lex"); e = gl.get(lx) if lx is not None else None
                    if e and isinstance(e.get("level"), (int, float)) and e.get("level") >= 1 and e.get("pos") != "propn" and lx not in seenset:   # (v492-DIZ) a name is no word to learn
                        seenset.add(lx); seen.append(lx)
        st["stats"] = {"chapters": len(chs), "sentences": sent, "tokens": toks}
        st["lexNew"] = seen
        st["chapters"] = json.dumps(chs, ensure_ascii=False, separators=(",", ":"))
        if isinstance(st.get("morph"), dict):
            st["morph"] = json.dumps(st["morph"], ensure_ascii=False, separators=(",", ":"))
    return stories


def course351(stories):
    """(v351-I) content/rules/izhar_map.json, cut to what the course page reads, as a JSON string on the izhar-al-asrar story
    (body key «course351»: tools/pubsplit.py moves it into that story's body slice, BODY341 delivers it with the body; the
    reader parses it on the course's first open). The page's door never carries it."""
    p = ROOT / "content/rules/izhar_map.json"
    st = next((s for s in stories if s["id"] == "izhar-al-asrar"), None)
    if not p.exists() or st is None: return
    m = json.loads(p.read_text(encoding="utf-8"))
    keep = ("id", "bab", "group", "item", "status", "pkg", "tr", "engine", "notes", "games", "examples", "pool", "ilal", "tc", "book")   # (v353-I) tc: the owner's translation; book: the book's own example
    items = []
    for x in m["items"]:
        y = {k: x[k] for k in keep if k in x}
        y["line"] = x["matn"]["line"]
        items.append(y)
    writer = [{k: w[k] for k in ("rule", "line", "ar", "said", "at")} for w in m["writer"] if w.get("vowelled")]
    st["course351"] = json.dumps({"counts": m["counts"], "items": items, "writer": writer}, ensure_ascii=False, separators=(",", ":"))


CAT_START = "// __CATALOG_START__"
CAT_END = "// __CATALOG_END__"
COV_START = "// __COVERS369_START__"
COV_END = "// __COVERS369_END__"
SCN_START = "// __SCENES377_START__"
SCN_END = "// __SCENES377_END__"


def load_covers(stories):
    """(v369-D) the door's pictures: COVERS369 = {pic: name → data URI, st: story id → "first second", src: collection → name,
    co: course → "first second"}. The SET of pictures is the files of content/covers/ (<name>.svg, <name>.webp) — a new file needs
    no code change; content/covers.json maps each story to two of them (`stories`) and may name one not drawn yet (`later`),
    which leads the day its file is there. A name without a file is dropped here, so the page never asks for a missing picture
    (a story left with none wears its own generated cover, v340). An SVG is carried as a CSS-ready data URI (double quotes →
    single, # and % escaped; < and > stay as they are, which the URL standard allows inside a data URI: 10 KB less in the page, v489),
    a bitmap as base64."""
    import base64
    import re
    d = ROOT / "content/covers"
    pic = {}
    if d.exists():
        for f in sorted(d.iterdir()):
            if not re.fullmatch(r"[a-z][a-z0-9]*", f.stem):
                continue
            if f.suffix == ".svg":
                t = re.sub(r">\s+<", "><", " ".join(f.read_text(encoding="utf-8").split()))
                if "'" in t:
                    raise SystemExit(f"{f}: an apostrophe in the SVG (the picture is carried in single quotes)")
                t = t.replace('"', "'").replace("%", "%25").replace("#", "%23")
                pic[f.stem] = t   # (v493) without its «data:image/svg+xml,»: the same nineteen letters 219 times; Door369.src puts them back
            elif f.suffix == ".webp":
                pic[f.stem] = "data:image/webp;base64," + base64.b64encode(f.read_bytes()).decode("ascii")
    mp = ROOT / "content/covers.json"
    m = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}
    have = lambda xs: [x for x in xs if x in pic]
    later = m.get("later") or {}
    st = {}
    ids = {s["id"] for s in stories}
    for sid, xs in (m.get("stories") or {}).items():
        if sid not in ids:
            continue
        if isinstance(xs, dict):  # v369-P: {pic, shows, why} — the story's own picture (a list under "pic" may add a second)
            xs = xs.get("pic") or []
            xs = [xs] if isinstance(xs, str) else xs
        ys = have(([later[sid]] if sid in later else []) + list(xs))
        ys = [y for i, y in enumerate(ys) if y not in ys[:i]][:2]
        if ys:
            st[sid] = " ".join(ys)
    src = {k: v for k, v in (m.get("sources") or {}).items() if v in pic}
    co = {k: " ".join(have(v)[:2]) for k, v in (m.get("courses") or {}).items() if have(v)}
    return {"pic": pic, "st": st, "src": src, "co": co}


def load_scenes(stories):
    """(v377-ART) the painted scenes: SCENES377 = {f: name → "pictures/<name>-<hash>.webp", s: story id → name, c: story id → its shelf card's
    file (v491-GOR, tools/scene_cards.py)}. The names are content/scenes.json's
    (each scene with the line of its story it shows, how it was made); the file is the one of prototype/pictures/ that carries the name.
    A scene without a file, or of a story that is not here, is dropped, so the page never asks for a missing picture."""
    import re
    mp, d = ROOT / "content/scenes.json", ROOT / "prototype/pictures"
    if not mp.exists():
        return {}
    m, files = json.loads(mp.read_text(encoding="utf-8")), {}
    for f in sorted(d.glob("*")) if d.is_dir() else []:
        x = re.fullmatch(r"([a-z0-9-]+)-[0-9a-f]{10}\.(?:webp|avif)", f.name)
        if x:
            files[x[1]] = "pictures/" + f.name
    ids = {s["id"] for s in stories}
    op = m.get("open") or []
    return {"o": [files[n] for n in op] if all(n in files for n in op) else [], "f": {n: files[n] for n in m["pictures"] if n in files}, "s": {k: v for k, v in m["stories"].items() if k in ids and v in files},
            "c": {k: files["card-" + k] for k in m["stories"] if k in ids and "card-" + k in files}}


def build_shelf_catalog(stories):
    """the one-line-per-story list the shell paints the library from BEFORE the stories are parsed (wave 127)"""
    return [{"id": st["id"], "group": st.get("group"), "title": st["title"], "subtitle": st.get("subtitle"), "level": st.get("level"),
             "levelName": st.get("levelName"), "chapters": len(st.get("chapters") or []),
             "sentences": sum(len(c.get("sentences") or []) for c in (st.get("chapters") or [])),
             "published": st.get("published"), "access": st.get("access")} for st in stories]


def load_mujam490():
    """(v490) the bāb of a verb as the classical dictionaries give it (content/rules/mujam380.json): root → bābs with their pages, and the books'
    names. BabModel asks it before it guesses."""
    p = ROOT / "content/rules/mujam380.json"
    if not p.exists():
        return None
    sys.path.insert(0, str(ROOT))
    from qissa_core.core_grammar.sarf.mujam380 import Mujam
    data = json.loads(p.read_text(encoding="utf-8"))
    table = Mujam(data).bab_table()
    used = {x[0] if i else x[1] for row in table.values() for part in row.split(";") for i, x in enumerate(part.split(","))}
    return {"books": {c: [b["title"], b["author"]] for c, b in data["books"].items() if c in used}, "roots": table}


def load_ishtiqaq():
    """content/rules/ishtiqaq.json with what the ingestion and learning layers add to it (wave 160): `cites` — every
    *.cites.json the treatise pipeline wrote (which rule is treated in which section of which source) — and
    `tendencies`, the induced tendencies of the Form I masdar. The table itself stays what both interpreters share."""
    p = ROOT / "content/rules/ishtiqaq.json"
    if not p.exists():
        return None
    law = json.loads(p.read_text(encoding="utf-8"))
    law["cites"] = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "content/rules").glob("*.cites.json"))]
    t = ROOT / "content/rules/masdar_tendencies.json"
    if t.exists():
        law["tendencies"] = json.loads(t.read_text(encoding="utf-8"))
    return law


def load_catechism():
    """content/catechism/*.json — the madrasah's sual-cevap banks (wave 64): {book, title{en,tr}, source, items[{id, n, q, a, ar[], notes[], story?, chapter?}]}."""
    out = []
    for f in sorted((ROOT / "content/catechism").glob("*.json")) if (ROOT / "content/catechism").is_dir() else []:
        out.append(json.loads(f.read_text(encoding="utf-8")))
    return out


def load_insaf():
    """content/rules/insaf_masail.json (v339-I) — Ibn al-Anbārī's al-Inṣāf, one record per masʾala, cut by script from
    research/sources/insaf-ibn-al-anbari-src.txt; every `_ar` field is a verbatim substring of that file."""
    p = ROOT / "content/rules/insaf_masail.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_ilal():
    """(v348-F) content/rules/ilal.json — the grammarians' own reasons (taʿlīl) cut by script from three commentaries and kept by hand
    (tools/ilal/); every `ar` is a verbatim substring of its source file. Shipped compact: the reasons, the books' names, and for each
    grammar note the topics content/rules/commentary_links.json joined it to (only topics that have a reason)."""
    p, q = ROOT / "content/rules/ilal.json", ROOT / "content/rules/commentary_links.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    keep = ("id", "topic", "kind", "ar", "pre", "book", "vol_page", "shamela_page", "en", "tr", "role", "cls", "case", "short", "why_at")
    rs = [{k: r[k] for k in keep if k in r} for r in d["reasons"]]
    have = {r["topic"] for r in rs}
    nt = {}
    if q.exists():
        for x in json.loads(q.read_text(encoding="utf-8"))["links"]:
            if x["topic"].startswith("note:"):
                t = [t for t in x["topics"] if t in have]
                if t:
                    nt[x["topic"][5:]] = t
    books = {k: {f: v[f] for f in ("ar", "short_en", "short_tr")} for k, v in d["books"].items()}
    return {"books": books, "reasons": rs, "noteTopics": nt}



def tashkil369_js():
    """(v369-vowel) content/models/tashkil369.json (tools/ml/train_tashkil.py) as four string constants: TASHKIL369 (the small meta JSON:
    bits, scales, the corpus named, the calibration table), TASHKIL369_T (bare word → frames, sorted, one line a word: found by bisection),
    TASHKIL369_F / _E (6-bit weights, one character each, read with charCodeAt). tools/pubsplit.py moves all four to the LAST body slice."""
    # (v373-ML) THE BUILD SWITCH. The page ships content/models/tashkil369.json — the CLEAN prior (tools/ml/tashkil_clean.py: the shelf's
    # vowels and the Qurʾān's, nothing derived from GPL data). The Tashkeela-trained prior (GPL-2.0, v369) is kept, not shipped:
    # research/ml/tashkil369-gpl-tashkeela.json; an EXPERIMENT build takes it with QISSA_TASHKIL=<that file> — never a build that ships.
    import os
    p = Path(os.environ["QISSA_TASHKIL"]) if os.environ.get("QISSA_TASHKIL") else ROOT / "content/models/tashkil369.json"
    if not p.exists():
        return [js(n, None) for n in ("TASHKIL369", "TASHKIL369_T", "TASHKIL369_F", "TASHKIL369_E")]
    m = json.loads(p.read_text(encoding="utf-8"))
    meta = {k: v for k, v in m.items() if k != "table"}
    meta["frame"] = {k: v for k, v in m["frame"].items() if k != "w"}; meta["ending"] = {k: v for k, v in m["ending"].items() if k != "w"}
    return [js("TASHKIL369", json.dumps(meta, ensure_ascii=False, separators=(",", ":"))), js("TASHKIL369_T", m["table"]),
            js("TASHKIL369_F", m["frame"]["w"]), js("TASHKIL369_E", m["ending"]["w"])]


def shahid378_js():
    """(v377-QWD) content/models/shahid378.txt (tools/ml/shahid378.py table): the witness counts, one sorted line a word, one string constant."""
    p = ROOT / "content/models/shahid378.txt"
    return js("SHAHID378_T", p.read_text(encoding="utf-8").rstrip("\n") if p.exists() else None)


def load_qatr():
    """(v368-Q) Sharḥ Qaṭr al-Nadā's map (content/rules/toc_qatr.json, tools/ledger/qatr_toc.py) with the ledger's status of each rule
    (content/rules/coverage_qatr.json) as ONE compact JSON string: tools/pubsplit.py moves it into the LAST body slice; the reader parses
    it when a «قطر الندى» card is opened or the course page first needs it (Qatr368.data).
    b: [id, title, Shamela pages a, b, printed a, b, Alfiyya unit, Iẓhār item, Shudhūr rules a, b]
    r: [id, bāb index, the matn, Shamela page, printed page, en, tr, status a / o / w / "", examples [words, page, 0 matn | 1 sharḥ, kind, pre, our vowels]]"""
    import re as _re
    p, c = ROOT / "content/rules/toc_qatr.json", ROOT / "content/rules/coverage_qatr.json"
    if not p.exists():
        return None
    t = json.loads(p.read_text(encoding="utf-8")); cov = json.loads(c.read_text(encoding="utf-8"))["entries"] if c.exists() else []
    key = lambda s: _re.sub(r"[أإآٱ]", "ا", _re.sub(r"[\u064b-\u0652\u0670\u0640]", "", s)).replace("ى", "ي").replace("ة", "ه")
    st = {e["id"]: ("w" if e.get("warn") else {"applied": "a", "offered": "o"}.get(e["status"], "")) for e in cov}
    sv = {key(pr["sv"]): pr["sv"] for e in cov for pr in e.get("probes", [])}
    bi = {b["id"]: k for k, b in enumerate(t["babs"])}
    def ex(e):
        k = key(e["t"]); v = sv.get(k) or (sv.get(k[1:]) if e.get("pre") else None) or ""
        return [e["t"], e["p"], 1 if e["in"] == "sharh" else 0, e["k"], e.get("pre", ""), v]
    bs = [[b["id"], b["title"], b["pages"][0], b["pages"][1], b["printed"][0], b["printed"][1], (b.get("links") or {}).get("alfiyya", ""),
           (b.get("links") or {}).get("izhar", ""), ((b.get("links") or {}).get("shudhur") or [0, 0])[0], ((b.get("links") or {}).get("shudhur") or [0, 0])[1]] for b in t["babs"]]
    rs = [[r["id"], bi[r["bab"]], r["ar"], r["page"], r["printed"], r["en"], r["tr"], st.get(r["id"], ""), [ex(e) for e in r["examples"]]] for r in t["rules"]]
    return json.dumps({"b": bs, "r": rs}, ensure_ascii=False, separators=(",", ":"))


def load_jana():
    """(v365-N) al-Janā al-dānī's map (content/rules/toc_jana.json, tools/ledger/jana_toc.py) with our sense glosses (content/rules/
    jana_glosses.json, review pending) as ONE compact JSON string: tools/pubsplit.py moves it into the LAST body slice; the reader parses it
    when a particle's «الجنى الداني» card or the particles' page first needs it (Jana365.data)."""
    import re as _re
    p, g = ROOT / "content/rules/toc_jana.json", ROOT / "content/rules/jana_glosses.json"
    if not p.exists():
        return None
    t = json.loads(p.read_text(encoding="utf-8")); G = json.loads(g.read_text(encoding="utf-8"))["glosses"] if g.exists() else {}
    def stem(l):
        l = _re.sub(r"^(أن (تكون|يكون|تقع|يقع)) ", "", l); return _re.split(r"[،.]| نحو| كقول| كقوله", l)[0].strip()
    def it(x):
        gl = G.get(stem(x["label"])) or ["", "", ""]
        return [x.get("n", 0), x["label"], x["line"], x["page"], gl[0], gl[1], gl[2] if len(gl) > 2 else ""]
    hs = [{"id": e["id"], "t": e["title"], "f": e["form"], "fv": e["form_v"], "ch": e["chapter"], "p": e["pages"], "pr": e["printed"],
           "h": e["head"], "d": [it(x) for x in e["divisions"]],
           "e": [{"i": r["intro"], "k": "s" if r["kind"] == "senses" else "o", "it": [it(x) for x in r["items"]]} for r in e["enumerations"]]}
          for e in t["harfs"]]
    out = {"v": 1, "ch": [c["ar"] for c in t["chapters"]], "src": t["source"], "harfs": hs}
    m = load_mughni368()
    if m:   # (v368-M) Mughnī al-labīb rides inside this lazy string as inner JSON strings (each parsed only when its card is tapped / its ḥarf opened)
        out["jm"] = m[0]; out["m368"] = m[1]
    return json.dumps(out, ensure_ascii=False, separators=(",", ":"))

def load_mughni368():
    """(v368-M) Mughnī al-labīb for the reader: (al-Janā id → Mughnī id, a small object of JSON STRINGS — one per entry, so a tapped card parses its own entry only) from content/rules/toc_mughni.json
    (tools/ledger/mughni_toc.py), join_harf.json (mughni_join.py) and our concept glosses harf_concepts.json (review pending). Only the
    lists of SENSES go to the page; the book's other enumerations (rulings, differences) stay in the toc."""
    pt, pj, pc = (ROOT / "content/rules" / n for n in ("toc_mughni.json", "join_harf.json", "harf_concepts.json"))
    if not (pt.exists() and pj.exists() and pc.exists()):
        return None
    import re as _re
    t = json.loads(pt.read_text(encoding="utf-8")); J = json.loads(pj.read_text(encoding="utf-8")); C = json.loads(pc.read_text(encoding="utf-8"))["concepts"]
    HAR = _re.compile(r"[ً-ْٰـ]")
    def key(x):
        return _re.sub(r"[أإآٱ]", "ا", HAR.sub("", x)).replace("ى", "ي").replace("ة", "ه")
    R = [(c[0], _re.compile(c[1])) for c in C]
    def cid(label):
        k = key(label)
        return next((i for i, rx in R if k.strip() and rx.search(k)), "")
    def sh(x):
        s = x.get("shahid")
        return [s["kind"], s["ar"], s["page"], s.get("cont", "")] if s else ["", "", 0, ""]
    E = {}
    for e in t["entries"]:
        runs = [{"k": r["k"], "i": r["intro"], "it": [[it["n"], it["label"], it["line"], it["page"], cid(it["label"])] + sh(it) for it in r["items"]]}
                for r in e["enumerations"] if r["kind"] == "senses"]
        E[e["id"]] = {"t": e["title"], "f": e["form"], "fv": e["form_v"], "p": e["pages"], "h": e["head"], "h2": e.get("head2", "") if not runs else "",
                      "sh": (sh(e) if e.get("shahid") else None), "e": runs}
    used = {c for e in E.values() for g in e["e"] for x in g["it"] for c in [x[4]] if c} | {r["c"] for p in J["pairs"] for r in p["rows"]}
    JJ = {p["m"]: {"j": p["j"], "r": [[r["c"], r["kind"], 1 if r.get("names_differ") else 0, r["m"], r["j"]] for r in p["rows"]],
                   "um": p.get("unpaired_m", []), "uj": p.get("unpaired_j", [])} for p in J["pairs"]}
    b2 = t["bab2"]
    def kind(x):
        return [x["n"], x["label"], x["line"], x["page"]] + sh(x)
    dj = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    for mid, e in E.items():
        if mid in JJ:
            e["J"] = JJ[mid]
    # inner STRINGS: one per entry (its senses and its join), X (khilāf rows, concept glosses, the entries only Mughnī heads), B (the bābs), B2
    doc = {"E": {mid: dj(e) for mid, e in E.items()},
           "X": dj({"K": J["khilaf"], "C": {c[0]: [c[2], c[3]] for c in C if c[0] in used},
                    "only": [[m, E[m]["f"], E[m]["fv"], E[m]["t"], E[m]["p"][0], E[m]["p"][1]] for m in J["m_only_entries"]]}),
           "B": dj([{"n": b["n"], "ar": b["ar"], "title": b["title"], "p": b["pages"], "s": [[s["ar"], s["page"]] for s in b["sections"]]} for b in t["babs"]]),
           "B2": dj({"defs": {k: [v["line"], v["page"]] for k, v in b2["defs"].items()}, "none": [kind(x) for x in b2["no_mahall"]], "has": [kind(x) for x in b2["has_mahall"]]})}
    jm = {j: p["m"] for p in J["pairs"] for j in p["j"]}
    return jm, doc

def load_alfcourse():
    """(v358-A) content/rules/alfiyya_course.json (tools/alfiyya_course.py) — the Alfiyya as a course, cut to what Alfiyya358 reads, as ONE JSON
    string: tools/pubsplit.py moves it into the LAST body slice (like ALFIYYA_JSON), the reader parses it on the course's first open."""
    p = ROOT / "content/rules/alfiyya_course.json"
    if not p.exists():
        return None
    c = json.loads(p.read_text(encoding="utf-8"))
    for u in c["units"]:
        u["corpus"] = [{k: x[k] for k in ("k", "ar", "w", "a")} for x in u["corpus"]]
    return json.dumps({k: c[k] for k in ("babs", "verses", "units", "counts")}, ensure_ascii=False, separators=(",", ":"))


def load_alftext():
    """(v371-X) content/rules/alfiyya_course_text.json (tools/alfiyya_text.py) — the Alfiyya course's en / tr explanations (a summary per unit,
    what each run of verses says), ONE JSON string of its own: tools/pubsplit.py moves it into the LAST body slice; AlfText371 parses it when a
    unit of the course is first opened (the course page itself does not read it)."""
    p = ROOT / "content/rules/alfiyya_course_text.json"
    if not p.exists():
        return None
    c = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps({"units": c["units"]}, ensure_ascii=False, separators=(",", ":"))


def load_iztext():
    """(v371-X) content/rules/izhar_course_text.json — our en / tr explanation of the Iẓhār units the received tercüme has no line for, ONE JSON
    string: tools/pubsplit.py moves it into the LAST body slice; IzText371 parses it when such a unit's card is first drawn."""
    p = ROOT / "content/rules/izhar_course_text.json"
    if not p.exists():
        return None
    return json.dumps(json.loads(p.read_text(encoding="utf-8"))["units"], ensure_ascii=False, separators=(",", ":"))


def load_huruf():
    """(v371-S) content/rules/huruf_course.json (tools/huruf_course.py) — the Ḥurūf al-Maʿānī course, cut to what Huruf371 reads, as ONE JSON
    string: tools/pubsplit.py moves it into the LAST body slice, the reader parses it on the course's first open."""
    p = ROOT / "content/rules/huruf_course.json"
    if not p.exists():
        return None
    c = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps({k: c[k] for k in ("concepts", "sentences", "units", "counts")}, ensure_ascii=False, separators=(",", ":"))


def load_sila365(name):
    """(v365-M · sila365) content/rules/ibari.json / sila.json (tools/sila365.py) — the set expressions and the verb with its preposition,
    each ONE JSON string: tools/pubsplit.py moves them into the LAST body slice; Ibari365 / Sila365 parse them on first need."""
    p = ROOT / "content/rules" / name
    if not p.exists():
        return None
    return json.dumps(json.loads(p.read_text(encoding="utf-8")), ensure_ascii=False, separators=(",", ":"))


def load_masala378():
    """(v376-GAM) content/masala_map.json (v376-FQH): the worship chapters as the book's own trees, ONE JSON string, parsed on the first map opened."""
    p = ROOT / "content/masala_map.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps({k: d[k] for k in ("v", "note", "kinds", "maps")}, ensure_ascii=False, separators=(",", ":"))


def load_first379():
    """(v379-BEG) content/first_steps.json: the first ladder of practice (from the first word to the first case ending), ONE JSON string, parsed on the first step opened."""
    p = ROOT / "content/first_steps.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps({k: d[k] for k in ("v", "words", "dem", "fresh", "was", "lines", "forms", "steps")}, ensure_ascii=False, separators=(",", ":"))


def load_kitab493():
    """(v493-KIT) content/kitab493.json, the small book: read by tools/kitab493.py first (a page under 90 % known words stops the build), its pages' figures printed; ONE JSON string, parsed when the book is opened."""
    import kitab493
    B, D, bad, rows = kitab493.check(); print("  my first book:\n" + kitab493.pages(rows))
    if bad: raise SystemExit("kitab493: " + "; ".join(bad))
    pg = [dict({k: p[k] for k in ("step", "new", "note", "lines") if k in p}, pct=round(r[4])) for p, r in zip(B["pages"], rows)]
    st = D["steps"][0]["end"]["st"]; first = next(x[2] for x in kitab493.ranking(D, B) if x[0] == st)
    return json.dumps({"title": B["title"], "words": B["words"], "forms": B["forms"], "pages": pg, "first": {"st": st, "pct": round(first["all"])}}, ensure_ascii=False, separators=(",", ":"))


def load_voice493():
    """(v493-SES) content/voice493.json: which texts a human voice has read AND a second person has passed (tools/voice493.py); nothing passed = null, and the page shows nothing."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("voice493", ROOT / "tools/voice493.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.for_page()


def load_like379():
    """(v379-BAL) content/likeness_steps.json: the balāgha course's first ladder (likeness), ONE JSON string, parsed on its first opening."""
    p = ROOT / "content/likeness_steps.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text(encoding="utf-8"))
    return json.dumps({k: d[k] for k in ("v", "sentences", "verses", "steps")}, ensure_ascii=False, separators=(",", ":"))


def load_lessons491(index=False):
    """(v491-DRS) content/lessons491.json: the sittings in the order of the Emsile and the Binâ. The road's index rides with the core; the sittings, written out by
    tools/lessons491.py (a sitting needs no story's body), are ONE JSON string, parsed on the first sitting opened."""
    p = ROOT / "content/lessons491.json"
    if not p.exists():
        return None
    import importlib.util
    spec = importlib.util.spec_from_file_location("lessons491", ROOT / "tools/lessons491.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    D = json.loads(p.read_text(encoding="utf-8"))
    return m.index(D) if index else json.dumps(m.resolved(D), ensure_ascii=False, separators=(",", ":"))


def load_alfiyya():
    """(v352-A) content/rules/alfiyya.json — the Alfiyya's verses cut by script from Ibn ʿAqīl's Sharḥ (tools/ledger/aqil_alfiyya.py).
    Shipped compact: the verses joined to a grammar note (the «Elfiye» cards, the «beyti bul» round's items) and, for the round's
    choices, the two nearest other verses of the bāb; every `ar` / `r` a verbatim substring of the source. Shipped as ONE JSON string,
    parsed on the first note that asks (`Alfiyya352.data()`): nothing is read on the door's path."""
    p = ROOT / "content/rules/alfiyya.json"
    if not p.exists():
        return None
    vs = json.loads(p.read_text(encoding="utf-8"))
    babs, keep = [], {}
    for v in vs:
        if v["notes"]:
            sib = [x for x in vs if x["bab"] == v["bab"] and not x["notes"] and x.get("rule_ar") != v.get("rule_ar")]
            sib.sort(key=lambda x: abs(x["n"] - v["n"]))
            for x in [v] + sib[:2]:
                keep[x["n"]] = x
    out = []
    for n in sorted(keep):
        v = keep[n]
        if v["bab"] not in babs:
            babs.append(v["bab"])
        d = {"n": n, "b": babs.index(v["bab"]), "ar": v["ar"], "p": v["page"], "sp": v["sp"]}
        if v["notes"]:
            d.update(notes=v["notes"], r=v.get("rule_ar"), rp=v.get("rule_page"), rs=v.get("rule_sp"))
            if v.get("en"):
                d.update(en=v["en"], tr=v["tr"])
        out.append(d)
    return {"babs": babs, "v": out}
def load_amthal():
    """content/rules/amthal_index.json (v348-A) — every proverb of al-Bakrī's Faṣl al-maqāl cut by script (tools/sources/amthal_index.py) from
    research/sources/fasl-al-maqal-bakri-src.txt: the mathal as the e-text prints it, its bāb, pages, the length of its tale, and the mathal-*
    package that carries the tale where one does."""
    p = ROOT / "content/rules/amthal_index.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None

def load_note_pointers():
    """(v379-FED) content/rules/note_pointers379.json — which note answers best when a note is opened from a word. Only the rules that are switched on,
    and of each only what NotePoint379 reads (the twin: tools/eval/notepoint379.py)."""
    p = ROOT / "content/rules/note_pointers379.json"
    if not p.exists(): return []
    return [{k: r[k] for k in ("note", "to", "keep", "w", "irab", "without", "prev") if k in r} for r in json.loads(p.read_text(encoding="utf-8"))["rules"] if r.get("on")]


def load_istilah372():
    """(v372-QWD) the grammarians' vocabulary for the Istilah372 lexicon class: content/rules/istilah372.json (the heads no glossary owns: root,
    pos, kind, gloss) and content/rules/iarab_terms.json (v372-DATA's 218 terms: category, meaning, label) — one lazy string, parsed on first use."""
    hp, tp = ROOT / "content/rules/istilah372.json", ROOT / "content/rules/iarab_terms.json"
    heads = json.loads(hp.read_text(encoding="utf-8"))["heads"] if hp.exists() else []
    terms = json.loads(tp.read_text(encoding="utf-8"))["terms"] if tp.exists() else []
    return json.dumps({"heads": heads, "terms": terms}, ensure_ascii=False, separators=(",", ":"))


def load_usul():
    """(v352-U) the uṣūl feeders, shipped small (≈ 12 KB): the kinds of ʿilla as al-Iqtirāḥ reports them + the {ilal id → kind} side table
    (content/rules/ilal_kinds.json), and the «İki yöntem» cards of the khilaf lab (content/rules/usul_methods.json). Every `*ar` is a
    verbatim substring of its source file (smoke «v352-U …»)."""
    p, q = ROOT / "content/rules/ilal_kinds.json", ROOT / "content/rules/usul_methods.json"
    out = {}
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        out["kinds"] = [{k: x[k] for k in ("id", "name_ar", "ex_ar", "page", "shamela", "by", "en", "tr")} for x in d["kinds"]]
        out["tags"] = {i: v["kind"] for i, v in d["tags"].items()}
    if q.exists():
        out["methods"] = json.loads(q.read_text(encoding="utf-8"))["cards"]
    return out or None


def build_catalog(pkgs):
    """Build a catalog.json index from discovered packages.

    Returns a catalog dict with packages sorted by level then id (stable/diff-friendly).
    Each package entry includes: id, title, level, levelName, version, access,
    storyGroup, reviewStatus, chapters (count).
    """
    catalog_packages = []
    for pkg in pkgs:
        manifest = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
        entry = {
            "id": manifest["id"],
            "title": manifest["title"],
            "level": manifest.get("level", 1),
            "levelName": manifest.get("levelName", ""),
            "version": manifest.get("version", ""),
            "published": manifest.get("published", ""),
            "access": manifest.get("access", "free"),
            "storyGroup": manifest.get("storyGroup", manifest["id"]),
            "reviewStatus": manifest.get("attribution", {}).get("reviewStatus", ""),
            "chapters": len(manifest.get("chapters", [])),
        }
        catalog_packages.append(entry)

    # Sort by level then id for deterministic output
    catalog_packages.sort(key=lambda p: (p["level"], p["id"]))

    return {
        "catalogVersion": "0.1",
        "generatedFrom": "tools/build_prototype.py",
        "packages": catalog_packages,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--package", type=Path, default=None,
                    help="build a standalone reader for a single package")
    ap.add_argument("--packages", type=Path, nargs="*", default=None)
    ap.add_argument("--grammar-dir", type=Path, default=ROOT / "content/grammar")
    ap.add_argument("--html", type=Path, default=ROOT / "prototype/reader.html")
    args = ap.parse_args()
    # (v380-SIZE) here, not at the top: five files load this one as a module, from places where page_data.py is not on the path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import page_data
    filtered = page_data.setup()   # the git filter that stores the page without the blocks below — written once per clone

    # Track whether we're doing a full discovery (for catalog write guard)
    is_full_discovery = False
    if args.package:
        pkgs = [args.package]
    elif args.packages:
        pkgs = args.packages
    else:
        pkgs = discover()
        is_full_discovery = True
    if not pkgs:
        raise SystemExit("no packages found")
    if is_full_discovery:   # (v492-KAY) no text without its kind, no note that speaks of files
        bad = kunye492.check(KUNYE492)[0]
        if bad:
            raise SystemExit("tools/kunye492.py: " + "; ".join(bad[:8]))

    irab_tr = load_irab_tr()
    stories = [build_story(p, irab_tr) for p in pkgs]
    grammar = build_grammar(args.grammar_dir)
    catalog_js = js("CATALOG", build_shelf_catalog(stories))   # from the bodies, before they are folded into strings
    lazy_bodies(stories)   # (wave 148)
    course351(stories)     # (v351-I) the Iẓhār course rides in the Iẓhār story's body — loaded with it, never at the door
    block = "\n".join([
        START,
        "// Generated by tools/build_prototype.py — DO NOT EDIT BY HAND.",
        f"// Packages: {', '.join(p.name for p in pkgs)}",
        js("STORIES", stories),
        js("GRAMMAR", grammar),
        js("BAB_MODEL", json.loads((ROOT / "content/models/bab_model.json").read_text(encoding="utf-8")) if (ROOT / "content/models/bab_model.json").exists() else None),
        js("MUJAM490", load_mujam490()),
        # (v379-BAL) the figure model's weight rides only while the page shows its shortlist (FigurePredictor.SHOWN379 in the template) — off since its reading on four held-out balāgha books
        js("FIGURE_MODEL", json.loads((ROOT / "content/models/figure_model.json").read_text(encoding="utf-8")) if figure_shown379() and (ROOT / "content/models/figure_model.json").exists() else None),
        # (wave 136) the IrabModel's weights, fitted by tools/gen_irab_model.js and gated against a fresh fit; the reader
        # reads them only when their corpus signature is its own (the single-package hadith reader trains as before)
        js("IRAB_MODEL", json.loads((ROOT / "content/models/irab_model.json").read_text(encoding="utf-8")) if (ROOT / "content/models/irab_model.json").exists() else None),
        js("CATECHISM", load_catechism()),
        # (wave 158) the derivation law table — one JSON, read by the reader's IshtiqaqEngine and by qissa_core alike
        js("ISHTIQAQ_LAW", load_ishtiqaq()),
        # (v339-I) al-Inṣāf's masāʾil — the khilaf lab and the gKhilaf game read this table only
        js("INSAF", load_insaf()),
        # (v348-F) the commentaries' reasons — the notes' «Neden böyle?», the reason chain, the rule of the day and «لِمَاذَا؟» read this
        js("ILAL", load_ilal()),
        # (v352-A) the Alfiyya's verses on the notes — the «Elfiye» cards and the «beyti bul» round read this
        js("ALFIYYA_JSON", json.dumps(load_alfiyya(), ensure_ascii=False, separators=(",", ":"))),
        # (v358-A) the Alfiyya course — one lazy string (the last body slice on the hosted copy), parsed on the course's first open
        js("ALFCOURSE358", load_alfcourse()),
        # (v371-X) the Alfiyya course's explanations (en / tr) — one lazy string of their own (the last body slice on the hosted copy)
        js("ALFTEXT371", load_alftext()),
        js("IZTEXT371", load_iztext()),
        js("AMTHAL", load_amthal()),
        # (v372-QWD) the grammarians' vocabulary — Istilah372's heads and the 218 terms, one lazy string
        js("ISTILAH372", load_istilah372()),
        js("NOTE_POINTERS379", load_note_pointers()),
        # (v365-M) set expressions + the verb's preposition — two lazy strings (the last body slice on the hosted copy)
        js("IBARI365", load_sila365("ibari.json")),
        js("SILA365", load_sila365("sila.json")),
        # (v376-GAM) the masʾala maps of the worship chapters — one lazy string (the last body slice on the hosted copy), read by Masala378
        js("MASALA378", load_masala378()),
        # (v379-BEG) the beginners' first steps — one lazy string (the last body slice on the hosted copy), read by Ilk379
        js("FIRST379", load_first379()), js("KITAB493", load_kitab493()),   # (v493-KIT) the small book beside the steps
        js("SES493", load_voice493()),   # (v493-SES) null until a person has heard and passed a recording
        js("VERSE379", (ROOT / "content/rules/verse_sentences.json").read_text(encoding="utf-8")),   # (v379-BEG) sentences that hold a verse: ids
        js("LIKE379", load_like379()),   # (v379-BAL)
        js("LESSIDX491", load_lessons491(True)), js("LESSONS491", load_lessons491()),   # (v491-DRS) the road's index · the sittings
        # (v491-UST) the small teacher: its frames, and the engine's own word on the endings of levels 1 to 3 (tools/ustad_votes.js) — two lazy strings (the last body slice on the hosted copy)
        js("USTAD491", json.dumps({k: v for k, v in json.loads((ROOT / "content/ustad.json").read_text(encoding="utf-8")).items() if k not in ("note", "review")}, ensure_ascii=False, separators=(",", ":"))),
        js("HERE491", json.dumps({k: {x: v[x] for x in ("tr", "en", "at")} for k, v in gloss_here.table().items()}, ensure_ascii=False, separators=(",", ":"))),   # (v491-ANL)
        js("MANA492", (ROOT / "content/rules/mana492.json").read_text(encoding="utf-8").strip()),   # (v492-FIL)
        js("HOCA494", json.dumps({**hoca492.neden_page(), "irab": hoca492.cevap()["irab"]}, ensure_ascii=False, separators=(",", ":"))),   # (v494-KAV) the chains of «Neden» the hoca has judged
        js("SLIP494", (ROOT / "content/rules/slip494.json").read_text(encoding="utf-8").strip()),   # (v494-CUM) the words and verbs of «Cümleme bak»
        js("TUR495", (ROOT / "content/rules/tur495.json").read_text(encoding="utf-8").strip()),   # (v495-HIZ) the ready questions of the seven games that walked the shelf (tools/tur495.js)
        js("NED494", json.dumps(neden494.page(), ensure_ascii=False, separators=(",", ":"))),   # (v494-HCV-N) singular or broken plural, and what governs a ẓarf: read word by word
        js("PLAIN491", json.dumps([{"id": t["id"], "tr": t["tr"], "en": t["en"], "f_tr": t["forms_tr"], "f_en": t["forms_en"], "p_tr": t["plain_tr"], "p_en": t["plain_en"], "n": t["note"], **({"only": t["only"]} if "only" in t else {}), **({"read": 1} if t["id"] in hoca492.cevap()["terms"] else {})}
                                   for t in json.loads((ROOT / "content/i18n/plain_terms.json").read_text(encoding="utf-8"))["terms"]], ensure_ascii=False, separators=(",", ":"))),   # (v491-ANL)
        js("VOTES491", (ROOT / "content/rules/ustad_votes.json").read_text(encoding="utf-8").strip()),
        # (v365-N) al-Janā al-dānī — the particles' map and our glosses, one lazy string (the last body slice on the hosted copy)
        js("JANA365", load_jana()),
        # (v371-S) the Ḥurūf al-Maʿānī course — one lazy string (the last body slice on the hosted copy), parsed on the course's first open
        js("HURUF371", load_huruf()),
        # (v368-Q) Sharḥ Qaṭr al-Nadā — the course map and the ledger's marks, one lazy string (the last body slice on the hosted copy)
        js("QATR368", load_qatr()),
        # (v369-vowel) the trained prior under the vowelling engine — four lazy strings (the last body slice on the hosted copy): the
        # meta JSON, the table of frames, the frame model's and the ending model's weights (one character a weight; nothing is parsed)
        *tashkil369_js(),
        shahid378_js(),

        # (v352-U) the kinds of ʿilla (al-Iqtirāḥ) and the khilaf lab's «İki yöntem» cards
        js("USUL", load_usul()),
        js("REF_GROUPS", [
            {"id": "sarf", "ar": "الصَّرْف",
             "label": {"en": "Morphology — after Emsile & Bina",
                       "tr": "Sarf — Emsile ve Binâ'ya göre"}},
            {"id": "nahw", "ar": "النَّحْو",
             "label": {"en": "Syntax — after al-Kafiya & Qatr al-Nada",
                       "tr": "Nahiv — Kâfiye ve Katru'n-Nedâ'ya göre"}},
            {"id": "awamil", "ar": "الْعَوَامِل",
             "label": {"en": "Governors — after Birgivi's Awamil",
                       "tr": "Âmiller — Birgivî'nin Avâmil'ine göre"}},
            {"id": "arud", "ar": "الْعَرُوض",
             "label": {"en": "Prosody — the metres and the rhyme, after al-Khalil",
                       "tr": "Arûz — bahirler ve kafiye, Halîl'e göre"}},
            {"id": "balagha", "ar": "الْبَلَاغَة",
             "label": {"en": "Rhetoric — after al-Qazwini's Talkhis",
                       "tr": "Belâgat — Kazvînî'nin Telhîs'ine göre"}},
            {"id": "bayan", "ar": "الْبَيَان",
             "label": {"en": "Figuration — the Talkhis, Fann 2: tashbih, majaz, kinaya",
                       "tr": "Beyân — Telhîs'in ikinci fenni: teşbih, mecaz, kinaye"}},
            {"id": "badi", "ar": "الْبَدِيع",
             "label": {"en": "Embellishment — the Talkhis, Fann 3: tibaq, muqabala, jinas",
                       "tr": "Bedî' — Telhîs'in üçüncü fenni: tıbâk, mukabele, cinas"}},
            # (v359-E) the first book: the Amthila and the pronouns where it teaches them — listed FIRST (top), appended here
            {"id": "emsile", "ar": "الْأَمْثِلَةُ", "top": True,
             "label": {"en": "Morphology — the Amthila, the first book: one verb's forms, their persons, and the pronouns",
                       "tr": "Sarf — Emsile, ilk kitap: bir fiilin sîgaları, çekimleri ve zamirler"}},
        ]),
        # (wave 127) the data script is the LAST script of the page; this line hands the shell its data
        'if (typeof window.__qissaDataReady === "function") window.__qissaDataReady();',
        END,
    ])

    html = args.html.read_text(encoding="utf-8")
    # (v380-SIZE) a single-package build fills only the data and the catalog; the pictures' two tables come with the page it is given
    if not is_full_discovery and page_data.STUB_MARK.decode() in html:
        raise SystemExit(f"{args.html} is the page as git stores it, without its data — run python3 tools/build_prototype.py first and copy the page it builds")
    i, j = html.find(START), html.find(END)
    if i == -1 or j == -1:
        raise SystemExit(f"markers {START} / {END} not found in {args.html}")
    html = html[:i] + block + html[j + len(END):]
    # (wave 127) the catalog at the top of the code script — the skeleton library is drawn from it before the data parses
    ci, cj = html.find(CAT_START), html.find(CAT_END)
    if ci == -1 or cj == -1:
        raise SystemExit(f"markers {CAT_START} / {CAT_END} not found in {args.html} — the reader predates wave 127")
    html = html[:ci] + "\n".join([CAT_START, catalog_js, CAT_END]) + html[cj + len(CAT_END):]
    # (v369-D) the door's pictures, in the code (the hosted copy's app.js): the skeleton's first rows wear them
    vi, vj = html.find(COV_START), html.find(COV_END)
    if vi != -1 and vj != -1 and is_full_discovery:
        html = html[:vi] + "\n".join([COV_START, js("COVERS369", load_covers(stories)), COV_END]) + html[vj + len(COV_END):]
    # (v377-ART) the painted scenes' table: names and addresses only, never a picture
    si, sj = html.find(SCN_START), html.find(SCN_END)
    if si != -1 and sj != -1 and is_full_discovery:
        import re
        sc = load_scenes(stories)
        op = json.dumps(sc.pop("o", []))   # the opening's seven files, in the small script that runs before the code
        html = html[:si] + "\n".join([SCN_START, js("SCENES377", sc), SCN_END]) + html[sj + len(SCN_END):]
        html = re.sub(r"/\*OP377\[\*/.*?/\*\]OP377\*/", lambda _: "/*OP377[*/" + op + "/*]OP377*/", html, count=1)
    # v491-DSA BEGIN — the Arabic face: its bytes in this page, its files' addresses in the entrance page. A page with an Arabic letter or mark the face
    # does not draw is not built (tools/ar_font.py: the one constant FACE).
    import ar_font
    ar_font.require(html)
    html = ar_font.put(html, ar_font.inline())
    if is_full_discovery and args.html.resolve() == (ROOT / "prototype/reader.html").resolve():
        door = ROOT / "prototype/welcome.html"
        was = door.read_text(encoding="utf-8")
        ar_font.require(was)
        now = ar_font.put(was, ar_font.linked())
        if now != was: page_data.write_over(str(door), now.encode("utf-8"))
    # v491-DSA END
    raw = html.encode("utf-8")
    del html
    page_data.write_over(str(args.html), raw)
    # (v380-SIZE) which data belong to the page git stores without them: size and hash of each block, constant and story
    if is_full_discovery and args.html.resolve() == (ROOT / "prototype/reader.html").resolve():
        page_data.write_lock(raw, ((st["id"], js("", st)[len("const  = "):-1].encode("utf-8")) for st in stories))
        if filtered: page_data.refresh(raw)
    del raw
    n_tokens = sum(st["stats"]["tokens"] for st in stories)   # (wave 148) the bodies are strings now
    print(f"Rebuilt {args.html}: {len(stories)} stories, {n_tokens} tokens, "
          f"{len(grammar)} grammar notes")

    # Build and write catalog only on full discovery, not on --package single builds
    if is_full_discovery:
        catalog = build_catalog(pkgs)
        catalog_path = ROOT / "content/catalog.json"
        catalog_path.write_text(
            json.dumps(catalog, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        print(f"Wrote catalog.json: {len(catalog['packages'])} packages")


if __name__ == "__main__":
    main()
