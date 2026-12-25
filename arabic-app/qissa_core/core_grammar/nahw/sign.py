"""The class of a word's iʿrāb sign — the naḥw twin under the case engine (v371-P, round 3): ``SignEngine.classify`` of prototype/reader.html.

``SignClassifier(mabni).classify(word, opt, mamnu)`` answers what the page's ``SignEngine.classify(word, opt)`` answers: the row of the
sign table a written word declines by (Shudhūr, the signs of iʿrāb; the Ājurrūmiyya, «bāb maʿrifat ʿalāmāt al-iʿrāb»):

* ``sahih``        the singular and broken plural that take tanwīn — ḍamma, fatḥa, kasra
* ``jamMuannath``  the sound feminine plural — the kasra stands in for the fatḥa
* ``mamnu``        the diptote — the fatḥa stands in for the kasra
* ``muthanna``     the dual and what is attached to it — alif / yāʾ
* ``jamMudhakkar`` the sound masculine plural and what is attached to it — wāw / yāʾ
* ``khamsa``       the five nouns in iḍāfa — wāw / alif / yāʾ
* ``maqsur`` / ``manqus`` / ``mudafYa``   the estimated vowels (taʿadhdhur, thiqal, ishtighāl)
* ``mudariSahih`` / ``mudariMutall`` / ``khamsaVerbs``   the muḍāriʿ: the vowel, the weak letter's deletion, the nūn
* ``mabni``        no sign — the case is a place

The answer is ``{cls, why, word, viaTag, mamnu}`` as the page returns it (``why`` the page's own English reason). The page reads one other
engine on the way, for the diptote by its causes: ``MamnuEngine.verdict(stem, {propn})``. (v380-OOP) Its twin answers it when the classifier
is built with one — ``SignClassifier(mabni, diptotes=MamnuEngine(lexicon, vouch))``, nahw/mamnu380.py — and no record is read; without one the
page's recorded answers are read from ``mamnu``, keyed ``"<stem>|<propn>"`` (true / false / u).

The check «v371-P — the case engine's twins agree» (tools/case_agree.py) classifies every token of the shelf with the options
``SignEngine.audit`` builds (pos, lex, lemma, plural, cell, the authored kase, the corpus tags, the next word, the rhyme).
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Callable, Dict, FrozenSet, Mapping, Optional

from .case import strip_ar

_AR = "ء-ي"
TANWIN = re.compile("[ًٌٍ]")
MULHAQ_JAM = re.compile(
    "^(أجمعون|اجمعون|أجمعين|اجمعين|أكتعون|أكتعين|أولو|اولو|أولي|اولي|عشرون|عشرين|ثلاثون|ثلاثين|أربعون|اربعون|أربعين|اربعين|خمسون|خمسين"
    "|ستون|ستين|سبعون|سبعين|ثمانون|ثمانين|تسعون|تسعين|سنون|سنين|بنون|بنين|أهلون|اهلون|أهلين|اهلين|عالمون|عالمين|أرضون|ارضون|أرضين|ارضين|عليون|عليين)$")
MULHAQ_MUTH = re.compile("^(اثنان|اثنين|اثنتان|اثنتين|اثنا|اثني|اثنتا|اثنتي|كلا|كلتا)$")
BROKEN_IN2 = re.compile("[ء-ي][ًٌٍَُِْ]?[ء-ي][ًٌٍَُِْ]?ا[ء-ي]ِينَ$")   # فَعَالِيل-shaped broken plurals that end like a sound plural
_ALEF = str.maketrans("أإآ", "ااا")
_FLAT = str.maketrans("أإآى", "اااي")


def _s(x: Any) -> str:
    """JS ``String(x)`` for the values the options carry."""
    if x is None:
        return "null"
    if x is True:
        return "true"
    if x is False:
        return "false"
    return str(x)


def _t(rx: str, s: str) -> bool:
    return re.search(rx, s) is not None


def nfc(w: Any) -> str:
    s = unicodedata.normalize("NFC", _s(w) if w else "")
    return re.sub("[«»،.:!؟۝﴾﴿]", "", s).strip()


def bare(w: Any) -> str:
    return re.sub("[^" + _AR + "]", "", strip_ar(nfc(w)))


def has_al(f: str) -> bool:
    return _t("^(?:[وف]َ)?(?:[بكل][َِ]?)?[اٱ][ً-ٰ]*ل", f) or _t("^(?:[وف]َ)?لِل(?![َُِ])", f)


_ENC_V = re.compile("^(.+[َُِّْاوي])(هُمَا|هِمَا|كُمَا|هُمْ|هِمْ|هُنَّ|هِنَّ|كُمْ|كُنَّ|نَا|نِي|هَا|هُ|هِ|كَ|كِ)$")
_ENC_N = re.compile("^(.+[َُِّْاوي])(هُمَا|هِمَا|كُمَا|هُمْ|هِمْ|هُنَّ|هِنَّ|كُمْ|كُنَّ|نَا|هَا|هُ|هِ|كَ|كِ)$")


def strip_enc(f: str, verb: bool = False) -> str:
    m = (_ENC_V if verb else _ENC_N).match(f)
    return m.group(1) if m and len(bare(m.group(1))) >= 2 and (not has_al(f) or _t("[ِّ]ي$|[ُّ]و$", m.group(1))) else f


def strip_proclitic(f: str) -> str:
    f = f.replace("ٰ", "ا")
    f = re.sub("^(?:[وف]َ)?لِ(?=ل[َُِ])", "", f, count=1)
    f = re.sub("^(?:[وف]َ)?(?:[بك]ِ|كَ|لِ(?!ل))(?=.{3})", "", f, count=1)
    return re.sub("^لِل(?=[ء-ي])", "ال", f, count=1)


def verb_prefix(f: str) -> bool:
    b = re.sub("^[وفسل]", "", bare(f), count=1)
    return _t("^[يتنأآ]", b) and len(b) >= 3


def lex_stem(lex: Any) -> str:
    s = re.sub("-.*$", "", _s(lex or "").lower(), count=1)
    return re.sub("[^a-z]", "", s)


def lex_ends_a(lex: Any) -> bool:
    return lex_stem(lex).endswith("a")


def skel_ar(b: str) -> int:
    return len(re.sub("[اويىءأإؤئع]", "", re.sub("^ال", "", b, count=1)))


def skel_lat(l: str) -> int:
    l = re.sub("(sh|th|kh|dh|gh)", "x", l)
    l = re.sub("([a-z])\\1", "\\1", l)
    return len(re.sub("[aeiouyw]", "", l))


def tail_is_stem(b: str, lex: Any) -> bool:
    l = lex_stem(lex)
    return bool(l) and skel_ar(b) <= skel_lat(l)


def pl_stem(f: Any) -> int:
    b = re.sub("[ً-ْٰـ]", "", unicodedata.normalize("NFC", _s(f or "")))
    b = re.sub("^(?:[وف]?(?:بال|لل|كال|ال)|[وف])(?=..)", "", b, count=1)
    b = re.sub("(?:كم|هم|هما|هن|كما|كن|ها|نا|ه|ك)$", "", b, count=1)
    return len(re.sub("(?:ون|ين|و|ي)$", "", b, count=1))


class Opt:
    """The options object, read as the page reads it: a missing key is ``undefined`` (``None`` here), and ``undefined`` is kept apart from a
    stored ``null`` only where the page compares with ``=== undefined`` (``pos_undefined``)."""

    def __init__(self, d: Mapping[str, Any]) -> None:
        self.d = dict(d)

    def __getattr__(self, k: str) -> Any:
        return self.d.get(k)

    @property
    def pos_undefined(self) -> bool:
        return "pos" not in self.d

    @property
    def tense(self) -> str:
        c = self.d.get("cell")
        return _s((c or {}).get("tense") or "") if isinstance(c, dict) else ""

    def tagged(self, tag: str) -> bool:
        t = self.d.get("tags")
        return isinstance(t, list) and tag in t

    @property
    def next_pos(self) -> str:
        n = self.d.get("next")
        return _s((n or {}).get("pos") or "") if n else ""

    @property
    def next_w(self) -> str:
        n = self.d.get("next")
        return nfc((n or {}).get("w") or "") if n else ""

    def with_(self, **kw: Any) -> "Opt":
        d = dict(self.d)
        d.update(kw)
        return Opt(d)


def annexed_to(f: str, o: Opt) -> bool:
    """The next word makes this one a muḍāf (a proper name is never the muḍāf)."""
    nx = o.next
    if not nx or not nx.get("w"):
        return False
    if o.pos == "propn" or TANWIN.search(f) or has_al(f):
        return False
    nw = nfc(nx.get("w"))
    if _t("^[وف]َ", nw) or _t("^(ا?بْنِ?|بِنْتِ?)$", re.sub("[ً-ٰ]", lambda m: m.group(0) if m.group(0) == "ْ" else "", nw)):
        return False
    npos = _s(nx.get("pos") or "")
    if not _t("^(noun|propn|adj)$", npos):
        return False
    if npos == "propn":
        return True
    nb = strip_enc(nw)
    if _t("ِ$|ِينَ$|َيْنِ$", nb) and not TANWIN.search(nb):
        return True
    if has_al(nw) and _t("ى$|ا$", nw):
        return True
    if _t("ٍّ?$", nw) and _t("ِ$|[َّ]يْ$|[َّ]ا$|[ُِّ][وي]$", f):
        return True
    return False


def _lemma_bare(o: Opt) -> str:
    return re.sub("[^" + _AR + "]", "", bare(nfc(_s(o.lemma)))) if o.lemma else ""


def joined_alif361(f0: str, f1: str, o: Opt) -> Optional[str]:
    """(v361-N) a final alif that is a joined pronoun's or «مَا»'s, not the lexeme's: the class, or None."""
    cands = set()
    for x in (f0, f1, strip_proclitic(f0), strip_proclitic(f1)):
        bx = bare(x)
        cands.add(re.sub("^ال", "", bx, count=1))
        cands.add(re.sub("^ال", "", re.sub("^[وف](?=ال)", "", bx, count=1), count=1))
    if any(_t("^(بين|بعد|قبل|عند|حين|ريث|مثل)ما$", g) for g in cands):
        return "sahih"
    l0 = re.sub("^ال", "", _lemma_bare(o), count=1) if o.lemma else ""
    if not l0 or _t("[اىأإآ]$", l0):
        return None
    forms = [l0] + ([l0[:-1] + "ت"] if l0.endswith("ة") else [])
    for g in cands:
        for s in ("هما", "كما", "ها", "نا"):
            if len(g) > len(s) + 1 and g.endswith(s) and g[:-len(s)] in forms:
                return "manqus" if l0.endswith("ي") and "ِي" in nfc(_s(o.lemma)) else "sahih"
    return None


def owns_tail(f1: str, o: Opt) -> bool:
    """(wave 157) the lexeme (or its plural) ends in the letter the clitic-stripper took."""
    lemma = bare(nfc(_s(o.lemma))) if o.lemma else ""
    plural = bare(nfc(_s(o.plural))) if o.plural else ""
    if not lemma and not plural:
        return False
    host = re.sub("^ال", "", bare(strip_proclitic(f1)), count=1)
    strip = strip_enc(strip_proclitic(f1), False)
    hb = re.sub("^ال", "", bare(strip), count=1)
    forms = []
    for L in (lemma, plural):
        if not L:
            continue
        l = re.sub("^ال", "", L, count=1)
        forms.append(l)
        if l.endswith("ة"):
            forms.append(l[:-1] + "ت")
        if l.endswith("ى"):
            forms.append(l[:-1] + "ا")
    src = o.plural or o.lemma
    manqus = any(L and _t("ٍ$", re.sub("[^ء-ٍ]", "", nfc(_s(src)))) for L in (lemma, plural))
    if host in forms:
        return True
    if any(x == hb + "ي" or (manqus and (x == hb or x + "ي" == hb)) for x in forms):
        return True
    if _t("[وياى]$", hb) and not _t("ّ[ًٌٍَُِ]?$", strip) and any(_t("[وياى]$", x) and x == hb for x in forms):
        return True
    return False


Result = Dict[str, Any]


class SignClassifier:
    """The page's ``SignEngine.classify``: the lexicon's letter-signs first (``fix345``), then the written word."""

    def __init__(self, mabni: FrozenSet[str], off_int372: bool = False, diptotes: Optional[Any] = None) -> None:
        self.mabni = mabni
        self.diptotes = diptotes       # (v380-OOP) mamnu380.MamnuEngine: asked instead of the record
        self.off_int372 = off_int372   # the page's SignEngine.offInt372

    @staticmethod
    def _R(f0: str) -> Callable[..., Result]:
        return lambda cls, why="", via_tag=False, mamnu=False: {"cls": cls, "why": why or "", "word": f0, "viaTag": bool(via_tag), "mamnu": bool(mamnu)}

    def _barred(self, stem: str, propn: Optional[bool], record: Mapping[str, Any]) -> Optional[Any]:
        """``MamnuEngine.verdict(stem, propn is None ? {} : {propn})``: the twin's :class:`~.mamnu380.Verdict`, or the page's recorded answer."""
        if self.diptotes is not None:
            return self.diptotes.verdict(stem, propn=propn)
        v = record.get(stem + "|" + ("u" if propn is None else "true" if propn else "false"))
        return v if isinstance(v, Mapping) else None

    # ── (v345-R) the letter-signs read from the lexicon before the surface (Shudhūr src l. 34, 39 / 41, 43, 48, 54, 30)
    def fix345(self, f0: str, f1: str, f: str, enc: bool, o: Opt, is_verb: bool, R) -> Optional[Result]:
        lemma = bare(nfc(_s(o.lemma))) if o.lemma else ""
        L, b1, b = lemma.translate(_ALEF), bare(f1), bare(f)
        k, t = _s(o.kase or ""), o.tense
        sub = _t("^(majzum|mansub|majzum2)$", t) or _t("^(jazm|nasb)$", k)
        if is_verb:
            if _t("[َ][وي][ُِ]نَّ$", f1):
                return R("khamsaVerbs", "five verbs (a weak-final verb before the nūn of emphasis)", True)
            if not sub:
                return None
            if o.rhyme and _t("[ُِ][وي]نَا$", f1) and L.endswith("ن"):
                return R("mudariSahih", "the rhyme's alif (al-iṭlāq), not the dual's")
            if enc and _t("[ىا]$", L) and _t("[^ي]َا$", f):
                return R("mudariMutall", "a maqṣūr verb before a pronoun")
            if _t("[ُ]ّ?وا$|ّوا$", f1) and "ّ" in f1:
                return R("khamsaVerbs", "five verbs")
            if _t("[^ْ][وي]َا$", f1) and _t("[وىاي]$", L) and not o.rhyme:
                return R("khamsaVerbs", "five verbs (the dual of a weak-final verb)")
            if _t("ِّ?ي$", f1) and o.tagged("afal-khamsa"):   # (v371-G) تَرُدِّي: NFC writes the kasra before the shadda
                return R("khamsaVerbs", "five verbs (the 2fs of a weak-final verb)", True)
            if _t("ُّ?و(?:كُمُ?|كُمْ|هُمُ?|هُمْ|نِي|نَا|هُ|هَا|كَ|كِ)$", f1):
                return R("khamsaVerbs", "five verbs (the plural's wāw before an object pronoun)")
            return None
        pos = _s(o.pos) if o.pos else ""
        if not _t("^(noun|propn|adj|adv|prep|part|pron)$", pos or "noun"):
            return None
        nx = o.next_w
        if _t("^(part|prep)$", pos) and _t("^[وت]َ?اللّ?ٰ?ه", f0) and k == "jarr":
            return R("sahih", "the Name after the oath's letter")
        if pos == "part" and o.tagged("maful-fih") and k:
            return R("sahih", "a ẓarf in naṣb")
        g = bare(strip_proclitic(f)).translate(_ALEF)
        if _t("^(اي|ايت|اية)(كم|هم|هما|ها|ه|كما|نا)?$", g) and "ّ" in f and k:
            return R("sahih", "ayy declines")
        if _t("^(ايما|سيما)$", bare(strip_proclitic(f0)).translate(_ALEF)):
            return R("sahih", "ayy / siyy + mā")

        def dual345() -> Optional[Result]:
            if not L or _t("[اىوي]$", L):
                return None
            S = re.sub("ة$", "ت", L, count=1)
            if ((b1 == S + "ا" and f1.endswith("َا") and (annexed_to(f1, o) or (o.next and _t("^(noun|propn|adj)$", o.next_pos))))
                    or (b1 == S + "اي" and f1.endswith("َايَ"))):
                return R("muthanna", "dual (by the lemma), its nūn dropped in annexation")
            if b1 == S + "ي" and _t("َي[َّ]{2}$", f1) and pos != "verb":
                return R("muthanna", "dual annexed to the speaker's yāʾ (by the lemma)")
            m = re.match("^(.*َيْ)(هِ|هِمَا|هِمْ|هُمْ|هُمَا|هَا|كَ|كِ|كُمْ|كُمَا|نَا|هِنَّ)$", f1)
            if m and bare(m.group(1)) == S + "ي":
                return R("muthanna", "dual (by the lemma) before a pronoun")
            return None

        if pos == "part" and k and o.lemma and not _t("[ًٌٍَُِْ]", _s(o.lemma)[-1:]) and dual345():
            return dual345()
        if _t("^(part|prep|pron)$", pos):
            return None
        if (_t("^(اب|اخ|حم|هن)$", L) and not TANWIN.search(f) and len(b) >= 2 and _t(re.escape(L[-1:]) + "[اوي]$", b)
                and (enc or (k == "jarr" and f.endswith("ِي") and o.next and _t("^(noun|propn)$", o.next_pos) and not has_al(nx)))):
            return R("khamsa", "five nouns (by the lemma)")
        # (v371-G) فَم without its mīm, annexed (a pronoun or a following noun; not the speaker's yāʾ) — Shudhūr l. 34; the tag is no longer required
        if L == "فم" and _t("^(في|فو|فا)$", b) and (o.tagged("five-nouns") or ((enc or annexed_to(f, o)) and not f1.endswith("يَّ"))):
            return R("khamsa", "five nouns (فَم without its mīm)", o.tagged("five-nouns"))
        if L.endswith("ى") and (enc or annexed_to(f, o)) and _t("[ىا]$", b):
            return R("maqsur", "maqṣūr (by the lemma)", False, o.tagged("mamnu-min-sarf") and not has_al(f))
        if o.tagged("mamnu-min-sarf") and o.tagged("ism-maqsur-manqus") and f.endswith("ٍ"):
            return R("mamnu", "manqūṣ diptote (tagged)", True)
        if o.tagged("mamnu-min-sarf") and pos == "propn" and _t("[ِ]ينَا$|[ُ]ونَا$", f1):
            return R("mamnu", "diptote (tagged) at the rhyme", True)
        d = dual345()
        if d:
            return d
        if L.startswith("اثن") and _t("^(اثنا|اثني|اثنتا|اثنتي)$", re.sub("^[وف]", "", b1, count=1)):
            return R("muthanna", "attached to the dual")
        return None

    def classify(self, word: Any, opt: Optional[Mapping[str, Any]] = None, mamnu: Optional[Mapping[str, Any]] = None) -> Optional[Result]:
        o = opt if isinstance(opt, Opt) else Opt(opt or {})
        mv = mamnu or {}
        f0 = nfc(word)
        if not f0:
            return None
        pos = _s(o.pos) if o.pos else ""
        is_verb0 = pos == "verb" or (o.pos_undefined and o.verb is True)
        # (v489) «فَاهُ» is فَم without its mīm (its fāʾ joins nothing); «لَبَّيْكَ» and its three fellows are attached to the dual (Ibn ʿAqīl, the chapter of annexation)
        fam = bool(_t("^فَا(هُ|هَا|هُمْ|هُمَا|هُنَّ|كَ|كِ|نَا)$", f0)) and bool(_t("^(فم|في|فو|فا)$", bare(nfc(_s(o.lemma)))))
        if not is_verb0 and _t("^(?:[وف]َ)?(لَبَّ|سَعْدَ|حَنَانَ|دَوَالَ)يْ(كَ|كِ|كُمْ|كُمَا|كُنَّ)$", f0):
            return {"cls": "muthanna", "why": "attached to the dual", "word": f0, "viaTag": False, "mamnu": False}
        f1 = f0 if fam else re.sub("^[وف]َ(?=.{3})", "", f0, count=1)
        f = strip_enc(f1, is_verb0)
        enc = f != f1
        if enc and has_al(f1) and lex_stem(o.lex).endswith("h"):
            f, enc = f1, False
        if enc and not is_verb0 and o.al363:
            f, enc = f1, False
        own_tail = False
        if enc and not is_verb0 and owns_tail(f1, o):
            f, enc, own_tail = f1, False, True
        b = bare(f)
        flat = b.translate(_FLAT)
        R = self._R(f0)
        is_verb = is_verb0
        sp0 = strip_proclitic(f0)
        if (pos in ("prep", "part") and _t("^(?:[وف]َ)?(?:[بكل]ِ|كَ)", f0)
                and (len(bare(f0)) >= 5 or (len(bare(sp0)) >= 3 and _t("[ًٌٍَُِ]$|ًا$|ًى$|ِّ?ي$", f0))
                     or (sp0 != f0 and len(bare(sp0)) >= 2 and _t("[ًٌٍَُِ]ّ?$|ِّ?ي$", f0)))):
            return self.classify(sp0, o.with_(pos="noun", al363=has_al(f0) or _t("^(?:[وف]َ)?لِلِا", f0), fused371=True), mv)
        x = self.fix345(f0, f1, f, enc, o, is_verb0, R)
        if x:
            return x
        if pos in ("part", "prep", "conj"):
            return R("mabni", "harf")
        if _t("^(حين|يوم|وقت|ساعة|عام)(ذاك|ذلك)$", bare(f1)):
            return R("sahih", "a ẓarf annexed to the demonstrative ذَاكَ")
        if _t("^(هذان|هذين|هاتان|هاتين|اللذان|اللذين|اللتان|اللتين|ذان|ذين|تان|تين)$", b) and not _t("[ًٌٍ]", f):   # (v489) «تِينٍ» is figs
            return R("muthanna", "dual demonstrative / relative")
        bsp = bare(strip_proclitic(f))
        if _t("^(أي|اي)$", bsp) and "ّ" in f:
            return R("sahih", "ayy declines")
        if _t("^(أيا|ايا)$", bsp) and _t("يًّا$|يًّ$|ًّا$", f):
            return R("sahih", "ayy declines — its tanwīn shows it (the built أَيُّ takes none; Shudhūr 33:s3 «وَأَيًّا»)")
        if pos == "pron" or ((flat in self.mabni or b in self.mabni) and not _t("[\u064b-\u064d]|^(?:[وف]\u064e)?ق\u0650ط", f0)
                             and not (_t("^(noun|propn)$", pos) and _t("^(?:[وف]َ)?هَ[ء-ي]", f0) and _t("^(هم|هن)$", b))):
            return R("mabni", "mabni")
        kase = _s(o.kase or "")
        lem_b = _lemma_bare(o)
        if is_verb:
            t = o.tense
            if _t("mazi|amr", t) or (not t and not _t("^[يتنأآ]", re.sub("^[وفسل](?=..)", "", bare(f1), count=1))):
                return R("mabni", "mazi / amr")
            sub = _t("^(majzum|mansub|majzum2)$", t) or _t("^(jazm|nasb)$", kase)
            if enc and o.tagged("naqis-verbs") and _t("َا$|ِي$|ُو$", f) and not _t("[ُّ]و$", f):
                return R("mudariMutall", "weak-final before a pronoun", True)
            if not enc and _t("ُو$|ِي$|َا$", f) and o.lemma and _t("[وىاي]$", lem_b) and not f.endswith("ُوا"):
                return R("mudariMutall", "weak-final: the lemma ends in a weak letter")
            if ((_t("[ُّ]ونَ$|[َّ]انِ$|[ِّ]ينَ$|َّ?وْنَ$|َّ?يْنَ$", f) and not sub)
                    or (_t("ُوا$|َا$|ِّ?ي$|َّ?وْا$|َوُا$|[ُّ]و$", f) and sub)):   # (v371-G) تَرُدِّيهِ: the shadda NFC sets after the kasra
                return R("khamsaVerbs", "five verbs")
            if (_t("[ُّ]ونَنِي?$|[ُّ]ونِي$|[ِّ]ينَنِي?$|[َّ]انِنِي?$", f1)
                    or (o.tagged("afal-khamsa") and _t("(ونَ|ينَ|انِ|ُنَّ|ِنَّ|انِّ|ونِ|ينِ)", f1))):
                return R("khamsaVerbs", "five verbs (nūn al-wiqāya / nūn al-tawkīd)", True)
            if ((_t("[وياى]$", b) and not _t("ُوا$", f))
                    or (o.lex and _t("[وىي]$", re.sub("[^" + _AR + "]", "", _s(o.lex))) and sub)):
                return R("mudariMutall", "weak-final")
            if _t("^(jazm|nasb)$", kase) and o.tagged("naqis-verbs"):
                return R("mudariMutall", "weak-final (nāqiṣ) under jazm", True)
            if kase == "jazm" and _t("[َُِ]$", f) and not _t("ّ[َُِ]$", f) and o.lemma and _t("[ىاوي]$", lem_b):
                return R("mudariMutall", "weak-final: the lemma ends in a weak letter")
            if (kase == "jazm" and _t("[َُِ]$", f) and not _t("ّ[َُِ]$", f)
                    and not (f.endswith("ِ") and o.next and _t("^(?:[وف]َ)?[اٱ]", o.next_w))
                    and not (len(lem_b) >= 2 and not _t("[ىاوي]$", lem_b))):
                return R("mudariMutall", "weak-final: jazm left a short vowel")
            return R("mudariSahih", "sound mudari")
        if pos and pos not in ("noun", "propn", "adj", "adv"):
            return R("mabni", pos)
        nounish = not pos or pos in ("noun", "propn", "adj", "adv")
        tanwin = bool(TANWIN.search(f))
        al = has_al(f)
        annexed = annexed_to(f, o)
        g = strip_proclitic(f)
        gb = bare(g)
        gflat = gb.translate(_FLAT)
        taksir, mamnu_tag, propn = o.tagged("jam-taksir"), o.tagged("mamnu-min-sarf"), pos == "propn"

        def any_(rx: str) -> bool:
            return _t(rx, flat) or _t(rx, gflat)

        gb_no_al = re.sub("^ال", "", gb, count=1)
        nxw = o.next_w
        if (_t("^(ابا|أبا|اخا|أخا|حما)$", bare(strip_proclitic(f))) and not TANWIN.search(f)
                and _t("^لَ?[َُِ]?(هُ|هَا|هُمْ|كَ|كِ|كُمْ|نَا|ي)$|^لَ(هُ|هَا|كَ)", nxw)):
            return R("khamsa", "the five nouns: «lā abā lahu», annexed across the lām")
        if (_t("[ء-ي]َيْ?ِ?$", f) and not TANWIN.search(f) and not _t("^(?:[وف]َ)?(?:[بلك]ِ)?ال", f) and len(bare(f)) >= 4
                and o.next and _t("^(noun|propn|pron|part)$", o.next_pos or "noun") and "ّ" not in f[-3:]):
            return R("muthanna", "a dual annexed: its nūn dropped, the yāʾ after a fatḥa")
        # (v372-INT) the yāʾ-form before a word whose written ending is a fatḥa or a ḍamma: no muḍāf ilayh (a muḍāf ilayh is in jarr) —
        # «قُتِلَ أَخِي يَوْمَ الْيَمَامَةِ», «يَا أَخِي كَيْفَ أَنْتَ»: the speaker's yāʾ (the page's SignEngine.classify, yaNotJarr372)
        # (v491 gate) «قَرَأَ أَخِي الْكِتَابَ»: a noun with the article and a written fatḥa (not the plural's ـِينَ), any noun with a written ḍamma: no jarr
        nx491 = re.sub("[«»\"،؛.:!؟]", "", nfc(nxw or "")).replace("ّ", "")
        ya_not_jarr = (not self.off_int372 and any_("^(ابي|اخي|حمي)$") and bool(o.next)   # before a ẓarf or a question word (never a name: أَبِي حَنِيفَةَ)
                       and _t("[َُ]$", nx491)
                       and (nx491.endswith("ُ") or (has_al(nxw) and not nx491.endswith("ِينَ"))
                            or _t("^(يوم|ليلة|ساعة|حين|وقت|عام|شهر|غداة|عشية|صباح|مساء|كيف|اين|متى|انى)$", bare(nxw or "").translate(_ALEF))))
        annexed5 = annexed or bool(not ya_not_jarr and o.next and _t("^(noun|propn)$", o.next_pos) and not _t("^[وف]َ", nxw)
                                   and (propn or (not TANWIN.search(nxw) and not has_al(nxw))))
        annex363 = bool(not ya_not_jarr and o.next and o.next_pos == "noun" and not _t("^[وف]َ", nxw) and has_al(nxw) and not TANWIN.search(nxw))
        if any_("^(ابي|اخي|حمي)$") and not enc and not annexed5 and not annex363 and not tanwin:
            return R("mudafYa", "five nouns annexed to the speaker's ya")
        if (any_("^(ابو|اخو|حمو|ذو|ابا|اخا|حما|ذا|ابي|اخي|حمي|ذي)$") and not tanwin
                and (enc or any_("^(ذو|ذا|ذي)$") or annexed5 or annex363 or not o.next)):
            return R("khamsa", "five nouns")
        if any_("^(كلا|كلي|كلتا|كلتي)$") and not _t("[أإ]", gb) and not (o.lemma and not _t("^(كلا|كلتا)$", lem_b)):
            return R("muthanna", "kilā with a pronoun: dual signs") if enc else R("maqsur", "kilā before a noun: estimated on the alif")
        if (enc or annexed) and _t("[ىا]$", b) and (lex_ends_a(o.lex) or o.tagged("ism-maqsur-manqus")):
            return R("maqsur", "maqṣūr with a pronoun" if enc else "maqṣūr annexed", False, propn or mamnu_tag)
        if (o.tagged("jam-mudhakkar-salim") and (_t("[ُّ]ونَ$|[ِّ]ينَ$|[ُّ]و$|[ِّ]ي$", f) or _t("[ُّ]ونْ$|[ِّ]ينْ$|[ُّ]ونَا$|[ِّ]ينَا$|ِيَّ$", f1))
                and (not propn or not mamnu_tag) and pl_stem(f) >= 2):
            return R("jamMudhakkar", "sound masculine plural (tagged)", True)
        if (o.tagged("al-muthanna")
                and (_t("[َّ]انِ$|[َّ]يْنِ$|[َّ]يْ$|[َّ]ا$|[َّ]يِ$", f) or _t("َيْ(?:هِ|هِمَا|هِمْ|هَا|كَ|كِ|كُمْ|كُمَا|نَا|هُمَا|هُمْ)$|َايَ$", f1))
                and (not propn or not mamnu_tag) and not (o.lemma and _t("[ىا]$|ًّى$", nfc(_s(o.lemma))))):
            return R("muthanna", "dual (tagged)", True)
        if (enc or annexed) and _t("[ِّ]ي$", f) and not _t("ِيّ$", f) and (lex_stem(o.lex).endswith("i") or o.tagged("ism-maqsur-manqus")):
            return R("manqus", "manqūṣ with a pronoun" if enc else "manqūṣ annexed")
        if o.fused371 and enc and f.endswith("َا") and not al:   # (v489) «بِعَصَاهُ»
            return R("maqsur", "maqṣūr with a pronoun: behind a jarr letter a dual would show its yāʾ")
        dual_full = _t("[َّ]انِ$|[َّ]يْنِ$", f)
        dual_trunc = (not own_tail and (nounish or not _t("^[يتنأ]", b))
                      and (_t("[َّ]يْ$", f) or (f1.endswith("َيَّ") and not al and o.tagged("al-muthanna"))
                           or (_t("[َّ]ا$|[َّ]يِ$", f) and (enc or annexed) and not (enc and (al or o.al363)))))
        if MULHAQ_MUTH.search(gb_no_al) or MULHAQ_MUTH.search(re.sub("^[أإ]", "ا", gb_no_al, count=1)):
            return R("muthanna", "attached to the dual")
        not_dual = (_t("[َّ]انِ$", f) and _t("^(jarr|nasb)$", kase)) or _t("(?:^|لْ?)[ء-ي]ُ[ء-ي]َيْنِ$", f)
        if not taksir and not not_dual and ((dual_full and not tail_is_stem(gb, o.lex)) or dual_trunc):
            return R("muthanna", "dual" if dual_full else "dual, its nūn dropped in annexation")
        if f.endswith("ِيَّ") and _t("^(بني|اولي|اهلي|ذوي|عالمي)$", gflat):
            return R("jamMudhakkar", "attached to the sound plural, with the speaker's ya")
        if MULHAQ_JAM.search(gb_no_al) or (_t("^(اولو|اولي|اهلو|اهلي|بنو|بني|ذوو|ذوي|عالمو|عالمي)$", re.sub("^ال", "", gflat, count=1)) and (enc or annexed)):
            return R("jamMudhakkar", "attached to the sound plural")
        pl_full = _t("[ُّ]ونَ$|[ِّ]ينَ$|[ُّ]ونْ$|[ِّ]ينْ$", f) and (nounish or not verb_prefix(f)) and pl_stem(f) >= 2
        pl_trunc = (not own_tail and (nounish or not verb_prefix(f)) and not al and len(b) >= 4 and not _t("ِيّ", f)
                    and (_t("[ُّ]و$", f) or (_t("[ِّ]ي$", f) and (enc or (annexed and o.tagged("jam-mudhakkar-salim"))))))
        broken = taksir or bool(BROKEN_IN2.search(re.sub("^(?:[وف]َ)?(?:[بكل]ِ?)?[اٱ][ً-ٰ]*ل", "", g, count=1)))
        if (not broken and not propn and not mamnu_tag
                and ((pl_full and not tail_is_stem(gb, o.lex)) or (pl_trunc and not (o.lemma and bare(_s(o.lemma)) == gb)))):
            return R("jamMudhakkar", "sound masculine plural" if pl_full else "sound masculine plural, its nūn dropped")
        if (_t("[َّ]اتٌ$|[َّ]اتٍ$|[َّ]اتِ$|[َّ]اتُ$|[َّ]اتَ$", f) and len(b) >= 4 and not _t("^(ذات|ذوات)$", b)
                and not (f.endswith("اتَ") and tail_is_stem(gb, o.lex)) and not (f.endswith("اتَ") and kase == "nasb")):
            return R("jamMuannath", "sound feminine plural")
        if "ً" in f and _t("ا$|ى$", b) and not f.endswith("ًى"):
            return R("sahih", "tanwin seat")
        j = joined_alif361(f0, f1, o) if _t("(ما|ها|نا)$", b) else None
        if j:
            return R(j, "manqūṣ: the final alif is a joined pronoun's (v361-N)" if j == "manqus"
                     else "the final alif is a joined pronoun's or «مَا»'s, not the lexeme's (v361-N)")
        if _t("[ىا]$", b) and len(b) > 2 and not _t("^(هذا|ذا|ما|لا|إذا|اذا|إلا|الا)$", b):
            return R("maqsur", "weak alif", False, not al and not annexed and not tanwin and (propn or mamnu_tag))
        if f.endswith("ًى"):
            return R("maqsur", "weak alif")
        if al and f.endswith("ِي") and not _t("ِيّ$", f) and len(b) > 4:
            return R("manqus", "manqus with al")
        if f.endswith("ٍ") and isinstance(o.manqusHint, str) and "المحذوفة" in o.manqusHint:
            return R("manqus", "manqus indefinite")
        if _t("[َّ]اتِي$", f) and not al and len(b) >= 5:
            return R("jamMuannath", "sound feminine plural with the speaker's ya")
        if f.endswith("ِي") and not al and not _t("ِيّ$", f) and len(b) >= 4:
            return R("mudafYa", "speaker's ya")
        if f.endswith("ِيَ") and not al and len(b) >= 4:
            return R("mudafYa", "speaker's ya (nasb)")
        if not tanwin and not al and not enc:
            why = ""
            if (_t("^(آخر|أخر|اخر)$", gb) or (len(gb) == 4 and _t("^أَ[ء-ي]ْ[ء-ي]َ[ء-ي]", g))
                    or (len(gb) == 3 and _t("^أَ[ء-ي]َ[ء-ي]ّ", g))):
                why = "afʿal"
            elif mamnu_tag:
                why = "diptote (tagged)"
            else:
                # (v371-G) behind a fused jarr letter the page asks MamnuEngine with no pos («u»: the lexicon decides whether it is a name)
                v = self._barred(g, None if o.fused371 else propn, mv)
                if v is not None and v.get("sure") and v.get("barred") and not v.get("mabni"):
                    why = "diptote: " + "+".join(_s(c) for c in (v.get("causes") or []))
                # (v371-G) a name certainly in jarr wearing the fatḥa, free of al / tanwīn / a pronoun / an annexation: the diptote's own sign (Shudhūr l. 30)
                # (v371-K) … the WRITTEN fatḥa: a question marked ``supposed371`` (QawaidEngine's mamnuJarr asks «were this kasra a fatḥa?») carries none
                elif ((propn or (o.fused371 and v is not None and v.get("propn"))) and f.replace("ّ", "").endswith("َ") and not annexed
                      and not o.supposed371 and (kase == "jarr" or (o.fused371 and not kase))):
                    why = "diptote: a name in jarr wearing the fatḥa"
            annexed_dip = ((annexed and not f.replace("ّ", "").endswith("َ")) or (own_tail and f.endswith("ِ"))
                           or (f.endswith("ِ") and (kase == "jarr" or not kase) and (bool(o.next) or bool(o.rhyme))))
            if why:
                return R("sahih", why + " — annexed, so fully declined") if annexed_dip else R("mamnu", why, why == "diptote (tagged)")
        return R("sahih", "sound")


__all__ = ["SignClassifier", "Opt", "annexed_to", "bare", "has_al", "nfc", "strip_enc", "strip_proclitic"]
