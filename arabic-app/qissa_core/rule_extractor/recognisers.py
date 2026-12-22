"""The recognisers (v373-RULE): each reads one thing in a statement and writes it into the record; none guesses.

A new kind of finding is a new class in :data:`DEFAULT`, in the order they are asked. What no recogniser took apart stays «raw».
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, Optional, Sequence, Tuple, Type

from . import cues as C
from .record import RuleRecord
from .text import Folded, norm
from .vocabulary import Concept, Mention, Vocabulary

_BR = re.compile(r"\{([^{}]+)\}|﴿([^﴿﴾]+)﴾|«([^«»]+)»|\"\s*([^\"]+?)\s*\"|“\s*([^“”]+?)\s*”|\(\s*([^()]*?\S \.\.\. \S[^()]*?)\s*\)")


@dataclass
class Statement:
    """A statement on the table: its letters, the concepts it names and which of its words are the author's own (not an example's)."""

    f: Folded
    mentions: List[Mention]
    section: List[Concept]
    in_quote: List[bool] = field(default_factory=list)     # «…» around the word
    in_example: List[bool] = field(default_factory=list)   # the word is part of an example

    def own(self, i: int) -> bool:
        return not self.in_example[i]

    def base(self, i: int) -> str:
        """The word without its joiner, when what is left is a cue."""
        n = self.f.toks[i].n
        if n[:1] in "وف" and len(n) > 3 and n not in C.FORMS:
            return n[1:]
        return n


def strip_wf(n: str) -> str:
    return n[1:] if n[:1] in "وف" and len(n) > 2 else n


class Recogniser(ABC):
    @abstractmethod
    def read(self, s: Statement, r: RuleRecord) -> None:
        """Writes what it finds."""


class Examples(Recogniser):
    """«نحو …», «كقولك …», the quoted words, and the āya between braces."""

    longest = 9

    def read(self, s: Statement, r: RuleRecord) -> None:
        f = s.f
        n = len(f.toks)
        s.in_quote = [False] * n
        s.in_example = [False] * n
        taken: List[Tuple[int, int, str, str]] = []
        for m in _BR.finditer(f.raw):
            g = next(i for i in range(1, 7) if m.group(i) is not None)
            i = next((k for k, t in enumerate(f.toks) if t.a >= m.start(g)), None)
            if i is None:
                continue
            j = i
            while j < n and f.toks[j].a < m.end(g):
                j += 1
            if j == i:
                continue
            for k in range(i, j):
                s.in_quote[k] = True
            taken.append((i, j, "aya" if g <= 2 else "verse" if g == 6 else "quote", m.group(g).strip()))
        names = {k for x in s.mentions for k in range(x.at, x.to)}
        for i, j, kind, txt in taken:
            # a quoted term («الْفَاعِلُ») is the author's word, a quoted sentence or form is his example
            if kind != "quote" or not all(k in names for k in range(i, j)):
                for k in range(i, j):
                    s.in_example[k] = True
                (r.shawahid.append({"kind": kind, "ar": txt}) if kind != "quote" else r.examples.append(txt))
        i = 0
        while i < n:
            w = strip_wf(f.toks[i].n)
            if s.in_example[i] or not (w in C.EX_OPEN or f.toks[i].n in C.EX_OPEN):
                i += 1
                continue
            j = i + 1
            if w == "مثل" and j in names and f.toks[j].n.startswith("ال") and not s.in_quote[j]:
                i += 1                                                       # «وَالنَّهْيُ مِثْلُ الْأَمْرِ فِي …» likens, it gives no example
                continue
            if j < n and f.toks[j].n in ("ذلك", "قوله", "قولك", "قولهم", "في", "تعالي", "قول") or j < n and w in ("مثال",):
                lead = ("ذلك", "قوله", "قولك", "قولهم", "تعالي", "عز", "وجل", "قول", "الرفع", "النصب", "الجر")
                while j < n and (f.toks[j].n in lead or f.toks[j].n == "في" and j + 1 < n and f.toks[j + 1].n in lead):      # «نحو في الدار صاحبها»: that «في» is the example's own
                    j += 1
            k = self._run(s, j)
            if k > j:
                r.examples.append(f.cut(j, k))
                for q in range(j, k):
                    s.in_example[q] = True
                i = k
            else:
                i += 1
        # the examples of a statement stand once
        r.examples = list(dict.fromkeys(x.strip(" ،,.:") for x in r.examples if x.strip(" ،,.:")))

    def _run(self, s: Statement, j: int) -> int:
        f, k, seen = s.f, j, set()
        while k < len(f.toks) and k - j < self.longest:
            w = f.toks[k].n
            if s.in_quote[k] and k == j:
                return j
            if k > j and (s.in_quote[k] or w in C.EX_STOP or strip_wf(w) in C.EX_STOP and w[:1] in "وف" or w in C.FORMS and len(w) > 4 and k - j >= 2):
                break
            if k > j and w[:1] == "ف" and w[1:] in seen:
                break                                                        # «زيدٌ قائمٌ فزيدٌ مبتدأٌ»: the author takes his example apart
            seen.add(w)
            if k == j and w in C.EX_STOP and w not in ("كان", "ان", "لا", "ما", "من", "مع", "عند", "علي", "في", "الي"):
                break
            k += 1
            if re.search(r"[.،,؛:(){}\[\]«»=]", f.stops_after(k - 1)):
                break
        return k


class Shawahid(Recogniser):
    """The Qurʾān in an example, by the wall helpers; an index is given or none is asked."""

    def __init__(self, index: Optional[object] = None) -> None:
        self.index = index

    def read(self, s: Statement, r: RuleRecord) -> None:
        if self.index is None:
            return
        out = []
        for x in r.shawahid:
            ref = self.index.find(x["ar"], marked=True) if x["kind"] == "aya" else None   # type: ignore[attr-defined]
            out.append({**x, **({"ref": "%d:%d" % ref} if ref else {})})
        keep = []
        for e in r.examples:
            ref = self.index.find(e) if len(e.split()) >= 4 else None   # type: ignore[attr-defined]
            if ref:
                out.append({"kind": "aya", "ar": e, "ref": "%d:%d" % ref})
            else:
                keep.append(e)
        r.shawahid, r.examples = out, keep


class Origins(Recogniser):
    """«قَائِلٌ أَصْلُهُ قَاوِلٌ», «وَالْأَصْلُ فِي … »: a form and what the book says it came from."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        f = s.f
        for i, t in enumerate(f.toks):
            if strip_wf(t.n) not in C.ASL or i + 1 >= len(f.toks) or i == 0 and not r.section:
                continue
            j = i + 1
            if strip_wf(f.toks[j].n) in ("في", "ان", "هو", "من"):
                continue
            if f.toks[j].n in ("عند", "كما") or f.toks[j].n in C.FORMS and not s.in_quote[j]:
                continue
            left = None
            k = i - 1
            while k >= 0 and i - k <= 4:
                w = f.toks[k].n
                if s.in_quote[k] or k == i - 1 and w not in C.FORMS and w not in ("لان", "و", "فان", "اذ", "قيل", "هو", "وهو", "في"):
                    left = f.cut(k, k + 1)
                    break
                k -= 1
            r.origins.append({"w": strip_mark(left or ""), "asl": strip_mark(f.cut(j, j + 1))})
        r.origins = [o for o in r.origins if o["asl"]]


def strip_mark(w: str) -> str:
    return w.strip(" «»\"“”،.:؛(){}[]")


class Rulings(Recogniser):
    """The ruling words, with a denial before them («لا يجوز»)."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        seen = set()
        for i, t in enumerate(s.f.toks):
            if s.in_example[i] or s.in_quote[i]:
                continue
            for w in (t.n, strip_wf(t.n), t.n[2:] if t.n.startswith("ال") else None):
                if w and w in C.FORMS:
                    rid, strong = C.FORMS[w]
                    if t.n.startswith("ال") and w == t.n[2:] and strong:
                        continue            # «الْجَمْعُ», «الْمَرْفُوعُ» name a thing; «الْحَذْفُ» may still be the ruling's noun
                    if w == "بني" and not (i + 1 < len(s.f.toks) and s.f.toks[i + 1].n in ("علي", "لان", "ما", "منها", "معها", "الفعل", "الاسم", "المنادي", "المضارع")):
                        continue            # «بني تميم»
                    strong = strong or self._verb(s, i)
                    neg = any(x in C.NEG or strip_wf(x) in C.NEG for x in (y.n for y in s.f.toks[max(0, i - 1): i]))
                    if (rid, neg) not in seen:
                        seen.add((rid, neg))
                        r.rulings.append({"id": rid, "w": s.f.cut(i, i + 1), **({"neg": True} if neg else {}), "_i": i, "_s": strong})
                    break


    @staticmethod
    def _verb(s: Statement, i: int) -> bool:
        """«حُذِفَ الواوُ»: a word that is also the ruling's noun rules when its vowels, or the noun it falls on, make it a verb."""
        t = s.f.toks[i]
        raw = s.f.raw[t.a: t.b].lstrip("وف")
        raw = raw[1:] if raw[:1] == "َ" else raw
        if re.match(r"^\S[ُ]\S[ِّ]", raw) or re.match(r"^أُ\S", raw):
            return True
        return t.n.startswith("ف") and len(t.n) == 4 and any(m.at == i + 1 for m in s.mentions)      # فحذف الواو, فقلبت …


class Conditions(Recogniser):
    """«إذا …», «إن …», «متى …», «بشرط …»: the clause, to the next stop or to where the ruling answers it."""

    longest = 16

    def read(self, s: Statement, r: RuleRecord) -> None:
        f, i, n = s.f, 0, len(s.f.toks)
        while i < n:
            if s.in_example[i]:
                i += 1
                continue
            w = strip_wf(f.toks[i].n)
            nxt = f.toks[i + 1].n if i + 1 < n else ""
            ok = w in C.COND and nxt or w == "ان" and self._shart(f, i, nxt)
            if w == "لو" and nxt not in ("كان", "لم", "كانت", "قيل", "سمي", "قلت", "سميت", "صغرت"):
                ok = False
            if w in ("اما", "عند", "حين", "حيث") and not re.match(r"^(ارادة|اراده|عدم|وجود|دخول|اجتماع|اتصال|الاضافه|الوقف|الوصل|كان|كانت|لم|التقاء)", nxt):
                ok = False
            if not ok:
                i += 1
                continue
            j = i + 1
            while j < n and j - i < self.longest:
                if re.search(r"[،,؛:.]", f.stops_after(j - 1)) and j - i >= 2:
                    break
                x = f.toks[j].n
                if j - i >= 2 and (x[:1] == "ف" and strip_wf(x) in C.FORMS or x in C.EX_OPEN and x not in ("كما", "قيل", "قلت", "تقول") or x in C.REASON or x in ("فان", "فانه", "فلا", "فانها", "فهو", "فهي", "الا", "وان", "واذا", "والا", "جاز", "وجب", "امتنع", "يجوز", "يجب")):
                    break
                j += 1
            c = f.cut(i, j)
            if c:
                r.conditions.append(c)
            i = j

    @staticmethod
    def _shart(f: Folded, i: int, nxt: str) -> bool:
        raw = f.raw[f.toks[i].a: f.toks[i].b]
        if "ّ" in raw or "أ" in raw:
            return False
        if "إِنْ" in raw or "إنْ" in raw:
            return True
        prev = f.toks[i - 1].n if i else ""
        if prev in ("الي", "علي", "من", "علم", "اعلم", "يجوز", "يجب", "قبل", "بعد", "لا", "الا", "يمكن"):
            return False
        return bool(C.COND_NEXT.match(nxt))


class Exceptions(Recogniser):
    """«إلا …» after an affirmative statement, «ما لم», «شذّ»; «لا … إلا» is a restriction and is kept apart (`only`)."""

    longest = 12

    def read(self, s: Statement, r: RuleRecord) -> None:
        f, n = s.f, len(s.f.toks)
        for m in C.EXC.finditer(f.line):
            i = f.tok_at(m.start(1))
            if not s.in_example[i]:
                r.exceptions.append(f.cut(i, self._to(s, i)))
        for i, t in enumerate(f.toks):
            if strip_wf(t.n) == "انما" and s.own(i):
                r.only.append(f.cut(i, self._to(s, i)))
            if s.in_example[i] or strip_wf(t.n) != C.ILLA or i == 0 or i + 1 >= n:
                continue
            raw = f.raw[t.a: t.b]
            if "أ" in raw:
                continue
            back = [strip_wf(x.n) for x in f.toks[max(0, i - 14): i]]
            cl = f.cut(i, self._to(s, i))
            (r.only if any(b in ("لا", "لم", "لن", "ليس", "ما", "غير", "يمتنع") for b in back) else r.exceptions).append(cl)

    def _to(self, s: Statement, i: int) -> int:
        f, j = s.f, i + 1
        while j < len(f.toks) and j - i < self.longest:
            if re.search(r"[،,؛:.]", f.stops_after(j - 1)) and j - i >= 2:
                break
            if j - i >= 2 and (f.toks[j].n in C.EX_OPEN or f.toks[j].n in C.REASON or f.toks[j].n in ("فانه", "فان", "فانها")):
                break
            j += 1
        return j


class Schools(Recogniser):
    """«خلافًا لـ», «عند البصريين», «ذهب سيبويه», «وقيل»."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        for p in (C.VIEW, C.VIEW2):
            for m in p.finditer(s.f.line):
                i = s.f.tok_at(m.start(1))
                j = s.f.tok_at(m.end(1) - 1) + 1
                if not s.in_example[i]:
                    x = s.f.cut(i, j)
                    if x not in r.schools:
                        r.schools.append(x)


class Reasons(Recogniser):
    """«لأنّ …», «للخفّة»: the grammarian's own reason."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        f, n = s.f, len(s.f.toks)
        for i, t in enumerate(f.toks):
            if s.in_example[i] or strip_wf(t.n) not in C.REASON:
                continue
            j = i + 1
            while j < n and j - i < 22 and not re.search(r"[.؛]", f.stops_after(j - 1)) and f.toks[j].n not in C.EX_OPEN - {"كما", "قيل", "قلت", "تقول"} and strip_wf(f.toks[j].n) not in C.REASON:
                j += 1
            r.reasons.append(f.cut(i, j))
            if len(r.reasons) >= 3:
                break


class Definitions(Recogniser):
    """«الفاعل ما …», «وهو كلّ …», «ويسمّى …», «نعني بـ …»."""

    longest_head = 12

    def read(self, s: Statement, r: RuleRecord) -> None:
        f = s.f
        if any(t.n in C.DEF_VERB or strip_wf(t.n) in C.DEF_VERB for i, t in enumerate(f.toks) if not s.in_example[i]):
            r.kinds.append("definition")
            return
        head = " ".join(t.n for t in f.toks[: self.longest_head + 4])
        if C.DEF_NAMED.search(f.line):
            r.kinds.append("definition")
            return
        known = {k for m in s.mentions if m.concept.weight >= 1 or m.concept.id in ("ism", "fil", "huruf", "haraka", "raf", "nasb", "jazm") for k in range(m.at, m.to)}
        m = C.DEF[0].match(head)
        if m and any(k in known for k in range(0, 5)) and not self._ruled_first(s, m, head):
            r.kinds.append("definition")
            return
        for p in C.DEF[1:]:
            m = p.search(f.line)
            if m:
                i = f.tok_at(m.start() + (1 if m.group(0).startswith(" ") else 0))
                if not s.in_example[i] and i <= self.longest_head and (known & set(range(max(0, i - 6), i + 8)) or s.section and any(c.weight for c in s.section)):
                    r.kinds.append("definition")
                    return
        if (C.DEF_BARE.match(head) or C.APPOS.match(head)) and any(c.weight for c in s.section) and len(f.toks) <= 26 and not any(x.get("_s") and x["_i"] <= 2 for x in r.rulings) and not r.conditions:
            r.kinds.append("definition")

    @staticmethod
    def _ruled_first(s: Statement, m: "re.Match[str]", head: str) -> bool:
        """«الواو كلّ …» is no definition when a ruling verb stands inside the match («الْمَفْعُولُ يُنْصَبُ اسْمًا»)."""
        return any(w in C.FORMS and C.FORMS[w][1] for w in m.group(0).split()[1:-1])


class Lists(Recogniser):
    """«أنواعه ثلاثة: …», «الأوّل … والثاني …», «وهي الواو والفاء وثمّ …»."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        f = s.f
        own = " ".join(t.n if s.own(i) else "·" for i, t in enumerate(f.toks))
        count = C.COUNT.search(own)
        ords = C.ORD.findall(own)
        items = self._items(s)
        if count or len(ords) >= 2 or C.ORDINAL.match(own) or len(items) >= (3 if len(f.toks) <= 12 else 4):
            r.kinds.append("list")
            r.items = items if len(items) >= 3 else []

    @staticmethod
    def _items(s: Statement) -> List[str]:
        """The words joined by «و» after «وهي» / «:» — at least three in a row."""
        f, best = s.f, []
        n = len(f.toks)
        for i in range(n):
            if not (f.toks[i].n in ("وهي", "هي", "وهن", "وهو") or ":" in f.stops_after(i)):
                continue
            j, cur, gap = i + 1, [], 0
            while j < n and gap <= 1:
                w = f.toks[j].n
                if not cur or w.startswith("و") and len(w) > 2 or re.search(r"[،,]", f.stops_after(j - 1)):
                    cur.append(f.cut(j, j + 1).strip("،, "))
                    gap = 0
                else:
                    gap += 1
                j += 1
            if len(cur) > len(best):
                best = cur
        return best


class Named(Recogniser):
    """«فزيدٌ مبتدأٌ وقائمٌ خبرُه»: the office the author gives a word of his example."""

    OFFICES = {"mubtada", "khabar", "fail", "naib-fail", "maful-bih", "maful-mutlaq", "maful-lah", "maful-maah", "maful-fih", "hal", "tamyiz", "istithna",
               "badal", "naat", "tawkid", "atf", "nida", "idafa", "kana", "inna", "asma-afal"}

    def read(self, s: Statement, r: RuleRecord) -> None:
        f = s.f
        pool = {t.n: k for k, t in enumerate(f.toks) if s.in_example[k]}
        for m in s.mentions:
            if m.concept.id not in self.OFFICES or m.at == 0 or not s.own(m.at) or f.toks[m.at].n.startswith("ال"):
                continue
            w = f.toks[m.at - 1].n
            if w in ("هو", "هي", "انه", "علي") and m.at >= 2:
                w = f.toks[m.at - 2].n
            for x in (w, strip_wf(w)):
                if x in pool and pool[x] < m.at and len(x) > 1 and x not in ("في", "من", "علي", "لا", "ما", "ان"):
                    k = pool[x]
                    r.named.append({"w": f.cut(k, k + 1), "term": m.concept.id})
                    break


class Term(Recogniser):
    """What the statement is about: the concept the ruling falls on, else the first weighty one, else the chapter's own subject."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        own = [m for m in s.mentions if s.own(m.at) or s.in_quote[m.at]]
        w2 = [m for m in own if m.concept.weight >= 2]
        w1 = [m for m in own if m.concept.weight == 1]
        chapter = next((c for c in s.section if c.weight >= 2), next((c for c in s.section if c.weight == 1), None))
        pick, via = None, ""
        ruled = [x["_i"] for x in r.rulings if x["_s"]]
        near = [m for m in w2 + w1 if ruled and abs(m.at - ruled[0]) <= 3]
        if "definition" in r.kinds and own and own[0].at <= 3 and own[0].concept.weight >= 1:
            pick, via = own[0], "subject"
        elif near:
            pick, via = min(near, key=lambda m: (-m.concept.weight, abs(m.at - ruled[0]))), "subject"
        elif w2:
            pick, via = w2[0], "first"
        if pick is None and chapter is not None:
            r.term = {"id": chapter.id, "ar": r.section or "", "via": "section"}
            sci = chapter.sci
        elif pick is None and w1:
            pick, via = w1[0], "first"
        if pick is not None:
            r.term = {"id": pick.concept.id, "ar": s.f.cut(pick.at, pick.to), "via": via}
            sci = pick.concept.sci
        if r.term:
            r.science = sci
            r.topics = list(dict.fromkeys([r.term["id"]] + [m.concept.id for m in w2 + w1]))


class Judge(Recogniser):
    """The kind — or «raw», with why."""

    ORDER = ("definition", "list", "disagreement", "exception", "condition", "ruling")

    def read(self, s: Statement, r: RuleRecord) -> None:
        strong = [x for x in r.rulings if x["_s"]]
        talk = C.TALK.search(" ".join(t.n if s.own(i) else "·" for i, t in enumerate(s.f.toks)))
        # a passive participle or a noun of ruling alone in the author's talk of a verse is no ruling
        about = [m for m in s.mentions if s.own(m.at) and not m.concept.id.startswith("t:")]
        grammar = bool(about) or bool(r.origins)
        kinds = list(r.kinds)
        if r.origins or strong or r.rulings and (r.conditions or r.only or len(r.rulings) >= 2 and len({x["id"] for x in r.rulings}) >= 2 or any(x.get("neg") for x in r.rulings) or any(x["id"] in ("form", "agree", "stay", "rad") for x in r.rulings) and (r.examples or r.reasons)):
            kinds.append("ruling")
        if r.conditions and "ruling" in kinds:
            kinds.append("condition")
        if r.exceptions and (r.rulings or r.examples):
            kinds.append("exception")
        if r.schools and (r.rulings or "definition" in kinds or any(re.search(r"خلاف|مذهب|اختلف|لغه|اجاز|منع|جوز|زعم", norm(x)) for x in r.schools)):
            kinds.append("disagreement")
        why = None
        n = len(s.f.toks)
        off = [i for i, k in enumerate(s.f.toks) if s.own(i) and strip_wf(k.n) in C.OFFICE_IND and i and not s.f.toks[i - 1].n.startswith("ال")]
        first = min([x["_i"] for x in strong] or [n])
        modal = {x["id"] for x in r.rulings} & C.MODAL
        if len(off) >= 2 and off[0] <= 8 and first > off[0] and not modal and not r.conditions and not {"definition"} & set(kinds):
            kinds, why = ["ruling"], "the analysis of a witness, not a rule"
        elif s.f.toks[0].n in C.GLOSS and not modal and not r.conditions:
            kinds, why = ["ruling"], "the gloss of a witness, not a rule"
        elif C.ORDER_TALK.search(s.f.line) and not modal and not r.conditions:
            kinds, why = ["ruling"], "the author on the order of his book"
        if why:
            pass
        elif not kinds:
            why = "no ruling, definition, count, exception or school's view was read"
        elif not grammar and not (r.term and (strong or "definition" in kinds or r.examples)):
            why = "nothing of grammar is named in it"
        elif talk and not strong and not {"definition", "list", "disagreement"} & set(kinds):
            why = "the author's talk of a verse or of his book: «%s»" % talk.group(1)
        elif len(s.f.toks) < 3:
            why = "too short to be a statement"
        if why:
            r.kind, r.kinds, r.why_raw = "raw", [], why
        else:
            r.kinds = [k for k in self.ORDER if k in kinds]
            r.kind = r.kinds[0]
        for x in r.rulings:
            x.pop("_i", None)
            x.pop("_s", None)


def default(index: Optional[object] = None) -> List[Recogniser]:
    """The recognisers in the order they are asked (each may read what the ones before it wrote)."""
    return [Examples(), Shawahid(index), Origins(), Rulings(), Conditions(), Exceptions(), Schools(), Reasons(), Definitions(), Lists(), Named(), Term(), Judge()]
