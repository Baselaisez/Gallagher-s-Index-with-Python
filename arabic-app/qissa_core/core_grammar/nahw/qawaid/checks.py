"""The base audit's rules (v371-Q): ``QawaidEngine.audit`` of prototype/reader.html, one class per ledger rule.

The page's audit is one function of twelve sections; a section may write lines of several rules, and one rule may be written by several
sections. Here each ledger rule is a class; every line it writes carries its place in the page's order (``Finding.order`` = the section,
then the page's own loop variables), and the checker sorts the lines of all rules by it — the ledger comes out line for line as the page
writes it (the review that follows reads the lines in that order).

The sections, in the page's order: 1 the jarr letter · 2 the iḍāfa chain · 3 the head the chain refused · 4 the annexed dual / plural ·
5 the jāzim and the nāṣib · 6 the condition frame · 7 inna's and kāna's ism · 8 the doer the analyzer pointed at · 9 the genus-lā ·
10 the vocative · 11 ال with tanwīn · 12 a jarr with no governor · 13 (v334 · B16, B46, B51) kāna's khabar, the verb's seats, the five
nouns, the two-word iḍāfa, the diptote, the decades' tamyīz · 14 the annexed vocative.

What each rule consults besides the case claims (``Reading.ck`` — the case twin) is named in its docstring: «record» = an answer of a
page engine with no Python twin, recorded by tools/qawaid_page371.js; «twin» = a Python twin.
"""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

from .base import Check
from .engines import EngineError
from .letters import bare, core, f16, five_nun, nfc, sub1, t
from .model import Finding, Word
from .reading import Reading

S_JARR, S_CHAIN, S_REFUSED, S_CONSTRUCT, S_MOOD, S_FRAME, S_NASIKH, S_FAIL, S_LAJINS, S_NIDA, S_AL, S_AMIL, S_B16, S_NIDA_MUDAF = range(1, 15)
# the places of section 13's lines inside one word's turn
B_KHABAR, B_FAIL, B_MAFUL, B_KHAMSA, B_IDAFA2, B_MAMNU, B_TAMYIZ = range(7)


def _B0(r: Optional[Word]) -> str:
    return core(r.w if r else "")


def _F(r: Optional[Word]) -> str:
    return f16(r.w if r else "")


def _propn(s: Reading, r: Word) -> bool:
    """The lexicon knows the written word as a proper name (record: ``RootFinder.nounFromCorpus``)."""
    try:
        n = s.engines.noun(r.w)
        return bool(n and "propn" in n.pos)
    except EngineError:
        return False


def _nasikh(s: Reading, i: int) -> bool:
    """A sister of kāna by ``NasikhGate.read`` (record)."""
    try:
        return s.engines.nasikh(i)
    except EngineError:
        return False


class Jarr(Check):
    """«مَا بَعْدَ حَرْفِ الْجَرِّ مَجْرُورٌ» — § 1. Consults: the claim (twin); ``fused`` → the lexicon (record)."""

    id = "jarr"
    seen_by = "a noun right after a jarr letter, or with one fused to it"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not r.is_noun or not (r.after_jarr or s.fused(r)):
                continue
            if r.cell:                                   # حَتَّى + muḍāriʿ: the letter wears its nāṣib face
                continue
            if i == 1 and core(r.w) == "بال" and core(s.words[0].w) == "ما":   # مَا بَالُ: the khabar of the question, no بِ
                continue
            k = s.ck(i)
            out.append(s.put("jarr", i, not s.breaks(k, "jarr"), k, "jarr", (S_JARR, i)))
        return out


class MudafIlayh(Check):
    """«الْمُضَافُ إِلَيْهِ مَجْرُورٌ» — § 2 (the chain), § 3 (the head the chain refused: كِتَابُ الطَّالِبُ), § 13 (غُلَامُ زَيْدٌ).
    Consults: the claim (twin); ``IdafaEngine.chain`` / ``notChain334``, ``TaalluqEngine.zarfBase328``, the lexicon (record);
    ``SignEngine.classify`` (twin) for the two-word sentence."""

    id = "mudafIlayh"
    seen_by = "a link of the iḍāfa chain; a bare vowelled head before a noun with the article; a two-word sentence of two nouns"

    def applies(self, s: Reading) -> bool:
        return sum(1 for r in s.words if r.is_noun) >= 1 and s.n >= 2

    def check(self, s: Reading) -> List[Finding]:
        walk = s.idafa()
        out: List[Finding] = list(walk.links)
        for i, r in enumerate(s.words):
            n = s.at(i + 1)
            if (not s.idafa_head(r) or n is None or not n.is_noun or (i + 1) in walk.in_chain or n.pk or core(r.w) in s.ZARF
                    or t("^نحو$", core(r.w))):
                continue
            if not t("^ال", core(n.w)):
                continue
            k = s.ck(i + 1)
            if k in ("raf", "nasb"):
                out.append(s.put("mudafIlayh", i + 1, False, k, "jarr", (S_REFUSED, i), head=i))
        out.extend(self._two_words(s))
        return out

    def _two_words(self, s: Reading) -> List[Finding]:
        if s.n != 2:
            return []
        r, nx = s.words[0], s.words[1]
        fr = _F(r)
        if not (r.is_noun and nx.is_noun and not r.pk and not nx.pk and not r.enc and t("[َُ]$", fr) and not t("[ًٌٍ]", fr)
                and not t("^ال", _B0(r)) and t("[ًٌ]$|ًا$", _F(nx)) and not r.alam):
            return []
        try:
            c = s.engines.sign_class(fr, {"pos": "noun"})
            n = s.engines.noun(r.w)
            sound = bool(c and c.cls == "sahih" and not (n and "propn" in n.pos))
        except EngineError:
            sound = False
        return [s.put("mudafIlayh", 1, False, s.ck(1), "jarr", (S_B16, 0, B_IDAFA2), head=0)] if sound else []


class MudafHuruf(Check):
    """«الْمُثَنَّى وَجَمْعُ الْمُذَكَّرِ السَّالِمُ إِذَا أُضِيفَا حُذِفَتْ نُونُهُمَا» — § 4. Consults: the claim (twin)."""

    id = "mudafHuruf"
    seen_by = "a noun the analyzer read as an annexed dual / sound plural (row.construct)"

    def applies(self, s: Reading) -> bool:
        return any(r.construct for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not r.construct or not r.is_noun:
                continue
            c, n = r.construct, s.at(i + 1)
            nun_kept = t("(ون|ين|ان)$", bare(r.w)) and len(bare(r.w)) >= 4
            k = s.ck(i + 1) if n is not None else None
            ok_next = n is None or bool(c.enc) or not s.breaks(k, "jarr")
            out.append(s.put("mudafHuruf", i, (not nun_kept) and ok_next, s.ck(i), "raf" if c.letter in ("waw", "alif") else "nasb/jarr",
                             (S_CONSTRUCT, i), letter=c.letter, num=c.num, mudafIlayh="enc" if c.enc else i + 1))
        return out


# (v372-INT) the page's switch QawaidEngine.offInt372 (False on the page), and kāna's past forms (the rows carry no cell for the family)
OFF_INT372 = False
_KANA_PAST372 = "^(كان|كانت|كانوا|كانا|صار|صارت|صاروا|اصبح|أصبح|اصبحت|أصبحت|اصبحوا|أصبحوا|امسى|أمسى|امست|أمست|اضحى|أضحى|ظل|ظلت|ظلوا|بات|باتت|ليس|ليست|دام|دامت)$"

def _mood_sites(s: Reading) -> List[Finding]:
    """§ 5 — the verb after a jāzim or a nāṣib: one scan, three ledger rules (jazm, nasbVerb, afalKhamsa)."""

    def scan() -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx = s.at(i + 1)
            if not (r.pk == "jazm" or r.pk == "nasb-verb" or (r.pk == "an-amb" and nx is not None and nx.is_verb)):
                continue
            if r.pk == "an-amb" and not OFF_INT372 and "ّ" in nfc(r.w):   # (v372-INT) the shadda written: the heavy أَنَّ, not the nāṣiba
                continue
            j = next((x for x in (i + 1, i + 2) if s.at(x) is not None and s.words[x].is_verb), None)
            if j is None:
                continue
            want = "jazm" if r.pk == "jazm" else "nasb"
            k, v = s.ck(j), s.words[j]
            if want == "nasb" and t("^[وف]?س", core(v.w)) and t("^[وف]?س[ً-ٰ]*[يتنأ]", nfc(v.w)):   # أَنْ سَتُمَارُ: the lightened أَنْ
                continue
            if v.cell and v.cell.mazi:                    # لَمَّا + māḍī, أَنْ + māḍī: no iʿrāb to keep
                continue
            if not OFF_INT372 and not v.cell and t(_KANA_PAST372, core(v.w)):   # (v372-INT) kāna's sisters carry no cell: a past form is a past verb
                continue
            nun_kept = five_nun(v.w) and k == "raf"
            rule = "afalKhamsa" if nun_kept else ("jazm" if want == "jazm" else "nasbVerb")
            out.append(s.put(rule, j, not s.breaks(k, want), k, want, (S_MOOD, i), by=i))
        return out

    return s.memo("mood", scan)


def _frame_sites(s: Reading) -> List[Finding]:
    """§ 6 — the condition frame (record: ``ShartEngine.read``; the lexicon for the elative taken for a verb): shart, afalKhamsa."""

    def scan() -> List[Finding]:
        out: List[Finding] = []
        try:
            frames = s.engines.shart_frames()
        except EngineError:
            frames = []
        for fi, f in enumerate(frames):
            if t("^(idha|law|lawla|amma|kullama|lamma)$", f.key):       # not a jāzim
                continue
            sh = s.at(f.shart) if f.shart is not None and f.shart >= 0 else None
            jw = s.at(f.jawab) if f.jawab is not None and f.jawab >= 0 else None
            shart_mazi = bool(sh is not None and sh.cell and sh.cell.mazi)
            if sh is not None and t("^[وف]?(كان|كانت)$", core(sh.w)):   # إِنْ كَانَ يَعْقِلُ: the muḍāriʿ is kāna's khabar
                continue
            before = s.at(f.jawab - 1) if jw is not None else None
            if jw is not None and before is not None and t("^[وفبلك]?(ما|من|الذي|التي)$", re.sub("[أإآ]", "ا", core(before.w))):
                continue                                                 # مَا يُقَابِلُهُ: the relative's verb is no jawāb
            if jw is not None and t("^[وف]?[أا][ء-ي]{3}$", core(jw.w)):
                try:
                    e = s.engines.noun(jw.w)
                    elative = bool(e and "verb" not in e.pos)
                except EngineError:
                    elative = False
                if elative:                                              # أَنْفَعُ: the elative the analyzer took for a verb
                    continue
            for which, j in enumerate((f.shart, f.jawab)):
                v = s.at(j) if j is not None else None
                if j is None or j < 0 or v is None or not v.is_verb:
                    continue
                if v.cell and v.cell.mazi:                               # a māḍī stands in the position of jazm
                    continue
                if which == 1 and shart_mazi:                            # إِنْ قَامَ زَيْدٌ يَقُومُ عَمْرٌو — the rafʿ answer is received
                    continue
                k = s.ck(j)
                nun_kept = five_nun(v.w) and k == "raf"
                out.append(s.put("afalKhamsa" if nun_kept else "shart", j, not s.breaks(k, "jazm"), k, "jazm", (S_FRAME, fi, which)))
        return out

    return s.memo("frames", scan)


class _Mood(Check):
    """The muḍāriʿ's mood under a governor: § 5 (after a jāzim / nāṣib) and § 6 (the condition frame)."""

    def applies(self, s: Reading) -> bool:
        return any(r.is_verb for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        return [f for f in _mood_sites(s) + _frame_sites(s) if f.rule == self.id]


class Jazm(_Mood):
    """«الْمُضَارِعُ بَعْدَ الْجَازِمِ مَجْزُومٌ» — § 5. Consults: the claim (twin)."""

    id = "jazm"
    seen_by = "a verb within two words after a jāzim (pk jazm)"


class NasbVerb(_Mood):
    """«الْمُضَارِعُ بَعْدَ النَّاصِبِ مَنْصُوبٌ» — § 5. Consults: the claim (twin)."""

    id = "nasbVerb"
    seen_by = "a verb within two words after a nāṣib (pk nasb-verb, or أَنْ before a verb)"


class AfalKhamsa(_Mood):
    """«الْأَفْعَالُ الْخَمْسَةُ تُنْصَبُ وَتُجْزَمُ بِحَذْفِ النُّونِ» — §§ 5–6: the verb keeps its nūn and its claim is rafʿ.
    Consults: the claim (twin); ``ShartEngine.read`` (record)."""

    id = "afalKhamsa"
    seen_by = "a muḍāriʿ in ـُونَ / ـَانِ / ـِينَ under a jāzim, a nāṣib or a condition"


class Shart(_Mood):
    """«فِعْلُ الشَّرْطِ وَجَوَابُهُ مَجْزُومَانِ» — § 6. Consults: the claim (twin); ``ShartEngine.read``, the lexicon (record)."""

    id = "shart"
    seen_by = "a condition frame of a jāzim tool (ShartEngine.read) whose condition or answer is a muḍāriʿ"


def _nasikh_ism(s: Reading) -> List[Finding]:
    """§ 7 — the first noun after inna / kāna, unless a jarr phrase or a ẓarf stands there as a fronted khabar."""

    def scan() -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if r.pk not in ("inna", "kana") or len(r.seg) > 1:
                continue
            n = s.at(i + 1)
            if n is None or not n.is_noun or s.fused(n) or n.after_jarr or n.pk == "pron":
                continue
            if sub1("(هما|هم|هن|كم|كن|نا|ها|ه|ك|ي)$", "", core(n.w)) in s.ZARF:
                continue
            k = s.ck(i + 1)
            if r.pk == "inna":
                out.append(s.put("innaIsm", i + 1, not s.breaks(k, "nasb"), k, "nasb", (S_NASIKH, i), by=i))
                continue
            # كَانَ مُتَرَدِّدًا: the ism is a hidden pronoun and the first noun is the khabar. The learner's error is TWO naṣb nouns in a row
            n2 = s.at(i + 2)
            k2 = s.ck(i + 2) if n2 is not None and n2.is_noun and not s.fused(n2) and not n2.after_jarr else None
            el_tam = bool(t("^[وف]?[أا][ء-ي]{2,3}$", core(n.w)) and n2 is not None and n2.is_noun and t("[اء]$", core(n2.w))
                          and not t("^ال", core(n2.w)))            # كَانَ أَشَدَّ خَفَاءً: the elative and its tamyīz are the khabar
            bad = k == "nasb" and k2 == "nasb" and not el_tam
            out.append(s.put("kanaIsm", i + 1, not bad, k, "raf", (S_NASIKH, i), by=i))
        return out

    return s.memo("nasikh-ism", scan)


class InnaIsm(Check):
    """«اسْمُ إِنَّ وَأَخَوَاتِهَا مَنْصُوبٌ» — § 7. Consults: the claim (twin); ``fused`` → the lexicon (record)."""

    id = "innaIsm"
    seen_by = "the noun right after a word of pk inna"

    def applies(self, s: Reading) -> bool:
        return any(r.pk == "inna" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        return [f for f in _nasikh_ism(s) if f.rule == self.id]


class KanaIsm(Check):
    """«اسْمُ كَانَ وَأَخَوَاتِهَا مَرْفُوعٌ» — § 7: two naṣb nouns in a row after kāna. Consults: the claim (twin); the lexicon (record)."""

    id = "kanaIsm"
    seen_by = "the noun right after a word of pk kana"

    def applies(self, s: Reading) -> bool:
        return any(r.pk == "kana" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        return [f for f in _nasikh_ism(s) if f.rule == self.id]


def _verb_seats(s: Reading) -> List[Finding]:
    """§ 13 — the verb's seats read off the case: the object in rafʿ beside an attached doer (ضَرَبْتُ زَيْدٌ), or the seats kept."""

    def scan() -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx, nx2 = s.at(i + 1), s.at(i + 2)
            if not (r.is_verb and not r.pk and not _nasikh(s, i) and nx is not None and nx.is_noun and not nx.after_jarr
                    and not s.fused(nx) and not nx.pk):
                continue
            k1 = s.ck(i + 1)
            say = s.SAY.search(_B0(r)) is not None
            cl = r.cell or r.cell2
            pi = cl.slot if cl else None
            subj_enc = t("^(ت|تم|تن|تما|نا)$", r.enc) or (pi is not None and pi not in (0, 3) and "majhul" not in cl.tense)

            def transitive() -> bool:
                try:
                    return not s.engines.lazim(r.lemma or r.w, r.root)
                except EngineError:
                    return True

            if subj_enc and not say and k1 == "raf" and not nx.enc and i == 0 and s.n == 2 and not t("^[وف]َ", _F(nx)) and transitive():
                out.append(s.put("maful", i + 1, False, k1, "nasb", (S_B16, i, B_MAFUL), by=i))
            elif k1 == "nasb" and subj_enc:
                out.append(s.put("maful", i + 1, True, k1, "nasb", (S_B16, i, B_MAFUL), by=i))
            elif not subj_enc and k1 == "raf" and nx2 is not None and nx2.is_noun and s.ck(i + 2) == "nasb" and not nx2.after_jarr and not nx2.pk:
                out.append(s.put("fail", i + 1, True, k1, "raf", (S_B16, i, B_FAIL)))
                out.append(s.put("maful", i + 2, True, "nasb", "nasb", (S_B16, i, B_MAFUL), by=i))
        return out

    return s.memo("verb-seats", scan)


class Fail(Check):
    """«الْفَاعِلُ مَرْفُوعٌ» — § 8 (the doer the analyzer pointed at; only a KEPT rule is written) and § 13 (the seats kept).
    Consults: the claim (twin); ``NasikhGate.read``, the lexicon (record)."""

    id = "fail"
    seen_by = "a noun the analyzer's note calls «likely the fa'il»; a verb with no attached doer before a rafʿ and a naṣb"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not r.is_noun or not any("likely the fa'il" in n for n in r.notes):
                continue
            if s.fused(r) or r.after_jarr:            # the Muʿrib's veto — the seat was never really offered
                continue
            k = s.ck(i)
            if k != "raf":                            # «likely» is a shortlist, not a verdict
                continue
            out.append(s.put("fail", i, True, k, "raf", (S_FAIL, i)))
        return out + [f for f in _verb_seats(s) if f.rule == "fail"]


class Maful(Check):
    """«الْمَفْعُولُ بِهِ مَنْصُوبٌ» — § 13. Consults: the claim (twin); ``NasikhGate.read``, ``LazimEngine.lazim``, the lexicon (record);
    the verbs of saying are the page's closed list ``Murib.SAY334`` (page_tables)."""

    id = "maful"
    seen_by = "a verb (no closed-class word, no sister of kāna) right before a plain noun"

    def applies(self, s: Reading) -> bool:
        return any(r.is_verb for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        return [f for f in _verb_seats(s) if f.rule == "maful"]


class LaJins(Check):
    """«اسْمُ لَا النَّافِيَةِ لِلْجِنْسِ مَبْنِيٌّ عَلَى الْفَتْحِ» — § 9. Consults: the claim (twin); ``TaqdimEngine.read`` (record)."""

    id = "laJins"
    seen_by = "a genus-lā frame of TaqdimEngine.read"

    def check(self, s: Reading) -> List[Finding]:
        try:
            tq = s.engines.taqdim()
        except EngineError:
            tq = []
        out: List[Finding] = []
        for x, f in enumerate(tq):
            if f.kind != "lajins" or s.at(f.ism) is None:
                continue
            k = s.ck(f.ism)
            out.append(s.put("laJins", f.ism, not s.breaks(k, "nasb"), k, "mabni", (S_LAJINS, x)))
        return out


class Munada(Check):
    """«الْمُنَادَى الْمُفْرَدُ الْمَعْرِفَةُ مَبْنِيٌّ عَلَى الضَّمِّ بِلَا تَنْوِينٍ» — § 10. Consults: the claim (twin); ``NidaEngine.read`` (record)."""

    id = "munada"
    seen_by = "a word of pk nida with a word after it"

    def applies(self, s: Reading) -> bool:
        return any(r.pk == "nida" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            n1, n2 = s.at(i + 1), s.at(i + 2)
            if r.pk != "nida" or n1 is None:
                continue
            try:
                v = s.engines.nida(r.w + " " + n1.w + (" " + n2.w if n2 is not None else ""))
            except EngineError:
                v = None
            if not v:
                continue
            if not v.ok:
                if v.reason == "tanwin":
                    out.append(s.put("munada", i + 1, False, "tanwin", "mabni", (S_NIDA, i)))
                continue
            k = s.ck(i + 1)
            want = "mabni" if v.ruling == "mabni" else "nasb"
            out.append(s.put("munada", i + 1, not s.breaks(k, want), k, want, (S_NIDA, i)))
        return out


class AlTanwin(Check):
    """«لَا يَجْتَمِعُ ال وَالتَّنْوِينُ» — § 11. Consults: ``DabtEngine.articleOn`` (record)."""

    id = "alTanwin"
    seen_by = "a noun whose letters open on ال and whose marks hold a tanwīn"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun and t("[ًٌٍ]", r.w) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not r.is_noun:
                continue
            w = nfc(r.w)
            if t("^ال", core(w)) and t("[ًٌٍ]", w) and core(w) != "الله" and s.engines.article_on(w):
                out.append(s.put("alTanwin", i, False, "tanwin", "no-tanwin", (S_AL, i)))
        return out


class JarrAmil(Check):
    """«لَا مَجْرُورَ بِلَا عَامِلِ جَرٍّ» — § 12: a written kasra whose claim is jarr must find a governor (a letter, an iḍāfa, a follower's
    share) within six steps back. Consults: the claim (twin); the iḍāfa walk, ``RootFinder.nounIndex``, ``DabtEngine.lex``, the lexicon (record)."""

    id = "jarrAmil"
    seen_by = "a plain noun whose claim is jarr and whose ending is a written kasra"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun and not r.pk for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        in_chain = None
        for i, r in enumerate(s.words):
            if not r.is_noun or r.pk:
                continue
            k = s.ck(i)
            if k != "jarr":
                continue
            if s.fused(r):
                continue
            w = nfc(r.w)
            if not t("[ٍِ][ً-ٰ]*$", re.sub("[«»،.:!؟]", "", w)):      # only a WRITTEN kasra is this rule's business
                continue
            if core(w) == "الله" or r.alam:                           # وَاللهِ: the qasam letters govern the jalāla
                continue
            b9 = core(w)
            if t("^[بل][ء-ي]{3}", b9) and not t("^[بل]ال", b9) and t("^[وف]?[ً-ٰ]*[بل]ِ", w):   # بِبَاءِ: the letter the analyzer left on its noun
                try:
                    w0 = sub1("^[وف][ً-ٰ]*", "", w)
                    if re.search(r"\bthis (ba|lam)\b|jarr clitic|ATTACHES to", " ".join(r.notes), re.I):
                        continue
                    if not s.engines.noun_index_has(b9) and s.engines.lex(sub1("^[بل][ً-ٰ]*", "", w0)):
                        continue
                except EngineError:
                    pass
            if i == 0:                                                # governed from the line above — out of frame
                continue
            if i == 1 and s.joiner(s.words[0]) and len(s.words[0].seg) == 1:
                continue
            if in_chain is None:
                in_chain = s.idafa().in_chain
            cw = core(r.w)
            if (r.cell or (t("ت$", cw) and r.lemma and t("َ$", nfc(r.lemma))) or t("^[وف]?(بن|ابن)$", cw) or t("^[وف]?[بكل]قول", cw)
                    or (t("(ين|ان)$", cw) and (r.construct or len(cw) >= 5))):
                continue
            governed = bool(r.after_jarr or i in in_chain)
            r_joined = len(r.seg) > 1 and t("^[وف]$", bare(r.seg[0]))
            asyndetic = t("ٍ$", w) and not t("^ال", core(w)) and not r_joined
            if (not governed and 1 <= i <= 2 and t("ٍ$", w) and not t("^ال", core(w))
                    and all(s.joiner(p) or t("^[وف]?لا$", core(p.w)) for p in s.words[:i])):
                governed = True                                       # وَلَا مُصَوَّرٍ opening a sentence
            j, steps = i - 1, 0
            while j >= 0 and steps < 6 and not governed:
                p = s.words[j]
                if p.pk == "jarr" or core(p.w) in s.ZARF:
                    governed = True
                    break
                if s.joiner(p) or self._fused_pron(p) or p.pk == "tafsir":
                    j, steps = j - 1, steps + 1
                    continue
                if not p.is_noun:
                    if p.is_verb and (r_joined or asyndetic):
                        j, steps = j - 1, steps + 1
                        continue
                    if p.is_particle and t("^(ma|man|mawsul|shart|shart-jazim|zarf-idh)$", p.pk) and (r_joined or asyndetic):
                        j, steps = j - 1, steps + 1
                        continue
                    break
                if p.after_jarr or s.fused(p) or j in in_chain or s.ck(j) == "jarr":
                    governed = True
                    break
                if p.pk:
                    j, steps = j - 1, steps + 1
                    continue
                if j == i - 1 and not t("[ًٌٍ]", nfc(p.w)) and not t("^ال", core(p.w)):   # a bare head the chain missed, directly before
                    governed = True
                    break
                if not OFF_INT372 and j == i - 1 and t("^(?:[وف]َ)?(?:بِ|لِ|كَ)[ء-ي]", nfc(p.w)) and t("ًى$", nfc(p.w)):   # (v372-INT) بِخُطًى سَرِيعَةٍ
                    governed = True
                    break
                j, steps = j - 1, steps + 1
            out.append(s.put("jarrAmil", i, governed, k, "governor", (S_AMIL, i)))
        return out

    @staticmethod
    def _fused_pron(p: Word) -> bool:
        return p.is_particle and len(p.seg) >= 2 and t("^(ني|نا|ه|ها|هم|هن|هما|ك|كم|كن|كما|ي)$", bare(p.seg[-1]))


class KanaKhabar(Check):
    """«خَبَرُ كَانَ وَأَخَوَاتِهَا مَنْصُوبٌ» — § 13 (كَانَ زَيْدٌ قَائِمٌ). Consults: the claim (twin); ``NasikhGate.read``, the lexicon (record)."""

    id = "kanaKhabar"
    seen_by = "a verb NasikhGate reads as a sister of kāna, before two plain nouns"

    def applies(self, s: Reading) -> bool:
        return s.n >= 3 and any(r.is_verb for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx, nx2 = s.at(i + 1), s.at(i + 2)
            if not (r.is_verb and _nasikh(s, i) and nx is not None and nx.is_noun and nx2 is not None and nx2.is_noun and not nx.after_jarr
                    and not nx2.after_jarr and not nx.pk and not nx2.pk and not s.fused(nx2)):
                continue
            ki, kk = s.ck(i + 1), s.ck(i + 2)
            def_ism = t("^ال", _B0(nx)) or nx.alam or bool(nx.enc) or _propn(s, nx)
            if ki == "raf" and def_ism and t("[ٌ]$", _F(nx2)) and s.at(i + 3) is None and i == 0:
                out.append(s.put("kanaKhabar", i + 2, False, kk, "nasb", (S_B16, i, B_KHABAR), by=i))
            elif ki == "raf" and def_ism and kk == "nasb":
                out.append(s.put("kanaKhabar", i + 2, True, kk, "nasb", (S_B16, i, B_KHABAR), by=i))
        return out


class Khamsa(Check):
    """«الْأَسْمَاءُ الْخَمْسَةُ تُعْرَبُ بِالْحُرُوفِ» — § 13 (بِأَبُوكَ؛ جَاءَ أَبَاكَ). Consults: ``Murib.doerSlot334`` (record)."""

    id = "khamsa"
    seen_by = "a plain noun whose letters are أبو / أخو / حمو or أبا / أخا / حما, with or without a pronoun and a jarr letter"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun and t("(اب|اخ|حم)[وا]", re.sub("[أإآ]", "ا", bare(r.w))) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            if not r.is_noun or r.pk:
                continue
            nx, pv = s.at(i + 1), s.at(i - 1)
            m = re.search("^([بلك])?(ابو|اخو|حمو|ابا|اخا|حما)(ك|ه|ها|هم|هما|كم|نا|ي)?$", re.sub("[أإآ]", "ا", _B0(r)))
            if not m:
                continue
            fr = _F(r)
            jp = bool(m.group(1)) and t("^(?:[وف]َ)?[بل]ِ|^(?:[وف]َ)?كَ", fr) and not t("^(?:[وف]َ)?[بلك][َُِ]?ا[َُِ]?ب[َُِ]?ا$", re.sub("[ًٌٍ]", "", fr))
            if (not t("[ًٌٍ]", fr) and (m.group(3) or (nx is not None and nx.is_noun))
                    and (jp or (not m.group(1) and pv is not None and pv.pk == "jarr"))):
                out.append(s.put("khamsa", i, False, "raf" if m.group(2).endswith("و") else "nasb", "jarr", (S_B16, i, B_KHAMSA)))
            elif (not m.group(1) and m.group(3) and m.group(2).endswith("ا") and i == 1 and s.n == 2 and s.words[0].is_verb
                  and s.engines.doer_slot(0, 1)):                      # جَاءَ أَبَاكَ: nothing else can be the doer
                out.append(s.put("khamsa", i, False, "nasb", "raf", (S_B16, i, B_KHAMSA)))
        return out


class MamnuJarr(Check):
    """«الْمَمْنُوعُ مِنَ الصَّرْفِ يُجَرُّ بِالْفَتْحَةِ» — § 13 (مَرَرْتُ بِأَحْمَدِ), unless annexed — or the rhyme of a verse.
    Consults: ``SignEngine.classify`` (twin; ``MamnuEngine.verdict`` from the record); ``fused`` → the lexicon (record)."""

    id = "mamnuJarr"
    seen_by = "a noun after a jarr letter (or fused to one) ending in a plain kasra, no article, no pronoun, no noun after it"

    def applies(self, s: Reading) -> bool:
        return any(r.is_noun and t("ِ$", _F(r)) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx = s.at(i + 1)
            fr = _F(r)
            if not (r.is_noun and (r.after_jarr or s.fused(r)) and t("ِ$", fr) and not t("^(?:[بلك]ِ)?ال", sub1("^[وف]َ", "", fr)) and not r.enc
                    and not (nx is not None and nx.is_noun) and not (s.versed and (i == s.n - 1 or "•" in r.punct))):
                continue
            try:
                # (v371-K) the fatḥa is this rule's supposition, not the writer's: SignEngine must not read it as the diptote's written sign
                c = s.engines.sign_class(sub1("ِ$", "َ", fr), {"pos": "propn" if r.alam else "noun", "kase": "jarr", "supposed371": True})
            except EngineError:
                c = None
            if c and c.cls == "mamnu" and (c.why == "afʿal" or r.alam) and not (i == s.n - 1 and s.n >= 6):
                out.append(s.put("mamnuJarr", i, False, "kasra", "fatha", (S_B16, i, B_MAMNU)))
        return out


class TamyizAdad(Check):
    """«تَمْيِيزُ الْعِشْرِينَ إِلَى التِّسْعِينَ مُفْرَدٌ مَنْصُوبٌ» — § 13 (عِشْرُونَ كِتَابٍ). Consults: the claim (twin)."""

    id = "tamyizAdad"
    seen_by = "a decade (عِشْرُونَ … تِسْعِينَ) right before a plain noun"

    def applies(self, s: Reading) -> bool:
        return any(t("(ون|ين)$", bare(r.w)) for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            nx = s.at(i + 1)
            if not (r.is_noun and t("^(عشر|ثلاث|اربع|أربع|خمس|ست|سبع|ثمان|تسع)(ون|ين)$", _B0(r)) and nx is not None and nx.is_noun
                    and not nx.pk and not nx.after_jarr):
                continue
            k = s.ck(i + 1)
            fn = _F(nx)
            if k == "jarr" and t("ٍ$", fn) and not t("^[وف]َ", fn) and not t("^ال", core(r.w)):
                out.append(s.put("tamyizAdad", i + 1, False, k, "nasb", (S_B16, i, B_TAMYIZ), by=i))
            elif k == "nasb" and t("ً", fn):
                out.append(s.put("tamyizAdad", i + 1, True, k, "nasb", (S_B16, i, B_TAMYIZ), by=i))
        return out


class MunadaMudaf(Check):
    """«الْمُنَادَى الْمُضَافُ مَنْصُوبٌ» — § 14 (يَا عَبْدُ اللهِ). Consults: the claim (twin); the lexicon (record)."""

    id = "munadaMudaf"
    seen_by = "a word of pk nida with two words after it"

    def applies(self, s: Reading) -> bool:
        return any(r.pk == "nida" for r in s.words)

    def check(self, s: Reading) -> List[Finding]:
        out: List[Finding] = []
        for i, r in enumerate(s.words):
            a, b = s.at(i + 1), s.at(i + 2)
            if r.pk != "nida" or a is None or b is None:
                continue
            w1, w2 = _F(a), _F(b)
            pn1 = a.alam or _propn(s, a)
            if (t("ُ$", w1) and not t("[ًٌٍ]", w1) and t("[ِ]$", w2) and not t("^ال", _B0(a)) and b.is_noun and not pn1
                    and s.ck(i + 2) == "jarr" and s.at(i + 3) is None):
                out.append(s.put("munadaMudaf", i + 1, False, "damma", "nasb", (S_NIDA_MUDAF, i)))
            elif t("َ$", w1) and not t("[ًٌٍ]", w1) and t("[ِ]$", w2) and b.is_noun:
                out.append(s.put("munadaMudaf", i + 1, True, "nasb", "nasb", (S_NIDA_MUDAF, i)))
        return out


# the ledger's own order (QawaidEngine.RULES); the audit's order is each line's ``order``
BASE_CHECKS: Tuple[type, ...] = (Jarr, MudafIlayh, Jazm, AfalKhamsa, NasbVerb, InnaIsm, KanaIsm, Fail, LaJins, Munada, Shart, AlTanwin, JarrAmil,
                                 KanaKhabar, MunadaMudaf, Maful, Khamsa, MamnuJarr, TamyizAdad, MudafHuruf)
