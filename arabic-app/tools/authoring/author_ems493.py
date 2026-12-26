"""Author the second stretch of the lesson road (v493-EMS): content/lessons491.json gets day 3 of the Emsile (the four commands, and a sitting that puts the
first three days together), the persons of the past and of the present, one line of a shelf story at the end of EVERY sitting, and three small tales of our own.

What is ours and what is not: the ORDER (commands after لَنْ; he, they two, they, she … I, we) is the order of our notes content/grammar/emsile-01, -02, -07.
No sentence here is the text of the Emsile. The tales and the lines of explanation are our own words and wait for a hoca (pending-scholarly-review).
No verb form is typed here as a fact: a form is asked from the engine by its cell; tools/lessons491.py --check derives it again, and the tales' verbs too.
Run: python3 tools/authoring/author_ems493.py        (it may be run again: it rewrites its own parts only)
"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools"))
import lessons491 as L

FILE = ROOT / "content/lessons491.json"; D = json.loads(FILE.read_text(encoding="utf-8")); M = D["more"]
OURS = ["e6", "e7", "e8"]; UNIT = "sahis"
KEYS = L.KEYS; two = lambda tr, en: {"tr": tr, "en": en}

# ---- one more verb for the tables: the tale's boy pushes the stone ----
if not any(v["root"] == "د ف ع" for v in M["verbs"]):
    M["verbs"].append({"root": "د ف ع", "bab": 3, "tr": ["itti", "iter", "itmek", "iten", "itilen", "itmedi", "itmiyor", "itmez", "itmeyecek"], "en": ["push", "pushes", "pushed", "pushed", "pushing"], "thing": 1})
V = {v["root"].replace(" ", ""): v for v in M["verbs"]}

# ---- the line about a form that was chosen (`why`) and about the form that is asked (`hint`) ----
WHY = {
    "liya": ("başta لِـ, sonda sükûn; orada olmayana emir", "لِـ in front, a silent end; a command for someone not here"),
    "laya": ("başta يَـ, sonda sükûn; orada olmayana yasak", "يَـ in front, a silent end; a ban for someone not here"),
    "emr": ("başında elif var, son harf susar; karşındakine emir", "an alif in front, a silent end; a command to the one before you"),
    "nahy": ("başında تَـ var, son harf susar; karşındakine yasak", "تَـ in front, a silent end; a ban to the one before you"),
    "m0": ("sona hiçbir ek gelmemiş; tek erkek", "nothing is added at the end; one man"),
    "m1": ("sonda uzun «â» var; iki kişi", "a long «ā» at the end; two people"),
    "m2": ("sonda uzun «û» var; ikiden çok erkek", "a long «ū» at the end; more than two men"),
    "m3": ("sonda sükûnlu تْ var; tek kadın", "a silent تْ at the end; one woman"),
    "m4": ("sonda ـتَا var; iki kadın", "ـتَا at the end; two women"),
    "m5": ("sonda ـنَ var, önündeki harf susar; ikiden çok kadın", "ـنَ at the end and a silent letter before it; more than two women"),
    "m6": ("sonda üstünlü ـتَ var; karşındaki erkek", "ـتَ with a fatha at the end; a man before you"),
    "m7": ("sonda ـتُمَا var; karşındaki iki kişi", "ـتُمَا at the end; two people before you"),
    "m8": ("sonda ـتُمْ var; karşındaki erkekler", "ـتُمْ at the end; the men before you"),
    "m9": ("sonda esreli ـتِ var; karşındaki kadın", "ـتِ with a kasra at the end; a woman before you"),
    "m11": ("sonda ـتُنَّ var; karşındaki kadınlar", "ـتُنَّ at the end; the women before you"),
    "m12": ("sonda ötreli ـتُ var; «ben»", "ـتُ with a damma at the end; «I»"),
    "m13": ("sonda ـنَا var; «biz»", "ـنَا at the end; «we»"),
    "z0": ("başında يَـ var, sona ek gelmemiş; tek erkek", "يَـ in front and nothing added at the end; one man"),
    "z1": ("başında يَـ, sonda ـَانِ var; iki erkek", "يَـ in front, ـَانِ at the end; two men"),
    "z2": ("başında يَـ, sonda ـُونَ var; ikiden çok erkek", "يَـ in front, ـُونَ at the end; more than two men"),
    "z3": ("başında تَـ var, sona ek gelmemiş; هِيَ ile «o (kadın)»", "تَـ in front, nothing at the end; with هِيَ it is «she»"),
    "z4": ("başında تَـ, sonda ـَانِ var; هُمَا ile iki kadın", "تَـ, then ـَانِ at the end; two women, with هُمَا"),
    "z5": ("başında يَـ, sonda ـْنَ var; ikiden çok kadın", "يَـ in front, ـْنَ at the end; more than two women"),
    "z6": ("başında تَـ var, sona ek gelmemiş; أَنْتَ ile «sen»", "تَـ in front, nothing at the end; with أَنْتَ it is «you»"),
    "z7": ("başında تَـ, sonda ـَانِ var; أَنْتُمَا ile «ikiniz»", "تَـ in front, ـَانِ at the end; with أَنْتُمَا, you two"),
    "z8": ("başında تَـ, sonda ـُونَ var; karşındaki erkekler", "تَـ in front, ـُونَ at the end; the men before you"),
    "z9": ("başında تَـ, sonda ـِينَ var; karşındaki kadın", "تَـ in front, ـِينَ at the end; a woman before you"),
    "z11": ("başında تَـ, sonda ـْنَ var; karşındaki kadınlar", "تَـ in front, ـْنَ at the end; the women before you"),
    "z12": ("başında أَ var; «ben»", "أَ in front; «I»"),
    "z13": ("başında نَـ var; «biz»", "نَـ in front; «we»"),
}
HINT = {
    "liya": ("Orada olmayan biri için emir: başta küçük bir لِـ olur.", "A command for someone who is not here: a small لِـ stands in front."),
    "laya": ("Orada olmayan biri için yasak: başta يَـ, son harf susar.", "A ban for someone who is not here: يَـ in front, and the last letter is silent."),
    "emr": ("Karşındakine emir: başta elif, son harf susar.", "A command to the one before you: an alif in front, and the last letter is silent."),
    "nahy": ("Karşındakine yasak: başta تَـ, son harf susar.", "A ban to the one before you: تَـ in front, and the last letter is silent."),
    "m0": ("Tek erkek: sona hiçbir ek gelmez.", "One man: nothing is added at the end."),
    "m1": ("İki kişi: sonda uzun «â» sesini ara.", "Two people: look for the long «ā» at the end."),
    "m2": ("İkiden çok erkek: sonda uzun «û» sesini ara.", "More than two men: look for the long «ū» at the end."),
    "m3": ("Tek kadın: sonda sükûnlu bir تْ olur.", "One woman: a silent تْ stands at the end."),
    "m4": ("İki kadın: önce ت, sonra uzun «â».", "Two women: first ت, then a long «ā»."),
    "m5": ("İkiden çok kadın: sonda ـنَ olur, önündeki harf susar.", "More than two women: ـنَ at the end, and the letter before it is silent."),
    "m6": ("Karşındaki erkek: sondaki ت üstünlü.", "A man before you: the ت at the end has a fatha."),
    "m7": ("Karşındaki iki kişi: sonda ـتُمَا olur.", "Two people before you: ـتُمَا at the end."),
    "m8": ("Karşındaki erkekler: sonda ـتُمْ olur.", "The men before you: ـتُمْ at the end."),
    "m9": ("Karşındaki kadın: sondaki ت esreli.", "A woman before you: the ت at the end has a kasra."),
    "m11": ("Karşındaki kadınlar: sonda ـتُنَّ olur.", "The women before you: ـتُنَّ at the end."),
    "m12": ("«Ben»: sondaki ت ötreli.", "«I»: the ت at the end has a damma."),
    "m13": ("«Biz»: sonda ـنَا olur.", "«We»: ـنَا at the end."),
    "z0": ("Tek erkek: başta يَـ, sonda ek yok.", "One man: يَـ in front, nothing added at the end."),
    "z1": ("İki erkek: başta يَـ, sonda ـَانِ.", "Two men: يَـ in front, ـَانِ at the end."),
    "z2": ("İkiden çok erkek: başta يَـ, sonda ـُونَ.", "More than two men: يَـ in front, ـُونَ at the end."),
    "z3": ("Tek kadın: baştaki harf تَـ olur.", "One woman: the letter in front is تَـ."),
    "z4": ("İki kadın: başta تَـ, sonda ـَانِ.", "Two women: تَـ in front, ـَانِ at the end."),
    "z5": ("İkiden çok kadın: başta yine يَـ, sonda ـْنَ.", "More than two women: يَـ in front again, ـْنَ at the end."),
    "z6": ("Karşındaki erkek: başta تَـ, sonda ek yok.", "A man before you: تَـ in front, nothing added at the end."),
    "z7": ("Karşındaki iki kişi: başta تَـ, sonda ـَانِ.", "Two people before you: تَـ in front, ـَانِ at the end."),
    "z8": ("Karşındaki erkekler: başta تَـ, sonda ـُونَ.", "The men before you: تَـ in front, ـُونَ at the end."),
    "z9": ("Karşındaki kadın: başta تَـ, sonda ـِينَ.", "A woman before you: تَـ in front, ـِينَ at the end."),
    "z11": ("Karşındaki kadınlar: başta تَـ, sonda ـْنَ.", "The women before you: تَـ in front, ـْنَ at the end."),
    "z12": ("«Ben»: baştaki harf أَ olur.", "«I»: the letter in front is أَ."),
    "z13": ("«Biz»: baştaki harf نَـ olur.", "«We»: the letter in front is نَـ."),
}
for k, (tr, en) in WHY.items(): M["why"][k] = two("{x} «{g}» demek: " + tr + ".", "{x} means «{g}»: " + en + ".")
for k, (tr, en) in HINT.items(): M["hint"][k] = two(tr, en)
M["why"].update({
    "cu": two("Ötre kalırsa bu bir haber olur, emir ya da yasak olmaz.", "If the damma stays it is news, not a command and not a ban."),
    "pa": two("Üstün olursa karşındaki erkek olur.", "With a fatha it would be a man before you."), "pi": two("Esre olursa karşındaki kadın olur.", "With a kasra it would be a woman before you."),
    "pu": two("Ötre olursa «ben» demiş olursun.", "With a damma you would say «I»."), "p0": two("Sükûn olursa «o (kadın)» demiş olursun.", "With a sukun you would say «she»."),
    "bu": two("«U» sesi, orta harf ötreliyse gelir.", "The sound «u» comes when the middle letter has a damma."), "bi": two("«İ» sesi, orta harf ötreli değilse gelir.", "The sound «i» comes when the middle letter has no damma."),
    "ba": two("Bu kelimelerde emrin ilk sesi «a» olmaz.", "In these words a command does not begin with «a».")})
M["why"].update({"c0": two("Sükûn emirde ve yasakta gelir.", "A sukun comes in a command and in a ban."), "ca": two("Üstün burada gelmez: emirde ve yasakta son harf susar.", "There is no fatha here: in a command and in a ban the last letter is silent."),
    "ct": two("Baştaki harfe bak: يَـ orada olmayana, تَـ karşındakine söylenir.", "Look at the first letter: يَـ is for someone absent, تَـ for the one before you."),
    "cl": two("لَمْ geçmişi anlatır; onunla emir ya da yasak olmaz.", "لَمْ speaks of the past; it makes no command and no ban."),
    "cn": two("Böyle bir kelime yok: ya ت susar ya önündeki harf, ikisi birden değil.", "There is no such word: either the ت is silent or the letter before it, never both and never neither.")})
M["hint"]["endp"] = two("Karşındaki erkeğe üstün, kadına esre, «ben» için ötre.", "A fatha to a man before you, a kasra to a woman, a damma for «I».")
M["hint"]["endc"] = two("Haberde ötre kalır; emirde ve yasakta son harf susar.", "In news the damma stays; in a command and in a ban the last letter is silent.")
M["hint"]["kim"] = two("Kelimenin başına ve sonuna bak: eki kimin eki?", "Look at the beginning and the end of the word: whose ending is it?")
M["hint"]["bas"] = two("Orta harfin harekesine bak: ötreyse «u», değilse «i».", "Look at the vowel of the middle letter: a damma gives «u», anything else gives «i».")


# ---- the small tools ----
def f(r, k):
    p, c = L.ROWS[KEYS.index(k)]; x = {"root": V[r]["root"], "bab": V[r]["bab"], "cell": c}
    if c == "masdar": x["end"] = "an"
    if c in ("fail", "maful"): x["end"] = "un"
    x["s"] = L.written(x); assert x["s"], (r, k)
    return [{"p": p}, x] if p else x


def forms(*a):
    o = []
    for x in a: o += x if isinstance(x, list) else [x]
    return o


def pro(k): return {"p": L.PRO[int(k[1:])]}
def said(r, k): return [pro(k), f(r, k)]
def g(r, k, l): return L.verb(V[r])[l][KEYS.index(k)]
def written(x): return " ".join(y.get("p") or y["s"] for y in (x if isinstance(x, list) else [x]))


turn = [0]
def place(right, others):
    """the right option goes to another place every time: 1, 2, 3, 1 …"""
    n = turn[0] % (len(others) + 1); turn[0] += 1; o = list(others); o.insert(n, right); return o, n


def tell(r, k):
    x = f(r, k); return two(*[M["why"][k][l].replace("{x}", written(x)).replace("{g}", g(r, k, l)) for l in ("tr", "en")])


def base(r): return dict(base=[f(r, "mazi")])
def start(r, new):
    return (f"{f(r, 'mazi')['s']} «{V[r]['tr'][0]}» demek. ", f"{f(r, 'mazi')['s']} means «he {V[r]['en'][2]}». ") if new else ("", "")


def want(k): p, c = L.ROWS[KEYS.index(k)]; return {"cell": c, "p": p} if p else {"cell": c}


def g2f(r, k, others, new=False):
    o, n = place(k, others); a = start(r, new)
    return dict(k="g2f", ask=two(a[0] + f"Hangisi «{g(r, k, 'tr')}»?", a[1] + f"Which one is «{g(r, k, 'en')}»?"), **(base(r) if new else {}), want=want(k), opts=[f(r, x) for x in o], right=n, hint=M["hint"][k], tell=tell(r, k))


def f2g(r, k, others, new=False, who=False):
    o, n = place(k, others); a = start(r, new); ar = said(r, k) if who else forms(f(r, k)); w = written(ar)
    return dict(k="f2g", ask=two(a[0] + f"{w} ne demek?", a[1] + f"What does {w} mean?"), **(base(r) if new else {}), ar=ar, opts=[dict(two(g(r, x, "tr"), g(r, x, "en")), **want(x)) for x in o], right=n, hint=M["hint"][k], tell=tell(r, k))


def kim(r, k, others, new=False):
    o, n = place(k, others); a = start(r, new); x = f(r, k)
    return dict(k="kim", ask=two(a[0] + f"{x['s']} derken işi yapan kim?", a[1] + f"In {x['s']}, who does the action?"), **(base(r) if new else {}), ar=[x], opts=[dict(two(L.WHO["tr"][int(y[1:])], L.WHO["en"][int(y[1:])]), cell=y) for y in o], right=n, hint=M["hint"]["kim"], tell=tell(r, k))


def fill(r, k, others, at, gap, tr, en):
    o, n = place(k, others); st, ch, sen = at; t = L.chapter(st, ch)[sen]
    return dict(k="fill", ask=two(tr, en), **base(r), ar=[dict(st=st, ch=ch, sen=sen, **{"from": 0, "to": len(t) - 1})], gap=gap, want=want(k), opts=[forms(f(r, x))[-1] for x in o], right=n, hint=M["hint"][k], tell=tell(r, k))


NAME = {"0": two("sükûn (harekesiz)", "sukun (no vowel)"), "u": two("ötre", "damma"), "a": two("üstün", "fatha"), "i": two("esre", "kasra")}
def end(r, k, marks, tr, en, hint, new=False):
    x = f(r, k); m = L.last(forms(x)[-1]["s"]); a = start(r, new)
    return dict(k="end", ask=two(a[0] + tr, a[1] + en), **(base(r) if new else {}), ar=forms(x), opts=[dict(NAME[c], mark=c) for c in marks], right=marks.index(m), hint=hint, tell=tell(r, k))


def order(r, ks, hint, tell_): return dict(k="order", ask=two("Okunuş sırasına koy.", "Put them in the order of the recitation."), items=[f(r, k) for k in ks], hint=hint, tell=tell_)
def ref(st, ch, sen): return {"st": st, "ch": ch, "sen": sen, "from": 0, "to": len(L.chapter(st, ch)[sen]) - 1}
def find(st, ch, sen, wants, ask, tell_, gl=None): return dict(at=ref(st, ch, sen), want=wants, ask=two(*ask), tell=two(*tell_), **({"gl": {w: two(*x) for w, x in gl.items()}} if gl else {}))          # gl: what a word means in THIS line, where the shelf's dictionary says another of its meanings («الرِّيح: koku») or only its parts
def term(ar, tr, en): return dict(ar=ar, tr=tr, en=en)


# ---- the tales: a line is «Turkish | English» and then its words «written | tr | en | root bab cell [what stands in front]» with the marks after them ----
def tale(tr, en, ar, *parts):
    out = []
    for part in parts:
        p = []
        for i, block in enumerate(part.strip().split("\n\n"), 1):
            head, *ws = [x.strip() for x in block.strip().split("\n")]; w = []
            for x in ws:
                a = [y.strip() for y in x.split("|")]; s = a[0]; m = ""
                while s[-1] in "،.!؟:": m = s[-1] + m; s = s[:-1]
                o = dict(s=s, tr=a[1], en=a[2])
                if m: o["p"] = m
                if len(a) > 3:
                    v = a[3].split(); o["v"] = [" ".join(v[0]), int(v[1]), v[2]]
                    if len(v) > 3: o["pre"] = v[3]
                w.append(o)
            h = [y.strip() for y in head.split("|")]; p.append(dict(id=f"s{i}", tr=h[0], en=h[1], w=w))
        out.append(p)
    return dict(tr=tr, en=en, ar=ar, parts=out)


exec((pathlib.Path(__file__).parent / "ems493_tales.py").read_text(encoding="utf-8"))
D["tales"] = TALES; L.take(D)
exec((pathlib.Path(__file__).parent / "ems493_sittings.py").read_text(encoding="utf-8"))

units = {u["id"]: u for u in D["units"]}; em = units["emsile"]
em["sittings"] = [s for s in em["sittings"] if s["id"] not in OURS] + DAY3
for s in em["sittings"]: s["day"] = {"e1": 1, "e2": 1, "e3": 2, "e4": 2, "e5": 2}.get(s["id"], 3)
D["units"] = [em, dict(id=UNIT, tr="Emsile sırasına göre: şahıslar", en="In the order of the Emsile: the persons", sittings=PERSONS), units["bina"]]
for u in D["units"]:
    for s in u["sittings"]:
        if s["id"] in FINDS: s["find"] = FINDS[s["id"]]
        if s["id"] in HOOKS: s["hook"] = HOOKS[s["id"]]
M["rows"].update(ROWS_OF); M["focus"].update(FOCUS)
order_of = [s["id"] for u in D["units"] for s in u["sittings"]]
for k in ("rows", "focus"): M[k] = {i: M[k][i] for i in order_of}
D["note"] = D["note"].split(" (v493-EMS)")[0] + " (v493-EMS) `day`: the day of the 14-day plan (task-ems492) a sitting belongs to; `tales`: small tales of our own for the sittings, st «@id»; `find`: one line of a shelf story in which a form of `want` stands."
D = {k: D[k] for k in ("v", "review", "note", "before", "tales", "units", "more")}


def dump(o, ind=0):
    """the way the file was written by hand: what is short stands on one line"""
    s = json.dumps(o, ensure_ascii=False); flat = not isinstance(o, (dict, list)) or all(not isinstance(k, (dict, list)) for k in (o.values() if isinstance(o, dict) else o))
    if not isinstance(o, (dict, list)) or flat and ind > 0 or ind > 1 and len(s) <= 210: return s
    p = " " * (ind + 1); b = [p + json.dumps(k) + ": " + dump(v, ind + 1) for k, v in o.items()] if isinstance(o, dict) else [p + dump(v, ind + 1) for v in o]
    a, z = "{}" if isinstance(o, dict) else "[]"; return a + "\n" + ",\n".join(b) + "\n" + " " * ind + z


FILE.write_text(dump(D) + "\n", encoding="utf-8")
print("sittings", len(order_of), "minutes", sum(s["min"] for u in D["units"] for s in u["sittings"]))
