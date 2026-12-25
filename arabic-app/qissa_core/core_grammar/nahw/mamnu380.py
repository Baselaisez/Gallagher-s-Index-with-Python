"""The diptote by its causes — ``MamnuEngine.verdict`` of prototype/reader.html (v380-OOP).

«وإنما يمنع الاسم من الصرف إذا وجد فيه علتان من علل تسع أو واحدة منها تقوم مقام العلتين» (Ibn ʿAqīl 3:321; al-Kāfiya p. 12 «ما فيه علتان من تسع، أو واحدة منها
تقوم مقامهما»). The page counts the causes on the word as written, asks the shelf's lexicon what its letters cannot show (is it a name, an
adjective, whose plural), and says whether the word is barred, by what, and what gives the kasra back. Here each part is an object:

* :class:`Cause`     one of the nine, and the alif of femininity beside them (:data:`CAUSES`): its three names, whether it stands for two, its source
* :class:`Exit`      what lifts the bar or gives the kasra back (:data:`EXITS`): ال, the iḍāfa, رُبَّ, the tanwīn, the tāʾ of صَيَاقِلَة, نُوح's quiet
                     middle, سِيبَوَيْهِ's built ending
* :class:`Rule`      one road to a finding: what the word must look like and which causes it then holds (:data:`ALONE`, :data:`NAMES`, :data:`DISMISSED`,
                     :data:`ADJECTIVES` — in the page's order; of the names' and the adjectives' rules the first that finds answers)
* :class:`Noun`      the word as the rules read it (its letters, its skeleton, its entry in the lexicon)
* :class:`Verdict`   the answer: ``causes``, ``barred``, ``sure``, ``exit``, ``jarr`` (the sign in jarr: «fatha» / «kasra»), ``rules`` (the rules
                     that found it, each with its :class:`Source`), ``lifts`` (what would give the kasra back), ``explain(lang)``

``MamnuEngine(lexicon, vouch).verdict(word, propn=…, pos=…, root=…, mudaf=…, rubba=…, wasf=…)``: ``lexicon`` is the noun lexicon's twin; the plural and
the adjective are read by :mod:`~.jam380` and :mod:`~.sifa380`. One question is still asked outside: ``vouch(word)`` — «do the paradigms know this
word as a verb's cell?» (``MamnuEngine.verbVouch``, RootFinder.fromCorpus), only for a name on يَفْعُل / تَفْعِل with no root in the lexicon.
:class:`~.vouch380.VerbVouch` puts it to the verb index's twin.

The twin answers as the page does also where the page errs; those places are listed with the books' rule in research/mamnu-faults-v380.json.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import cached_property
from typing import Any, Callable, Dict, FrozenSet, List, Mapping, Optional, Sequence, Tuple

from .jam380 import MuntahaReader, lemma_letters
from .noun_lexicon import NounHit, NounLexicon
from .sifa380 import DerivedShape
from .text import JS_WS, fold_alef, js_str, letters, nfc, trim

_L = "[ء-ي]"
_M = "[ً-ٰ]"


def _t(rx: str, s: str) -> bool:
    return re.search(rx.replace("$", "\\Z"), s) is not None        # JavaScript's $ is the very end, Python's stands before a last line break too


# ---- the books ----------------------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Source:
    """A line of a book, as printed. ``file``: its text in research/sources (the tests find ``words`` there)."""

    book: str
    place: str
    words: str
    file: str

    def __str__(self) -> str:
        return f"{self.book} {self.place} «{self.words}»"


def _aqil(place: str, words: str) -> Source:
    return Source("Sharḥ Ibn ʿAqīl", place, words, "sharh-ibn-aqil-src.txt")


def _kafiya(place: str, words: str) -> Source:
    return Source("al-Kāfiya", place, words, "al-kafiya-matn-shamela-src.txt")


def _izhar(place: str, words: str) -> Source:
    return Source("Iẓhār al-Asrār", place, words, "izhar-al-asrar-matn-lithograph.txt")


# ---- the causes ---------------------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Cause:
    key: str
    ar: str
    en: str
    tr: str
    alone: bool        # one cause standing for two
    source: Source


CAUSES: Mapping[str, Cause] = {c.key: c for c in (
    Cause("alamiyya", "الْعَلَمِيَّةُ", "a proper name", "alemiyet", False,
          _aqil("3:338", "العلمية تمنع الصرف مع التركيب ومع زيادة الألف والنون ومع التأنيث ومع العجمة ومع وزن الفعل")),
    Cause("tanith", "التَّأْنِيثُ", "femininity — by meaning or by the tāʾ", "müenneslik — mânen yahut lafzen", False,
          _aqil("3:331", "فإن كان العلم مؤنثا بالهاء امتنع من الصرف مطلقا")),
    Cause("wasfiyya", "الْوَصْفِيَّةُ", "an adjective", "vasfiyet", False,
          _aqil("3:326", "الصفة تمنع مع الألف والنون الزائدتين ومع وزن الفعل ومع العدل")),
    Cause("waznFil", "وَزْنُ الْفِعْلِ", "the pattern of a verb", "fiil vezni", False,
          _aqil("3:333", "إذا كان علما وهو على وزن يخص الفعل أو يغلب فيه")),
    Cause("adl", "الْعَدْلُ", "deviation from the base pattern", "adl", False,
          _kafiya("p. 12", "خروجه عن صيغته الأصليّة")),
    Cause("muntaha", "صِيغَةُ مُنْتَهَى الْجُمُوعِ", "the ultimate-plural pattern — one cause standing for two",
          "münteha'l-cümû vezni — tek başına iki sebep yerine", True,
          _aqil("3:327", "كل جمع بعد ألف تكسيره حرفان أو ثلاثة أوسطها ساكن نحو مساجد ومصابيح")),
    Cause("tarkib", "التَّرْكِيبُ الْمَزْجِيُّ", "a fused compound", "mezcî terkib", False,
          _aqil("3:329", "مما يمنع صرف الاسم العلمية والتركيب نحو معد يكرب وبعلبك")),
    Cause("ujma", "الْعُجْمَةُ", "foreign origin", "ucmet", False,
          _aqil("3:332", "وشرطه أن يكون علما في اللسان الأعجمى وزائدا على ثلاثة أحرف كإبراهيم وإسماعيل")),
    Cause("alifNun", "زِيَادَةُ الْأَلِفِ وَالنُّونِ", "the added alif and nun", "elif-nûn ziyadesi", False,
          _aqil("3:330", "إذا كان علما وفيه ألف ونون زائدتان كغطفان وأصبهان")),
    Cause("alifTanith", "أَلِفُ التَّأْنِيثِ", "the alif of femininity, long or short — one cause standing for two",
          "elif-i te'nîs, memdûde yahut maksûre — tek başına iki sebep yerine", True,
          _aqil("3:321", "ألف التأنيث مقصورة كانت كحبلى أو ممدودة كحمراء")),
)}


# ---- what lifts it ------------------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Exit:
    key: str
    ar: str
    en: str
    tr: str
    source: Source


EXITS: Mapping[str, Exit] = {e.key: e for e in (
    Exit("al", "دَخَلَتْ عَلَيْهِ ال فَرَجَعَتِ الْكَسْرَةُ", "with the article the kasra comes back", "harf-i tarif gelince kesra geri gelir",
         _kafiya("p. 13", "وجميع الباب باللاّم أو الإضافة ينجرّ بالكسر")),
    Exit("idafa", "أُضِيفَ فَرَجَعَتِ الْكَسْرَةُ", "annexed, the kasra comes back", "muzâf olunca kesra geri gelir",
         _aqil("3:321", "فإن أضيف أو دخلت عليه أل جر بالكسرة نحو مررت بأحمدكم وبالأحمد")),
    Exit("rubba", "رُبَّ تُنَكِّرُهُ فَتَسْقُطُ الْعَلَمِيَّةُ", "rubba makes it indefinite: the proper-name cause falls, and foreignness alone cannot bar it",
         "rubbe onu nekre kılar: alemiyet düşer, ucmet tek başına men edemez",
         _aqil("3:337", "فإذا نكرتها صرفتها لزوال أحد سببيها وهو العلمية")),
    Exit("wayh", "مَا خُتِمَ بِوَيْهِ مَبْنِيٌّ عَلَى الْكَسْرِ", "a name ending in -wayh is mabni on the kasra, not a diptote",
         "veyh ile biten kesre üzere mebnîdir, gayr-i munsarif değil",
         _aqil("1:125", "وتقول فيما ختم بويه جاءني سيبويه ورأيت سيبويه ومررت بسيبويه فتبنيه على الكسر")),
    Exit("taa", "لَحِقَتْهُ التَّاءُ فَانْصَرَفَ", "the plural took the tāʾ marbūṭa: it declines in full", "tâ-i merbûta alan çoğul munsariftir",
         _aqil("3:327", "فإن تحرك الثاني صرف نحو صياقلة")),
    Exit("sakin", "ثُلَاثِيٌّ سَاكِنُ الْوَسَطِ فَيَنْصَرِفُ", "a three-letter name with a quiet middle declines in full", "ortası sâkin üç harfli alem munsariftir",
         _aqil("3:332", "تصرف ما كان علما أعجميا على ثلاثة أحرف سواء كان محرك الوسط كشتر أو ساكنة كنوح ولوط")),
    Exit("tanwin", "نُوِّنَ فَهُوَ مُنْصَرِفٌ", "it carries tanwin: fully declined", "tenvinlidir: munsariftir",
         _aqil("3:320", "وعلامة المنصرف أن يجر بالكسرة مع الألف واللام والإضافة وبدونهما وأن يدخله الصرف وهو التنوين")),
)}

# ---- the page's closed lists: what a word's letters cannot show, by name -------------------------------------------------------------
FEM_NAMES: FrozenSet[str] = frozenset("مريم زينب هاجر سعاد دمشق بغداد حمص سارة عائشة فاطمة خديجة آسية بلقيس هند".split())
FOREIGN: FrozenSet[str] = frozenset((
    "سيرين دلامة قسطنطين هرقل بطرس بولس يوحنا قيصر بيلاطس هيرودس يهوذا ابراهيم إبراهيم يعقوب يوسف اسماعيل إسماعيل اسحاق إسحاق هارون اسرائيل "
    "إسرائيل آدم ادم داود داوود سليمان ايوب أيوب يونس ادريس إدريس الياس إلياس زكريا فرعون قارون هامان جبريل ميكائيل بنيامين يوشع كنعان فلسطين "
    "بابل برلين انقرة أنقرة يأجوج مأجوج طالوت جالوت اسطنبول إسطنبول").split())
COMPOUNDS: FrozenSet[str] = frozenset(("حضرموت", "بعلبك", "نيويورك", "معديكرب", "معد يكرب"))
TURNED_NUMBERS: FrozenSet[str] = frozenset(
    "ثناء مثنى ثلاث مثلث رباع مربع خماس مخمس سداس مسدس سباع مسبع ثمان مثمن تساع متسع عشار معشر اخر أخر".split())
_NUMBER = "^(احد|أحد|اثن|ثلاث|اربع|أربع|خمس|ست|سبع|ثمان|تسع|عشر|مائ|مئ|الف|ألف)"     # DabtEngine.NUMBERS: how a number's word begins


# ---- the word -----------------------------------------------------------------------------------------------------------------------
@dataclass
class Noun:
    """The word as the rules read it. ``given``: what the caller knows of it (propn, pos, root, wasf), None where nothing was said."""

    word: str                                  # the written word, its stops off
    lexicon: NounLexicon
    plurals: MuntahaReader
    vouch: Callable[[str], bool]
    given: Mapping[str, Any] = field(default_factory=dict)

    @cached_property
    def has_al(self) -> bool:
        return _t(f"^[اٱ]{_M}*ل", self.word)

    @cached_property
    def stem(self) -> str:
        """The word without its article."""
        return re.sub(f"^[اٱ]{_M}*ل{_M}*", "", self.word, count=1) if self.has_al else self.word

    @cached_property
    def skel(self) -> str:
        """The stem without tanwīn and without one closing vowel (a vowel under a shadda stays: NFC writes it before the shadda)."""
        return re.sub("[ًٌٍَُِ]$", "", re.sub("[ًٌٍ]", "", self.stem), count=1)

    @cached_property
    def bare(self) -> str:
        return letters(nfc(self.stem))

    @cached_property
    def entry(self) -> Optional[NounHit]:
        return self.lexicon.lookup(self.stem)

    @cached_property
    def pos(self) -> str:
        return js_str((self.entry.pos if self.entry else None) or self.given.get("pos"))

    @cached_property
    def propn(self) -> bool:
        p = self.given.get("propn")
        return self.pos == "propn" if p is None else bool(p)

    @cached_property
    def root(self) -> str:
        return js_str(self.given.get("root") or (self.entry.root if self.entry else None))

    def _gloss(self, k: str) -> str:
        g = self.entry.gloss if self.entry else None
        return js_str(g.get(k)) if isinstance(g, Mapping) else ""

    @cached_property
    def gloss(self) -> str:
        return (self._gloss("en") + " " + self._gloss("tr")).lower() if self.entry and self.entry.gloss else ""

    @cached_property
    def quiet_middle(self) -> bool:
        """Three letters, the second quiet: هِنْد، نُوح."""
        return (len(self.bare) == 3 and _t(f"^{_L}[َُِ]?{_L}(ْ|[اوي](?!{_M}))", self.skel) and _t(f"^{_L}{_M}*{_L}{_M}*{_L}$", self.skel)
                and not _t(f"^{_L}{_M}*{_L}[َُِ]{_L}$", self.skel))

    @cached_property
    def number(self) -> bool:
        return _t(_NUMBER, self.bare)

    @cached_property
    def turned_number(self) -> bool:
        """أُحَاد's kind, by the page's list, on فُعَال or مَفْعَل."""
        return self.bare in TURNED_NUMBERS and _t(f"^{_L}ُ{_L}َا{_L}$|^مَ{_L}ْ{_L}(َ{_L}|ى)$", self.skel)

    @cached_property
    def long_alif(self) -> Optional[bool]:
        """``AlamaEngine.mamdudVerdict``: is the ـَاء an augment (صَحْرَاء) or does its hamza stand for the root's third (دُعَاء)? None: no root to ask."""
        rs = [r for r in re.split("[" + JS_WS + "]+", self.root) if r]
        if not self.bare.endswith("اء") or len(rs) != 3:
            return None
        return re.sub("[أإؤئٱ]", "ء", rs[2]) not in ("و", "ي", "ى", "ء")

    @cached_property
    def adjective(self) -> bool:
        """An adjective by the caller's word, by its shape or by its gloss — unless the lexicon holds it as a noun (أَرْنَب with its أَرَانِب)."""
        wasf = self.given.get("wasf")
        if wasf is not None:
            return bool(wasf)
        said = _DEFECT.search(self.gloss) is not None
        if not said and not {"ism-tafdil", "colour", "sifa-mushabbaha"} & set(DerivedShape.read(self.stem).kinds):
            return False
        # the page asks DabtEngine.lex here too; it begins with this same look-up, so where there is an entry it is this entry
        e = self.entry
        noun = e is not None and self.pos == "noun" and (bool(e.plural) or _t("^(?i:a|an|the)[" + JS_WS + "]", self._gloss("en")))
        return not (noun and not said and not _TEMPER.search(self.gloss))


_DEFECT = re.compile(
    r"\b(more|most|-er|-est|colou?r|red|black|white|green|yellow|blue|blind|deaf|lame|mute|thirsty|hungry|angry|drunk|full|leprous|bald|scabbed|one-eyed"
    r"|cross-eyed|hunchbacked|crippled|dumb|hoarse)\b|adjective of defect|أَفْعَل adjective|daha |en |renk|kırmızı|siyah|beyaz|yeşil|sarı|mavi|kör|sağır|topal"
    r"|dilsiz|susuz|aç|kızgın|sarhoş|alacalı|cüzzamlı|\bkel\b|şaşı|kambur|kusur bildiren", re.ASCII)
_TEMPER = re.compile(r"\b(fool|foolish|stupid|wise|brave|coward|generous|noble|mean|lazy)\b|ahmak|akıllı|cesur|korkak|cömert|tembel", re.ASCII)
_FULLNESS = re.compile(
    r"\b(sifa|ṣifa|adjective|awake|thirsty|hungry|angry|drunk|full|sated|tired|lazy|sleepy|naked|ashamed|joyful|sorrowful)\b|susuz|aç\b|kızgın|sarhoş|uykulu"
    r"|uyanık|çıplak", re.ASCII)


# ---- the rules ----------------------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Rule:
    """``when(noun)`` → the rule's ``causes`` are in the word. ``exit``: the word is let out instead (نُوح). ``doubt(noun)``: found, but not surely.
    ``last``: asked only where no rule before it found anything."""

    name: str
    causes: Tuple[str, ...]
    when: Callable[[Noun], bool]
    source: Source
    exit: Optional[str] = None
    doubt: Optional[Callable[[Noun], bool]] = None
    last: bool = False


# one cause standing for two ----------------------------------------------------------------------------------------------------------
_MUNTAHA, _ALIF = ("muntaha",), ("alifTanith",)
_SRC_PLURAL = CAUSES["muntaha"].source
_SRC_ALIF = _aqil("3:322", "سواء كانت الألف مقصورة ك حبلى أو ممدودة ك حمراء علما كان ما هي فيه ك زكرياء أو غير علم")


def _known_plural(n: Noun) -> bool:
    if n.bare.endswith("ة"):
        return False
    j = n.plurals.read(n.stem)
    return j is not None and j.sure


def _plural_shape(n: Noun) -> bool:
    """The letters of the measure — not a yāʾ with the shadda (كُرْسِيّ's nisba), not the dual's ـَيْنِ, not a singular the lexicon holds whole."""
    if n.bare.endswith("ة") or n.plurals.shape(n.bare) is None or _t(f"ي{_M}*ّ{_M}*$|َيْ?نِ?$", n.stem):
        return False
    return not (n.entry is not None and not n.entry.via_plural and lemma_letters(n.entry.lemma) == n.bare)


def _long_alif_by_shape(n: Noun) -> bool:
    return (n.long_alif is None and n.bare.endswith("اء") and len(n.bare) >= 5
            and _t(f"^{_L}َ{_L}ْ{_L}َاء$|^{_L}ُ{_L}َ{_L}َاء$|^أَ{_L}ْ{_L}ِ{_L}َاء$", n.skel))


ALONE: Tuple[Rule, ...] = (
    Rule("the plural of a known singular (مَسَاجِد)", _MUNTAHA, _known_plural, _SRC_PLURAL),
    Rule("the plural's shape", _MUNTAHA, _plural_shape, _aqil("3:327", "إذا كان الجمع على هذا الوزن منع وإن لم يكن في أوله ميم فيدخل ضوارب وقناديل في ذلك"), last=True),
    Rule("the long alif, by its root (صَحْرَاء)", _ALIF, lambda n: n.long_alif is True and len(n.bare) >= 5, _SRC_ALIF),
    Rule("the long alif, by its measure (فُقَرَاء، أَصْدِقَاء)", _ALIF, _long_alif_by_shape, _izhar("p. 150", "وكل مؤنث بالألف مقصورة أو ممدودة نحو حبلى وحمراء"), last=True),
    Rule("the short alif on فُعْلَى / فَعْلَى (حُبْلَى)", _ALIF, lambda n: len(n.bare) == 4 and _t(f"^{_L}[َُ]{_L}ْ{_L}َ?ى$", n.skel), _SRC_ALIF),
    Rule("فَعْلَى with its middle doubled (شَتَّى)", _ALIF, lambda n: len(n.bare) == 3 and _t(f"^{_L}[َُ]{_L}{_M}*ّ{_M}*ى$", n.skel), _SRC_ALIF),
    Rule("فُعْلَى written with an alif (دُنْيَا)", _ALIF, lambda n: len(n.bare) == 4 and _t(f"^{_L}ُ{_L}ْ{_L}َا$", n.skel), _SRC_ALIF),
    Rule("فَوَاعِل, its last two letters one (خَوَاصّ)", _MUNTAHA, lambda n: len(n.bare) == 4 and _t(f"^{_L}َ{_L}َا{_L}ّ$", n.skel), _SRC_PLURAL),
    Rule("فَعَالَى / فُعَالَى (صَحَارَى)", _ALIF, lambda n: len(n.bare) == 5 and _t(f"^{_L}[َُ]{_L}َا{_L}َ?ى$", n.skel), _SRC_ALIF),
)
#: أَشْيَاء is barred though its alif is argued over: before every other rule
ASHYA = Rule("أَشْيَاء", _ALIF, lambda n: _t("^[اأ]شياء$", n.bare),
             Source("al-Shāfiya (in Raḍī's Sharḥ)", "1:21", "أَوْ إِلَى مَنْعِ الصرف بغير علة على الأصح نَحْوَ أَشْيَاءَ، فَإِنَّها لَفْعَاءُ", "sharh-al-shafiya-radi-src.txt"))


# a name and its second cause ---------------------------------------------------------------------------------------------------------
_YAFUL = f"^[يتن]َ{_L}ْ{_L}[َُِ]{_L}$|^[يتن]َ{_L}[ِ]ي{_L}$|^[يتن]َ{_L}ُو{_L}$"          # يَشْكُر، يَزِيد، يَمُوت
_FAAL = f"^{_L}َ{_L}َّ{_L}$"                                                          # شَمَّر


def _verb_measure(n: Noun) -> bool:
    b = n.bare
    if not (_t(f"^أَ{_L}ْ{_L}َ{_L}$|{_YAFUL}|{_FAAL}", n.skel) or (b[0] == "ي" and b.endswith("ى") and len(b) == 4)):
        return False
    first = re.sub("[" + JS_WS + "]+", "", n.root)[:1]
    return not (first == b[0] and b[0] in "يتنأ")     # the prefix must be EXTRA: تَمِيم (ت م م) is فَعِيل


def _verb_measure_doubt(n: Noun) -> bool:
    """يَقِين or يَزِيد? With no root to say whether the first letter is one of its own, the paradigms are asked for a verb's cell."""
    return not trim(n.root) and n.bare[0] in "يتن" and not _t(_FAAL, n.skel) and not n.vouch(n.stem)


def _fem(n: Noun) -> bool:
    return fold_alef(n.bare) in FEM_NAMES


def _foreign(n: Noun) -> bool:
    return n.bare in FOREIGN or fold_alef(n.bare) in FOREIGN


NAMES: Tuple[Rule, ...] = (
    Rule("a name in ة (طَلْحَة)", ("alamiyya", "tanith"), lambda n: n.bare.endswith("ة"), CAUSES["tanith"].source),
    Rule("a woman's or a city's name of three letters, the second quiet (هِنْد)", (), lambda n: _fem(n) and n.quiet_middle,
         _kafiya("p. 12", "(هند) يجوز صرفه، و (زينب) و (سقر) و (ماه)"), exit="sakin"),
    Rule("a woman's or a city's name (زَيْنَب)", ("alamiyya", "tanith"), _fem, _aqil("3:331", "فإن كان على أزيد من ذلك امتنع من الصرف كزينب وسعاد علمين")),
    Rule("two words fused (بَعْلَبَكّ)", ("alamiyya", "tarkib"), lambda n: n.bare in COMPOUNDS, CAUSES["tarkib"].source),
    Rule("a name in ـَان (عِمْرَان)", ("alamiyya", "alifNun"), lambda n: n.bare.endswith("ان") and len(n.bare) >= 5, CAUSES["alifNun"].source),
    Rule("a name on a verb's measure (أَحْمَد، يَزِيد، شَمَّر)", ("alamiyya", "waznFil"), _verb_measure,
         _aqil("3:333", "كأحمد ويزيد فإن كلا من الهمزة والياء يدل على معنى في الفعل"), doubt=_verb_measure_doubt),
    Rule("a name on فُعَل (عُمَر)", ("alamiyya", "adl"), lambda n: _t(f"^{_L}ُ{_L}َ{_L}$", n.skel), _aqil("3:335", "العلم المعدول إلى فعل كعمر وزفر وثعل")),
    # never reached: the page's list of foreign names holds neither نُوح nor لُوط (mamnu-faults-v380.json, «nuh-never-reached»)
    Rule("a foreign name of three letters, the second quiet (نُوح)", (), lambda n: _foreign(n) and n.quiet_middle, EXITS["sakin"].source, exit="sakin"),
    Rule("a foreign name (إِبْرَاهِيم)", ("alamiyya", "ujma"), _foreign, CAUSES["ujma"].source),
)

# an adjective and its second cause ---------------------------------------------------------------------------------------------------
_FALAN = f"^{_L}َ{_L}ْ{_L}َان$"

ADJECTIVES: Tuple[Rule, ...] = (
    Rule("أَفْعَل of comparison, colour or defect (أَحْمَر)", ("wasfiyya", "waznFil"),
         lambda n: n.adjective and _t(f"^أَ{_L}ْ?{_L}َ{_L}$", n.skel) and not n.bare.endswith("ة"),
         _aqil("3:323", "إذا انضم إليها كونها على وزن أفعل ولم تقبل التاء نحو أحمر وأخضر")),
    Rule("فَعْلَان of fullness or want (عَطْشَان)", ("wasfiyya", "alifNun"),
         lambda n: n.adjective and _t(_FALAN, n.skel) and n.bare[0] not in "أا" and (n.given.get("wasf") is True or _FULLNESS.search(n.gloss) is not None),
         _aqil("3:323", "وذلك نحو سكران وعطشان وغضبان")),
    Rule("a number turned from its base (ثُلَاث، مَثْنَى)", ("wasfiyya", "adl"), lambda n: n.turned_number,
         _aqil("3:326", "وذلك في أسماء العدد المبنية على فعال ومفعل كثلاث ومثنى")),
)

#: a cause looked for and dismissed: the word is SURELY free, not unknown
DISMISSED: Tuple[Rule, ...] = (
    Rule("a plain number (أَرْبَع)", (), lambda n: n.number and not n.turned_number, _aqil("3:323–324", "وإن كانت الصفة عارضة كأربع فإنه ليس صفة في الأصل بل اسم")),
    Rule("أَفْعَال: one letter after the plural's alif (أَرْكَان)", (), lambda n: _t(f"^أَ{_L}ْ{_L}َا{_L}$", n.skel), _SRC_PLURAL),
)
NOUN_FALAN = Rule("فَعْلَان, a noun (شَيْطَان)", (),
                  lambda n: _t(_FALAN, n.skel) and n.bare[0] not in "أا" and n.pos == "noun" and n.given.get("wasf") is not True,
                  _kafiya("p. 13", "الألف والنّون: إن كانا فى اسم فشرطه العلميّة"))


# ---- the answer ---------------------------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Verdict:
    """``causes`` as the page lists them (a cause two rules find stands twice); ``sure``: the engine vouches for ``barred``, True or False."""

    word: str
    causes: Tuple[str, ...] = ()
    barred: bool = False
    sure: bool = False
    exit: Optional[str] = None
    mabni: bool = False
    jarr: str = "kasra"
    propn: Optional[bool] = None
    unsure_wazn: bool = False
    rules: Tuple[Rule, ...] = ()

    @property
    def diptote(self) -> bool:
        """Surely barred from tanwīn — what the engines that ask the verdict act on."""
        return self.sure and self.barred and not self.mabni

    @property
    def sources(self) -> Tuple[Source, ...]:
        """The lines of the books behind the answer: each rule that found it, and what lifted it (a rule that lets out has its own line: هِنْد's is not
        نُوح's)."""
        lifted = [EXITS[self.exit].source] if self.exit and not any(r.exit == self.exit for r in self.rules) else []
        return tuple(dict.fromkeys([r.source for r in self.rules] + lifted))

    @property
    def lifts(self) -> Tuple[str, ...]:
        """What would give this word its kasra back (al-Kāfiya p. 13; Ibn ʿAqīl 3:337 for the name made indefinite)."""
        if not self.barred or self.exit:
            return ()
        return ("al", "idafa") + (("rubba",) if self.causes[:2] == ("alamiyya", "ujma") else ())

    def get(self, key: str, default: Any = None) -> Any:
        """The page's object by its own names — so a twin that read the record reads the verdict."""
        return self.as_page().get(key, default)

    def as_page(self) -> Dict[str, Any]:
        o: Dict[str, Any] = {"word": self.word, "causes": list(self.causes), "barred": self.barred, "sure": self.sure, "exit": self.exit,
                             "mabni": self.mabni, "jarr": self.jarr}
        if self.propn is not None:
            o["propn"] = self.propn
        if self.unsure_wazn:
            o["unsureWazn"] = True
        return o

    def explain(self, lang: str = "en") -> Dict[str, str]:
        """``MamnuEngine.explain``: the verdict in Arabic and in ``lang`` («en» / «tr»)."""
        def jarr(s: str) -> str:
            return " ".join(re.sub("[ٌُ]$", "ِ", re.sub("ُّ$", "ِّ", w)) for w in s.split(" "))

        def li(s: str) -> str:
            return "لِ" + (re.sub(f"^ا{_M}*", "", s) if _t(f"^ا{_M}*ل", s) else s)
        cs = [CAUSES[k] for k in self.causes]
        if cs:
            ar = "مَمْنُوعٌ مِنَ الصَّرْفِ " + li(jarr(cs[0].ar)) + "".join(" وَ" + jarr(c.ar) for c in cs[1:])
            text = " + ".join(getattr(c, lang) for c in cs)
        else:
            ar = "" if self.mabni else "مُنْصَرِفٌ"
            text = "" if self.mabni else ("munsarif" if lang == "tr" else "fully declined")
        x = EXITS[self.exit] if self.exit else None
        return {"ar": ar + (" — " + x.ar if x else ""), "text": text + (" — " + getattr(x, lang) if x else "")}


# ---- the engine ---------------------------------------------------------------------------------------------------------------------
class MamnuEngine:
    """``MamnuEngine.verdict``. ``vouch`` defaults to «no verb is known»: a rootless يَفْعُل name is then never sure."""

    def __init__(self, lexicon: NounLexicon, vouch: Optional[Callable[[str], bool]] = None) -> None:
        self.lexicon = lexicon
        self.plurals = MuntahaReader(lexicon)
        self.vouch = vouch or (lambda w: False)

    def verdict(self, word: Any, *, propn: Optional[bool] = None, pos: Optional[str] = None, root: Optional[str] = None, mudaf: bool = False,
                rubba: bool = False, wasf: Optional[bool] = None) -> Optional[Verdict]:
        w = trim(re.sub("[«»،.:!؟]", "", nfc(js_str(word))))
        if not w:
            return None
        n = Noun(w, self.lexicon, self.plurals, self.vouch, {"propn": propn, "pos": pos, "root": root, "wasf": wasf})
        if len(n.bare) < 3:
            return Verdict(w)
        if _t("[ًٌٍ]", w):                                 # the tanwīn is the receipt of ṣarf
            return Verdict(w, sure=True, exit="tanwin")
        if ASHYA.when(n):
            return Verdict(w, ASHYA.causes, barred=True, sure=True, jarr="fatha", rules=(ASHYA,))
        if n.bare.endswith("ويه"):
            return Verdict(w, sure=True, exit="wayh", mabni=True, propn=n.propn)
        found = self._alone(n)
        free: Sequence[Rule] = ()                          # what let the word out: a name's quiet middle, a cause looked for and dismissed
        exit_: Optional[str] = "taa" if not n.propn and _t(f"^{_L}{{2}}ا{_L}{{2,3}}ة$", n.bare) else None
        if not found:
            one = next((r for r in NAMES if r.when(n)), None) if n.propn else None
            if one is not None and one.exit:
                exit_, free = one.exit, [one]
            elif one is not None:
                found = [one]
            if not n.propn:
                free = [r for r in DISMISSED if r.when(n)]
                if not n.number or n.bare in TURNED_NUMBERS:
                    found = [r for r in ADJECTIVES if r.when(n)][:1]
                    free = list(free) + ([NOUN_FALAN] if not found and NOUN_FALAN.when(n) else [])
        if not found:
            return Verdict(w, sure=exit_ == "taa" or any(r.exit is None for r in free), exit=exit_, propn=n.propn, rules=tuple(free))
        return self._lift(n, found, exit_, mudaf, rubba)

    @staticmethod
    def _alone(n: Noun) -> List[Rule]:
        """Every sole cause the word holds, in order (a rule marked ``last`` only where none was found before it)."""
        out: List[Rule] = []
        for r in ALONE:
            if not (r.last and out) and r.when(n):
                out.append(r)
        return out

    @staticmethod
    def _lift(n: Noun, found: Sequence[Rule], exit_: Optional[str], mudaf: bool, rubba: bool) -> Verdict:
        """A barred word: is it lifted — by the article, by the iḍāfa (the kasra back, the causes standing), by رُبَّ (the name a name no more)?"""
        causes = tuple(c for r in found for c in r.causes)
        doubt = any(r.doubt is not None and r.doubt(n) for r in found)
        barred = True
        if n.has_al:
            exit_ = "al"
        elif mudaf:
            exit_ = "idafa"
        elif rubba and {"alamiyya", "ujma"} <= set(causes):
            exit_, barred = "rubba", False
        return Verdict(n.word, causes, barred=barred, sure=not doubt, exit=exit_, jarr="fatha" if barred and not exit_ else "kasra", propn=n.propn,
                       unsure_wazn=doubt, rules=tuple(found))


__all__ = ["ADJECTIVES", "ALONE", "CAUSES", "Cause", "DISMISSED", "EXITS", "Exit", "MamnuEngine", "NAMES", "Noun", "Rule", "Source", "Verdict"]
