"""Avicennian Temporal-Modal Semantic Model-Checker & Vectorized 2,944-Mood Auditor."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np

from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES, ModalityKind, get_modality
from .propositions import Form, Proposition, Term


@dataclass(frozen=True, slots=True)
class AvicennianModel:
    """Finite relational temporal-modal structure (D, W, w0, T, t_spec, V)."""

    domain: tuple[int, ...]
    worlds: tuple[int, ...]
    actual_world: int
    times: tuple[int, ...]
    special_time: int
    extensions: dict[str, frozenset[tuple[int, int, int]]]

    def holds_term(self, term: Term, d: int, w: int, t: int) -> bool:
        in_ext = (d, w, t) in self.extensions.get(term.name, frozenset())
        return (not in_ext) if term.negated else in_ext

    def subject_instances_actual(self, subject: Term) -> list[int]:
        w0 = self.actual_world
        return [d for d in self.domain if any(self.holds_term(subject, d, w0, t) for t in self.times)]

    def subject_instances_possible(self, subject: Term) -> list[int]:
        return [
            d
            for d in self.domain
            if any(self.holds_term(subject, d, w, t) for w in self.worlds for t in self.times)
        ]

    def _individual_satisfies_simple(
        self,
        d: int,
        subject: Term,
        predicate: Term,
        mod_id: str,
        affirmative: bool,
    ) -> bool:
        w0 = self.actual_world
        ts = self.special_time

        def p_at(w: int, t: int) -> bool:
            val = self.holds_term(predicate, d, w, t)
            return val if affirmative else (not val)

        def s_at(w: int, t: int) -> bool:
            return self.holds_term(subject, d, w, t)

        if mod_id == "daruriyya_mutlaqa":
            return all(p_at(w, t) for w in self.worlds for t in self.times)
        if mod_id == "daima_mutlaqa":
            return all(p_at(w0, t) for t in self.times)
        if mod_id == "mashruta_amma":
            actual_s_times = [t for t in self.times if s_at(w0, t)]
            return all(p_at(w, t) for t in actual_s_times for w in self.worlds) and all(
                p_at(w, t) for w in self.worlds for t in self.times if s_at(w, t)
            )
        if mod_id == "urfiyya_amma":
            return all(p_at(w0, t) for t in self.times if s_at(w0, t))
        if mod_id == "hiniyya_mutlaqa":
            return any(p_at(w0, t) for t in self.times if s_at(w0, t))
        if mod_id == "hiniyya_mumkina":
            return any(p_at(w, t) for w in self.worlds for t in self.times if s_at(w0, t))
        if mod_id == "waqtiyya_mutlaqa":
            return all(p_at(w, ts) for w in self.worlds)
        if mod_id == "waqtiyya_mumkina":
            return any(p_at(w, ts) for w in self.worlds)
        if mod_id == "muntashira_mutlaqa":
            return any(all(p_at(w, t) for w in self.worlds) for t in self.times)
        if mod_id == "daima_mumkina":
            return all(any(p_at(w, t) for w in self.worlds) for t in self.times)
        if mod_id == "mutlaqa_amma":
            return any(p_at(w0, t) for t in self.times)
        if mod_id == "mumkina_amma":
            return any(p_at(w, t) for w in self.worlds for t in self.times)
        raise ValueError(f"Unsupported simple modality in semantics: {mod_id}")

    def evaluate(
        self,
        prop: Proposition,
        *,
        haqiqiyya_possible_subject: bool = False,
    ) -> bool:
        mod = prop.modality
        if mod.base_modality_id and mod.restriction_modality_id:
            base_mod = get_modality(mod.base_modality_id)
            rest_mod = get_modality(mod.restriction_modality_id)
            if mod.id == "urfiyya_la_daima_fil_bad":
                assert prop.form == Form.E
                base = Proposition(prop.subject, prop.predicate, Form.E, base_mod)
                rest = Proposition(prop.subject, prop.predicate, Form.I, rest_mod)
                return self.evaluate(base, haqiqiyya_possible_subject=haqiqiyya_possible_subject) and self.evaluate(
                    rest, haqiqiyya_possible_subject=haqiqiyya_possible_subject
                )
            base = Proposition(prop.subject, prop.predicate, prop.form, base_mod)
            rest = Proposition(prop.subject, prop.predicate, prop.form.flip_quality(), rest_mod)
            if prop.form.is_particular:
                subjs = self.subject_instances_actual(prop.subject)
                aff_base = prop.form.is_affirmative
                return any(
                    self._individual_satisfies_simple(d, prop.subject, prop.predicate, base.modality.id, aff_base)
                    and self._individual_satisfies_simple(d, prop.subject, prop.predicate, rest.modality.id, not aff_base)
                    for d in subjs
                )
            return self.evaluate(base, haqiqiyya_possible_subject=haqiqiyya_possible_subject) and self.evaluate(
                rest, haqiqiyya_possible_subject=haqiqiyya_possible_subject
            )

        use_poss_subj = haqiqiyya_possible_subject and mod.id == "daruriyya_mutlaqa" and prop.form == Form.E
        subjs = (
            self.subject_instances_possible(prop.subject)
            if use_poss_subj
            else self.subject_instances_actual(prop.subject)
        )

        if prop.form == Form.A:
            actual_subjs = self.subject_instances_actual(prop.subject)
            if not actual_subjs:
                return False
            return all(
                self._individual_satisfies_simple(d, prop.subject, prop.predicate, mod.id, True)
                for d in subjs
            )
        if prop.form == Form.E:
            return all(
                self._individual_satisfies_simple(d, prop.subject, prop.predicate, mod.id, False)
                for d in subjs
            )
        if prop.form == Form.I:
            return any(
                self._individual_satisfies_simple(d, prop.subject, prop.predicate, mod.id, True)
                for d in subjs
            )
        if prop.form == Form.O:
            actual_subjs = self.subject_instances_actual(prop.subject)
            if not actual_subjs:
                return True
            return any(
                self._individual_satisfies_simple(d, prop.subject, prop.predicate, mod.id, False)
                for d in subjs
            )
        raise ValueError(f"Unknown form {prop.form}")

    def describe(self, terms: Iterable[str] = ("S", "M", "P")) -> dict:
        summary: dict[str, list[str]] = {}
        for tname in terms:
            triples = sorted(self.extensions.get(tname, frozenset()))
            summary[tname] = [f"(d={d}, w={w}, t={t})" for d, w, t in triples]
        return {
            "domain": list(self.domain),
            "worlds": list(self.worlds),
            "actual_world": self.actual_world,
            "times": list(self.times),
            "special_time": self.special_time,
            "extensions": summary,
        }


@dataclass(frozen=True, slots=True)
class Counterexample:
    model: AvicennianModel
    minor: Proposition
    major: Proposition
    target_conclusion: Proposition
    minor_truth: bool
    major_truth: bool
    conclusion_truth: bool

    def as_dict(self) -> dict:
        return {
            "minor": self.minor.short_code(),
            "major": self.major.short_code(),
            "target_conclusion": self.target_conclusion.short_code(),
            "minor_truth": self.minor_truth,
            "major_truth": self.major_truth,
            "conclusion_truth": self.conclusion_truth,
            "model": self.model.describe(
                (self.minor.subject.name, self.minor.predicate.name, self.major.subject.name, self.major.predicate.name)
            ),
        }


def _generate_candidate_models(
    term_names: tuple[str, str, str],
    max_individuals: int = 2,
) -> Iterable[AvicennianModel]:
    worlds = (0, 1)
    times = (0, 1)
    wt_coords = [(0, 0), (0, 1), (1, 0), (1, 1)]
    t0, t1, t2 = term_names

    def mask_to_ext(d: int, mask: int) -> frozenset[tuple[int, int, int]]:
        return frozenset((d, w, t) for idx, (w, t) in enumerate(wt_coords) if (mask >> idx) & 1)

    for m0 in range(16):
        e0 = mask_to_ext(0, m0)
        for m1 in range(16):
            e1 = mask_to_ext(0, m1)
            for m2 in range(16):
                e2 = mask_to_ext(0, m2)
                yield AvicennianModel(
                    domain=(0,),
                    worlds=worlds,
                    actual_world=0,
                    times=times,
                    special_time=0,
                    extensions={t0: e0, t1: e1, t2: e2},
                )

    if max_individuals < 2:
        return

    patterns = (0, 1, 3, 5, 7, 9, 12, 15)
    for a0 in patterns:
        for b0 in patterns:
            e0 = mask_to_ext(0, a0) | mask_to_ext(1, b0)
            for a1 in patterns:
                for b1 in patterns:
                    e1 = mask_to_ext(0, a1) | mask_to_ext(1, b1)
                    for a2 in patterns:
                        for b2 in patterns:
                            e2 = mask_to_ext(0, a2) | mask_to_ext(1, b2)
                            yield AvicennianModel(
                                domain=(0, 1),
                                worlds=worlds,
                                actual_world=0,
                                times=times,
                                special_time=0,
                                extensions={t0: e0, t1: e1, t2: e2},
                            )


class SemanticModelChecker:
    """Checks soundness of syllogisms & immediate inferences and finds countermodels."""

    def find_syllogism_counterexample(
        self,
        minor: Proposition,
        major: Proposition,
        target_conclusion: Proposition,
        *,
        haqiqiyya_possible_subject: bool = False,
        max_models_2ind: int = 30000,
    ) -> Counterexample | None:
        terms = tuple(
            dict.fromkeys(
                [
                    minor.subject.name,
                    minor.predicate.name,
                    major.subject.name,
                    major.predicate.name,
                ]
            )
        )
        if len(terms) != 3:
            raise ValueError(f"Expected 3 distinct syllogistic terms, got {terms}")

        checked = 0
        for model in _generate_candidate_models((terms[0], terms[1], terms[2]), max_individuals=2):
            if len(model.domain) == 2:
                checked += 1
                if checked > max_models_2ind:
                    break
            if not model.evaluate(minor, haqiqiyya_possible_subject=haqiqiyya_possible_subject):
                continue
            if not model.evaluate(major, haqiqiyya_possible_subject=haqiqiyya_possible_subject):
                continue
            if not model.evaluate(target_conclusion, haqiqiyya_possible_subject=haqiqiyya_possible_subject):
                return Counterexample(
                    model=model,
                    minor=minor,
                    major=major,
                    target_conclusion=target_conclusion,
                    minor_truth=True,
                    major_truth=True,
                    conclusion_truth=False,
                )
        return None

    def find_conversion_counterexample(
        self,
        source: Proposition,
        candidate_converse: Proposition,
        *,
        haqiqiyya_possible_subject: bool = False,
    ) -> AvicennianModel | None:
        s_name = source.subject.name
        p_name = source.predicate.name
        worlds = (0, 1)
        times = (0, 1)
        wt_coords = [(0, 0), (0, 1), (1, 0), (1, 1)]

        def mask_to_ext(d: int, mask: int) -> frozenset[tuple[int, int, int]]:
            return frozenset((d, w, t) for idx, (w, t) in enumerate(wt_coords) if (mask >> idx) & 1)

        for m0 in range(16):
            for m1 in range(16):
                model = AvicennianModel(
                    domain=(0,),
                    worlds=worlds,
                    actual_world=0,
                    times=times,
                    special_time=0,
                    extensions={s_name: mask_to_ext(0, m0), p_name: mask_to_ext(0, m1)},
                )
                if model.evaluate(source, haqiqiyya_possible_subject=haqiqiyya_possible_subject) and not model.evaluate(
                    candidate_converse, haqiqiyya_possible_subject=haqiqiyya_possible_subject
                ):
                    return model

        patterns = (0, 1, 3, 5, 7, 9, 12, 15)
        for a0 in patterns:
            for b0 in patterns:
                for a1 in patterns:
                    for b1 in patterns:
                        model = AvicennianModel(
                            domain=(0, 1),
                            worlds=worlds,
                            actual_world=0,
                            times=times,
                            special_time=0,
                            extensions={
                                s_name: mask_to_ext(0, a0) | mask_to_ext(1, b0),
                                p_name: mask_to_ext(0, a1) | mask_to_ext(1, b1),
                            },
                        )
                        if model.evaluate(source, haqiqiyya_possible_subject=haqiqiyya_possible_subject) and not model.evaluate(
                            candidate_converse, haqiqiyya_possible_subject=haqiqiyya_possible_subject
                        ):
                            return model
        return None


class VectorizedSemanticAuditor:
    """High-speed NumPy vectorized semantic verifier across thousands of Avicennian models.

    Evaluates all 4,096 1-individual models (2 worlds x 2 times) plus 4,096 diverse
    2-individual models (8,192 models total) in parallel to audit every productive mood.
    """

    def __init__(self, seed: int = 42) -> None:
        # 1-individual models: (4096, 1, 2, 2)
        grid = np.arange(4096, dtype=np.int32)
        m_s = (grid >> 8) & 15
        m_m = (grid >> 4) & 15
        m_p = grid & 15

        def _unpack_1ind(mask_vec: np.ndarray) -> np.ndarray:
            arr = np.zeros((4096, 1, 2, 2), dtype=bool)
            for idx, (w, t) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
                arr[:, 0, w, t] = ((mask_vec >> idx) & 1).astype(bool)
            return arr

        self._s1 = _unpack_1ind(m_s)
        self._m1 = _unpack_1ind(m_m)
        self._p1 = _unpack_1ind(m_p)

        # 2-individual deterministic diverse models: (4096, 2, 2, 2)
        rng = np.random.default_rng(seed)
        self._s2 = rng.integers(0, 2, size=(4096, 2, 2, 2), dtype=bool)
        self._m2 = rng.integers(0, 2, size=(4096, 2, 2, 2), dtype=bool)
        self._p2 = rng.integers(0, 2, size=(4096, 2, 2, 2), dtype=bool)
        self.num_models = 8192

    @staticmethod
    def _ind_sat_simple(
        S: np.ndarray,
        P: np.ndarray,
        mod_id: str,
        affirmative: bool,
    ) -> np.ndarray:
        """Return shape (N, D) boolean array: individual d satisfies simple mod_id."""
        Pt = P if affirmative else (~P)
        # Actual world w0 = 0; special time t0 = 0
        P_w0 = Pt[:, :, 0, :]   # (N, D, T)
        S_w0 = S[:, :, 0, :]    # (N, D, T)

        if mod_id == "daruriyya_mutlaqa":
            return np.all(Pt, axis=(2, 3))
        if mod_id == "daima_mutlaqa":
            return np.all(P_w0, axis=2)
        if mod_id == "mashruta_amma":
            # At every actual S time, P holds in all worlds; and at every (w,t) where S holds, P holds.
            s_act_any_t = S_w0[:, :, None, :]  # (N, D, 1, T)
            c1 = np.all((~s_act_any_t) | Pt, axis=(2, 3))
            c2 = np.all((~S) | Pt, axis=(2, 3))
            return c1 & c2
        if mod_id == "urfiyya_amma":
            return np.all((~S_w0) | P_w0, axis=2)
        if mod_id == "hiniyya_mutlaqa":
            return np.any(S_w0 & P_w0, axis=2)
        if mod_id == "hiniyya_mumkina":
            return np.any(S_w0[:, :, None, :] & Pt, axis=(2, 3))
        if mod_id == "waqtiyya_mutlaqa":
            return np.all(Pt[:, :, :, 0], axis=2)
        if mod_id == "waqtiyya_mumkina":
            return np.any(Pt[:, :, :, 0], axis=2)
        if mod_id == "muntashira_mutlaqa":
            return np.any(np.all(Pt, axis=2), axis=2)
        if mod_id == "daima_mumkina":
            return np.all(np.any(Pt, axis=2), axis=2)
        if mod_id == "mutlaqa_amma":
            return np.any(P_w0, axis=2)
        if mod_id == "mumkina_amma":
            return np.any(Pt, axis=(2, 3))
        raise ValueError(f"Unsupported simple modality: {mod_id}")

    def _eval_vec(
        self,
        S: np.ndarray,
        P: np.ndarray,
        form: Form,
        mod_id: str,
        *,
        haqiqiyya_e_daruriyya: bool = False,
    ) -> np.ndarray:
        """Evaluate proposition truth vector of shape (N,) over batch of models (N, D, W, T)."""
        mod = get_modality(mod_id)
        s_act = np.any(S[:, :, 0, :], axis=2)  # (N, D)
        has_act = np.any(s_act, axis=1)        # (N,)

        if mod.base_modality_id and mod.restriction_modality_id:
            if mod.id == "urfiyya_la_daima_fil_bad":
                assert form == Form.E
                v_base = self._eval_vec(S, P, Form.E, mod.base_modality_id)
                v_rest = self._eval_vec(S, P, Form.I, mod.restriction_modality_id)
                return v_base & v_rest
            if form.is_particular:
                aff = form.is_affirmative
                b_ind = self._ind_sat_simple(S, P, mod.base_modality_id, aff)
                r_ind = self._ind_sat_simple(S, P, mod.restriction_modality_id, not aff)
                return np.any(s_act & b_ind & r_ind, axis=1)
            v_base = self._eval_vec(S, P, form, mod.base_modality_id)
            v_rest = self._eval_vec(S, P, form.flip_quality(), mod.restriction_modality_id)
            return v_base & v_rest

        use_poss = haqiqiyya_e_daruriyya and mod_id == "daruriyya_mutlaqa" and form == Form.E
        subj_mask = np.any(S, axis=(2, 3)) if use_poss else s_act
        ind_sat = self._ind_sat_simple(S, P, mod_id, form.is_affirmative)

        if form == Form.A:
            return has_act & np.all((~subj_mask) | ind_sat, axis=1)
        if form == Form.E:
            return np.all((~subj_mask) | ind_sat, axis=1)
        if form == Form.I:
            return np.any(subj_mask & ind_sat, axis=1)
        # Form.O
        return (~has_act) | np.any(subj_mask & ind_sat, axis=1)

    def audit_engine(self, engine) -> dict:
        """Vectorized soundness audit over every productive mood produced by QiyasEngine."""
        from .syllogism import Figure, Syllogism

        terms1 = {"S": self._s1, "M": self._m1, "P": self._p1}
        terms2 = {"S": self._s2, "M": self._m2, "P": self._p2}
        cache: dict[tuple[str, str, str, str, bool], np.ndarray] = {}

        def _get_vec(sname: str, pname: str, form: Form, mod_id: str, haq_e: bool) -> np.ndarray:
            key = (sname, pname, form.value, mod_id, haq_e)
            if key not in cache:
                v1 = self._eval_vec(terms1[sname], terms1[pname], form, mod_id, haqiqiyya_e_daruriyya=haq_e)
                v2 = self._eval_vec(terms2[sname], terms2[pname], form, mod_id, haqiqiyya_e_daruriyya=haq_e)
                cache[key] = np.concatenate([v1, v2])
            return cache[key]

        checked = 0
        counterexamples: list[dict] = []
        forms = (Form.A, Form.E, Form.I, Form.O)

        for fig in Figure:
            for mf in forms:
                for mjf in forms:
                    for mm in ALL_CORE_MODALITY_IDS:
                        for mjm in ALL_CORE_MODALITY_IDS:
                            if fig == Figure.FIRST:
                                minor = Proposition.make("S", "M", mf, mm)
                                major = Proposition.make("M", "P", mjf, mjm)
                            elif fig == Figure.SECOND:
                                minor = Proposition.make("S", "M", mf, mm)
                                major = Proposition.make("P", "M", mjf, mjm)
                            elif fig == Figure.THIRD:
                                minor = Proposition.make("M", "S", mf, mm)
                                major = Proposition.make("M", "P", mjf, mjm)
                            else:
                                minor = Proposition.make("M", "S", mf, mm)
                                major = Proposition.make("P", "M", mjf, mjm)

                            res = engine.evaluate(Syllogism(fig, minor, major))
                            if not res.is_productive or res.conclusion is None:
                                continue
                            checked += 1
                            conc = res.conclusion
                            # Only the Fārābī column takes the subject as possible. v1.7 switched to that
                            # reading for every school here, which hid four unsound necessary conclusions.
                            haq = (
                                engine.school.value == "farabi_imkan"
                                and fig in (Figure.SECOND, Figure.FOURTH)
                                and (
                                    (mf == Form.E and mm == "daruriyya_mutlaqa")
                                    or (mjf == Form.E and mjm == "daruriyya_mutlaqa")
                                )
                            )
                            v_min = _get_vec(minor.subject.name, minor.predicate.name, mf, mm, haq)
                            v_maj = _get_vec(major.subject.name, major.predicate.name, mjf, mjm, haq)
                            v_conc = _get_vec(conc.subject.name, conc.predicate.name, conc.form, conc.modality.id, haq)
                            bad = v_min & v_maj & (~v_conc)
                            if np.any(bad):
                                counterexamples.append({
                                    "figure": fig.value,
                                    "minor": minor.short_code(),
                                    "major": major.short_code(),
                                    "conclusion": conc.short_code(),
                                    "bad_models": int(np.sum(bad)),
                                })

        return {
            "school": engine.school.value,
            "models_per_syllogism": self.num_models,
            "checked_productive": checked,
            "verified_sound": checked - len(counterexamples),
            "counterexamples_found": len(counterexamples),
            "counterexamples": counterexamples[:20],
        }
