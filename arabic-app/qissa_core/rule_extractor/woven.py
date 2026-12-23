"""A commentary woven with its matn (v374-QWD) — «الشرح الممزوج», as al-Jāmī's al-Fawāʾid al-Ḍiyāʾiyya on the Kāfiya.

Such an edition has two kinds of brackets with two meanings: “ … ” holds the matn, which the commentator's sentence runs through, and ( … )
holds a form or a sentence he speaks OF. So the first is the author's prose and is no example, and the second is an example where he says so
(«نحو (جاءني زيد)», «في قولك (…)», «إذا قلت (…)») and otherwise a word he names. The offices are read with their object at hand:

* «فـ (درهما) تمييز», «(كل شيء) مبتدأ»                    the office after the quoted word;
* «(راكبا) منصوب على الحالية», «ارتفاع (زيد) بالابتداء»      the office by its abstract noun.

A book is read this way by ``"woven": true`` on its file in ``rule_feeds.json``; every other book is read as before.
"""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

from . import cues as C
from .recognisers import Examples, Named, Recogniser, Statement, default, strip_wf
from .record import RuleRecord

_PAREN = re.compile(r"\(\s*([^()]+?)\s*\)")
_AYA = re.compile(r"\{\s*([^{}]+?)\s*\}")
#: what says that the bracket after it is an example (beside the openers of every book)
SAYS = frozenset("قلت قلنا قولك قولنا قولهم تقول يقال كقولك كقولنا كقولهم نحو مثل مثلا".split())
#: before an example, these say that it is NOT one: «احترازا عن نحو …», «فلا يصح مثل …»
OUT = frozenset("ليخرج يخرج خرج احتراز احترازا احترز احترزنا يصح يجوز يرد ينتقض بخلاف غير ليس لئلا ليلا امتنع يمتنع لا لم لن".split())
#: a term's word that is not the office here: «في جميع الأحوال», «في ابتداء الكلام», «لتأكيد النفي»
LOOSE = re.compile("(احوال|ابتداء|تاكيد|عطف|صفات)$|^(بابتداء|لتاكيد)")
#: the office by its abstract noun, after «على» or a bāʾ
ABSTRACT = {"الحاليه": "hal", "التمييز": "tamyiz", "المصدريه": "maful-mutlaq", "المفعوليه": "maful-bih", "الفاعليه": "fail", "الابتداء": "mubtada", "الخبريه": "khabar",
            "البدليه": "badal", "الظرفيه": "maful-fih", "الحال": "hal", "المصدر": "maful-mutlaq", "الظرف": "maful-fih"}
MARFU = frozenset("ارتفاع رفع مرفوع ارتفع انتصاب نصب منصوب انتصب فانتصابه وانتصابه".split())


class WovenExamples(Examples):
    """«( … )» after a word that says «example»; the matn's marks are nobody's quotation."""

    def read(self, s: Statement, r: RuleRecord) -> None:
        f, n = s.f, len(s.f.toks)
        s.in_quote, s.in_example = [False] * n, [False] * n
        self.quotes: List[Tuple[int, int, str]] = []
        said = False
        for m in sorted([*_PAREN.finditer(f.raw), *_AYA.finditer(f.raw)], key=lambda m: m.start()):
            i = next((k for k, t in enumerate(f.toks) if t.a >= m.start(1)), None)
            if i is None:
                continue
            j = i
            while j < n and f.toks[j].a < m.end(1):
                j += 1
            if j == i:
                continue
            for k in range(i, j):
                s.in_quote[k] = True
            before = [strip_wf(t.n) for t in f.toks[max(0, i - 2): i]]
            opened = bool(before) and (before[-1] in SAYS or before[0] in SAYS and before[-1] in ("لك", "له", "تعالي", "مثلا"))
            joined = said and i and f.toks[i - 1].n in ("و", "او") or said and i and s.in_quote[i - 1]
            said = bool(opened or joined)
            aya = m.re is _AYA
            if aya or said and j - i >= 2 and not all(t.n[:1] == "و" for t in f.toks[i + 1: j]):
                for k in range(i, j):
                    s.in_example[k] = True
                (r.shawahid.append({"kind": "aya", "ar": m.group(1)}) if aya else r.examples.append(m.group(1)))
        r.examples = [x for x in dict.fromkeys(re.sub(r"\s+", " ", re.sub("[“”]", " ", x)).strip(" ،,.:؟?!") for x in r.examples) if x]      # a mark of the matn left inside is the edition's


class WovenNamed(Named):
    """The office of a word of the example: the word quoted alone, or the plain word before the office («فزيد بدل»); a quoted phrase has no one word to ask of."""

    NOT = frozenset("في من علي لا ما ان الا او ام اما لو بل حتي ثم قد عن الي انه انها هو هي".split())
    #: before the quoted word, these speak of its neighbour: «ما بعد (لو) فاعل»
    BESIDE = frozenset("بعد قبل غير مثل معني لفظ عدا دون".split())

    def read(self, s: Statement, r: RuleRecord) -> None:
        f, n = s.f, len(s.f.toks)
        pool: dict = {}
        for k, t in enumerate(f.toks):
            if s.in_example[k]:
                pool.setdefault(t.n, k)
        at = {m.at: m.concept.id for m in s.mentions if m.concept.id in self.OFFICES and s.own(m.at) and not s.in_quote[m.at] and not re.match("[وفبكل]?ال|لل", f.toks[m.at].n)}
        got: List[dict] = []
        i = 0
        while i < n:                                        # the word quoted alone
            if s.in_quote[i] and not s.in_example[i]:
                j = i + 1
                while j < n and s.in_quote[j] and not re.search(r"[()]", f.stops_after(j - 1)):
                    j += 1
                prev = strip_wf(f.toks[i - 1].n) if i else ""
                if j == i + 1 and prev not in self.BESIDE:
                    office = self._after(s, at, j) or (self._abstract(f, j) if prev in MARFU else None)
                    self._put(got, f, pool, f.toks[i].n, i, office)
                i = j
            else:
                i += 1
        for k, office in at.items():                        # the plain word before the office
            if k and not s.in_quote[k - 1] and not re.search(r"[،,.؛:]", f.stops_after(k - 1)):
                self._put(got, f, pool, strip_wf(f.toks[k - 1].n), k - 1, office)
        two = {x["w"] for x in got if len({y["term"] for y in got if y["w"] == x["w"]}) > 1}     # two readings of one word: no question to ask
        r.named = [x for x in got if x["w"] not in two]
        self._about(s, r)

    def _put(self, got: List[dict], f, pool: dict, w: str, at: int, office: Optional[str]) -> None:
        if not office or w not in pool or pool[w] >= at or len(w) < 2 or w in self.NOT:
            return
        x = {"w": f.cut(pool[w], pool[w] + 1), "term": office}
        if x not in got:
            got.append(x)

    def _about(self, s: Statement, r: RuleRecord) -> None:
        """What each example is an example of: the nearest office the author names before it, with no stop between."""
        f = s.f
        office = {m.at: m.concept.id for m in s.mentions if m.concept.id in self.OFFICES and s.own(m.at) and not s.in_quote[m.at] and not LOOSE.search(re.sub("^[وفبكل]?ال", "", f.toks[m.at].n) if f.toks[m.at].n not in ("الابتداء", "التاكيد") else "")}
        if any(t.n in ("معمول", "المعمول", "المشبهه", "معمولها") for t in f.toks):       # there «الصفة» is the ṣifa mushabbaha
            office = {k: v for k, v in office.items() if v != "naat"}
        r.about = []
        r.examples = [e for e in r.examples if len(e.split()) <= 12]
        for e in r.examples:
            i = next((k for k in range(len(f.toks)) if s.in_example[k] and (not k or not s.in_example[k - 1] or re.search(r"[()]", f.stops_after(k - 1))) and f.raw[f.toks[k].a:].startswith(e[:12])), None)
            if i is None:
                continue
            j = i
            while j < len(f.toks) and s.in_example[j] and (j == i or not re.search(r"[()]", f.stops_after(j - 1))):
                j += 1
            if j + 1 < len(f.toks) and f.toks[j].n == "في" and j + 1 in office:      # «نحو (كم رجلا ضربت) في المفعول به»
                r.about.append({"ar": e, "term": office[j + 1]})
                continue
            said = next((self._abstract(f, k) for k in range(j, min(j + 3, len(f.toks))) if self._abstract(f, k)), None)
            if said:                                                                 # «(ما مررت بأحد إلا زيد) بالجر على البدلية»
                r.about.append({"ar": e, "term": said})
                continue
            if any(strip_wf(t.n) in OUT for t in f.toks[max(0, i - 8): i]):
                continue
            for k in range(i - 1, max(-1, i - 8), -1):
                if re.search(r"[.؛]", f.stops_after(k)):
                    break
                if k in office:
                    r.about.append({"ar": e, "term": office[k]})
                    break

    def _after(self, s: Statement, at: dict, j: int) -> Optional[str]:
        f = s.f
        if j >= len(f.toks) or re.search(r"[،,.؛:]", f.stops_after(j - 1)):
            return None
        if j in at:
            return None if at[j] == "atf" else at[j]                    # «(X) عطف على (Y)»: the commentator on his matn
        if j + 1 in at and f.toks[j].n in ("هو", "وهو", "هنا", "ههنا", "فيه") and not s.in_quote[j]:
            return at[j + 1]
        return self._abstract(f, j + 1) if f.toks[j].n in ("منصوب", "مرفوع", "مجرور") else None

    @staticmethod
    def _abstract(f, j: int) -> Optional[str]:
        t = [x.n for x in f.toks[j: j + 2]]
        if t and t[0][:1] == "ب" and t[0][1:] in ABSTRACT:
            return ABSTRACT[t[0][1:]]
        return ABSTRACT.get(t[1]) if len(t) > 1 and t[0] == "علي" else None


def woven(index: Optional[object] = None) -> List[Recogniser]:
    """The recognisers for a woven commentary."""
    out = default(index)
    return [WovenExamples() if type(q) is Examples else WovenNamed() if type(q) is Named else q for q in out]
