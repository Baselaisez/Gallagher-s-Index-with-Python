"""What the logic books report about each disputed rule, set beside the machine and the checker.

The words come from data/rule_quotes.json, copied from Ibn ʿArafa's Mukhtaṣar (d. 803/1401) and
al-Khūnajī's Jumal. Ibn ʿArafa is a later witness who reports who held what; he is not a substitute
for reading Taḥrīr or the Shamsiyya themselves.

For every position two questions are answered by computation, not by hand:
* which of the machine's three columns gives the same result;
* on which readings of the propositions the independent checker finds that result valid. Two things
  vary: whether "S" means what is actually S or what can be S, and whether a mashrūṭa is necessary
  *while* the description holds or necessary *to the description*.
"""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any

from .analytics import DEFAULT_DATA_DIR
from .immediate import ImmediateInferenceEngine
from .independent_audit import get_checker, to_prop
from .independent_check import READINGS, WASF_READINGS
from .propositions import Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from .universal_proof import EverySize

DEFAULT_RULE_QUOTES_PATH = DEFAULT_DATA_DIR / "rule_quotes.json"

D1, D2, W1, W2 = "daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma"
A1, T1, T2, M1 = "mutlaqa_amma", "waqtiyya_mutlaqa", "muntashira_mutlaqa", "mumkina_amma"
C1, C2, C3, C4 = "mashruta_khassa", "urfiyya_khassa", "wujudiyya_la_daruriyya", "wujudiyya_la_daima"
C5, C6, C7 = "waqtiyya", "muntashira", "mumkina_khassa"
HIN, HIN_LD, PARTIAL = "hiniyya_mutlaqa", "hiniyya_la_daima", "urfiyya_la_daima_fil_bad"

# A case is (premises, result). One premise is a conversion; three items are a mood.
Case = tuple[tuple[Any, ...], tuple[str, str] | None]


def _conv(form: str, modality: str, result: tuple[str, str] | None) -> Case:
    return (form, modality), result


def _mood(figure: int, minor: tuple[str, str], major: tuple[str, str], result: tuple[str, str] | None) -> Case:
    return (figure, minor, major), result


def _t(tr: str, en: str) -> dict[str, str]:
    return {"tr": tr, "en": en}


def _pos(holders: dict[str, str], result: dict[str, str], cases: list[Case], quote: str) -> dict[str, Any]:
    return {"holders": holders, "result": result, "cases": cases, "quote": quote}


LATER = _t("Müteahhirîn", "The later logicians")
SK = _t("Sirâcüddin el-Urmevî ve Hûnecî", "Sirāj al-Dīn al-Urmawī and al-Khūnajī")
REPORT = _t("İbn Arafe'nin naklettiği kâide", "The rule as Ibn ʿArafa gives it")

RULES: tuple[dict[str, Any], ...] = (
    {"id": "nec_e", "topic": "aks", "title": _t("Küllî sâlibe zarûriyyenin aksi", "Converting the necessary universal negative"),
     "positions": [
         _pos(LATER, _t("dâime-i mutlaka olur", "becomes perpetual"), [_conv("E", D1, ("E", D2))], "nec_e"),
         _pos(_t("İbn Sînâ ve Fahreddin er-Râzî", "Avicenna and Fakhr al-Dīn al-Rāzī"), _t("kendisi gibi kalır", "converts as itself"),
              [_conv("E", D1, ("E", D1))], "nec_e"),
     ],
     "why": "nec_e_why",
     "note": _t("Müteahhirînin gerekçesi, denetleyicinin karşı örneğiyle aynı noktayı gösterir: zıtlık zât ile mahmûl arasındadır, vasıf ile değil.",
                "The later logicians' reason points to the same place as the checker's counterexample: the clash is with the essence, not with the description.")},
    {"id": "mashruta_e", "topic": "aks", "title": _t("Küllî sâlibe meşrûtanın aksi", "Converting the negative mashrūṭa"),
     "positions": [_pos(_t("İbn Arafe; Sirâc, Hûnecî ve İbn Vâsıl'a da nispet eder", "Ibn ʿArafa, who also ascribes it to Sirāj, al-Khūnajī and Ibn Wāṣil"),
                        _t("örfiyye-i âmme olur", "becomes an ʿurfiyya ʿāmma"), [_conv("E", W1, ("E", W2))], "mashruta_e")]},
    {"id": "khassa_e", "topic": "aks", "title": _t("İki hâssanın küllî sâlibesi", "The universal negatives of the two khāṣṣas"),
     "positions": [_pos(REPORT, _t("örfiyye, “ba‘zısında lâ-devâm” kaydıyla", "an ʿurfiyya with “not perpetually, of some”"),
                        [_conv("E", C1, ("E", PARTIAL)), _conv("E", C2, ("E", PARTIAL))], "khassa_e")]},
    {"id": "waqti_e", "topic": "aks", "title": _t("Vaktiyye ve ötekilerin küllî sâlibesi", "The universal negatives of the waqtiyya and the rest"),
     "positions": [_pos(REPORT, _t("aksetmez", "does not convert"),
                        [_conv("E", m, None) for m in (C5, C6, C4, C3, A1, M1, C7)], "waqti_e")],
     "note": _t("Misâli aydır: terbî‘ vaktinde hiçbir ay tutulmuş değildir; ama “hiçbir tutulan ay değildir” hiçbir cihetle doğru olmaz.",
                "His example is the moon: at quadrature no moon is eclipsed, yet “nothing eclipsed is a moon” is true in no mode at all.")},
    {"id": "actual_a", "topic": "aks", "title": _t("Fiilî mûcebelerin aksi", "Converting the actual affirmatives"),
     "positions": [_pos(REPORT, _t("cüz'iyye, mutlaka-i âmme olur", "a particular general absolute"),
                        [_conv(f, m, ("I", A1)) for f in "AI" for m in (A1, C3, C4)], "actual_a")],
     "note": _t("“S” S olması mümkin olan demekse netîce ancak mümkine-i âmmedir; Fârâbî sütunu bunu verir. Bu, hesapla bulunmuştur, Fârâbî'den nakil değildir.",
                "If “S” means what can be S, only a general possible follows, and that is what the Fārābī column gives. This was computed; it is not quoted from al-Fārābī.")},
    {"id": "perp_a", "topic": "aks", "title": _t("Dâimeler ve âmmelerin mûcebesi", "The affirmatives of the perpetuals and the ʿāmmas"),
     "positions": [
         _pos(_t("İlk mantıkçılar", "The earliest logicians"), _t("mutlaka-i âmme", "a general absolute"),
              [_conv("A", m, ("I", A1)) for m in (D1, D2, W1, W2)], "perp_a"),
         _pos(SK, _t("hîniyye-i mutlaka", "a ḥīniyya muṭlaqa"), [_conv("A", m, ("I", HIN)) for m in (D1, D2, W1, W2)], "perp_a"),
     ],
     "note": _t("“S” fiilen S olan demekse ikisi de doğrudur ve ikincisi daha kuvvetlidir. Makinenin kudemâ sütunu da ikincisini kullanır; bu noktada tarihî söze uymaz.",
                "If “S” means what is actually S, both hold and the second says more. The machine's Qudamāʾ column uses the second too, so here it does not follow the historical position.")},
    {"id": "possible_a", "topic": "aks", "title": _t("Mümkin mûcebelerin aksi", "Converting the possible affirmatives"),
     "positions": [
         _pos(_t("Mütekaddimîn", "The earlier logicians"), _t("mümkine-i âmme olur", "becomes a general possible"),
              [_conv("A", M1, ("I", M1)), _conv("A", C7, ("I", M1))], "possible_a"),
         _pos(LATER, _t("aksetmez", "does not convert"), [_conv("A", M1, None), _conv("A", C7, None)], "possible_a"),
     ],
     "note": _t("Makinenin kudemâ sütunu burada müteahhirîn gibi davranır; nakledilen mütekaddimîn sözünü yalnız Fârâbî sütunu tutar.",
                "Here the machine's Qudamāʾ column behaves like the later logicians; only the Fārābī column keeps the position reported of the earlier ones.")},
    {"id": "particular_o", "topic": "aks", "title": _t("İki hâssanın cüz'î sâlibesi", "The particular negatives of the two khāṣṣas"),
     "positions": [
         _pos(_t("İlk mantıkçılar", "The earliest logicians"), _t("aksetmez", "does not convert"), [_conv("O", C1, None), _conv("O", C2, None)], "particular_o"),
         _pos(SK, _t("kendisi gibi akseder", "converts as itself"), [_conv("O", C1, ("O", C1)), _conv("O", C2, ("O", C2))], "particular_o"),
         _pos(_t("İbn Vâsıl; İbn Arafe tasvîb eder", "Ibn Wāṣil, approved by Ibn ʿArafa"), _t("meşrûta da örfiyye gibi akseder", "the mashrūṭa too converts like the ʿurfiyya"),
              [_conv("O", C1, ("O", C2)), _conv("O", C2, ("O", C2))], "particular_o_wasil"),
     ]},
    {"id": "f1_actual", "topic": "sekl1", "title": _t("Birinci şekil, fiilî suğrâ", "Figure 1 with an actual minor"),
     "positions": [
         _pos(REPORT, _t("vasfiyye olmayan kübrâ: netîce kübrâ gibidir", "major not descriptional: the conclusion is like the major"),
              [_mood(1, ("A", a), ("A", b), ("A", b)) for a in (D1, C4) for b in (D1, D2, T1, T2, A1, C3, C4, C5, C6, M1, C7)], "f1_like_major"),
         _pos(REPORT, _t("vasfiyye kübrâ, mutlaka veya vücûdiyye suğrâ", "descriptional major, absolute or wujūdiyya minor"),
              [_mood(1, ("A", a), ("A", b), ("A", r)) for a in (A1, C3, C4) for b, r in ((W1, A1), (W2, A1), (C1, C4), (C2, C4))], "f1_wasfi"),
         _pos(REPORT, _t("zarûrî suğrâ, meşrûta kübrâ: zarûriyye", "necessary minor, mashrūṭa major: necessary"), [_mood(1, ("A", D1), ("A", W1), ("A", D1))], "f1_perp"),
     ]},
    {"id": "f1_possible", "topic": "sekl1", "title": _t("Birinci şekilde mümkin suğrâ", "A possible minor in Figure 1"),
     "positions": [
         _pos(_t("Unvanda Fârâbî'nin re'yi", "On al-Fārābī's view of the subject term"), _t("zarûrî kübrâ ile müntic, netîce zarûriyye", "productive; necessary with a necessary major"),
              [_mood(1, ("A", M1), ("A", D1), ("A", D1))], "f1_possible"),
         _pos(_t("Müntic sayanlar", "Those who count it productive"), _t("mutlaka veya dâime kübrâ ile mümkine-i âmme", "a general possible with an absolute or perpetual major"),
              [_mood(1, ("A", M1), ("A", b), ("A", M1)) for b in (A1, D2)], "f1_possible_result"),
         _pos(_t("Fiiliyyeti şart koşanlar", "Those who require actuality"), _t("akîm", "sterile"), [_mood(1, ("A", M1), ("A", b), None) for b in (D1, D2, A1, M1)], "f1_possible"),
     ],
     "note": _t("Makinenin Fârâbî sütunu mutlaka ve dâime kübrâda daha kuvvetli netîce verir, çünkü kübrâyı da “M olması mümkin olan her şey” diye okur.",
                "The machine's Fārābī column gives a stronger conclusion with absolute and perpetual majors, since it reads the major too as about everything that can be M.")},
    {"id": "f2_nec", "topic": "sekl2", "title": _t("İkinci şekilde zarûrî öncül", "A necessary premise in Figure 2"),
     "positions": [
         _pos(_t("İbn Sînâ ve ilk mantıkçılar", "Avicenna and the earliest logicians"), _t("tek zarûrî öncül yeter: netîce zarûriyye", "one necessary premise is enough: the conclusion is necessary"),
              [_mood(2, ("A", a), ("E", b), ("E", D1)) for a, b in ((D1, D1), (D1, D2), (D2, D1), (D1, A1), (A1, D1))], "f2_nec"),
         _pos(SK, _t("netîce dâime", "the conclusion is perpetual"),
              [_mood(2, ("A", a), ("E", b), ("E", D2)) for a, b in ((D1, D1), (D1, D2), (D2, D1), (D1, A1), (A1, D1))], "f2_nec"),
     ],
     "note": _t("Makinenin kudemâ ve Fârâbî sütunları ancak iki öncül de zarûrî iken zarûriyye verir; nakledilen söz daha geniştir.",
                "The machine's Qudamāʾ and Fārābī columns give a necessary conclusion only when both premises are necessary; the reported position is wider.")},
    {"id": "f2_mashruta", "topic": "sekl2", "title": _t("İkinci şekilde iki meşrûta", "Two mashrūṭas in Figure 2"),
     "positions": [_pos(_t("Mahmûl vasfa zarûrî ise", "If the predicate is necessary to the description"), _t("meşrûta-i âmme", "a general mashrūṭa"),
                        [_mood(2, ("A", a), ("E", b), ("E", W1)) for a, b in ((W1, W1), (W1, C1), (C1, C1))], "f2_mashruta")],
     "why": "f2_mashruta_proviso",
     "note": _t("Metin hükmü meşrûtanın okunuşuna bağlar. Makinenin örfiyye-i âmme netîcesi daha zayıftır ve her okuyuşta geçerlidir.",
                "The text ties the result to how the mashrūṭa is read. The machine's ʿurfiyya ʿāmma is weaker and holds on every reading.")},
    {"id": "f2_waqti", "topic": "sekl2", "title": _t("İkinci şekilde vaktiyye suğrâ, meşrûta kübrâ", "A waqtiyya minor with a mashrūṭa major in Figure 2"),
     "positions": [
         _pos(SK, _t("vaktiyye-i mutlaka", "an absolute waqtiyya"), [_mood(2, ("A", C5), ("E", b), ("E", T1)) for b in (W1, C1)], "f2_waqti"),
         _pos(_t("Aynı yerdeki itirâz (sâhibi matbû metinde açık değil)", "The objection in the same place (the printed text does not say whose)"),
              _t("vaktiyye çıkmaz; mutlaka-i âmme kalır", "no waqtiyya; a general absolute remains"), [_mood(2, ("A", C5), ("E", b), ("E", A1)) for b in (W1, C1)], "f2_waqti_against"),
     ]},
    {"id": "f4_moods", "topic": "sekl4", "title": _t("Dördüncü şeklin sonraki darbları", "The later moods of Figure 4"),
     "positions": [
         _pos(_t("Kâtibî, Risâle (Şemsiyye müellifi)", "al-Kātibī, Risāla (author of the Shamsiyya)"), _t("sekizinci darb: (E, I) → O", "the eighth mood: (E, I) → O"),
              [_mood(4, ("E", C1), ("I", W2), ("O", C2))], "f4_eight"),
         _pos(_t("Sirâcüddin el-Urmevî", "Sirāj al-Dīn al-Urmawī"), _t("cüz'î sâlibe hâssa ise müntic", "productive if the particular negative is a khāṣṣa"),
              [_mood(4, ("O", C1), ("A", D1), "any"), _mood(4, ("A", D1), ("O", C1), "any")], "f4_six_seven"),
     ],
     "note": _t("Gelenbevî'nin sekiz darbının sonraki üçü burada Kâtibî ve Sirâc'a nispetle geçer.", "The three later moods of Gelenbevî's eight are found here, ascribed to al-Kātibī and Sirāj.")},
)


@lru_cache(maxsize=1)
def rule_quotes() -> dict[str, dict[str, Any]]:
    return json.loads(DEFAULT_RULE_QUOTES_PATH.read_text(encoding="utf-8"))


def _premises(case: Case) -> list[tuple[str, str, str, str]]:
    p = case[0]
    if len(p) == 2:
        return [("S", "P", *p)]
    figure, minor, major = p
    return get_checker().mood(figure, *minor, *major)


def machine_result(school: str, case: Case) -> tuple[str, str] | None:
    props = [Proposition.make(a, b, Form(f), m) for a, b, f, m in _premises(case)]
    if len(props) == 1:
        got = ImmediateInferenceEngine(school=school).convert_simple(props[0]).converse
    else:
        got = QiyasEngine(school=school).evaluate(Syllogism(Figure(case[0][0]), *props)).conclusion
    return to_prop(got)[2:] if got else None  # type: ignore[return-value]


def _holds(case: Case, reading: str, wasf: str) -> bool:
    """Is the reported result right on this reading? For "does not convert": is there truly no converse?"""
    chk, prem, result = EverySize(reading, wasf), _premises(case), case[1]
    s, p = ("P", "S") if len(prem) == 1 else ("S", "P")
    if result is None or result == "any":
        # A conversion keeps the quality, so an affirmative with a true negative consequence still "does not convert".
        kinds = ("AI" if prem[0][2] in "AI" else "EO") if len(prem) == 1 else "AEIO"
        found = any(f in kinds for f, _ in chk.valid_conclusions(prem, s, p))
        return found if result == "any" else not found
    return chk.valid(prem, (s, p, *result))


@lru_cache(maxsize=1)
def compare() -> list[dict[str, Any]]:
    """Every rule with its positions, the columns that agree, and the readings on which it holds."""
    q = rule_quotes()
    out = []
    for rule in RULES:
        rows = []
        for pos in rule["positions"]:
            agree = {}
            for school in LogicSchool:
                got = [machine_result(school.value, c) for c in pos["cases"]]
                agree[school.value] = sum(g is not None if c[1] == "any" else g == c[1] for g, c in zip(got, pos["cases"]))
            holds = [{"subject": r, "wasf": w} for r in READINGS for w in WASF_READINGS if all(_holds(c, r, w) for c in pos["cases"])]
            rows.append({"holders": pos["holders"], "result": pos["result"], "quote": q[pos["quote"]], "cases": len(pos["cases"]),
                         "machine": agree, "agrees": [s for s, n in agree.items() if n == len(pos["cases"])],
                         "holds_on": holds, "holds_everywhere": len(holds) == len(READINGS) * len(WASF_READINGS)})
        out.append({"id": rule["id"], "topic": rule["topic"], "title": rule["title"], "positions": rows,
                    "why": q[rule["why"]] if "why" in rule else None, "note": rule.get("note")})
    return out
