"""A study path that follows the learner's mistakes.

No questions are stored: each is generated from a seed, answered by the engine, and kept only if the
independent checker agrees. Wrong options carry the mistake that produces them, so a wrong answer
says what went wrong, and that mistake comes back in the next questions.

The server keeps nothing. The browser sends the learner's history and gets the next question.
"""

from __future__ import annotations

import random
from functools import lru_cache
from typing import Any

from .corpus import SOURCE_STATUS
from .immediate import ImmediateInferenceEngine
from .independent_audit import check_mood, get_checker, restriction_propositions, to_prop
from .universal_proof import EverySize
from .independent_check import COMPOUNDS, SIMPLES
from .modalities import ALL_CORE_MODALITY_IDS, get_modality
from .propositions import Form, Proposition
from .syllogism import Figure, QiyasEngine, Syllogism
from .umur_amme import QUESTIONS, _istisnai_valid

SCHOOL = "shamsiyya_gelenbevi"
TERM_ORDER = {1: (("S", "M"), ("M", "P")), 2: (("S", "M"), ("P", "M")), 3: (("M", "S"), ("M", "P")), 4: (("M", "S"), ("P", "M"))}
CORE_SIMPLE = tuple(m for m in ALL_CORE_MODALITY_IDS if m in SIMPLES)
CORE_COMPOUND = tuple(m for m in ALL_CORE_MODALITY_IDS if m in COMPOUNDS)


def _t(tr: str, en: str) -> dict[str, str]:
    return {"tr": tr, "en": en}


LESSONS: tuple[dict[str, Any], ...] = (
    {"id": "simple", "needs": (), "title": _t("Basît cihetler ve kuvvetleri", "The simple modes and their strength"),
     "text": _t("Basît kaziyye tek hüküm taşır. Dört soru sorun: hüküm zarûrî mi, dâimî mi, fiilî mi, mümkin mi? Zât var oldukça mı, vasıf sürdükçe mi, belli bir vakitte mi? Daha kuvvetli olan, daha zayıf olanı gerektirir; tersi doğru değildir.",
                "A simple proposition carries one judgement. Ask: is it necessary, perpetual, actual or possible? As long as the essence exists, as long as the description holds, or at some time? The stronger entails the weaker, never the reverse."),
     "books": "Burhân s. 330–348 · Tehzîb s. 8 · Tahrîr, 2. makale 3. fasıl"},
    {"id": "compound", "needs": ("simple",), "title": _t("Mürekkeb cihetler", "The compound modes"),
     "text": _t("Mürekkeb kaziyye iki hükümdür: bir asıl ve bir kayıt. “Lâ-dâimen” kaydı, keyfiyeti ters ve kemmiyeti aynı olan bir mutlaka-i âmmedir; “lâ-bi'z-zarûre” kaydı ise bir mümkine-i âmmedir.",
                "A compound proposition is two judgements: a base and a restriction. “Not always” is a general absolute of opposite quality and the same quantity; “not necessarily” is a general possible of opposite quality."),
     "books": "Burhân s. 350–358 · Tehzîb s. 8"},
    {"id": "contradiction", "needs": ("simple",), "title": _t("Tenâkuz", "Contradiction"),
     "text": _t("Nakîz üç şeyi değiştirir: kemmiyet, keyfiyet ve cihet. Zarûretin nakîzi imkân, devâmın nakîzi ıtlâktır. Vasıf ve vakit kaydı ise kalır.",
                "A contradictory changes three things: quantity, quality and mode. Necessity is answered by possibility, perpetuity by actuality. The reference to the description or to the time stays."),
     "books": "Burhân s. 420 · Tehzîb s. 9 · Tahrîr, 3. makale 1. fasıl"},
    {"id": "conversion", "needs": ("contradiction",), "title": _t("Aks-i müstevî", "Conversion"),
     "text": _t("Terimler yer değiştirir; keyfiyet ve doğruluk korunur. Mûcebeler cüz'î olarak akseder. Sâlibe-i külliye yalnız devâm taşıyan altı kaziyyede akseder; sâlibe-i cüz'iyye yalnız iki hâssada akseder.",
                "The terms change places; quality and truth are kept. Affirmatives convert to particulars. A universal negative converts only in the six modes that carry perpetuity; a particular negative only in the two special (khāṣṣa) modes."),
     "books": "Burhân s. 408 · Tehzîb s. 10 · Tahrîr, 3. makale 2. fasıl"},
    {"id": "conditions", "needs": (), "title": _t("Dört şeklin şartları", "The conditions of the four figures"),
     "text": _t("Birinci: suğrâ mûcebe, kübrâ küllî. İkinci: öncüller keyfiyette farklı, kübrâ küllî. Üçüncü: suğrâ mûcebe, öncüllerden biri küllî. Dördüncünün şartları daha karışıktır; birinciye çevirerek düşünün.",
                "First: minor affirmative, major universal. Second: premises of different quality, major universal. Third: minor affirmative, one premise universal. The fourth is more tangled; think by reducing it to the first."),
     "books": "Burhân s. 516, 529 · Tehzîb s. 11"},
    {"id": "mixed1", "needs": ("compound", "conditions"), "title": _t("Birinci şeklin muhtelitâtı", "Mixed modes in the first figure"),
     "text": _t("Suğrâ fiilî olmalıdır. Netîce kübrâya uyar; ancak kübrâ dört vasfiyyeden biriyse suğrâya uyar: suğrânın kaydı ve ona özel zarûret atılır, kübrâda lâ-devâm varsa eklenir.",
                "The minor must be actual. The conclusion follows the major, unless the major is one of the four descriptionals: then it follows the minor, dropping the minor's restriction and its own necessity, and adding the major's “not always” if it has one."),
     "books": "Burhân s. 534–536 · Tahrîr, muhtelitât"},
    {"id": "mixed2", "needs": ("mixed1", "conversion"), "title": _t("İkinci şeklin muhtelitâtı", "Mixed modes in the second figure"),
     "text": _t("Ya suğrâ dâimî olmalı ya da kübrâ sâlibesi akseden altıdan biri. Mümkine yalnız zarûriyye veya meşrûta ile kullanılır. Bir öncülde zâtî devâm varsa netîce dâimedir.",
                "Either the minor is perpetual, or the major is one of the six whose negative converts. A possible premise works only with a necessary or conditional (mashrūṭa) one. If a premise has essential perpetuity, the conclusion is perpetual."),
     "books": "Burhân s. 541 · Tahrîr, muhtelitât"},
    {"id": "mixed34", "needs": ("mixed2",), "title": _t("Üçüncü ve dördüncü şekil", "The third and fourth figures"),
     "text": _t("Üçüncü şekilde suğrâ fiilî olmalıdır; netîce kübrâya, kübrâ vasfiyye ise suğrânın aksine uyar. Dördüncü şekilde ircâ yolunu bulun: hangi öncülün aksi sizi bildiğiniz bir şekle götürür?",
                "In the third figure the minor must be actual; the conclusion follows the major, or the converse of the minor when the major is descriptional. In the fourth look for the reduction: which premise, once converted, takes you to a figure you know?"),
     "books": "Burhân s. 529, 534–536 · Tehzîb s. 11"},
    {"id": "istisnai", "needs": (), "title": _t("Kıyâs-ı istisnâî", "Conditional syllogisms"),
     "text": _t("Muttasılada iki adım geçerlidir: mukaddemi koymak tâlîyi koyar; tâlîyi kaldırmak mukaddemi kaldırır. Öteki ikisi netîce vermez.",
                "From “if A then C” two steps are valid: asserting A gives C; denying C denies A. The other two give nothing."),
     "books": "Burhân s. 485–486 · Tehzîb s. 13"},
    {"id": "umur", "needs": ("conditions", "istisnai"), "title": _t("Umûr-ı âmme: itiraz nereye?", "The general questions: where does the objection strike?"),
     "text": _t("Kelâm delilinde itirazın yerini bulmak yarım cevaptır. Bir öncüle karşı mı (men‘), orta terimin iki anlama gelmesine mi, yoksa delil kabul edilse bile netîceye mi (nakz, mu‘âraza)?",
                "In a kalām argument, locating the objection is half the answer. Is it against a premise (manʿ), against a middle term used in two senses, or against the conclusion even if the argument is granted (naqḍ, muʿāraḍa)?"),
     "books": "Tehzîb s. 19–33 · es-Sahâif s. 73–152"},
)
LESSON_BY_ID = {lesson["id"]: lesson for lesson in LESSONS}

MISTAKES: dict[str, dict[str, str]] = {
    "wrong_direction": _t("Zayıftan kuvvetliye geçtiniz. Umumî olan hususî olanı gerektirmez.", "You went from the weaker to the stronger. The more general does not entail the more specific."),
    "restriction_quality": _t("Kaydın keyfiyeti asıldan ters olmalıdır.", "The restriction must have the opposite quality to the base."),
    "restriction_mode": _t("Lâ-devâm mutlaka, lâ-zarûret mümkine verir; ikisi karıştırıldı.", "“Not always” gives an absolute, “not necessarily” a possible; you swapped them."),
    "kept_quantity": _t("Nakîzde kemmiyet de değişmelidir; küllînin karşısına cüz'î gelir.", "Quantity must change too: a universal is contradicted by a particular."),
    "mode_not_dualised": _t("Cihet kendi nakîzine çevrilmedi.", "The mode was not turned into its opposite."),
    "lost_description": _t("Vasıf veya vakit kaydı kayboldu ya da eklendi.", "The reference to the description or to the time was lost or added."),
    "converted_universally": _t("Mûcebe külliye küllî olarak aksetmez: “her insan hayvandır”dan “her hayvan insandır” çıkmaz.", "A universal affirmative does not convert universally: “every man is an animal” does not give “every animal is a man”."),
    "kept_mode": _t("Kaziyyenin cihetini akiste aynen korudunuz; burada korunmaz.", "You kept the original mode in the converse; it is not preserved here."),
    "does_not_convert": _t("Bu kaziyye akseder; “aksetmez” dediniz.", "This proposition does convert; you said it does not."),
    "converts_anyway": _t("Bu kaziyye aksetmez: karşı örneği vardır.", "This proposition does not convert: there is a countermodel."),
    "missed_condition": _t("Şekil şartlarından biri eksik.", "One of the figure's conditions is missing."),
    "saw_no_conclusion": _t("Şartlar tamam; bu darb netîce verir.", "The conditions are met; this mood does yield a conclusion."),
    "followed_minor": _t("Netîceyi suğrânın cihetine uydurdunuz.", "You gave the conclusion the minor's mode."),
    "followed_major": _t("Netîceyi kübrânın cihetine uydurdunuz.", "You gave the conclusion the major's mode."),
    "too_strong": _t("Bu, öncüllerden çıkandan fazlasını söylüyor.", "This says more than follows from the premises."),
    "too_weak": _t("Bu doğrudur, ama daha kuvvetlisi çıkar.", "This is true, but something stronger follows."),
    "other_mode": _t("Bu cihet öncüllerden çıkmaz.", "This mode does not follow from the premises."),
    "invalid_step": _t("Tâlîyi koymak veya mukaddemi kaldırmak netîce vermez.", "Asserting the consequent or denying the antecedent yields nothing."),
    "valid_step_missed": _t("Bu geçerli iki adımdan biridir.", "This is one of the two valid steps."),
    "wrong_target": _t("İtiraz başka bir yere yöneliktir.", "The objection is aimed elsewhere."),
}

FORM_NAMES = {"A": _t("Küllî mûcebe", "Universal affirmative"), "E": _t("Küllî sâlibe", "Universal negative"),
              "I": _t("Cüz'î mûcebe", "Particular affirmative"), "O": _t("Cüz'î sâlibe", "Particular negative")}


def _mode_label(m: str) -> dict[str, str]:
    lab = get_modality(m).label
    return {"tr": lab.tr, "en": lab.en, "ar": lab.ar}


def _claim(form: str, m: str) -> dict[str, str]:
    lab = _mode_label(m)
    return {"tr": f"{FORM_NAMES[form]['tr']}, {lab['tr']}", "en": f"{FORM_NAMES[form]['en']}, {lab['en']}", "ar": lab["ar"]}


def _prop_text(subject: str, predicate: str, form: str, m: str) -> dict[str, str]:
    return Proposition.make(subject, predicate, Form(form), m).as_dict()["rendered"]


Option = tuple[str, dict[str, str], str]  # id, label, the mistake it shows ("" for the right answer)


def _make(skill: str, prompt: dict[str, str], options: list[Option], why: dict[str, str], rng: random.Random,
          given: list[dict[str, str]] | None = None) -> dict[str, Any]:
    unique: dict[str, Option] = {}
    for o in options:
        unique.setdefault(o[0], o)
    chosen = list(unique.values())[:4]
    rng.shuffle(chosen)
    answer = next(o[0] for o in options if not o[2])
    return {"skill": skill, "prompt": prompt, "given": given or [], "options": chosen, "answer": answer, "why": why}


def _q_simple(rng: random.Random) -> dict[str, Any] | None:
    chk, a = EverySize(), rng.choice(CORE_SIMPLE)

    def entails(x: str, y: str) -> bool:  # the checker, not the lattice: the lattice omits some true entailments
        return chk.valid([("S", "P", "A", x)], ("S", "P", "A", y))

    follows = [m for m in CORE_SIMPLE if m != a and entails(a, m)]
    not_follows = [m for m in CORE_SIMPLE if m != a and not entails(a, m)]
    if not follows or len(not_follows) < 3:
        return None
    right = rng.choice(follows)
    wrong = rng.sample(not_follows, 3)
    return _make("simple", _t("Bu kaziyye doğruysa, aynı terimlerle hangisi de kesin doğrudur?", "If this is true, which of these must also be true of the same terms?"),
                 [(right, _mode_label(right), "")] + [(m, _mode_label(m), "wrong_direction" if entails(m, a) else "other_mode") for m in wrong],
                 _t(f"{_mode_label(a)['tr']}, {_mode_label(right)['tr']} kaziyyesinden ehastır; onu gerektirir.", f"{_mode_label(a)['en']} is stronger than {_mode_label(right)['en']} and entails it."),
                 rng, [_prop_text("S", "P", "A", a)])


def _q_compound(rng: random.Random) -> dict[str, Any] | None:
    m, form = rng.choice(CORE_COMPOUND), rng.choice("AEIO")
    base, rest = restriction_propositions(("S", "P", form, m))
    other = "mumkina_amma" if rest[3] == "mutlaqa_amma" else "mutlaqa_amma"
    right = f"{rest[2]}:{rest[3]}"
    return _make("compound", _t("Bu kaziyyenin kaydı hangi hükmü ekler?", "Which judgement does this proposition's restriction add?"),
                 [(right, _claim(rest[2], rest[3]), ""), (f"{form}:{rest[3]}", _claim(form, rest[3]), "restriction_quality"),
                  (f"{rest[2]}:{other}", _claim(rest[2], other), "restriction_mode"), (f"{form}:{other}", _claim(form, other), "restriction_quality")],
                 _t(f"Asıl: {_claim(base[2], base[3])['tr']}. Kayıt: {_claim(rest[2], rest[3])['tr']}.", f"Base: {_claim(base[2], base[3])['en']}. Restriction: {_claim(rest[2], rest[3])['en']}."),
                 rng, [_prop_text("S", "P", form, m)])


def _q_contradiction(rng: random.Random) -> dict[str, Any] | None:
    m, form = rng.choice(CORE_SIMPLE), rng.choice("AEIO")
    res = ImmediateInferenceEngine().contradict(Proposition.make("S", "P", Form(form), m))
    c = to_prop(res.contradictory)
    if not EverySize().contradictory(("S", "P", form, m), c):
        return None
    contrary = {"O": "E", "I": "A", "A": "I", "E": "O"}[c[2]]
    swap = {"mutlaqa_amma": "hiniyya_mutlaqa", "mumkina_amma": "hiniyya_mumkina", "hiniyya_mutlaqa": "mutlaqa_amma", "hiniyya_mumkina": "mumkina_amma",
            "waqtiyya_mumkina": "mumkina_amma", "daima_mumkina": "mumkina_amma", "daruriyya_mutlaqa": "mashruta_amma", "daima_mutlaqa": "urfiyya_amma"}.get(c[3], "mutlaqa_amma")
    return _make("contradiction", _t("Bu kaziyyenin nakîzi hangisidir?", "Which is the contradictory of this proposition?"),
                 [(f"{c[2]}:{c[3]}", _claim(c[2], c[3]), ""), (f"{contrary}:{c[3]}", _claim(contrary, c[3]), "kept_quantity"),
                  (f"{c[2]}:{m}", _claim(c[2], m), "mode_not_dualised"), (f"{c[2]}:{swap}", _claim(c[2], swap), "lost_description")],
                 _t(res.rule_tr, res.rule_en), rng, [_prop_text("S", "P", form, m)])


NONE_LABEL = {"tr": "Aksetmez", "en": "It does not convert", "ar": "لا تنعكس"}


def _q_conversion(rng: random.Random) -> dict[str, Any] | None:
    chk = EverySize()
    m, form = rng.choice(ALL_CORE_MODALITY_IDS), rng.choice("AAEEEIO")
    src = ("S", "P", form, m)
    res = ImmediateInferenceEngine().convert_simple(Proposition.make("S", "P", Form(form), m))
    valid = chk.valid_conclusions([src], "P", "S")
    options: list[Option]
    if res.converse is None:
        if valid:
            return None  # the tables and the checker differ here; not a fair question
        options = [("none", NONE_LABEL, "")] + [(f"{f}:{x}", _claim(f, x), "converts_anyway") for f, x in ((form, m), ("I" if form in "AI" else "O", "mutlaqa_amma"), (form, "mumkina_amma"))]
    else:
        c = to_prop(res.converse)[2:]
        if c not in chk.strongest(valid, "P", "S"):
            return None
        options = [(f"{c[0]}:{c[1]}", _claim(*c), "")]
        for f, x, why in ((form, m, "converted_universally" if form == "A" else "kept_mode"), (c[0], m, "kept_mode"),
                          (c[0], "mumkina_amma", "too_weak"), (c[0], "daruriyya_mutlaqa", "too_strong")):
            if (f, x) == c:
                continue
            ok = chk.valid([src], ("P", "S", f, x))
            if ok and not chk.valid([("P", "S", *c)], ("P", "S", f, x)):
                continue  # valid and not weaker: would be a second right answer
            options.append((f"{f}:{x}", _claim(f, x), "too_weak" if ok else why))
        options.insert(3, ("none", NONE_LABEL, "does_not_convert"))
    return _make("conversion", _t("Bu kaziyyenin aks-i müstevîsi (P – S) hangisidir?", "What is the converse (P – S) of this proposition?"),
                 options, _t(res.rule_tr, res.rule_en), rng, [_prop_text("S", "P", form, m)])


def _mood(fig: int, f1: str, m1: str, f2: str, m2: str):
    a, b = TERM_ORDER[fig]
    return QiyasEngine(school=SCHOOL).evaluate(Syllogism(Figure(fig), Proposition.make(*a, Form(f1), m1), Proposition.make(*b, Form(f2), m2)))


YES, NO = {"tr": "Netîce verir", "en": "It yields a conclusion", "ar": "منتج"}, {"tr": "Netîce vermez", "en": "It yields nothing", "ar": "عقيم"}


def _q_conditions(rng: random.Random) -> dict[str, Any] | None:
    fig = rng.choice((1, 2, 3, 4))
    # one premise pair in two is productive, so that guessing does not pay
    pairs = [(a, b) for a in "AEIO" for b in "AEIO"]
    want = rng.random() < 0.5
    rng.shuffle(pairs)
    for f1, f2 in pairs:
        res = _mood(fig, f1, "daruriyya_mutlaqa", f2, "daruriyya_mutlaqa")
        if res.is_productive == want:
            break
    second = check_mood(SCHOOL, fig, f1, "daruriyya_mutlaqa", f2, "daruriyya_mutlaqa")
    if second["verdict"] != "agree":
        return None
    a, b = TERM_ORDER[fig]
    options = [("yes", YES, "" if want else "missed_condition"), ("no", NO, "saw_no_conclusion" if want else "")]
    why = (_t(f"Netîce: {FORM_NAMES[res.conclusion.form.value]['tr']} (S – P).", f"Conclusion: {FORM_NAMES[res.conclusion.form.value]['en']} (S – P).")
           if want else _t(res.failure_reason_tr, res.failure_reason_en))
    q = _make("conditions", _t(f"{fig}. şekil: bu iki öncül S – P hakkında netîce verir mi?", f"Figure {fig}: do these premises yield a conclusion about S – P?"), options, why, rng,
              [_prop_text(*a, f1, "daruriyya_mutlaqa"), _prop_text(*b, f2, "daruriyya_mutlaqa")])
    return q


def _q_mixed(skill: str, figures: tuple[int, ...], rng: random.Random) -> dict[str, Any] | None:
    chk, fig = EverySize(), rng.choice(figures)
    f1, f2 = rng.choice([(a, b) for a in "AEIO" for b in "AEIO" if _mood(fig, a, "daruriyya_mutlaqa", b, "daruriyya_mutlaqa").is_productive])
    m1, m2 = rng.choice(ALL_CORE_MODALITY_IDS), rng.choice(ALL_CORE_MODALITY_IDS)
    res = _mood(fig, f1, m1, f2, m2)
    second = check_mood(SCHOOL, fig, f1, m1, f2, m2)
    if second["verdict"] != "agree" or (not res.is_productive and rng.random() < 0.5):
        return None
    prem = get_checker().mood(fig, f1, m1, f2, m2)
    a, b = TERM_ORDER[fig]
    given = [_prop_text(*a, f1, m1), _prop_text(*b, f2, m2)]
    none = {"tr": "Netîce vermez", "en": "Nothing follows", "ar": "عقيم"}
    prompt = _t(f"{fig}. şekil: netîcenin (S – P) ciheti nedir?", f"Figure {fig}: what is the mode of the conclusion (S – P)?")
    if not res.is_productive:
        options = [("none", none, "")] + [(m, _mode_label(m), "missed_condition") for m in dict.fromkeys((m1, m2, "mumkina_amma", "mutlaqa_amma"))]
        return _make(skill, prompt, options, _t(res.failure_reason_tr, res.failure_reason_en), rng, given)
    cf, cm = to_prop(res.conclusion)[2:]
    if (cf, cm) not in chk.strongest(chk.valid_conclusions(prem, "S", "P")):
        return None  # the books' rule gives less than follows; a sharp learner would be marked wrong
    options = [(cm, _mode_label(cm), "")]
    for m, why in ((m2, "followed_major"), (m1, "followed_minor"), ("daruriyya_mutlaqa", "too_strong"), ("mutlaqa_amma", "other_mode"), ("mumkina_amma", "too_weak"), ("daima_mutlaqa", "too_strong")):
        if m == cm or m not in SIMPLES and m not in COMPOUNDS:
            continue
        ok = chk.valid(prem, ("S", "P", cf, m))
        if ok and not chk.valid([("S", "P", cf, cm)], ("S", "P", cf, m)):
            continue
        options.append((m, _mode_label(m), "too_weak" if ok else why))
    options.insert(3, ("none", none, "saw_no_conclusion"))
    how = res.proof_steps[-1] if res.proof_steps else None
    return _make(skill, prompt, options, _t(how.tr, how.en) if how else _claim(cf, cm), rng, given)


def _q_istisnai(rng: random.Random) -> dict[str, Any] | None:
    step = rng.choice(("affirm_antecedent", "deny_consequent", "affirm_consequent", "deny_antecedent"))
    ok = _istisnai_valid(step)
    subject = rng.choice((("güneş doğmuşsa", "gündüzdür", "güneş doğmamıştır", "gündüz değildir", "güneş doğmuştur", "the sun is up", "it is day"),
                          ("bu insansa", "hayvandır", "bu insan değildir", "hayvan değildir", "bu insandır", "this is a man", "it is an animal")))
    neg = {"the sun is up": "the sun is not up", "it is day": "it is not day", "this is a man": "this is not a man", "it is an animal": "it is not an animal"}
    tr = {"affirm_antecedent": subject[4], "deny_consequent": subject[3], "affirm_consequent": subject[1], "deny_antecedent": subject[2]}[step]
    en = {"affirm_antecedent": subject[5], "deny_consequent": neg[subject[6]], "affirm_consequent": subject[6], "deny_antecedent": neg[subject[5]]}[step]
    names = {"affirm_antecedent": _t("mukaddemi koymak", "asserting the antecedent"), "deny_consequent": _t("tâlîyi kaldırmak", "denying the consequent"),
             "affirm_consequent": _t("tâlîyi koymak", "asserting the consequent"), "deny_antecedent": _t("mukaddemi kaldırmak", "denying the antecedent")}[step]
    return _make("istisnai", _t("Bu iki öncülden bir netîce çıkar mı?", "Does anything follow from these two premises?"),
                 [("yes", YES, "" if ok else "invalid_step"), ("no", NO, "valid_step_missed" if ok else "")],
                 _t(f"Bu, {names['tr']}tır; {'geçerlidir' if ok else 'netîce vermez'}.", f"This is {names['en']}; it is {'valid' if ok else 'not valid'}."), rng,
                 [_t(f"Eğer {subject[0]}, {subject[1]}.", f"If {subject[5]}, {subject[6]}."), _t(tr[0].upper().replace("I", "İ") + tr[1:] + "." if tr[0] == "i" else tr[0].upper() + tr[1:] + ".", en[0].upper() + en[1:] + ".")])


TARGETS = {
    "minor": _t("Suğrâya (küçük öncüle)", "The minor premise"), "major": _t("Kübrâya (büyük öncüle)", "The major premise"),
    "middle": _t("Orta terimin iki anlama gelmesine", "A middle term used in two senses"),
    "form": _t("Delilin gösterdiği şeyin türüne: fark zihindedir", "What kind of difference the argument shows: only one in the mind"),
    "conclusion": _t("Netîceye: öncüller kabul edilse de dâvâ tamamlanmaz veya çürür", "The conclusion: even with the premises granted, the thesis fails or is not reached"),
    "consequent": _t("Tâlîye: şart cümlesinin sonucu gerekmez", "The consequent: it does not follow from the condition"),
}


def _q_umur(rng: random.Random) -> dict[str, Any] | None:
    q = rng.choice(QUESTIONS)
    o = rng.choice(q["objections"])
    arg = next(a for a in q["arguments"] if a["id"] == o["against"])
    if o["targets"] == "form":
        return None
    pool = ["consequent", "conclusion", "middle"] if arg["kind"] == "istisnai" else ["minor", "major", "middle", "conclusion"]
    options: list[Option] = [(o["targets"], TARGETS[o["targets"]], "")] + [(t, TARGETS[t], "wrong_target") for t in pool if t != o["targets"]]
    if arg["kind"] == "istisnai":
        given = [_t(f"Delil: {arg['antecedent']['tr']}, {arg['consequent']['tr']}.", f"Argument: {arg['antecedent']['en']}, {arg['consequent']['en']}.")]
    else:
        given = [_t(f"Delil: S = {arg['S']['tr']}; M = {arg['M']['tr']}; P = {arg['P']['tr']} ({arg['figure']}. şekil).",
                    f"Argument: S = {arg['S']['en']}; M = {arg['M']['en']}; P = {arg['P']['en']} (figure {arg['figure']}).")]
    given.append(_t(f"İtiraz: {o['text']['tr']}", f"Objection: {o['text']['en']}"))
    why = o["reply"] or q["modern"]["breaks"]
    prefix = _t("Verilen cevap: ", "The reply given: ") if o["reply"] else _t("Konunun modern tarafı: ", "On the modern side: ")
    return _make("umur", _t(f"{q['title']['tr']} İtiraz delilin neresine yöneliktir?", f"{q['title']['en']} Where does the objection strike?"), options,
                 _t(prefix["tr"] + why["tr"], prefix["en"] + why["en"]), rng, given) | {"question_id": q["id"]}


GENERATORS = {
    "simple": _q_simple, "compound": _q_compound, "contradiction": _q_contradiction, "conversion": _q_conversion,
    "conditions": _q_conditions, "mixed1": lambda r: _q_mixed("mixed1", (1,), r), "mixed2": lambda r: _q_mixed("mixed2", (2,), r),
    "mixed34": lambda r: _q_mixed("mixed34", (3, 4), r), "istisnai": _q_istisnai, "umur": _q_umur,
}


@lru_cache(maxsize=2048)
def _generate(skill: str, seed: int) -> dict[str, Any]:
    rng = random.Random(f"{skill}:{seed}")
    for _ in range(400):
        q = GENERATORS[skill](rng)
        if q is not None and len(q["options"]) >= 2 and any(o[0] == q["answer"] for o in q["options"]):
            return q
    raise RuntimeError(f"no question for {skill}")


# Bayesian knowledge tracing: P(known) starts at START; a right answer may be a guess, a wrong one a slip.
START, LEARN, SLIP = 0.2, 0.15, 0.1
MASTERED = 0.85


def mastery(history: list[dict[str, Any]]) -> dict[str, float]:
    known = {lesson["id"]: START for lesson in LESSONS}
    for h in history:
        s = h.get("skill")
        if s not in known:
            continue
        p, guess = known[s], 0.5 if s in ("conditions", "istisnai") else 0.25
        if h.get("right"):
            p = p * (1 - SLIP) / (p * (1 - SLIP) + (1 - p) * guess)
        else:
            p = p * SLIP / (p * SLIP + (1 - p) * (1 - guess))
        known[s] = p + (1 - p) * LEARN
    return {k: round(v, 3) for k, v in known.items()}


def next_skill(history: list[dict[str, Any]], rng: random.Random) -> tuple[str, str]:
    """The next lesson and the reason: a repeated mistake, a review, or the next step of the path."""
    known = mastery(history)
    recent = [h.get("skill") for h in history[-1:]]
    last_wrong = next((h for h in reversed(history[-4:]) if not h.get("right") and h.get("skill") in known), None)
    if last_wrong and known[last_wrong["skill"]] < MASTERED and history[-1] is not last_wrong:
        return last_wrong["skill"], "repeat"
    done = [s for s in known if known[s] >= MASTERED]
    if done and history and len(history) % 5 == 0:
        last_seen = {s: max((i for i, h in enumerate(history) if h.get("skill") == s), default=-1) for s in done}
        return min(done, key=lambda s: last_seen[s]), "review"
    open_ = [x["id"] for x in LESSONS if known[x["id"]] < MASTERED and all(known[n] >= MASTERED for n in x["needs"])]
    if open_:
        started = [s for s in open_ if any(h.get("skill") == s for h in history)]
        return (started or open_)[0], "path"
    return rng.choice([s for s in known if s not in recent]), "review"


def public_question(skill: str, seed: int) -> dict[str, Any]:
    q = _generate(skill, seed)
    return {"skill": skill, "seed": seed, "prompt": q["prompt"], "given": q["given"], "question_id": q.get("question_id"),
            "options": [{"id": o[0], "label": o[1]} for o in q["options"]]}


def next_question(history: list[dict[str, Any]], *, lesson: str | None = None, seed: int | None = None) -> dict[str, Any]:
    seed = random.randrange(1 << 30) if seed is None else seed
    skill, reason = (lesson, "chosen") if lesson else next_skill(history, random.Random(seed))
    if skill not in GENERATORS:
        raise KeyError(skill)
    if reason == "repeat":  # look for a question where the same mistake is possible again
        wanted = next(h.get("mistake") for h in reversed(history) if not h.get("right") and h.get("skill") == skill)
        for i in range(12):
            if any(o[2] == wanted for o in _generate(skill, seed + i)["options"]):
                seed += i
                break
    return {**public_question(skill, seed), "reason": reason, "mastery": mastery(history), "lesson": LESSON_BY_ID[skill]}


def grade(skill: str, seed: int, answer: str) -> dict[str, Any]:
    q = _generate(skill, seed)
    chosen = next((o for o in q["options"] if o[0] == answer), None)
    if chosen is None:
        raise KeyError(answer)
    right = answer == q["answer"]
    return {"right": right, "answer": q["answer"], "answer_label": next(o[1] for o in q["options"] if o[0] == q["answer"]),
            "mistake": chosen[2] or None, "mistake_text": MISTAKES.get(chosen[2]), "why": q["why"],
            "status": "derived", "status_label": SOURCE_STATUS["derived"]}


def path(history: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    history = history or []
    known = mastery(history)
    answered = {x["id"]: sum(h.get("skill") == x["id"] for h in history) for x in LESSONS}
    return {"mastered_at": MASTERED, "lessons": [
        {**x, "needs": list(x["needs"]), "mastery": known[x["id"]], "answered": answered[x["id"]], "open": all(known[n] >= MASTERED for n in x["needs"])} for x in LESSONS]}
