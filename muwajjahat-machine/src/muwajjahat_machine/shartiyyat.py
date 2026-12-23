"""Hypothetical / Conditional & Disjunctive Syllogisms (Sharṭiyyāt & Qiyās Istithnāʾī).

Implements Burhān-ı Gelenbevî (pp. 547–590) and Taḥrīr al-Qawāʿid al-Manṭiqiyya:
- Qiyās Istithnāʾī (Modus Ponens / Tollens for Muttaṣila; all 8 moods of Munfaṣila)
- Qiyās Iqtirānī Sharṭī (Muttaṣilatayn across 4 Figures — strictly 5 moods in Fig 4!)
- Kıyâs-ı Mukassem (Constructive Dilemma combining Munfaṣila + Ḥamliyya majors)
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import re

from .modalities import ModalityLattice
from .propositions import Form, Proposition
from .syllogism import Figure


class ConditionalRelation(str, Enum):
    LUZUMIYYA = "luzumiyya"      # لزومية / Lüzûmiyye (causal/essential implication)
    ITTIFAQIYYA = "ittifaqiyya"  # اتفاقية / İttifâkıyye (coincidental/material implication)


class DisjunctionType(str, Enum):
    HAQIQIYYA = "haqiqiyya"              # حقيقية (ممانعة الجمع والخلو) — exclusive & exhaustive (XOR)
    MANIAT_AL_JAM = "maniat_al_jam"      # مانعة الجمع — cannot both be true (NAND-like)
    MANIAT_AL_KHULUWW = "maniat_al_khuluww"  # مانعة الخلو — cannot both be false (OR-like)


@dataclass(frozen=True, slots=True)
class ConditionalProposition:
    """A conditional hypothetical proposition (Qaḍiyya Sharṭiyya Muttaṣila)."""

    antecedent: str
    consequent: str
    form: Form = Form.A
    relation: ConditionalRelation = ConditionalRelation.LUZUMIYYA

    def render(self, lang: str = "en") -> str:
        rel_ar = "لزوماً" if self.relation == ConditionalRelation.LUZUMIYYA else "اتفاقاً"
        rel_tr = "Lüzûmî" if self.relation == ConditionalRelation.LUZUMIYYA else "İttifâkî"
        rel_en = "Luzūmiyya" if self.relation == ConditionalRelation.LUZUMIYYA else "Ittifāqiyya"
        if lang == "ar":
            q = {
                Form.A: f"كلما كان ({self.antecedent}) كان ({self.consequent})",
                Form.E: f"ليس البتة إذا كان ({self.antecedent}) كان ({self.consequent})",
                Form.I: f"قد يكون إذا كان ({self.antecedent}) كان ({self.consequent})",
                Form.O: f"قد لا يكون إذا كان ({self.antecedent}) كان ({self.consequent})",
            }[self.form]
            return f"{q} [{rel_ar}]"
        if lang == "tr":
            q = {
                Form.A: f"Her ne zaman ({self.antecedent}) olsa ({self.consequent}) olur",
                Form.E: f"Hiçbir zaman ({self.antecedent}) olduğunda ({self.consequent}) olmaz",
                Form.I: f"Bazen ({self.antecedent}) olduğunda ({self.consequent}) olur",
                Form.O: f"Bazen ({self.antecedent}) olduğunda ({self.consequent}) olmaz",
            }[self.form]
            return f"{q} [{rel_tr}]"
        q = {
            Form.A: f"Whenever ({self.antecedent}) then ({self.consequent})",
            Form.E: f"Never if ({self.antecedent}) then ({self.consequent})",
            Form.I: f"Sometimes if ({self.antecedent}) then ({self.consequent})",
            Form.O: f"Sometimes if ({self.antecedent}) then not ({self.consequent})",
        }[self.form]
        return f"{q} [{rel_en}]"

    def as_dict(self) -> dict:
        return {
            "antecedent": self.antecedent,
            "consequent": self.consequent,
            "form": self.form.value,
            "relation": self.relation.value,
            "rendered": {
                "ar": self.render("ar"),
                "tr": self.render("tr"),
                "en": self.render("en"),
            },
        }


@dataclass(frozen=True, slots=True)
class DisjunctiveHypothetical:
    """A disjunctive hypothetical proposition (Qaḍiyya Sharṭiyya Munfaṣila)."""

    branches: tuple[str, ...]
    form: Form = Form.A
    disj_type: DisjunctionType = DisjunctionType.HAQIQIYYA
    relation: ConditionalRelation = ConditionalRelation.LUZUMIYYA

    def render(self, lang: str = "en") -> str:
        t_ar = {
            DisjunctionType.HAQIQIYYA: "حقيقية",
            DisjunctionType.MANIAT_AL_JAM: "مانعة الجمع",
            DisjunctionType.MANIAT_AL_KHULUWW: "مانعة الخلو",
        }[self.disj_type]
        t_tr = {
            DisjunctionType.HAQIQIYYA: "Hakîkıyye",
            DisjunctionType.MANIAT_AL_JAM: "Mâniatü'l-Cem'",
            DisjunctionType.MANIAT_AL_KHULUWW: "Mâniatü'l-Hulüv",
        }[self.disj_type]
        if lang == "ar":
            return f"إما ({' ) أو ( '.join(self.branches)}) [{t_ar}]"
        if lang == "tr":
            return f"Ya ({' ) yahut ( '.join(self.branches)}) [{t_tr}]"
        return f"Either ({') OR ('.join(self.branches)}) [{self.disj_type.value}]"

    def as_dict(self) -> dict:
        return {
            "branches": list(self.branches),
            "form": self.form.value,
            "disj_type": self.disj_type.value,
            "relation": self.relation.value,
            "rendered": {
                "ar": self.render("ar"),
                "tr": self.render("tr"),
                "en": self.render("en"),
            },
        }


class IstithnaiEngine:
    """Evaluates Qiyās Istithnāʾī (Exceptive / Reduplicative Syllogisms)."""

    def evaluate_conditional(self, cond: ConditionalProposition, action: str) -> dict:
        """Evaluate conditional Istithnāʾī.

        action in:
          - assert_antecedent (وضع المقدم -> وضع التالي / Modus Ponens)
          - deny_consequent   (رفع التالي -> رفع المقدم / Modus Tollens)
          - assert_consequent (وضع التالي -> عقيم / Fallacy of Affirming Consequent)
          - deny_antecedent   (رفع المقدم -> عقيم / Fallacy of Denying Antecedent)
        """
        valid_actions = ("assert_antecedent", "deny_consequent", "assert_consequent", "deny_antecedent")
        if action not in valid_actions:
            raise ValueError(f"action must be one of {valid_actions}")

        if cond.form != Form.A:
            return {
                "is_productive": False,
                "rule": "sterile_non_universal_shartiyya",
                "conclusion": None,
                "explanation": {
                    "ar": "القياس الاستثنائي من المتصلة يشترط أن تكون الشرطية موجبة كلية.",
                    "tr": "Muttasıla istisnâî kıyâsta şartıyyenin mûcebe-i külliye olması şarttır.",
                    "en": "Conditional Istithnāʾī requires a universal affirmative conditional (Form A).",
                },
            }

        if action == "assert_antecedent":
            return {
                "is_productive": True,
                "rule": "wad_al_muqaddam",
                "conclusion": {"statement": cond.consequent, "asserted": True},
                "explanation": {
                    "ar": f"استثناء عين المقدم ({cond.antecedent}) ينتج عين التالي ({cond.consequent}).",
                    "tr": f"Ayn-ı mukaddemin ({cond.antecedent}) istisnâsı ayn-ı tâlîyi ({cond.consequent}) intâc eder.",
                    "en": f"Asserting antecedent ({cond.antecedent}) yields consequent ({cond.consequent}) [Modus Ponens].",
                },
            }
        if action == "deny_consequent":
            return {
                "is_productive": True,
                "rule": "raf_al_tali",
                "conclusion": {"statement": f"not ({cond.antecedent})", "asserted": False, "target": cond.antecedent},
                "explanation": {
                    "ar": f"استثناء نقيض التالي (رفع {cond.consequent}) ينتج نقيض المقدم (رفع {cond.antecedent}).",
                    "tr": f"Nakîz-ı tâlînin (ref‘-i {cond.consequent}) istisnâsı nakîz-ı mukaddemi (ref‘-i {cond.antecedent}) intâc eder.",
                    "en": f"Denying consequent ({cond.consequent}) yields denial of antecedent ({cond.antecedent}) [Modus Tollens].",
                },
            }
        if action == "assert_consequent":
            return {
                "is_productive": False,
                "rule": "sterile_wad_al_tali",
                "conclusion": None,
                "explanation": {
                    "ar": "استثناء عين التالي عقيم لجواز أن يكون التالي أعم من المقدم.",
                    "tr": "Ayn-ı tâlînin istisnâsı akîmdir; tâlî mukaddemden e‘amm olabilir.",
                    "en": "Sterile: asserting consequent does not entail antecedent (fallacy of affirming consequent).",
                },
            }
        return {
            "is_productive": False,
            "rule": "sterile_raf_al_muqaddam",
            "conclusion": None,
            "explanation": {
                "ar": "استثناء نقيض المقدم عقيم لجواز قيام التالي بسبب آخر.",
                "tr": "Nakîz-ı mukaddemin istisnâsı akîmdir; tâlî başka sebeple de bulunabilir.",
                "en": "Sterile: denying antecedent does not deny consequent (fallacy of denying antecedent).",
            },
        }

    def evaluate_disjunctive(
        self,
        disj: DisjunctiveHypothetical,
        branch_index: int,
        asserted: bool,
    ) -> dict:
        """Evaluate disjunctive Istithnāʾī across Ḥaqīqiyya, Māniʿat al-Jamʿ, and Māniʿat al-Khuluww."""
        if not (0 <= branch_index < len(disj.branches)):
            raise IndexError("branch_index out of range")
        if disj.form != Form.A:
            return {
                "is_productive": False,
                "rule": "sterile_non_universal_munfasila",
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط إيجاب المنفصلة وكليتها.",
                    "tr": "Munfasılanın mûcebe-i külliye olması şarttır.",
                    "en": "Disjunctive Istithnāʾī requires a universal affirmative disjunction (Form A).",
                },
            }

        chosen = disj.branches[branch_index]
        others = [b for i, b in enumerate(disj.branches) if i != branch_index]

        if asserted:
            # Asserting one branch denies the others iff exclusion holds (Haqiqiyya or Mani'at al-Jam')
            if disj.disj_type in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_JAM):
                denied = [f"not ({b})" for b in others]
                return {
                    "is_productive": True,
                    "rule": "istithna_wad_in_jam",
                    "conclusion": {"statement": " AND ".join(denied), "denied_branches": others},
                    "explanation": {
                        "ar": f"استثناء عين ({chosen}) في المنفصلة المانعة الجمع ينتج نقيض الباقي ({', '.join(others)}).",
                        "tr": f"Mâni‘atü'l-cem‘de ({chosen})'in isbâtı diğerlerinin nefyini ({', '.join(others)}) intâc eder.",
                        "en": f"Asserting ({chosen}) denies the remaining branch(es): {', '.join(others)}.",
                    },
                }
            return {
                "is_productive": False,
                "rule": "sterile_wad_in_maniat_khuluww",
                "conclusion": None,
                "explanation": {
                    "ar": "مانعة الخلو تجوز الجمع بين الطرفين، فلا ينتج استثناء العين نقيض الآخر.",
                    "tr": "Mâni‘atü'l-hulüvde iki tarafın ictimâı câiz olduğundan birinin isbâtı diğerini nefyetmez.",
                    "en": "Sterile: Māniʿat al-Khuluww (inclusive OR) allows multiple branches to hold together.",
                },
            }

        # Denying one branch asserts remaining disjunction iff exhaustiveness holds (Haqiqiyya or Mani'at al-Khuluww)
        if disj.disj_type in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_KHULUWW):
            stmt = others[0] if len(others) == 1 else f"Either ({') OR ('.join(others)})"
            return {
                "is_productive": True,
                "rule": "istithna_raf_in_khuluww",
                "conclusion": {"statement": stmt, "asserted_branches": others},
                "explanation": {
                    "ar": f"رفع ({chosen}) في المنفصلة المانعة الخلو ينتج إثبات الباقي ({stmt}).",
                    "tr": f"Mâni‘atü'l-hulüvde ({chosen})'in ref‘i kalan tarafın ({stmt}) sübûtunu intâc eder.",
                    "en": f"Denying ({chosen}) establishes the remaining alternative: {stmt}.",
                },
            }
        return {
            "is_productive": False,
            "rule": "sterile_raf_in_maniat_jam",
            "conclusion": None,
            "explanation": {
                "ar": "مانعة الجمع تجوز الخلو عن الطرفين معاً، فلا ينتج رفع العين ثبوت الآخر.",
                "tr": "Mâni‘atü'l-cem‘de iki tarafın birlikte kalkması câiz olduğundan birinin ref‘i diğerini isbât etmez.",
                "en": "Sterile: Māniʿat al-Jamʿ (NAND-like) allows all branches to be false simultaneously.",
            },
        }


def _split_polarity(clause: str) -> tuple[bool, str]:
    """Return (is_negated, normalized_core) for hypothetical branches in EN/TR/AR."""
    s = clause.strip()
    is_neg = False
    for pat in (
        r"^(?:not|¬)\s+(.+)$",
        r"^(?:non-|lâ-|la-)\s*(.+)$",
        r"^ليس\s+(.+)$",
    ):
        m = re.match(pat, s, flags=re.IGNORECASE)
        if m:
            is_neg = True
            s = m.group(1).strip()
            break
    if not is_neg:
        m_tr = re.match(r"^(.+?)\s+(?:değildir|degildir|değil|degil|olmaz)$", s, flags=re.IGNORECASE)
        if m_tr:
            is_neg = True
            s = m_tr.group(1).strip()
    return is_neg, re.sub(r"\s+", " ", s).strip().casefold()


def _negate_display(clause: str) -> str:
    s = clause.strip()
    m = re.match(r"^(?:not|¬)\s+(.+)$", s, flags=re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m_tr = re.match(r"^(.+?)\s+(?:değildir|degildir|değil|degil)$", s, flags=re.IGNORECASE)
    if m_tr:
        return m_tr.group(1).strip()
    return f"not ({s})"


class IqtiraniShartiEngine:
    """Evaluates Qiyās Iqtirānī Sharṭī (Muttaṣilatayn & Kıyâs-ı Mukassem) per Burhān-ı Gelenbevî."""

    def __init__(self) -> None:
        self.lattice = ModalityLattice()

    def evaluate_muttasilatayn(
        self,
        figure: Figure,
        minor: ConditionalProposition,
        major: ConditionalProposition,
    ) -> dict:
        """Evaluate syllogism of two conditional propositions (Gelenbevî pp. 548–550).

        Note Gelenbevî p. 550: Figure 4 has strictly 5 moods (no O-conversion for conditionals),
        and the relation is Luzūmiyya iff both premises are Luzūmiyya.
        """
        mf, mjf = minor.form, major.form
        conc_rel = (
            ConditionalRelation.LUZUMIYYA
            if (minor.relation == ConditionalRelation.LUZUMIYYA and major.relation == ConditionalRelation.LUZUMIYYA)
            else ConditionalRelation.ITTIFAQIYYA
        )

        # Determine S and P across Figures 1–4
        if figure == Figure.FIRST:
            # Minor: A -> M, Major: M -> C  => A -> C
            valid = mf.is_affirmative and mjf.is_universal
            conc_form = Form.from_qq(mf.quantity, mjf.quality) if valid else None
            ant, cons = minor.antecedent, major.consequent
        elif figure == Figure.SECOND:
            # Minor: A -> M, Major: C -> M => A -> C
            valid = (mf.quality != mjf.quality) and mjf.is_universal
            conc_form = (Form.E if mf.is_universal else Form.O) if valid else None
            ant, cons = minor.antecedent, major.antecedent
        elif figure == Figure.THIRD:
            # Minor: M -> A, Major: M -> C => A -> C
            valid = mf.is_affirmative and (mf.is_universal or mjf.is_universal)
            conc_form = (Form.I if mjf.is_affirmative else Form.O) if valid else None
            ant, cons = minor.consequent, major.consequent
        else:
            # Figure 4: Minor M -> A, Major C -> M => A -> C (Strictly 5 classical moods per Gelenbevî p. 549-550!)
            f4_map = {
                (Form.A, Form.A): Form.I,
                (Form.A, Form.I): Form.I,
                (Form.E, Form.A): Form.E,
                (Form.A, Form.E): Form.O,
                (Form.I, Form.E): Form.O,
            }
            conc_form = f4_map.get((mf, mjf))
            valid = conc_form is not None
            ant, cons = minor.consequent, major.antecedent

        if not valid or conc_form is None:
            return {
                "is_productive": False,
                "figure": figure.value,
                "conclusion": None,
                "explanation": {
                    "ar": f"غير منتج في الشكل {figure.value} من الشرطيات المتصلة (وإنتاج الرابع محصور في الضروب الخمسة).",
                    "tr": f"Muttasıla şartıyyelerde {figure.value}. şeklin bu darbı akîmdir (4. şekil yalnız 5 darbta münticdir).",
                    "en": f"Sterile in Figure {figure.value} for conditional syllogisms (Fig. 4 is restricted to the 5 classical moods).",
                },
            }

        conc = ConditionalProposition(antecedent=ant, consequent=cons, form=conc_form, relation=conc_rel)
        return {
            "is_productive": True,
            "figure": figure.value,
            "conclusion": conc.as_dict(),
            "explanation": {
                "ar": f"ينتج متصلة ({conc_form.value}) بجهة ({conc_rel.value}) تبعاً لأخس المقدمتين.",
                "tr": f"Mukaddimeteynin ehassına tâbi olarak ({conc_form.value}) ve ({conc_rel.value}) cihetiyle netîce verir.",
                "en": f"Productive: yields {conc_form.value} conditional with {conc_rel.value} relation (weakest of the two premises).",
            },
        }

    def evaluate_qiyas_mukassem(
        self,
        subject: str,
        disj_branches: list[str],
        disj_type: DisjunctionType,
        branch_majors: list[Proposition],
    ) -> dict:
        """Evaluate Kıyâs-ı Mukassem (Gelenbevî p. 586):

        Minor: Every `subject` is either B1 or B2 or ... or Bn (Māniʿat al-Khuluww / Ḥaqīqiyya).
        Majors: For every Bi, `Every Bi is P [mod_i]` (or `No Bi is P [mod_i]`).
        Conclusion: `Every subject is P` (or `No subject is P`) with strongest common consequence modality.
        """
        if disj_type not in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_KHULUWW):
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "شرط قياس المقسم كون المنفصلة حقيقية أو مانعة الخلو، ولا ينتج بمانعة الجمع فقط.",
                    "tr": "Kıyâs-ı mukassemde munfasılanın hakîkıyye veya mâni‘atü'l-hulüv olması şarttır.",
                    "en": "Qiyās al-Muqassam requires a Ḥaqīqiyya or Māniʿat al-Khuluww disjunction (exhaustive over cases).",
                },
            }
        if len(disj_branches) < 2 or len(disj_branches) != len(branch_majors):
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يجب تطابق عدد أجزاء الانفصال مع عدد الكبرى الحملية.",
                    "tr": "Munfasıla cüzleri ile hamlî kübrâların sayısı eşit olmalıdır.",
                    "en": "Number of disjunctive branches must match number of categorical major premises.",
                },
            }

        target_pred = branch_majors[0].predicate
        target_form = branch_majors[0].form
        if target_form not in (Form.A, Form.E):
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط في الشكل الأول للمقسم كلية الكبرى الحملية.",
                    "tr": "Mukassemde hamlî kübrâların külliye olması şarttır.",
                    "en": "All categorical major premises in Qiyās al-Muqassam must be universal (A or E).",
                },
            }

        for branch, maj in zip(disj_branches, branch_majors):
            if maj.subject.name != branch or maj.predicate != target_pred or maj.form != target_form:
                return {
                    "is_productive": False,
                    "conclusion": None,
                    "explanation": {
                        "ar": "يجب اتحاد المحمول والكيف والكلية في جميع الكبرى ومطابقة موضوعاتها لأجزاء المنفصلة.",
                        "tr": "Hamlî kübrâların mevzûları munfasıla cüzlerine mutâbık ve mahmûl ile keyf/kemleri müttehid olmalıdır.",
                        "en": "Each categorical major must match its branch subject and share the same universal form and predicate.",
                    },
                }

        common_mod = branch_majors[0].modality
        for maj in branch_majors[1:]:
            common_mod = self.lattice.strongest_common_consequence(common_mod, maj.modality, core_only=False)

        conc = Proposition.make(subject, target_pred, target_form, common_mod)
        return {
            "is_productive": True,
            "conclusion": conc.as_dict(),
            "explanation": {
                "ar": f"ينتج بالقياس المقسم: {conc.render('ar')}.",
                "tr": f"Kıyâs-ı mukassem ile netîce: {conc.render('tr')}.",
                "en": f"Productive via Qiyās al-Muqassam: {conc.render('en')}.",
            },
        }

    def evaluate_hamliyya_muttasila(
        self,
        cond: ConditionalProposition,
        cat_major: Proposition,
    ) -> dict:
        """Mixed Syllogism: Minor is Muttaṣila (If A then M), Major is Universal Ḥamliyya (Every/No M is P [mod])."""
        if cond.form != Form.A:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط إيجاب المتصلة الصغرى وكليتها.",
                    "tr": "Muttasıla suğrânın mûcebe-i külliye olması şarttır.",
                    "en": "Mixed conditional-categorical syllogism requires universal affirmative conditional minor (Form A).",
                },
            }
        if not cat_major.form.is_universal:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط كلية الكبرى الحملية في الاقتران المختلط.",
                    "tr": "Muhtelit iktirânda hamlî kübrânın külliye olması şarttır.",
                    "en": "Categorical major premise must be universal (A or E).",
                },
            }
        m_name = cat_major.subject.name
        if m_name.lower() not in cond.consequent.lower():
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يجب اشتراك تالي المتصلة مع موضوع الحملية الكبرى.",
                    "tr": "Muttasılanın tâlîsinde hamlî kübrânın mevzûu bulunmalıdır.",
                    "en": f"Middle term '{m_name}' must appear in the conditional's consequent.",
                },
            }

        conc_form = Form.A if cat_major.form == Form.A else Form.E
        new_cons = f"{m_name} is {cat_major.predicate.render('en')} [{cat_major.modality.label.en}]"
        if conc_form == Form.E:
            new_cons = f"{m_name} is not {cat_major.predicate.render('en')} [{cat_major.modality.label.en}]"
        conc = ConditionalProposition(
            antecedent=cond.antecedent,
            consequent=new_cons,
            form=Form.A,
            relation=cond.relation,
        )
        return {
            "is_productive": True,
            "conclusion": conc.as_dict(),
            "modality": cat_major.modality.id,
            "explanation": {
                "ar": f"ينتج من المتصلة والحملية متصلةً جديدةً بجهة ({cat_major.modality.label.ar}).",
                "tr": f"Muttasıla ile hamlîden ({cat_major.modality.label.tr}) cihetli yeni bir muttasıla netîce çıkar.",
                "en": f"Productive mixed conditional-categorical syllogism -> {conc.render('en')}.",
            },
        }

    def evaluate_munfasilatayn(
        self,
        disj1: DisjunctiveHypothetical,
        disj2: DisjunctiveHypothetical,
    ) -> dict:
        """Evaluate Qiyās Iqtirānī min al-Munfaṣilatayn (Two Disjunctives, Gelenbevî pp. 575–581)."""
        if disj1.form != Form.A or disj2.form != Form.A:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط إيجاب المنفصلتين وكليتهما (Form A).",
                    "tr": "Munfasılateyn kıyâsında her iki munfasılanın mûcebe-i külliye (A) olması şarttır.",
                    "en": "Two-disjunctive syllogism requires both premises to be universal affirmative (Form A).",
                },
            }
        if len(disj1.branches) != 2 or len(disj2.branches) != 2:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يتألف قياس المنفصلتين القياسي من منفصلتين ذاتَي جزأين.",
                    "tr": "İki cüzlü (ikili) munfasılalar arasında tam hadd-i evsat eşleşmesi kurulur.",
                    "en": "Binary (2-branch) disjunctions are required for clean middle-part elimination.",
                },
            }

        pol1 = [_split_polarity(b) for b in disj1.branches]
        pol2 = [_split_polarity(b) for b in disj2.branches]

        match_pair: tuple[int, int, bool] | None = None
        for i, (neg1, core1) in enumerate(pol1):
            for j, (neg2, core2) in enumerate(pol2):
                if core1 and core1 == core2:
                    complementary = neg1 != neg2
                    match_pair = (i, j, complementary)
                    if complementary:
                        break
            if match_pair and match_pair[2]:
                break

        if match_pair is None:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "لا يوجد جزء مشترك (أوسط) بين المنفصلتين.",
                    "tr": "İki munfasıla arasında müşterek bir cüz (orta terim) bulunamadı.",
                    "en": "No shared branch exists between the two disjunctive premises.",
                },
            }

        i, j, complementary = match_pair
        r1 = disj1.branches[1 - i]
        r2 = disj2.branches[1 - j]
        t1, t2 = disj1.disj_type, disj2.disj_type
        rel = (
            ConditionalRelation.LUZUMIYYA
            if (disj1.relation == ConditionalRelation.LUZUMIYYA and disj2.relation == ConditionalRelation.LUZUMIYYA)
            else ConditionalRelation.ITTIFAQIYYA
        )

        if complementary:
            # Exhaustive pair (Haqiqiyya / Khuluww) -> Maniat al-Khuluww (or Haqiqiyya if both Haqiqiyya)
            # Restrictive pair (Haqiqiyya / Jam) -> Maniat al-Jam
            if t1 == DisjunctionType.HAQIQIYYA and t2 == DisjunctionType.HAQIQIYYA:
                out_type = DisjunctionType.HAQIQIYYA
            elif t1 in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_KHULUWW) and t2 in (
                DisjunctionType.HAQIQIYYA,
                DisjunctionType.MANIAT_AL_KHULUWW,
            ):
                out_type = DisjunctionType.MANIAT_AL_KHULUWW
            elif t1 in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_JAM) and t2 in (
                DisjunctionType.HAQIQIYYA,
                DisjunctionType.MANIAT_AL_JAM,
            ):
                out_type = DisjunctionType.MANIAT_AL_JAM
            else:
                return {
                    "is_productive": False,
                    "conclusion": None,
                    "explanation": {
                        "ar": "لا ينتج من اجتماع مانعة الجمع فقط مع مانعة الخلو فقط دون حقيقية (الكلنبوي ص ٥٧٨).",
                        "tr": "Biri sırf mâni‘atü'l-cem‘, diğeri sırf mâni‘atü'l-hulüv olan iki munfasıladan netîce çıkmaz (Gelenbevî s. 578).",
                        "en": "Sterile: pure Māniʿat al-Jamʿ combined with pure Māniʿat al-Khuluww fails to produce a disjunction (Gelenbevî p. 578).",
                    },
                }

            conc = DisjunctiveHypothetical((r1, r2), form=Form.A, disj_type=out_type, relation=rel)
            return {
                "is_productive": True,
                "mode": "munfasilatayn_complementary",
                "eliminated_middle": disj1.branches[i],
                "conclusion": conc.as_dict(),
                "explanation": {
                    "ar": f"إذ وجد جزء مشترك متناقض ({disj1.branches[i]} / {disj2.branches[j]})، يُحذف وينتج: {conc.render('ar')}.",
                    "tr": f"Ortak cüzün müsbet/menfî tekâbülü ({disj1.branches[i]} ↔ {disj2.branches[j]}) hazfedilerek netîce hâsıl olur: {conc.render('tr')}.",
                    "en": f"Complementary middle branches ({disj1.branches[i]} vs. {disj2.branches[j]}) resolve to {conc.render('en')}.",
                },
            }

        # Same-polarity middle (M in both): productive when BOTH are Haqiqiyya -> yields conditional equivalence r1 <-> r2!
        if t1 == DisjunctionType.HAQIQIYYA and t2 == DisjunctionType.HAQIQIYYA:
            conc = ConditionalProposition(r1, r2, form=Form.A, relation=rel)
            return {
                "is_productive": True,
                "mode": "munfasilatayn_identical_haqiqiyya",
                "eliminated_middle": disj1.branches[i],
                "conclusion": conc.as_dict(),
                "explanation": {
                    "ar": f"كلتا المنفصلتين حقيقية واشتركتا في عين الجزء ({disj1.branches[i]}): يلزم التلازم بين الطرفين ({r1} ⇄ {r2}).",
                    "tr": f"İki hakîkıyye munfasıla aynı cüzde ({disj1.branches[i]}) ortaklaştığından iki taraf arasında mütekâbil lüzûm çıkar: {conc.render('tr')}.",
                    "en": f"Two Ḥaqīqiyya disjunctions sharing identical middle ({disj1.branches[i]}) entail equivalence: {conc.render('en')}.",
                },
            }

        return {
            "is_productive": False,
            "conclusion": None,
            "explanation": {
                "ar": "اتحاد الجزء المشترك في الإثبات دون حقيقية فيهما لا يوجب الإنتاج.",
                "tr": "Ortak cüz aynı keyfiyette olup iki öncül birden hakîkıyye olmadığından munfasılateyn netîce vermez.",
                "en": "Sterile: same-polarity shared branch only produces when both disjunctions are strictly Ḥaqīqiyya.",
            },
        }

    def evaluate_muttasila_plus_munfasila(
        self,
        cond: ConditionalProposition,
        disj: DisjunctiveHypothetical,
    ) -> dict:
        """Evaluate mixed Muttaṣila + Munfaṣila syllogism (Gelenbevî pp. 582–585)."""
        if cond.form != Form.A or disj.form != Form.A:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يشترط في المختلط من المتصلة والمنفصلة إيجاب المقدمتين وكليتهما (A).",
                    "tr": "Muttasıla ile munfasıla ihtilâtında her iki mukaddimenin külliye-i mûcebe (A) olması şarttır.",
                    "en": "Mixed conditional-disjunctive requires Form A for both premises.",
                },
            }
        if len(disj.branches) != 2:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "المنفصلة في هذا الاقتران ذات جزأين.",
                    "tr": "Bu iktirân için iki cüzlü munfasıla gerekir.",
                    "en": "Requires a binary (2-branch) disjunctive premise.",
                },
            }

        c_neg, c_core = _split_polarity(cond.consequent)
        b_pols = [_split_polarity(b) for b in disj.branches]
        match_idx = None
        same_sign = True
        for idx, (b_neg, b_core) in enumerate(b_pols):
            if b_core and b_core == c_core:
                match_idx = idx
                same_sign = (b_neg == c_neg)
                break

        if match_idx is None:
            return {
                "is_productive": False,
                "conclusion": None,
                "explanation": {
                    "ar": "يجب اشتراك تالي المتصلة مع أحد جزأي المنفصلة.",
                    "tr": "Muttasılanın tâlîsi munfasılanın cüzlerinden biriyle ortak olmalıdır.",
                    "en": "The conditional's consequent must match one branch of the disjunction.",
                },
            }

        other = disj.branches[1 - match_idx]
        rel = (
            ConditionalRelation.LUZUMIYYA
            if (cond.relation == ConditionalRelation.LUZUMIYYA and disj.relation == ConditionalRelation.LUZUMIYYA)
            else ConditionalRelation.ITTIFAQIYYA
        )

        # Case 1: Cond = A -> M, Disj has M & other (same_sign=True).
        # If Disj cannot both be true (Haqiqiyya / Maniat al-Jam), M rules out other => A -> not(other)
        if same_sign and disj.disj_type in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_JAM):
            conc = ConditionalProposition(cond.antecedent, _negate_display(other), form=Form.A, relation=rel)
            equiv_disj = DisjunctiveHypothetical((cond.antecedent, other), form=Form.A, disj_type=DisjunctionType.MANIAT_AL_JAM, relation=rel)
            return {
                "is_productive": True,
                "mode": "muttasila_munfasila_same_sign",
                "conclusion": conc.as_dict(),
                "equivalent_disjunction": equiv_disj.as_dict(),
                "explanation": {
                    "ar": f"بضم المتصلة إلى المنفصلة المانعة للجمع يُنتج لزوم نقيض الجزء الآخر: {conc.render('ar')}.",
                    "tr": f"Muttasıla tâlîsiyle mâni‘atü'l-cem‘/hakîkıyye cüzü örtüşünce diğer cüzün nakîzi lâzım gelir: {conc.render('tr')}.",
                    "en": f"Mixed A→M with ¬(M∧C) yields {conc.render('en')} (equiv. Māniʿat al-Jamʿ on {cond.antecedent}, {other}).",
                },
            }

        # Case 2: Cond = A -> M, Disj has ¬M & other (same_sign=False).
        # If Disj cannot both be false (Haqiqiyya / Maniat al-Khuluww), M forces ¬M false, so other holds => A -> other!
        if (not same_sign) and disj.disj_type in (DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_KHULUWW):
            conc = ConditionalProposition(cond.antecedent, other, form=Form.A, relation=rel)
            equiv_disj = DisjunctiveHypothetical((_negate_display(cond.antecedent), other), form=Form.A, disj_type=DisjunctionType.MANIAT_AL_KHULUWW, relation=rel)
            return {
                "is_productive": True,
                "mode": "muttasila_munfasila_complementary",
                "conclusion": conc.as_dict(),
                "equivalent_disjunction": equiv_disj.as_dict(),
                "explanation": {
                    "ar": f"بضم المتصلة إلى المنفصلة المانعة للخلو في نقيض التالي ينتج: {conc.render('ar')}.",
                    "tr": f"Tâlînin nakîzini ihtivâ eden mâni‘atü'l-hulüv/hakîkıyye ile diğer cüz netîce çıkar: {conc.render('tr')}.",
                    "en": f"Mixed A→M with (¬M ∨ C) resolves by hypothetical chain to {conc.render('en')}.",
                },
            }

        return {
            "is_productive": False,
            "conclusion": None,
            "explanation": {
                "ar": "نوع الانفصال هنا لا يوافق جهة التقابل مع تالي المتصلة للإنتاج.",
                "tr": "Seçilen munfasıla nev‘i (cem‘/hulüv), ortak cüzün müsbet/menfî durumu ile telif edilmediğinden kıyâs akîmdir.",
                "en": "Sterile: disjunction type does not match the polarity of the shared conditional consequent.",
            },
        }


class ShartiyyatImmediateEngine:
    """Tanāquḍ and ʿAks Mustawī for Conditional (Muttaṣila) and Disjunctive (Munfaṣila) propositions (Gelenbevî pp. 435–440)."""

    def contradict_conditional(self, cond: ConditionalProposition) -> dict:
        flipped = cond.form.flip_both()
        contra = ConditionalProposition(cond.antecedent, cond.consequent, flipped, cond.relation)
        return {
            "source": cond.as_dict(),
            "contradictory": contra.as_dict(),
            "rule": {
                "ar": "نقيض المتصلة موافق في الاتصال واللزوم/الاتفاق ومخالف في الكم والكيف (الكلنبوي ص ٤٣٥).",
                "tr": "Muttasılanın nakîzi ittisâl ve lüzûm/ittifâkta muvâfık, kem ve keyfde muhâliftir (Gelenbevî s. 435).",
                "en": "Conditional Tanāquḍ preserves relation (luzūm/ittifāq) while flipping quantity & quality (A↔O, E↔I).",
            },
        }

    def contradict_disjunctive(self, disj: DisjunctiveHypothetical) -> dict:
        flipped = disj.form.flip_both()
        contra = DisjunctiveHypothetical(disj.branches, flipped, disj.disj_type, disj.relation)
        return {
            "source": disj.as_dict(),
            "contradictory": contra.as_dict(),
            "rule": {
                "ar": "نقيض المنفصلة موافق في الانفصال والنوع (حقيقية/مانعة جمع/خلو) ومخالف في الكم والكيف.",
                "tr": "Munfasılanın nakîzi infisâl ve nev‘de muvâfık, kem ve keyfde muhâliftir.",
                "en": "Disjunctive Tanāquḍ preserves disjunction type while flipping quantity & quality (A↔O, E↔I).",
            },
        }

    def convert_conditional(self, cond: ConditionalProposition) -> dict:
        if cond.form == Form.O:
            return {
                "source": cond.as_dict(),
                "converts": False,
                "converse": None,
                "rule": {
                    "ar": "المتصلة السالبة الجزئية لا تنعكس.",
                    "tr": "Muttasıla sâlibe-i cüz'iyye mün‘akis olmaz (Gelenbevî s. 550).",
                    "en": "Particular negative conditional (Form O) does not convert.",
                },
            }
        target_form = Form.I if cond.form in (Form.A, Form.I) else Form.E
        converse = ConditionalProposition(cond.consequent, cond.antecedent, target_form, cond.relation)
        return {
            "source": cond.as_dict(),
            "converts": True,
            "converse": converse.as_dict(),
            "rule": {
                "ar": f"تنعكس المتصلة ({cond.form.value}) إلى ({target_form.value}) بتبديل المقدم والتالي.",
                "tr": f"Muttasıla ({cond.form.value}), mukaddem ile tâlînin tebdîliyle ({target_form.value}) olarak mün‘akis olur.",
                "en": f"Conditional ({cond.form.value}) converts to ({target_form.value}) by swapping antecedent and consequent.",
            },
        }

    def contrapose_conditional(self, cond: ConditionalProposition) -> dict:
        """ʿAks al-Naqīḍ (Contraposition) of a Universal Conditional: (A → B) ⊢ (¬B → ¬A) (Gelenbevî p. 551)."""
        if cond.form == Form.A:
            contra = ConditionalProposition(
                antecedent=_negate_display(cond.consequent),
                consequent=_negate_display(cond.antecedent),
                form=Form.A,
                relation=cond.relation,
            )
            return {
                "source": cond.as_dict(),
                "converts": True,
                "contrapositive": contra.as_dict(),
                "rule": {
                    "ar": "كلما صدق المقدم لزم التالي ⊢ كلما انتفى التالي انتفى المقدم (عكس النقيض الموافق في المتصلة — الكلنبوي ص ٥٥١).",
                    "tr": "Muttasıla A'nın aks-i nakîzi: Mukaddemden tâlî lâzım gelince, tâlînin ref‘inden mukaddemin ref‘i lâzım gelir (Gelenbevî s. 551).",
                    "en": "Universal conditional (Form A) contraposes by negating & swapping: (A → B) yields (¬B → ¬A).",
                },
            }
        if cond.form == Form.E:
            contra = ConditionalProposition(
                antecedent=_negate_display(cond.consequent),
                consequent=_negate_display(cond.antecedent),
                form=Form.I,
                relation=cond.relation,
            )
            return {
                "source": cond.as_dict(),
                "converts": True,
                "contrapositive": contra.as_dict(),
                "rule": {
                    "ar": "المتصلة السالبة الكلية تنعكس نقيضاً إلى جزئية موجبة في النقيضين.",
                    "tr": "Muttasıla küllî sâlibenin aks-i nakîz-i muhâlifi: Bazı (¬Tâlî) hâlinde (¬Mukaddem) olur.",
                    "en": "Universal negative conditional (Form E) contraposes to particular Form I on negated terms.",
                },
            }
        return {
            "source": cond.as_dict(),
            "converts": False,
            "contrapositive": None,
            "rule": {
                "ar": f"المتصلة ({cond.form.value}) لا ينضبط عكس نقيضها اللازم هنا.",
                "tr": f"Muttasıla ({cond.form.value}) cüz'î olup aks-i nakîz ile lüzûmî netîce vermez.",
                "en": f"Conditional form {cond.form.value} does not validly contrapose.",
            },
        }
