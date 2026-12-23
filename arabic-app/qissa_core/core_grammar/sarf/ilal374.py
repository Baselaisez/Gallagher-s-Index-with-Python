"""The hamza's rules and the rest of the typed origin's chapter (v374-QWD) — the page's ``Ilal374``, one class per rule.

Four rules the books REQUIRE of an origin (each is a step of the derivation) and six they PERMIT (each is an offer beside it, never a step).
Every rule names its book's line (``cite``), reads and writes the unit list and nothing else, and has its own switch (``on``).

    >>> from qissa_core.core_grammar.sarf.ilal374 import Ilal374
    >>> Ilal374().step("أَظْبُيٌ", "pre")
    ('damma-ya', 'أَظْبِيٌ')
    >>> [o.out for o in Ilal374().offers("مَسْأَلَةٌ")]
    ['مَسَلَةٌ']
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from .orthography import DAMMA, FATHA, KASRA, SHADDA, SUKUN, Unit, is_sakin, join, parse, vowel

HAMZA = "ءأإؤئ"
MUD = "يتنأ"
IDGHAM_TA = "تدثذزسشصضطظ"      # the eleven letters (Maqṣūd L424–L428)
IFTIAL_AYN = "تدذزسصضطظ"       # Marāḥ L574
FATHATAN = "\u064b"
TANWIN_RJ = "\u064c\u064d"


def _written_sukun(x: Unit) -> bool:
    return x.m == SUKUN


def _hamza(x: Optional[Unit]) -> bool:
    return x is not None and x.c in HAMZA and SHADDA not in x.m


def _sound(x: Unit) -> bool:
    return x.c not in "وياىآةء" and x.c not in HAMZA


def _give(x: Unit, v: str) -> None:
    x.m = x.m.replace(SUKUN, "") + v


class IlalQaida(ABC):
    """One rule: its id, whether it is required or permitted, its line, and one decision over the units."""

    id: str = ""
    kind: str = "wajib"             # wajib: a step · jaiz: an offer
    at: str = ""                    # pre / post: before the engine's own table, or when that table is done
    cite: Tuple[str, str] = ("", "")

    def __init__(self) -> None:
        self.on = True

    @abstractmethod
    def fire(self, u: List[Unit]) -> int:
        """Mutate ``u``; the index where the rule acted, or -1."""

    def also(self, u: List[Unit]) -> Optional[List[Unit]]:
        return None

    def run(self, u: List[Unit]) -> Optional[Tuple[List[Unit], int]]:
        if not self.on:
            return None
        v = [Unit(x.c, x.m, x.origin) for x in u]
        at = self.fire(v)
        return (v, at) if at >= 0 else None


class DammaYa(IlalQaida):
    id, at = "damma-ya", "pre"
    cite = ("فقلبت الضمة كسره لتصح الياء فصار أظبي فعومل معاملة قاض", "ibn_aqil:9261")

    def fire(self, u: List[Unit]) -> int:
        i = len(u) - 1
        if i > 2 and u[i].c == "ا" and not u[i].m and u[i - 1].m == FATHATAN:
            i -= 1
        elif i < 2 or not any(t in u[i].m for t in TANWIN_RJ):
            return -1
        if i < 2 or u[i].c != "ي" or SHADDA in u[i].m or vowel(u[i - 1].m) != DAMMA:
            return -1
        u[i - 1].m = u[i - 1].m.replace(DAMMA, KASRA, 1)
        return i - 1


class Hamzatayn(IlalQaida):
    id, at = "hamzatayn", "pre"
    cite = ("وَإِذَا اجْتَمَعَتْ هَمْزَتَانِ وَكَانَتِ الْأُولَى مَفْتُوحَةً وَالثَّانِيَةُ سَاكِنَةً تُقْلَبُ الثَّانِيَةُ أَلِفًا", "marah:616")

    def fire(self, u: List[Unit]) -> int:
        if len(u) < 3 or u[0].c not in "أإا" or not _hamza(u[1]) or not _written_sukun(u[1]):
            return -1
        v = vowel(u[0].m)
        if v == FATHA:
            u[0:2] = [Unit("آ", "")]
            return 0
        if v not in (DAMMA, KASRA) or not v:
            return -1
        u[1] = Unit("و" if v == DAMMA else "ي", "")
        return 1


class HamzatAfal(IlalQaida):
    id, at = "hamzat-afal", "pre"
    cite = ("وَحُذِفَتْ لِاجْتِمَاعِ الْهَمْزَتَيْنِ فِي «أُكْرِمُ»، لِأَنَّ أَصْلَهُ «أُأَكْرِمُ»", "marah:337")

    def fire(self, u: List[Unit]) -> int:
        if (len(u) < 5 or u[0].c not in MUD or vowel(u[0].m) != DAMMA or not _hamza(u[1]) or vowel(u[1].m) != FATHA
                or not _written_sukun(u[2]) or not vowel(u[3].m) or SHADDA in u[3].m):
            return -1
        del u[1]
        return 1


class HamzatYara(IlalQaida):
    id, at = "hamzat-yara", "post"
    cite = ("وَهٰذَا التَّخْفِيفُ وَاجِبٌ فِي «يَرَى» دُونَ أَخَوَاتِهِ لِكَثْرَةِ الِاسْتِعْمَالِ", "marah:633")

    def fire(self, u: List[Unit]) -> int:
        if (len(u) < 4 or u[0].c not in MUD or vowel(u[0].m) not in (FATHA, DAMMA) or u[1].c != "ر" or not _written_sukun(u[1])
                or not _hamza(u[2]) or not vowel(u[2].m) or u[3].c not in "ىياو"):
            return -1
        _give(u[1], vowel(u[2].m))
        del u[2]
        return 1


class TakhfifNaql(IlalQaida):
    id, kind = "takhfif-naql", "jaiz"
    cite = ("نَحْوُ «مَسَلَةٌ»، أَصْلُهُ «مَسْأَلَةٌ»، وَ «مَلَكٌ»، أَصْلُهُ «مَلْأَكٌ»", "marah:606")

    def fire(self, u: List[Unit]) -> int:
        for i in range(1, len(u) - 1):
            if not _hamza(u[i + 1]) or not vowel(u[i + 1].m) or not _written_sukun(u[i]):
                continue
            if not _sound(u[i]) and not (u[i].c in "وي" and vowel(u[i - 1].m) == FATHA):
                continue
            if i == 2 and u[i].c == "ي" and vowel(u[0].m) == DAMMA:
                continue        # the diminutive's yāʾ takes no vowel (L611): it is merged
            if u[i].c == "ل" and (u[i - 1].c in "اٱ" or (i == 1 and u[0].c == "ل")) and i < 4:
                continue        # the article's lām: a road of its own (لَحْمَرُ, L607)
            _give(u[i], vowel(u[i + 1].m))
            del u[i + 1]
            return i
        return -1


class TakhfifIdgham(IlalQaida):
    id, kind = "takhfif-idgham", "jaiz"
    cite = ("نَحْوُ «خَطِيَّةٌ» وَ «مَقْرُوَّةٌ» وَ «أُفَيِّسٌ»", "marah:611")

    def fire(self, u: List[Unit]) -> int:
        for i in range(2, len(u) - 1):
            x, h, p, b = u[i], u[i + 1], vowel(u[i - 1].m), u[i - 2]
            if not _hamza(h) or not any("\u064b" <= m <= "\u0650" for m in h.m) or not is_sakin(x):
                continue
            madd = (x.c == "ي" and p == KASRA) or (x.c == "و" and p == DAMMA)
            asli = (b.c in MUD + "م" and bool(vowel(b.m))) or (b.c == "ل" and (_written_sukun(b) or not b.m))
            tasgir = x.c == "ي" and _written_sukun(x) and p == FATHA and i == 2 and vowel(u[0].m) == DAMMA
            if (not madd or asli) and not tasgir:
                continue        # «مزيدا»: the letter of مَجِيءٌ, يَجِيءُ is a radical (asli)
            u[i:i + 2] = [Unit(x.c, SHADDA + h.m)]
            return i
        return -1


class TakhfifSakin(IlalQaida):
    id, kind = "takhfif-sakin", "jaiz"
    cite = ("نَحْوُ «رَاسٌ» وَ «لُومٌ» وَ «بِيرٌ»", "marah:597")

    def fire(self, u: List[Unit]) -> int:
        for i in range(1, len(u)):
            p = vowel(u[i - 1].m)
            if not _hamza(u[i]) or not _written_sukun(u[i]) or not p or (i == 1 and u[0].c in HAMZA + "ا"):
                continue
            u[i] = Unit("ا" if p == FATHA else "و" if p == DAMMA else "ي", "")
            return i
        return -1


class TakhfifFath(IlalQaida):
    id, kind = "takhfif-fath", "jaiz"
    cite = ("إِلَّا إِذَا كَانَتْ مَفْتُوحَةً وَمَا قَبْلَهَا مَكْسُورَةً أَوْ مَضْمُومَةً فَتُجْعَلُ يَاءً أَوْ وَاوًا، نَحْوُ «مِيَرٌ» وَ «جُوَنٌ»", "marah:600")

    def fire(self, u: List[Unit]) -> int:
        for i in range(1, len(u)):
            p = vowel(u[i - 1].m)
            if u[i].c not in "ؤئ" or vowel(u[i].m) != FATHA or p not in (KASRA, DAMMA) or not p:
                continue        # a hamza that opens its word (بِأَنَّ) is not lightened (L628): it keeps its alif
            u[i].c = "و" if p == DAMMA else "ي"
            return i
        return -1


class IdghamTa(IlalQaida):
    id, kind = "idgham-ta", "jaiz"
    cite = ("وَيُدْغَمُ تَاءُ تَفَعُّلٍ وَتَفَاعُلٍ فِيمَا بَعْدَهَا بِاجْتِلَابِ الْهَمْزَةِ", "marah:587")

    def fire(self, u: List[Unit]) -> int:
        for k in (1, 0):
            if k and not ((u[0].c in MUD and vowel(u[0].m) in (FATHA, DAMMA) and vowel(u[0].m)) or (u[0].c == "م" and vowel(u[0].m) == DAMMA)):
                continue
            if len(u) < k + 4:
                continue
            t, f, a, z = u[k:k + 4]
            if t.c != "ت" or vowel(t.m) != FATHA or SHADDA in t.m or f.c not in IDGHAM_TA or vowel(f.m) != FATHA or SHADDA in f.m:
                continue
            av, zv = vowel(a.m), vowel(z.m)
            if SHADDA in a.m:   # the bāb's own shape: the ʿayn doubled, or the alif; تَظَلُّونَ, تَصَارِيفُ, تَشَاءُ are none
                if not av or (not k and (av == KASRA or (av == DAMMA and z.c == "و"))):
                    continue
            elif a.c != "ا" or a.m or not zv or len(u) < k + 5 or (not k and zv == KASRA):
                continue
            f.m = SHADDA + vowel(f.m)
            del u[k]
            if not k:
                u.insert(0, Unit("ا", KASRA))
            return k
        return -1


class IdghamTaIftial(IlalQaida):
    id, kind = "idgham-ta-iftial", "jaiz"
    cite = ("وَيَجُوزُ الْإِدْغَامُ إِذَا وَقَعَ بَعْدَ تَاءِ الِافْتِعَالِ مِنْ حُرُوفِ «تدذز سصضطظ»", "marah:574")

    def fire(self, u: List[Unit]) -> int:
        if (len(u) < 5 or u[0].c not in MUD or vowel(u[0].m) != FATHA or not _sound(u[1]) or not _written_sukun(u[1]) or u[2].c != "ت"
                or vowel(u[2].m) != FATHA or SHADDA in u[2].m or u[3].c not in IFTIAL_AYN or vowel(u[3].m) != KASRA or SHADDA in u[3].m
                or not vowel(u[4].m) or SHADDA in u[4].m):
            return -1           # يَسْتَطِيعُ, يَسْتَدِلُّ are istifʿāl: not merged (L589)
        _give(u[1], FATHA)
        u[3].m = SHADDA + u[3].m
        del u[2]
        return 1

    def also(self, u: List[Unit]) -> Optional[List[Unit]]:
        v = [Unit(x.c, x.m) for x in u]
        v[1].m = v[1].m.replace(FATHA, KASRA, 1)
        return v


@dataclass(frozen=True)
class Offer:
    """A form the books permit beside the derivation."""

    rule: str
    out: str
    also: Optional[str] = None


class Ilal374:
    """The chapter: its rules in order, one step at a time, and what may be said beside a word."""

    CLASSES = (DammaYa, Hamzatayn, HamzatAfal, HamzatYara, TakhfifNaql, TakhfifIdgham, TakhfifSakin, TakhfifFath, IdghamTa, IdghamTaIftial)

    def __init__(self) -> None:
        self.on = True
        self.rules: List[IlalQaida] = [c() for c in self.CLASSES]

    def rule(self, rid: str) -> Optional[IlalQaida]:
        return next((r for r in self.rules if r.id == rid), None)

    def cites(self) -> Dict[str, Tuple[str, str]]:
        return {r.id: r.cite for r in self.rules}

    def step(self, w: str, at: str) -> Optional[Tuple[str, str]]:
        """The first required rule of that turn (``pre`` / ``post``) that acts on the word: (its id, the word after it)."""
        u = parse(w)
        if not self.on or not u:
            return None
        for r in self.rules:
            if r.kind == "wajib" and r.at == at:
                x = r.run(u)
                if x:
                    return r.id, join(x[0])
        return None

    def offers(self, w: str) -> List[Offer]:
        u, out = parse(w), []
        if not self.on or len(u) < 3:
            return out
        for r in self.rules:
            if r.kind != "jaiz":
                continue
            x = r.run(u)
            if x:
                b = r.also(x[0])
                out.append(Offer(r.id, join(x[0]), join(b) if b else None))
        return out
