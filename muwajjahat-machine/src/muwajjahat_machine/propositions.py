"""Categorical modal propositions, terms, and disjunctive contradictories."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .modalities import Modality, ModalityKind, get_modality
from .terminology import FORMS


class Quantity(str, Enum):
    UNIVERSAL = "universal"    # كلي / Küllî
    PARTICULAR = "particular"  # جزئي / Cüz'î


class Quality(str, Enum):
    AFFIRMATIVE = "affirmative"  # موجب / Mûceb
    NEGATIVE = "negative"        # سالب / Sâlib


class Form(str, Enum):
    A = "A"  # Universal Affirmative
    E = "E"  # Universal Negative
    I = "I"  # Particular Affirmative
    O = "O"  # Particular Negative

    @property
    def quantity(self) -> Quantity:
        return Quantity.UNIVERSAL if self in (Form.A, Form.E) else Quantity.PARTICULAR

    @property
    def quality(self) -> Quality:
        return Quality.AFFIRMATIVE if self in (Form.A, Form.I) else Quality.NEGATIVE

    @property
    def is_universal(self) -> bool:
        return self in (Form.A, Form.E)

    @property
    def is_particular(self) -> bool:
        return self in (Form.I, Form.O)

    @property
    def is_affirmative(self) -> bool:
        return self in (Form.A, Form.I)

    @property
    def is_negative(self) -> bool:
        return self in (Form.E, Form.O)

    def flip_both(self) -> Form:
        """Contradictory form: A <-> O, E <-> I."""
        return {Form.A: Form.O, Form.O: Form.A, Form.E: Form.I, Form.I: Form.E}[self]

    def flip_quality(self) -> Form:
        return {Form.A: Form.E, Form.E: Form.A, Form.I: Form.O, Form.O: Form.I}[self]

    def to_particular(self) -> Form:
        return {Form.A: Form.I, Form.E: Form.O, Form.I: Form.I, Form.O: Form.O}[self]

    @classmethod
    def from_qq(cls, quantity: Quantity, quality: Quality) -> Form:
        if quantity == Quantity.UNIVERSAL:
            return Form.A if quality == Quality.AFFIRMATIVE else Form.E
        return Form.I if quality == Quality.AFFIRMATIVE else Form.O


@dataclass(frozen=True, slots=True)
class Term:
    """A categorical subject or predicate term, optionally term-negated (maʿdūla)."""

    name: str
    negated: bool = False

    def negate(self) -> Term:
        return Term(name=self.name, negated=not self.negated)

    def render(self, lang: str = "en") -> str:
        if not self.negated:
            return self.name
        if lang == "ar":
            return f"لا-{self.name}"
        if lang == "tr":
            return f"lâ-{self.name}"
        return f"non-{self.name}"

    def as_dict(self) -> dict:
        return {"name": self.name, "negated": self.negated}


@dataclass(frozen=True, slots=True)
class Proposition:
    """A modalized categorical proposition (Qadiyya Hamliyya Muwajjaha)."""

    subject: Term
    predicate: Term
    form: Form
    modality: Modality

    @classmethod
    def make(
        cls,
        subject: str | Term,
        predicate: str | Term,
        form: str | Form,
        modality: str | Modality,
    ) -> Proposition:
        s = Term(subject) if isinstance(subject, str) else subject
        p = Term(predicate) if isinstance(predicate, str) else predicate
        f = Form(form) if isinstance(form, str) else form
        m = get_modality(modality) if isinstance(modality, str) else modality
        return cls(subject=s, predicate=p, form=f, modality=m)

    @property
    def quantity(self) -> Quantity:
        return self.form.quantity

    @property
    def quality(self) -> Quality:
        return self.form.quality

    def decompose(self) -> tuple[Proposition, Proposition | None]:
        """Decomposes a murakkaba proposition into its two basita parts.

        For a universal murakkaba (A or E), the first part retains the proposition's
        form, and the second (restriction) part has the SAME subject and predicate,
        the SAME quantity (or particular if specified; for universal A/E in Shamsiyya
        the lā-dawām/lā-ḍarūra restriction applies to every/some depending on reading:
        specifically in Shamsiyya, A/E murakkaba entails the opposite quality with
        the restriction modality of the SAME quantity for universal A/E, and SAME
        particularity for I/O).
        Wait: Let's be 100% exact per Taḥrīr / Burhān-ı Gelenbevî:
          - Universal A (kullī): "Every S is P [base], and NO S is P [restriction]"?
            Yes! For example, Mashrūṭa Khāṣṣa A ("Every writer moves fingers necessarily while writing, not perpetually")
            means: Every S is P (Mashrūṭa ʿĀmma) AND No S is P perpetually (i.e., Every S is NOT-P at some time: Muṭlaqa ʿĀmma E!).
            Wait: check Particular I (baʿḍī): "Some S is P [base] AND that same some is NOT P at some time" -> O (Muṭlaqa ʿĀmma)!
            That is why in Taḥrīr:
              - A (kullī mūjiba) -> A(base) ∧ E(restriction)  [both universal!]
              - E (kullī sāliba) -> E(base) ∧ A(restriction)  [both universal!]
              - I (juzʾī mūjiba) -> I(base) ∧ O(restriction)  [both particular (referring to the same some)!]
              - O (juzʾī sāliba) -> O(base) ∧ I(restriction)  [both particular (referring to the same some)!]
            In all four cases: restriction_form = self.form.flip_quality()!
        """
        if self.modality.kind != ModalityKind.MURAKKABA or not self.modality.base_modality_id:
            return self, None
        base_mod = get_modality(self.modality.base_modality_id)
        rest_mod = get_modality(self.modality.restriction_modality_id or "mutlaqa_amma")
        base_prop = Proposition(self.subject, self.predicate, self.form, base_mod)
        rest_prop = Proposition(self.subject, self.predicate, self.form.flip_quality(), rest_mod)
        return base_prop, rest_prop

    def render(self, lang: str = "en") -> str:
        s_str = self.subject.render(lang)
        p_str = self.predicate.render(lang)
        if lang == "ar":
            q_word = {
                Form.A: f"كل {s_str} هو {p_str}",
                Form.E: f"لا شيء من {s_str} بـ{p_str}",
                Form.I: f"بعض {s_str} هو {p_str}",
                Form.O: f"بعض {s_str} ليس بـ{p_str}",
            }[self.form]
            return f"{q_word} ({self.modality.label.ar})"
        if lang == "tr":
            q_word = {
                Form.A: f"Her {s_str}, {p_str}'dir",
                Form.E: f"Hiçbir {s_str}, {p_str} değildir",
                Form.I: f"Bazı {s_str}, {p_str}'dir",
                Form.O: f"Bazı {s_str}, {p_str} değildir",
            }[self.form]
            return f"{q_word} [{self.modality.label.tr}]"
        q_word = {
            Form.A: f"Every {s_str} is {p_str}",
            Form.E: f"No {s_str} is {p_str}",
            Form.I: f"Some {s_str} is {p_str}",
            Form.O: f"Some {s_str} is not {p_str}",
        }[self.form]
        return f"{q_word} [{self.modality.label.en}]"

    def short_code(self) -> str:
        return f"{self.form.value}({self.subject.render('en')}, {self.predicate.render('en')}) [{self.modality.id}]"

    def as_dict(self) -> dict:
        return {
            "subject": self.subject.as_dict(),
            "predicate": self.predicate.as_dict(),
            "form": self.form.value,
            "form_label": FORMS[self.form.value].as_dict(),
            "modality": self.modality.id,
            "modality_label": self.modality.label.as_dict(),
            "rendered": {
                "ar": self.render("ar"),
                "tr": self.render("tr"),
                "en": self.render("en"),
            },
        }


@dataclass(frozen=True, slots=True)
class DisjunctiveProposition:
    """Inclusive disjunction (Manfaṣila Māniʿat al-Khuluww) representing contradiction of a murakkaba."""

    left: Proposition
    right: Proposition

    def render(self, lang: str = "en") -> str:
        if lang == "ar":
            return f"إما ({self.left.render('ar')}) أو ({self.right.render('ar')})"
        if lang == "tr":
            return f"Ya ({self.left.render('tr')}) yahut ({self.right.render('tr')})"
        return f"Either ({self.left.render('en')}) OR ({self.right.render('en')})"

    def as_dict(self) -> dict:
        return {
            "type": "disjunction",
            "ar_type": "منفصلة مانعة الخلو",
            "tr_type": "Munfasıla-i Mâniatü'l-Hulüv",
            "en_type": "Inclusive Disjunction (Māniʿat al-Khuluww)",
            "left": self.left.as_dict(),
            "right": self.right.as_dict(),
            "rendered": {
                "ar": self.render("ar"),
                "tr": self.render("tr"),
                "en": self.render("en"),
            },
        }
