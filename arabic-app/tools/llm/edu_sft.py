# -*- coding: utf-8 -*-
"""edu_sft.py — (v376-LLM) the data of the first EDUCATIONAL language model: seven small tasks, each with an answer a machine can check.

  python3 tools/llm/edu_sft.py build  --work WORK --facts WORK/facts.jsonl [--tokenizer DIR] [--wall-extra FILE.jsonl …]
      → WORK/edu_{train,dev,test}.jsonl (scratch, never committed) · WORK/edu_panel.jsonl (the fixed DEV panel the notebook scores) ·
        tools/llm/edu_split.json · research/llm/edu-data-v376.txt
  python3 tools/llm/edu_sft.py bundle --work WORK --out qissa_edu_bundle.zip      what the owner puts on his Drive (no TEST row in it)

THE TASKS (field `task`), and where each target comes from (field `src`):
  irab   the marked word → its AUTHORED iʿrāb line                                                             src = authored
  book   letters only, the marked word → the VERBATIM phrase of a classical iʿrāb book (public domain)          src = classical
  why    why the word ends as it does, EN / TR. `ladder`: the app's «Neden?» steps, sentence frames filled from the authored line
         (Illa346.chain)                                                                                       src = template
         `note`: the shelf's own EN / TR line where it gives a reason (because / çünkü …)                      src = authored
         `line`: the shelf's own EN / TR line of 60 characters or more                                         src = authored
  hint   a hint that names neither role, state nor sign: the course's own question for the role («Neyi? Kimi?») + the governor the
         AmilEngine reads, in a fixed frame                                                                    src = template
         `ask`: a grammar note's title → the note's own guiding questions                                      src = authored
  fix    a sentence with ONE ending rewritten by the app's AlamaEngine → the word, its right form, the reason (ladder steps)   src = template
         a sentence left as it is → «no mistake» (so that a false alarm is measured)                           src = template
         the notes' «common mistakes»: wrong → right → why                                                     src = authored
  rule   the course explanations of v372 (Alfiyya, Izhār, Ḥurūf)                                               src = authored
  ask    the notes' plain + explanation, and the catechism's question → answer                                 src = authored
No target is another model's output. The frames of `hint` and `fix` are fixed sentences written in THIS file (FRAMES) and wait for the hoca.

THE SPLIT: a story group keeps the side v372 gave it (tools/llm/iarab_split.json); a new group is drawn by the same seeded rule. Notes, catechism
items and rule units are split by their own id. THE WALLS: v372's two walls on every sentence, on the classical rows AND on the Arabic runs
inside every explanation; proved again on the written files. The locked sets are never opened (a hashed list of ḥadīth windows stands in for one).
"""
import argparse, collections, glob, hashlib, json, os, pathlib, re, statistics, sys, unicodedata, zipfile

HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import iarab_prompt as P  # noqa: E402
import iarab_sft as S     # noqa: E402

SEED = "v376-LLM"
CAP_SAME_LINE = 12                                                     # TRAIN: one (word, line) pair at most this often (v372: 40)
SHARE = {"irab": .44, "why": .24, "fix": .16, "hint": .08, "book": .02, "rule": .02, "ask": .04}      # the mix of any prefix of TRAIN
PANEL = {"irab": 200, "why": 120, "fix": 160, "hint": 80, "book": 40}   # the DEV panel (600 rows); rule / ask are read by the hoca, not scored
LANGS = ("tr", "en")
nfc = lambda s: unicodedata.normalize("NFC", str(s or ""))
AR = re.compile(r"[\u0621-\u0652\u0670\u0671][\u0621-\u0652\u0670\u0671\s،؛:]*")
ALTERNATIVE = re.compile("(^|[ ،(])(أو|ويجوز|يجوز|وقيل|يحتمل|ويحتمل)[ :]")
REASON = {"tr": re.compile(r"\b(çünkü|zira|bu yüzden|sebebiyle|olduğu için|olduğundan|bitiştiği için)\b", re.I), "en": re.compile(r"\b(because|since|therefore|for it is|so it is)\b", re.I)}
STATE = {"raf": ("merfû", "marfūʿ (rafʿ)"), "nasb": ("mansub", "manṣūb (naṣb)"), "jarr": ("mecrûr", "majrūr (jarr)"), "jazm": ("meczûm", "majzūm (jazm)")}

# what a hint may never contain (the answer): roles, states, signs — as the course writes them, Arabic letters included
LEAK = {
    "tr": r"mübted|haber|fâil|fail\b|mef'?[uû]l|muzâf|mecr[uû]r|mans[uû]b|merf[uû]|mecz[uû]m|mebn[iî]|na't|sıfat|bedel|te'kid|atıf|ma't[uû]f|\bh[aâ]l\b|temyi|zarf|münâd|müstesn|damme|zamme|fetha|kesre|sük[uû]n|\bref\b|\bnasb|\bcer\b|\bcezm",
    "en": r"mubtad|khabar|subject|predicate|fāʿil|\bdoer|mafʿūl|\bobject|muḍāf|annex|majrūr|manṣūb|marfūʿ|majzūm|mabnī|naʿt|adjective|badal|substitute|tawkīd|ʿaṭf|maʿṭūf|coupled|ḥāl\b|tamyīz|adverb|vocative|munādā|mustathnā|ḍamma|fatḥa|kasra|sukūn|\brafʿ|\bnaṣb|\bjarr\b|\bjazm",
}
LEAK = {k: re.compile(v, re.I) for k, v in LEAK.items()}
LEAK_AR = re.compile("مبتدا|خبر|فاعل|مفعول|مضاف|مجرور|منصوب|مرفوع|مجزوم|نعت|بدل|حال|تمييز|ضمه|فتحه|كسره|سكون")

# the frames (fixed sentences; {g} = the governor or the word followed, {q} = the course's questions) — pending-scholarly-review
FRAMES = {
    "hint": {
        "tr": {"amil": "Önce «{g}» kelimesine bak: bu kelimeyi etkileyen odur. ", "tabi": "Bu kelime «{g}» kelimesini izler: önce onun sonuna bak, sonra bununkine. ",
               "self": "Kelimenin başına bitişen harfe bak: o harf, ardındaki isme ne yapar? ", "manevi": "Kelimenin önüne bak: onu etkileyen yazılı bir kelime var mı, yok mu? ",
               "none": "Cümlede bu kelimenin hangi kelimeye bağlandığını bul. ", "q": "Kitabın sorusunu sor: {q} ", "nq": "",
               "end": "Cevabını bulunca son harfin bunu nasıl gösterdiğini söyle."},
        "en": {"amil": "Look first at «{g}»: it is what acts on this word. ", "tabi": "This word follows «{g}»: look at the end of that one first, then at the end of this one. ",
               "self": "Look at the letter joined to the front of the word: what does it do to the noun after it? ", "manevi": "Look at what stands before the word: is there a written word that acts on it, or none? ",
               "none": "Find the word in the sentence to which this one is tied. ", "q": "Ask the book's question: {q} ", "nq": "",
               "end": "When you have the answer, say how the last letter shows it."}},
    "fix": {"tr": {"bad": "Yanlış: «{w}». Doğrusu: «{r}».", "ok": "Yanlış yok: cümlede yanlış bir hareke yok."}, "en": {"bad": "Wrong: «{w}». Right: «{r}».", "ok": "No mistake: no ending in the sentence is wrong."}},
}
ASKIN = {"tr": "Dil: Türkçe", "en": "Language: English"}


def h(*a): return int(hashlib.sha1(("|".join((SEED,) + tuple(str(x) for x in a))).encode("utf-8")).hexdigest()[:12], 16)


def windowed(words, i, mark):
    if mark: return P.sentence_text(words, i)
    n = P.WINDOW; a, b = (0, len(words)) if len(words) <= 2 * n + 1 else (max(0, i - n), min(len(words), i + n + 1)); out = []
    for w in words[a:b]:
        out.append(("«" if w.get("qb") else "") + w["full"] + ("»" if w.get("qa") else "") + (w.get("punct") or ""))
    return ("… " if a else "") + " ".join(out) + (" …" if b < len(words) else "")


NADWI = ("qisas-al-nabiyyin-", "al-sira-al-nabawiyya-nadwi")      # his own words (d. 1999): the owner has to settle the rights; the stories «in the manner of» his readers are original


def notes():
    N = {}
    for f in sorted(glob.glob(str(ROOT / "content/grammar/*.json"))):
        n = json.loads(pathlib.Path(f).read_text(encoding="utf-8")); N[n["id"]] = n
    return N


def short_questions(n, lang):
    """the guiding QUESTIONS a note asks (never its answers): items that are one short question"""
    out = []
    for q in ((n or {}).get("question") or {}).get(lang) or []:
        q = re.sub(r"\s*\([^)]*\)\s*$", "", q).strip()
        if len(q) <= 45 and q.endswith("?") and "—" not in q: out.append(q)
    return out


def ladder(t, lang):
    """the «Neden?» steps of a word that make the short reason: role · family (or what it follows) · governor · sign; for a built word role · bina · built"""
    s = {}
    for x in t["s"]: s.setdefault(x["k"], x)
    if any(k.startswith("hikaya") for k in s) or "role" not in s: return None
    order = ("role", "family", "follow", "governor", "sign") if not (t["r"].get("built") or t["r"].get("mahall")) else ("role", "bina", "governor", "built")
    got = [s[k] for k in order if k in s and s[k][lang]]
    if len(got) < 2: return None
    txt = " ".join(re.sub(r"\s*\((the line does not|satırda yazılı değil)[^)]*\)", "", x[lang]) for x in got)
    return re.sub(r" — (satır böyle söylüyor|kendi satırı da aynısını söyler: \S+?)\.", ".", txt).replace(", as the line says.", ".")


def ar_grams(text):
    """five-word windows of the Arabic runs inside an explanation"""
    G = set()
    for m in AR.findall(text or ""): G |= S.grams5(m.split())[0]
    return G


def build(A):
    work = pathlib.Path(A.work); rep = []; say = lambda *x: (rep.append(" ".join(str(y) for y in x)), print(*x))
    sents = list(S.shelf()); C = S.claims(sents, work); F = {}
    for l in open(A.facts, encoding="utf-8"):
        d = json.loads(l); F[d["id"]] = d["t"]
    # the split: v372's sides stand; new groups are drawn by the same rule over the groups v372 did not know
    old = json.loads((HERE / "iarab_split.json").read_text(encoding="utf-8")); side = {g: sd for sd, L in old["groups"].items() for g in L}
    gw = collections.Counter(); [gw.update({s["story"]: len(s["words"])}) for s in sents]; new = sorted((g for g in gw if g not in side), key=lambda g: S.sha(S.SEED + "|" + g))
    for j, g in enumerate(new): side[g] = "train" if gw[g] >= S.BIG else ("test", "dev", "train", "train", "train", "train", "train")[j % 7]
    say("v376-LLM — the data of the educational language model (tools/llm/edu_sft.py build), seed «%s»" % SEED, "")
    say("THE SHELF: %d packages, %d story groups, %d sentences, %d words; %d groups new since v372: %s" % (len({s["package"] for s in sents}), len(gw), len(sents), sum(gw.values()), len(new), {g: side[g] for g in new}))
    # walls
    FD = S.ft_data(); W, wn = FD.build_wall(str(work))
    for f in ("fawaid_typed", "roles371_open"):
        for r in FD.read_jsonl(ROOT / "content/eval" / (f + ".jsonl")): W.add((r.get("text") or "").split(), "DEV (%s)" % f, r.get("id")); wn["%s records" % f] += 1
    for f in A.wall_extra or []:
        k = 0
        for r in FD.read_jsonl(f):
            for key in ("arabic", "text", "bare", "full"):
                if isinstance(r.get(key), str): W.add(r[key].split(), "extra wall", r.get("id")); k += 1
        wn["extra wall file %s (records)" % os.path.basename(f)] = k
    say("", "WALL 1 — the evaluation firewall (v371-M's, plus fawaid_typed and roles371_open):"); [say("  %-86s %6d" % kv) for kv in wn.items()]
    d1 = collections.Counter(); keep = []
    for s in sents:
        x = W.hit([w["full"] for w in s["words"]])
        if x: d1[side[s["story"]]] += 1
        else: keep.append(s)
    say("  sentences dropped:", dict(d1))
    G = {"test": [set(), set()], "dev": [set(), set()]}
    for s in keep:
        if side[s["story"]] in G: g, w = S.grams5([w["full"] for w in s["words"]]); G[side[s["story"]]][0].update(g); G[side[s["story"]]][1].add(w)
    d2 = collections.Counter(); final = []
    for s in keep:
        sd = side[s["story"]]; g, w = S.grams5([w["full"] for w in s["words"]])
        hit = next((o for o in {"dev": ["test"], "train": ["dev", "test"]}.get(sd, []) if g & G[o][0] or (len(w.split()) < 5 and w in G[o][1])), None)
        if hit: d2["%s ← %s" % (sd, hit)] += 1
        else: final.append(s)
    say("WALL 2 — five words shared between the sides, sentences dropped:", dict(d2))
    out = tuple(x for w in A.without or [] for x in (NADWI if w == "nadwi" else (w,)))
    if out:      # after the walls, so that the sides and what they meet stay the same with and without
        k = len(final); left = sorted({s["package"] for s in final if s["package"].startswith(out)}); final = [s for s in final if not s["package"].startswith(out)]; say("LEFT OUT (--without): %s — %d sentences" % (", ".join(left), k - len(final)))
    N = notes(); rows = collections.defaultdict(list); drop = collections.Counter()

    def add(sd, task, form, src, rid, lang, user, output, gold=None, **kw):
        r = {"id": rid, "task": task, "form": form, "src": src, "lang": lang, "split": sd, "user": user, "output": nfc(output).strip()}
        if gold: r["gold"] = gold
        r.update(kw); rows[sd].append(r)

    for s in final:
        sd = side[s["story"]]; T = F.get(s["id"]) or []; ok = len(T) == len(s["words"]); drop["sentences without page facts"] += not ok; cl = C.get(s["id"]) or []; meta = {"story": s["story"], "review": s["review"]}
        for i, (w, line) in enumerate(zip(s["words"], s["lines"])):
            line = line.strip()
            if not line: continue
            c = cl[i] if i < len(cl) and cl[i] else {}; wid = "%s#%d" % (s["id"], i); t = T[i] if ok else {}
            rows[sd].append({"id": wid, "task": "irab", "form": "line", "src": "authored", "lang": "ar", "split": sd, "words": s["words"], "i": i, "word": w["full"], "output": line,
                             "claim": {k: c.get(k) for k in ("role", "case", "sign", "gov")}, **meta})
            sent = windowed(s["words"], i, True); r = t.get("r") or {}; g = t.get("g") or {}
            if not t.get("s") or r.get("cited") or r.get("conf"): drop["words with no clean ladder"] += 1; continue
            lang = LANGS[h("lang", wid) % 2]; base = lambda q: ("Sentence: %s\nWord: %s\n%s\n%s" % (sent, w["full"], q, ASKIN[lang]))
            gold = {"role": r.get("role") or r.get("verb") or r.get("part") or "", "kase": r.get("kase") or "", "sign": r.get("sign") or "", "gov": g.get("w") or "", "gk": g.get("k") or "", "built": bool(r.get("built")), "rname": (t.get("R") or {}).get(lang, "")}
            lad = ladder(t, lang)
            if lad and (r.get("role") or r.get("verb") or h("part", wid) % 8 == 0):
                add(sd, "why", "ladder", "template", wid + ":why", lang, base("Form: steps"), lad, gold, **meta)
            for tl in LANGS:      # the shelf's own line in that language
                txt = (s.get("tl") or {}).get(tl, [""] * len(s["words"]))[i]
                if len(txt) < 40: continue
                rs = bool(REASON[tl].search(txt))
                if rs or (len(txt) >= 60 and h("line", wid, tl) % 6 == 0):
                    add(sd, "why", "note" if rs else "line", "authored", "%s:%s:%s" % (wid, "note" if rs else "line", tl), tl, "Sentence: %s\nWord: %s\nForm: %s\n%s" % (sent, w["full"], "the reason" if rs else "one line", ASKIN[tl]), txt, gold, **meta)
            # hint
            if gold["kase"] and not r.get("built") and (r.get("role") or r.get("verb") == "mudari"):
                fr = FRAMES["hint"][lang]; q = []
                for k in t.get("n") or []:
                    q = short_questions(N.get(k), lang)
                    if q: break
                kind = gold["gk"] if gold["gk"] in ("amil", "tabi", "self", "manevi") else "none"
                if kind in ("amil", "tabi") and not gold["gov"]: kind = "none"
                txt = fr[kind].format(g=gold["gov"]) + (fr["q"].format(q=" ".join("«%s»" % x for x in q[:3])) if q else fr["nq"]) + fr["end"]
                if LEAK[lang].search(txt.replace("«%s»" % gold["gov"], "")): drop["hints dropped by the leak check"] += 1
                else: add(sd, "hint", "guide", "template", wid + ":hint", lang, base("Give a hint."), txt, {**gold, "q": q[:3], "kind": kind}, **meta)
            # fix
            X = t.get("x") or {}; right = nfc(w["full"]); bad = sorted({nfc(v) for k, v in X.items() if nfc(v) != right})
            if bad and lad and gold["kase"] and not ALTERNATIVE.search(re.sub("[\u064B-\u0652]", "", nfc(line))) and len(s["words"]) >= 3:
                wrong = bad[h("bad", wid) % len(bad)]; ww = [dict(x) for x in s["words"]]; ww[i]["full"] = wrong; reason = " ".join(lad.split("\n"))
                add(sd, "fix", "ending", "template", wid + ":fix", lang, "Sentence: %s\n%s" % (windowed(ww, i, False), ASKIN[lang]), FRAMES["fix"][lang]["bad"].format(w=wrong, r=right) + " " + reason, {**gold, "wrong": wrong, "right": right}, **meta)
                if h("clean", wid) % 3 == 0:
                    add(sd, "fix", "clean", "template", wid + ":clean", lang, "Sentence: %s\n%s" % (windowed(s["words"], i, False), ASKIN[lang]), FRAMES["fix"][lang]["ok"], {"wrong": "", "right": ""}, **meta)

    # explanations: notes, mistakes, questions, catechism, course rules — by their own id; the Arabic inside meets both walls
    hard = {"dev": G["test"][0], "train": G["dev"][0] | G["test"][0], "test": set()}
    def side_of(kind, k): return {0: "test", 1: "dev"}.get(h("unit", kind, k) % 10, "train")
    def addx(task, form, unit, rid, lang, user, output, gold=None):
        sd = side_of(form if form == "catechism" else "note", unit); txt = user + " \n " + output
        if ar_grams(txt) & hard[sd] or any(W.hit(m.split()) for m in AR.findall(txt) if len(m.split()) >= 4): drop["explanations dropped by a wall"] += 1; return
        add(sd, task, form, "authored", rid, lang, user, output, gold)
    for k, n in N.items():
        for lang in LANGS:
            ttl = "%s — %s" % (n["title"].get("ar", ""), n["title"].get(lang, "")); ex = " / ".join(e.get("ar", "") for e in n.get("examples", [])[:2]); pl, xp = (n.get("plain") or {}).get(lang), (n.get("explanation") or {}).get(lang)
            if pl: addx("ask", "note", k, "n:%s:p:%s" % (k, lang), lang, "Rule: %s\nExample: %s\nQuestion: in one sentence, what is it?\n%s" % (ttl, ex, ASKIN[lang]), pl)
            if xp and len(xp) < 1100: addx("ask", "note", k, "n:%s:x:%s" % (k, lang), lang, "Rule: %s\nExample: %s\nQuestion: explain it to a student.\n%s" % (ttl, ex, ASKIN[lang]), xp)
            q = short_questions(n, lang)
            if q: addx("hint", "questions", k, "n:%s:q:%s" % (k, lang), lang, "Rule: %s\nGive the questions that lead a student to it.\n%s" % (ttl, ASKIN[lang]), " ".join("«%s»" % x for x in q[:6]), {"q": q[:6], "kind": "questions"})
            for j, m in enumerate(n.get("commonMistakes") or []):
                y = (m.get("why") or {}).get(lang)
                if not (y and m.get("wrong") and m.get("right")): continue
                arab = all(len(re.findall("[ء-ي]", m[z])) > 0.8 * len(re.findall(r"[^\W\d_]", re.sub("[\u064B-\u0652]", "", m[z]))) for z in ("wrong", "right"))
                if arab: addx("fix", "mistake", k, "n:%s:m%d:%s" % (k, j, lang), lang, "Sentence: %s\n%s" % (m["wrong"], ASKIN[lang]), "%s %s" % (FRAMES["fix"][lang]["bad"].format(w=m["wrong"], r=m["right"]), y), {"wrong": m["wrong"], "right": m["right"], "mistake": 1})
                else: addx("ask", "mistake", k, "n:%s:m%d:%s" % (k, j, lang), lang, "Rule: %s\nA student says: %s\nCorrect the student.\n%s" % (ttl, m["wrong"], ASKIN[lang]), "%s %s" % (m["right"], y))
    for f in sorted(glob.glob(str(ROOT / "content/catechism/*.json"))):
        d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        for it in d["items"]:
            for lang in LANGS:
                if (it.get("q") or {}).get(lang) and (it.get("a") or {}).get(lang): addx("ask", "catechism", it["id"], "c:%s:%s" % (it["id"], lang), lang, "Question: %s\n%s" % (it["q"][lang], ASKIN[lang]), it["a"][lang])
    for r in S.rule_rows():
        if ar_grams(r["example"] + " \n " + r["output"]) & hard[r["split"]]: drop["explanations dropped by a wall"] += 1; continue
        rows[r["split"]].append({**r, "form": r["source"], "src": "authored"})
    # classical books: letters only; dev files are DEV, train files TRAIN; both walls again
    for f, sd, book in (("iarab372_quran_train", "train", 0), ("iarab372_quran_dev", "dev", 0), ("iarab372_hadith_train", "train", 1), ("iarab372_hadith_dev", "dev", 1)):
        for r in FD.read_jsonl(ROOT / "content/eval" / (f + ".jsonl")):
            tk = r["text"].split()
            if (sd == "train" and W.hit(tk)) or S.grams5(tk)[0] & hard[sd]: drop["classical records dropped by a wall (%s)" % sd] += 1; continue
            bw = [{"full": S._MARK.sub("", x)} for x in tk]
            for x in r["words"]:
                src = (x.get("src") or [x])[0]; ph = src.get("phrase")
                if not ph or not x.get("cls") or x["i"] >= len(bw): continue
                if FD.I372.IC.word_refutes(x["cls"], tk[x["i"]]): drop["classical labels the word itself refutes («مِنْ» a noun, «وَهُوَ» a verb)"] += 1; continue   # (v380)
                ph = re.sub(r"^[^()«»]{1,40}\)\s*", "", ph).strip(" :،.")
                add(sd, "book", src.get("book") or r.get("book"), "classical", "%s#%d" % (r["id"], x["i"]), "ar", "الجملة: %s\nالكلمة: %s" % (P.sentence_text(bw, x["i"]), bw[x["i"]]["full"]), S._MARK.sub("", ph), {"cls": x["cls"], "role": x.get("role") or "", "kase": x.get("case") or ""})
    # the last pass of wall 2, over EVERY written text (explanations quote the same matn in several places): DEV gives way to TEST, TRAIN to both
    def rg(r): return S.grams5([w["full"] for w in r["words"]])[0] if "words" in r else ar_grams(r.get("user", r.get("example", "")) + " \n " + r["output"])
    far = set(); sen = lambda sd: set().union(*map(rg, {r["id"].split("#")[0]: r for r in rows[sd] if "words" in r}.values())); stt, std, ste = sen("train"), sen("dev"), sen("test")
    for sd in ("test", "dev", "train"):
        kp = []; no = far | {"test": stt | std, "dev": stt | ste, "train": set()}[sd]
        for r in rows[sd]:      # an explanation held out for DEV / TEST may not quote a sentence of TRAIN either
            if "words" not in r and not no.isdisjoint(rg(r)): drop["rows dropped by the last pass of wall 2 (%s)" % sd] += 1
            else: kp.append(r)
        rows[sd] = kp
        if sd != "train": far |= set().union(*map(rg, {(r["id"].split("#")[0] if r["task"] == "irab" else r["id"]): r for r in kp}.values()))
    # TRAIN: thin the repeated (word, line) pairs; then order so that ANY prefix has the mix of SHARE
    seen = collections.Counter(); tr = []; raw = len(rows["train"])
    for r in sorted(rows["train"], key=lambda r: h("cap", r["id"])):
        if r["task"] == "irab":
            k = (S.fold(r["word"]), r["output"]); seen[k] += 1
            if seen[k] > CAP_SAME_LINE: continue
        if r["task"] == "why" and r["form"] == "ladder":
            k = ("why", S.fold(r["user"].split("\nWord: ")[1].split("\n")[0]), r["lang"], r["output"]); seen[k] += 1
            if seen[k] > 4: continue
        tr.append(r)
    byt = collections.defaultdict(list); [byt[r["task"]].append(r) for r in tr]
    pos = []
    for t, L in byt.items():      # inside a task: authored rows are the scarce ones, so forms are dealt in turn
        forms = collections.defaultdict(list); [forms[r["form"]].append(r) for r in L]; seq = [((j + .5) / len(X), h("o", r["id"]), r) for X in forms.values() for j, r in enumerate(X)]; seq.sort(key=lambda z: z[:2])
        pos += [((j + .5) / SHARE[t], h("p", r["id"]), r) for j, (_, _, r) in enumerate(seq)]
    pos.sort(key=lambda z: z[:2]); rows["train"] = [r for _, _, r in pos]
    say("", "TRAIN thinned: a (word, line) pair at most %d times, a ladder of one word at most 4: %d → %d rows" % (CAP_SAME_LINE, raw, len(tr))); [say("  %-60s %6d" % kv) for kv in sorted(drop.items())]
    # proof on what is written
    GG = {sd: set().union(*map(rg, {(r["id"].split("#")[0] if r["task"] == "irab" else r["id"]): r for r in rows[sd]}.values())) for sd in ("train", "dev", "test")}
    st = {sd: {r["story"] for r in rows[sd] if r.get("story")} for sd in rows}
    cross = {a + "∩" + b: len(GG[a] & GG[b]) for a, b in (("train", "test"), ("train", "dev"), ("dev", "test"))}
    w1 = sum(1 for sd in rows for r in {(r["id"].split("#")[0]): r for r in rows[sd] if "words" in r}.values() if W.hit([w["full"] for w in r["words"]]))
    say("", "PROOF on the written rows: 5-word windows shared %s · story groups shared %d · sentences that meet wall 1: %d" % (cross, len(st["train"] & st["dev"] | st["train"] & st["test"] | st["dev"] & st["test"]), w1))
    if any(cross.values()) or w1: say("  !! NOT CLEAN")
    # panel
    pan = []
    for t, k in PANEL.items():
        L = [r for r in rows["dev"] if r["task"] == t and r["form"] != "questions"]; forms = collections.defaultdict(list); [forms[r["form"]].append(r) for r in sorted(L, key=lambda r: h("panel", r["id"]))]
        quota = {"fix": {"ending": .5, "clean": .25, "mistake": .25}, "why": {"ladder": .6, "note": .3, "line": .1}}.get(t); got = []
        if t == "irab":       # half by frequency, half with an office: particles would fill the panel
            of = [r for r in forms["line"] if r["claim"].get("role")]; got = of[:int(k * .7)]; ids = {r["id"] for r in got}; got += [r for r in forms["line"] if r["id"] not in ids and not r["claim"].get("role")][:k - len(got)]
        elif quota: [got.extend(forms[f][:int(round(k * q))]) for f, q in quota.items()]
        else: got = [r for f in sorted(forms) for r in forms[f]]; got = sorted(got, key=lambda r: h("panel", r["id"]))[:k]
        pan += got
    ctx = {r["id"].split("#")[0] for r in pan if r["task"] == "irab"}; L = {}
    for r in rows["dev"]:
        if r["task"] == "irab" and r["id"].split("#")[0] in ctx: L.setdefault(r["id"].split("#")[0], {})[r["i"]] = r["output"]
    for r in pan:
        if r["task"] == "irab": r["ctx"] = L[r["id"].split("#")[0]]; r["engine_line"] = ((F.get(r["id"].split("#")[0]) or [{}] * 999)[r["i"]].get("m") or {}).get("ar", "")
    import edu_gate as EG
    nn = EG.nearest(pan, rows["train"])      # the rival that needs no network at all: the line the same written word has in a TRAIN story
    for r in pan:
        if r["task"] == "irab": r["nn_line"] = nn.get(r["id"]) or r["engine_line"]
    hashes = {}
    for name, D in (("edu_train", rows["train"]), ("edu_dev", rows["dev"]), ("edu_test", rows["test"]), ("edu_panel", pan)):
        txt = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in D); (work / (name + ".jsonl")).write_text(txt, encoding="utf-8"); hashes[name] = {"rows": len(D), "sha1": S.sha(txt)}
    say("", "ROWS by task and form (src = where the target comes from):"); say("  %-6s %-11s %-10s %8s %8s %8s %8s" % ("task", "form", "src", "train", "dev", "test", "panel"))
    K = sorted({(r["task"], r["form"], r["src"]) for sd in rows for r in rows[sd]}, key=lambda k: (list(SHARE).index(k[0]), k[1])); cnt = lambda D, k: sum(1 for r in D if (r["task"], r["form"], r["src"]) == k)
    for k in K: say("  %-6s %-11s %-10s %8d %8d %8d %8d" % (k + tuple(cnt(D, k) for D in (rows["train"], rows["dev"], rows["test"], pan))))
    for nm, D in (("train", rows["train"]), ("dev", rows["dev"])):
        c = collections.Counter(r["src"] for r in D); say("  %s: %d rows — authored %d, classical %d, template %d (%.1f %%)" % (nm, len(D), c["authored"], c["classical"], c["template"], 100 * c["template"] / len(D)))
    for n in (10000, 20000, 40000, 60000):
        c = collections.Counter(r["task"] for r in rows["train"][:n]); s2 = collections.Counter(r["src"] for r in rows["train"][:n]); say("  the first %d TRAIN rows: %s · template %.1f %%" % (n, dict(c), 100 * s2["template"] / n))
    if A.tokenizer:
        from tokenizers import Tokenizer
        tok = Tokenizer.from_file(os.path.join(A.tokenizer, "tokenizer.json")); tl = lambda x: len(tok.encode(x).ids); say("", "TOKENS (%s): prompt / output, median · p95 · max" % os.path.basename(A.tokenizer.rstrip("/"))); allm = []
        for t in SHARE:
            R = [r for r in rows["train"] if r["task"] == t][:1500]; p = sorted(tl(" ".join(m["content"] for m in P.messages(r))) for r in R); o = sorted(tl(r["output"]) for r in R); q = lambda v, x: v[int(x * (len(v) - 1))]
            m = statistics.mean(p) + statistics.mean(o) + 14; allm.append((t, m)); say("  %-6s prompt %d · %d · %d | output %d · %d · %d | mean row %.0f" % (t, q(p, .5), q(p, .95), p[-1], q(o, .5), q(o, .95), o[-1], m))
        say("  mean row over the mix: %.0f tokens; all %d TRAIN rows ≈ %.1f M tokens" % (sum(SHARE[t] * m for t, m in allm), len(tr), sum(len(byt[t]) * m for t, m in allm) / 1e6))
    if not A.without: (HERE / "edu_split.json").write_text(json.dumps({"_": "v376-LLM — the split of the educational model's data (tools/llm/edu_sft.py build): v372's sides, new groups drawn by the same seeded order; walls as v372.", "seed": SEED, "new_groups": {g: side[g] for g in new},
        "groups": {sd: sorted(g for g in gw if side[g] == sd) for sd in ("train", "dev", "test")}, "files": hashes, "dropped_wall1": dict(d1), "dropped_wall2": dict(d2), "proof": cross}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    out = ROOT / ("research/llm/edu-data-v376%s.txt" % ("-without" if A.without else "")); out.write_text("\n".join(rep) + "\n", encoding="utf-8"); print("→", out)


BUNDLE = ("edu_colab.py", "iarab_prompt.py", "iarab_train.py", "iarab_eval.py", "edu_eval.py", "edu_gate.py", "edu_sft.py", "iarab_sft.py", "line_readers.js", "iarab_read.js")


def bundle(A):
    work = pathlib.Path(A.work)
    with zipfile.ZipFile(A.out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in BUNDLE: z.write(HERE / f, "qissa_edu/" + f)
        for n in ("edu_train", "edu_panel"): z.write(work / (n + ".jsonl"), "qissa_edu/data/%s.jsonl" % n)
    print("bundle →", A.out, "%.1f MB" % (os.path.getsize(A.out) / 1e6))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--work", required=True); b.add_argument("--facts", required=True); b.add_argument("--tokenizer"); b.add_argument("--wall-extra", nargs="*"); b.add_argument("--without", nargs="*", help="packages to leave out, by the beginning of the id; «nadwi» = the four packages of al-Nadwī's own text")
    z = sub.add_parser("bundle"); z.add_argument("--work", required=True); z.add_argument("--out", required=True)
    A = ap.parse_args(); {"build": build, "bundle": bundle}[A.cmd](A)
