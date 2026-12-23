# -*- coding: utf-8 -*-
"""(v379-BAL) The labelled examples that may stand in the repository.  table379.py rows2.jsonl train.jsonl OUT.jsonl [--show N]

train.jsonl is measure379.py's: grades A and B, nothing of the held set, nothing walled. One line = one example under one figure (the same example from several
books is one line; `books` names them all). Two sieves, by words, on the example and on the author's words round it:
  OUT     an obscene word (the coarse words of hijāʾ and mujūn) in the example or beside it: the line is not written at all, only counted;
  page:0  wine, love of youths, a body described, open abuse: kept for machines, never to be shown to a reader; so is every verse that only the late anthologies (LATE) give, until a person has read it.
Everything else gets page:1. A Qurʾān line is its place (sūra:āya:word), never text. The sieve reads words, not meaning: a verse still needs a person's eye before a reader sees it
(`pending-scholarly-review`)."""
import collections, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import books379 as K
from measure379 import grade
P = r"(?:^|(?<=\s))[وف]?[بلك]?(?:ال|لل)?"; E = r"(?:ه|ها|هم|هن|ك|كم|ي|نا|ا|ان|ين|ون|ات|ت|ته|تها|وه)?(?=\s|$)"
def rx(s, more=""): return re.compile("|".join(P + "(?:" + w + ")" + E for w in s.split()) + more)
# folded letters (books379.fold): hamza seats are alif/waw/ya, ta marbuta is ha
OUT = rx("""استاه استك استه افتض افتضاض اكساس انيك اير ايره ايور بظر بظراء بظره بظور بول بيضتيه تنيك جامعها جعس جماعها جنابه حائض حشفه حيض خراء خراه خصي خصيتين خصيتيه خصيه دبره دبرها ديوث زاني زانيه زب زبه زنيه زواني سحاق شبق ضراط ضرط ضرطه عاهر عاهره
 عجان عذرتها عواهر عورته عوره غايط غلمه فرجه فرجها فروجها فسا فسوه فقاح فقحه قحاب قحب قحبه قواد قواده لاط لواط لوطي مابون مجامعه مخنث مخنثون مخنثين منكوح منكوحه منيوك منيوكه مومس مومسات ناك ناكح نياك نيك يبول يجامع يخرا يسلح يضرط يفسو يلوط ينكح ينيك""", "|(?:^|(?<=\\s))و?(?:ال)?كس(?:ك|ها)?(?=\\s|$)")
LATE = ("ibn-hijja", "ibn-masum", "umari")   # anthologies of the age of double meanings: a word sieve cannot read an innuendo, so what ONLY they give waits for a person
SOFT = rx("""مجون عجان رمان نحور النحور ترائب ترائبها مهفهف مهفهفه شادن مليحه وصال_ عناق_ ضجيع ضاجع يضاجع مضجع_ خمر خمره خمور مدام مدامه راح_ صهباء قهوه كميت عقار سلاف سلافه نبيذ كاس كووس اكواب ندمان نديم ندامي ساقي ساق_ سكر سكران سكاري دن دنان حان حانه خمار شمول عاتق_ امرد مرد_ عذار عذاره غلام_ ساقيه_ ردف ردفه ارداف كفل كفله
 نهد نهدها نهود ثدي ثديها ثديي عجيزه عجز_ مخدع لثم لثمت رضاب ريقه ريقها ريقته ملثم مقبله قبلته قبلتها كشح كشحه خصره خصرها غلاله زنديق كلب كلاب_ خنزير لعنه لعن قرد لييم ليام سفله ابن_الزانيه جيد_ """.replace("_", "ﻩ"))
def main():
    T = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]; G = collections.defaultdict(list); full = {json.loads(l)["id"]: 1 for l in open(sys.argv[1], encoding="utf-8")}
    for r in T: assert r["id"] in full; G[(r["ex"], r["kind"])].append(r)
    n = collections.Counter(); out = []; show = []
    for (ex, kind), g in sorted(G.items(), key=lambda z: (z[0][1], z[0][0])):
        g.sort(key=lambda r: (grade(r), r["id"])); r = g[0]; own = "" if r["form"] == "quran" else K.fold(r["text"]); near = " ".join(K.fold(x.get("intro", "")[-120:] + " " + x.get("comment", "")[:160]) for x in g)
        m = OUT.search(own) or (r["form"] != "quran" and OUT.search(near))
        if m: n["out"] += 1; show.append(("OUT", m.group(0), r)); continue
        s = r["form"] != "quran" and SOFT.search(own); late = r["form"] != "quran" and all(x["book"] in LATE for x in g); n["page0" if s or late else "page1"] += 1; n[grade(r)] += 1; show.append(("SOFT" if s else "late" if late else "ok", s.group(0) if s else "", r))
        out.append(dict(id=r["id"], figure=kind, form=r["form"], text=r["text"], grade=grade(r), books=sorted({"%s %s%s" % (x["book"], "%s:" % x["vol"] if x["vol"] else "", x["page"]) for x in g}), **({"other": r["other"]} if r.get("other") else {}), page=0 if s or late else 1, status="pending-scholarly-review"))
    with open(sys.argv[3], "w", encoding="utf-8") as o:
        for r in out: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(len(out), dict(n), collections.Counter(r["figure"] for r in out).most_common(12))
    if "--show" in sys.argv:
        import random; k = int(sys.argv[sys.argv.index("--show") + 1]); rnd = random.Random(int(sys.argv[-1]) if len(sys.argv) > 6 else 3)
        for t in ("OUT", "SOFT", "ok"):
            q = [x for x in show if x[0] == t and x[2]["form"] != "quran"]; print("==", t, len(q))
            for x in rnd.sample(q, min(k, len(q))): print(x[1].strip(), "|", x[2]["book"], x[2]["kind"], "|", x[2]["text"][:170])
if __name__ == "__main__": main()
