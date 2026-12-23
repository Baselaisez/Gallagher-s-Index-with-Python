"""Figure 1 Reduction Engine (İrcâ-i Eşkâl ilâ'ş-Şekli'l-Evvel) & Cross-School Comparator.

Unifies all three classical reduction methods taught in Taḥrīr al-Qawāʿid al-Manṭiqiyya,
Tahdhīb al-Manṭiq, and Burhān-ı Gelenbevî:
1. Direct Conversion + Transposition (ʿAks Mustawī + Tabdīl al-Tartīb)
2. Burhān al-Khulf (Reductio ad Absurdum to Figure 1)
3. Burhān al-Iftirāḍ (Ecthesis / Instantiation to Figure 1)

Also provides `compare_syllogism_across_schools(syl)` across the three historical schools:
- Shamsiyya / Gelenbevî (المتأخرون / الكلنبوي)
- Qudamāʾ (القدماء)
- Al-Fārābī bi-l-imkān (الفارابي)
"""

from __future__ import annotations

from typing import Any

from .classical_mantiq import IftiradProver
from .immediate import ImmediateInferenceEngine
from .modalities import ModalityLattice
from .proof_engines import KhulfProver
from .propositions import Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism

SCHOOL_LABELS: dict[str, dict[str, str]] = {
    LogicSchool.SHAMSIYYA_GELENBEVI.value: {
        "ar": "مذهب الشمسية والكلنبوي (المتأخرون)",
        "tr": "Şemsiyye & Gelenbevî (Müteahhirîn)",
        "en": "Shamsiyya & Gelenbevî (Post-Classical)",
    },
    LogicSchool.QUDAMA.value: {
        "ar": "مذهب القدماء",
        "tr": "Kudemâ Mezhebi (5 Darb-ı Râbiʿ)",
        "en": "Qudamāʾ (Classical 5 Figure-4 Moods)",
    },
    LogicSchool.FARABI_IMKAN.value: {
        "ar": "مذهب الفارابي (الاعتبار الإمكاني)",
        "tr": "Fârâbî Mezhebi (İmkân İtibarı)",
        "en": "Al-Fārābī (bi-l-Imkān Possibility Reading)",
    },
}


def _render_trilingual_prop(prop: Proposition | None) -> dict[str, str] | None:
    if prop is None:
        return None
    return {
        "ar": prop.render("ar"),
        "tr": prop.render("tr"),
        "en": prop.render("en"),
    }


class FigureReductionEngine:
    """Computes every classical Figure 1 reduction path for a categorical modal syllogism."""

    def __init__(self, school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI) -> None:
        self.school = LogicSchool(school)
        self.engine = QiyasEngine(school=self.school)
        self.imm = ImmediateInferenceEngine(school=self.school.value)
        self.lattice = ModalityLattice()
        self.khulf = KhulfProver(school=self.school)
        self.iftirad = IftiradProver(school=self.school)

    def _compare_reduced_modality(
        self, reduced_conc: Proposition, canonical_conc: Proposition
    ) -> dict[str, Any]:
        rm, cm = reduced_conc.modality, canonical_conc.modality
        if rm.id == cm.id:
            return {
                "status": "exact",
                "tr": f"Aks yolu tam ciheti korur ({rm.label.tr}).",
                "en": f"Direct conversion preserves the exact canonical modality ({rm.label.en}).",
                "ar": f"العكس يحفظ الجهة نفسها ({rm.label.ar}).",
            }
        if self.lattice.entails(rm, cm):
            return {
                "status": "stronger",
                "tr": f"İrcâ netîcesi ({rm.label.tr}), genel kaide netîcesinden ({cm.label.tr}) daha güçlüdür.",
                "en": f"Reduced conclusion ({rm.label.en}) is stronger than canonical ({cm.label.en}).",
                "ar": f"النتيجة المرتدة ({rm.label.ar}) أقوى من ({cm.label.ar}).",
            }
        if self.lattice.entails(cm, rm):
            return {
                "status": "weaker",
                "tr": (
                    f"Doğrudan aks-i müstevî ciheti zayıflatır ({cm.label.tr} → {rm.label.tr}); "
                    "asıl güçlü ciheti isbât için Hulf veya İftirâz gerekir."
                ),
                "en": (
                    f"Direct conversion weakens modality ({cm.label.en} → {rm.label.en}); "
                    "Khulf or Iftirāḍ is needed to recover the full canonical strength."
                ),
                "ar": (
                    f"العكس المباشر يُضعف الجهة ({cm.label.ar} ← {rm.label.ar})؛ "
                    "وإثبات أقوى جهة يتم بالخلف أو الافتراض."
                ),
            }
        return {
            "status": "divergent",
            "tr": f"İrcâ ciheti ({rm.label.tr}) ile aslî netîce ({cm.label.tr}) arasında fark vardır.",
            "en": f"Reduced modality ({rm.label.en}) differs from canonical ({cm.label.en}).",
            "ar": f"تختلف الجهة المرتدة ({rm.label.ar}) عن الأصلية ({cm.label.ar}).",
        }

    def _try_direct_conversion(
        self, syl: Syllogism, canonical_conc: Proposition
    ) -> dict[str, Any]:
        fig = syl.figure
        if fig == Figure.FIRST:
            return {
                "applicable": True,
                "strategy": "already_figure_1",
                "label": {
                    "ar": "الشكل الأول بيّن الإنتاج بنفسه",
                    "tr": "Şekl-i Evvel (Beyyin bi-Nefsihî / İrcâ Gerekmez)",
                    "en": "Figure 1 (Self-Evident / No Reduction Needed)",
                },
                "steps": [
                    {
                        "step": 1,
                        "ar": "القياس موضوع أصلاً في الشكل الأول البيّن بذاته.",
                        "tr": "Kıyâs zâten Şekl-i Evvel'de olup bedîhî olarak netîce verir.",
                        "en": "Syllogism is already in Figure 1, which is self-evidently productive.",
                    }
                ],
                "figure1_syllogism": {
                    "minor": syl.minor.as_dict(),
                    "major": syl.major.as_dict(),
                },
                "reduced_conclusion": canonical_conc.as_dict(),
                "modality_preservation": self._compare_reduced_modality(canonical_conc, canonical_conc),
            }

        attempts: list[dict[str, Any]] = []

        if fig == Figure.SECOND:
            # 1) Convert Major (P-M -> M-P), pair (S-M, M-P) in F1 -> S-P
            cmaj = self.imm.convert_simple(syl.major)
            if cmaj.converts and cmaj.converse is not None:
                f1_syl = Syllogism(Figure.FIRST, syl.minor, cmaj.converse)
                f1_res = self.engine.evaluate(f1_syl)
                if f1_res.is_productive and f1_res.conclusion and f1_res.conclusion.form == canonical_conc.form:
                    attempts.append({
                        "applicable": True,
                        "strategy": "aks_kubra",
                        "label": {
                            "ar": "عكس الكبرى إلى الشكل الأول",
                            "tr": "Kübrânın Aks-i Müstevîsi ile Şekl-i Evvel'e İrcâ",
                            "en": "Convert Major (ʿAks Mustawī) to Figure 1",
                        },
                        "steps": [
                            {
                                "step": 1,
                                "ar": f"نعكس الكبرى ({syl.major.render('ar')}) إلى ({cmaj.converse.render('ar')}).",
                                "tr": f"Kübrâ ({syl.major.render('tr')}) aks-i müstevî ile çevrilir: {cmaj.converse.render('tr')}.",
                                "en": f"Convert Major ({syl.major.render('en')}) to: {cmaj.converse.render('en')}.",
                            },
                            {
                                "step": 2,
                                "ar": f"ينتظم مع الصغرى في الشكل الأول فينتج {f1_res.conclusion.render('ar')}.",
                                "tr": f"Suğrâ ile Şekl-i Evvel'de birleşerek netîce verir: {f1_res.conclusion.render('tr')}.",
                                "en": f"Combines with Minor in Figure 1 to yield {f1_res.conclusion.render('en')}.",
                            },
                        ],
                        "figure1_syllogism": {
                            "minor": syl.minor.as_dict(),
                            "major": cmaj.converse.as_dict(),
                        },
                        "reduced_conclusion": f1_res.conclusion.as_dict(),
                        "modality_preservation": self._compare_reduced_modality(f1_res.conclusion, canonical_conc),
                    })

            # 2) Convert Minor (S-M -> M-S), transpose (P-M, M-S) in F1 -> P-S, convert back -> S-P
            cmin = self.imm.convert_simple(syl.minor)
            if cmin.converts and cmin.converse is not None:
                f1_syl = Syllogism(Figure.FIRST, syl.major, cmin.converse)
                f1_res = self.engine.evaluate(f1_syl)
                if f1_res.is_productive and f1_res.conclusion is not None:
                    c_conc = self.imm.convert_simple(f1_res.conclusion)
                    if c_conc.converts and c_conc.converse is not None and c_conc.converse.form == canonical_conc.form:
                        attempts.append({
                            "applicable": True,
                            "strategy": "aks_sughra_wa_tartib_wa_netice",
                            "label": {
                                "ar": "عكس الصغرى والترتيب ثم عكس النتيجة",
                                "tr": "Suğrâ + Tertîb + Netîce Aksi ile Şekl-i Evvel'e İrcâ",
                                "en": "Convert Minor + Transpose Premises + Convert Conclusion",
                            },
                            "steps": [
                                {
                                    "step": 1,
                                    "ar": f"نعكس الصغرى إلى ({cmin.converse.render('ar')}) ونبدّل الترتيب.",
                                    "tr": f"Suğrâ ({cmin.converse.render('tr')}) çevrilip Kübrâ ile yer değiştirilir.",
                                    "en": f"Convert Minor to ({cmin.converse.render('en')}) and transpose premises.",
                                },
                                {
                                    "step": 2,
                                    "ar": f"ينتج في الشكل الأول ({f1_res.conclusion.render('ar')}).",
                                    "tr": f"Şekl-i Evvel netîcesi: {f1_res.conclusion.render('tr')}.",
                                    "en": f"Figure 1 yields {f1_res.conclusion.render('en')}.",
                                },
                                {
                                    "step": 3,
                                    "ar": f"نعكس النتيجة عكساً مستوياً إلى ({c_conc.converse.render('ar')}).",
                                    "tr": f"Netîce tekrar aks olunarak {c_conc.converse.render('tr')} elde edilir.",
                                    "en": f"Convert Figure 1 conclusion back to {c_conc.converse.render('en')}.",
                                },
                            ],
                            "figure1_syllogism": {
                                "minor": syl.major.as_dict(),
                                "major": cmin.converse.as_dict(),
                            },
                            "reduced_conclusion": c_conc.converse.as_dict(),
                            "modality_preservation": self._compare_reduced_modality(c_conc.converse, canonical_conc),
                        })

        elif fig == Figure.THIRD:
            # 1) Convert Minor (M-S -> S-M), pair (S-M, M-P) in F1 -> S-P
            cmin = self.imm.convert_simple(syl.minor)
            if cmin.converts and cmin.converse is not None:
                f1_syl = Syllogism(Figure.FIRST, cmin.converse, syl.major)
                f1_res = self.engine.evaluate(f1_syl)
                if f1_res.is_productive and f1_res.conclusion and f1_res.conclusion.form == canonical_conc.form:
                    attempts.append({
                        "applicable": True,
                        "strategy": "aks_sughra",
                        "label": {
                            "ar": "عكس الصغرى إلى الشكل الأول",
                            "tr": "Suğrânın Aks-i Müstevîsi ile Şekl-i Evvel'e İrcâ",
                            "en": "Convert Minor (ʿAks Mustawī) to Figure 1",
                        },
                        "steps": [
                            {
                                "step": 1,
                                "ar": f"نعكس الصغرى ({syl.minor.render('ar')}) إلى ({cmin.converse.render('ar')}).",
                                "tr": f"Suğrâ ({syl.minor.render('tr')}) aks-i müstevî ile çevrilir: {cmin.converse.render('tr')}.",
                                "en": f"Convert Minor ({syl.minor.render('en')}) to: {cmin.converse.render('en')}.",
                            },
                            {
                                "step": 2,
                                "ar": f"ينتظم في الشكل الأول مع الكبرى فينتج ({f1_res.conclusion.render('ar')}).",
                                "tr": f"Kübrâ ile Şekl-i Evvel'de netîce verir: {f1_res.conclusion.render('tr')}.",
                                "en": f"Pairs with Major in Figure 1 yielding {f1_res.conclusion.render('en')}.",
                            },
                        ],
                        "figure1_syllogism": {
                            "minor": cmin.converse.as_dict(),
                            "major": syl.major.as_dict(),
                        },
                        "reduced_conclusion": f1_res.conclusion.as_dict(),
                        "modality_preservation": self._compare_reduced_modality(f1_res.conclusion, canonical_conc),
                    })

            # 2) Convert Major (M-P -> P-M), transpose (P-M, M-S) in F1 -> P-S, convert back -> S-P
            cmaj = self.imm.convert_simple(syl.major)
            if cmaj.converts and cmaj.converse is not None:
                f1_syl = Syllogism(Figure.FIRST, cmaj.converse, syl.minor)
                f1_res = self.engine.evaluate(f1_syl)
                if f1_res.is_productive and f1_res.conclusion is not None:
                    c_conc = self.imm.convert_simple(f1_res.conclusion)
                    if c_conc.converts and c_conc.converse is not None and c_conc.converse.form == canonical_conc.form:
                        attempts.append({
                            "applicable": True,
                            "strategy": "aks_kubra_wa_tartib_wa_netice",
                            "label": {
                                "ar": "عكس الكبرى والترتيب ثم عكس النتيجة",
                                "tr": "Kübrâ + Tertîb + Netîce Aksi ile Şekl-i Evvel'e İrcâ",
                                "en": "Convert Major + Transpose + Convert Conclusion",
                            },
                            "steps": [
                                {
                                    "step": 1,
                                    "ar": f"نعكس الكبرى إلى ({cmaj.converse.render('ar')}) ونبدّل الترتيب.",
                                    "tr": f"Kübrâ ({cmaj.converse.render('tr')}) çevrilip Suğrâ ile yer değiştirilir.",
                                    "en": f"Convert Major to ({cmaj.converse.render('en')}) and transpose.",
                                },
                                {
                                    "step": 2,
                                    "ar": f"ينتج في الشكل الأول ({f1_res.conclusion.render('ar')}) ثم ينعكس إلى ({c_conc.converse.render('ar')}).",
                                    "tr": f"Şekl-i Evvel'de ({f1_res.conclusion.render('tr')}) çıkıp aks olunur: {c_conc.converse.render('tr')}.",
                                    "en": f"Figure 1 yields {f1_res.conclusion.render('en')}, converting to {c_conc.converse.render('en')}.",
                                },
                            ],
                            "figure1_syllogism": {
                                "minor": cmaj.converse.as_dict(),
                                "major": syl.minor.as_dict(),
                            },
                            "reduced_conclusion": c_conc.converse.as_dict(),
                            "modality_preservation": self._compare_reduced_modality(c_conc.converse, canonical_conc),
                        })

        elif fig == Figure.FOURTH:
            # 1) Transpose premises (P-M, M-S -> P-S) in F1, then convert conclusion back to S-P
            f1_transposed = Syllogism(Figure.FIRST, syl.major, syl.minor)
            f1_res = self.engine.evaluate(f1_transposed)
            if f1_res.is_productive and f1_res.conclusion is not None:
                c_conc = self.imm.convert_simple(f1_res.conclusion)
                if c_conc.converts and c_conc.converse is not None and c_conc.converse.form == canonical_conc.form:
                    attempts.append({
                        "applicable": True,
                        "strategy": "tabdil_tartib_wa_aks_netice",
                        "label": {
                            "ar": "تبديل الترتيب ثم عكس النتيجة",
                            "tr": "Tertîb Değişikliği + Netîce Aksi ile Şekl-i Evvel'e İrcâ",
                            "en": "Transpose Premises + Convert Conclusion",
                        },
                        "steps": [
                            {
                                "step": 1,
                                "ar": f"نبدّل الترتيب بجعل الكبرى صغرى للأول ({syl.major.render('ar')}) والصغرى كبرى له ({syl.minor.render('ar')}).",
                                "tr": f"Tertîb aks olunup ({syl.major.render('tr')}) suğrâ, ({syl.minor.render('tr')}) kübrâ yapılarak Şekl-i Evvel kurulur.",
                                "en": f"Transpose Major and Minor into Figure 1 yielding intermediate conclusion on {f1_res.conclusion.subject.name}–{f1_res.conclusion.predicate.name}.",
                            },
                            {
                                "step": 2,
                                "ar": f"ينتج ({f1_res.conclusion.render('ar')}) وبعكسه تثبت ({c_conc.converse.render('ar')}).",
                                "tr": f"Şekl-i Evvel netîcesi ({f1_res.conclusion.render('tr')}) aks olunarak {c_conc.converse.render('tr')} elde edilir.",
                                "en": f"Figure 1 yields {f1_res.conclusion.render('en')}, converting to {c_conc.converse.render('en')}.",
                            },
                        ],
                        "figure1_syllogism": {
                            "minor": syl.major.as_dict(),
                            "major": syl.minor.as_dict(),
                        },
                        "reduced_conclusion": c_conc.converse.as_dict(),
                        "modality_preservation": self._compare_reduced_modality(c_conc.converse, canonical_conc),
                    })

            # 2) Convert BOTH premises (M-S -> S-M, P-M -> M-P) -> Figure 1 (S-M, M-P -> S-P)
            cmin = self.imm.convert_simple(syl.minor)
            cmaj = self.imm.convert_simple(syl.major)
            if cmin.converts and cmin.converse is not None and cmaj.converts and cmaj.converse is not None:
                f1_both = Syllogism(Figure.FIRST, cmin.converse, cmaj.converse)
                f1_res2 = self.engine.evaluate(f1_both)
                if f1_res2.is_productive and f1_res2.conclusion and f1_res2.conclusion.form == canonical_conc.form:
                    attempts.append({
                        "applicable": True,
                        "strategy": "aks_muqaddimatayn",
                        "label": {
                            "ar": "عكس المقدمتين إلى الشكل الأول",
                            "tr": "İki Mukaddimenin Aksiyle Şekl-i Evvel'e İrcâ",
                            "en": "Convert Both Premises to Figure 1",
                        },
                        "steps": [
                            {
                                "step": 1,
                                "ar": f"نعكس الصغرى إلى ({cmin.converse.render('ar')}) والكبرى إلى ({cmaj.converse.render('ar')}).",
                                "tr": f"Suğrâ ({cmin.converse.render('tr')}) ve Kübrâ ({cmaj.converse.render('tr')}) aks-i müstevî ile çevrilir.",
                                "en": f"Convert Minor to ({cmin.converse.render('en')}) and Major to ({cmaj.converse.render('en')}).",
                            },
                            {
                                "step": 2,
                                "ar": f"ينتظم في الشكل الأول مباشرة فينتج ({f1_res2.conclusion.render('ar')}).",
                                "tr": f"Doğrudan Şekl-i Evvel'de netîce verir: {f1_res2.conclusion.render('tr')}.",
                                "en": f"Directly forms Figure 1 yielding {f1_res2.conclusion.render('en')}.",
                            },
                        ],
                        "figure1_syllogism": {
                            "minor": cmin.converse.as_dict(),
                            "major": cmaj.converse.as_dict(),
                        },
                        "reduced_conclusion": f1_res2.conclusion.as_dict(),
                        "modality_preservation": self._compare_reduced_modality(f1_res2.conclusion, canonical_conc),
                    })

        if attempts:
            # Prefer exact modality preservation if available
            attempts.sort(
                key=lambda a: 0 if a["modality_preservation"]["status"] == "exact" else 1
            )
            primary = dict(attempts[0])
            primary["alternative_direct_routes"] = attempts[1:]
            return primary

        return {
            "applicable": False,
            "strategy": "none",
            "label": {
                "ar": "لا ينعكس مباشرةً إلى الشكل الأول",
                "tr": "Doğrudan Aks ile Şekl-i Evvel'e İrcâ Mümkün Değil",
                "en": "Direct Conversion to Figure 1 Not Applicable",
            },
            "reason": {
                "ar": "تعذّر عكس المقدمات أو النتيجة هنا (مثل السالبة الجزئية O أو الممكنة)، فيُصار إلى الخلف أو الافتراض.",
                "tr": "Bu darbda O (cüz'î sâlibe) veya mümkine sebebiyle doğrudan aks-i müstevî ile Şekl-i Evvel'e ircâ yapılamaz; Burhân-ı Hulf veya İftirâz kullanılır.",
                "en": "Non-convertible premise/conclusion form (such as O or mumkina) precludes direct conversion; use Burhān al-Khulf or Iftirāḍ instead.",
            },
            "steps": [],
            "alternative_direct_routes": [],
        }

    def reduce_to_figure1(self, syl: Syllogism) -> dict[str, Any]:
        """Compute all applicable classical Figure 1 reduction routes + recommendation."""
        base = self.engine.evaluate(syl)
        if not base.is_productive or base.conclusion is None:
            return {
                "school": self.school.value,
                "school_label": SCHOOL_LABELS[self.school.value],
                "figure": syl.figure.value,
                "mood_name": base.mood_name,
                "is_productive": False,
                "fallacy_code": base.fallacy_code,
                "failure_reason": {
                    "ar": base.failure_reason_ar,
                    "tr": base.failure_reason_tr,
                    "en": base.failure_reason_en,
                },
                "preferred_route": None,
                "direct_conversion": {"applicable": False, "steps": []},
                "khulf": {"applicable": False},
                "iftirad": {"applicable": False},
            }

        direct = self._try_direct_conversion(syl, base.conclusion)
        khulf_res = self.khulf.prove_by_khulf(syl)
        khulf_applicable = bool(khulf_res.get("is_productive")) and syl.figure != Figure.FIRST
        khulf_block = {
            "applicable": khulf_applicable,
            "steps": khulf_res.get("khulf_steps", []) if khulf_applicable else [],
            "reason": khulf_res.get("reason")
            if khulf_applicable
            else (
                "Figure 1 is self-evident; Khulf is only needed for Figures 2–4."
                if syl.figure == Figure.FIRST
                else khulf_res.get("reason", "Not applicable.")
            ),
        }

        ifti_res = self.iftirad.prove_by_iftirad(syl)
        ifti_block = {
            "applicable": bool(ifti_res.get("applicable")),
            "witness": ifti_res.get("witness"),
            "steps": ifti_res.get("steps", []),
            "citation": ifti_res.get("citation"),
            "reason_tr": ifti_res.get("reason_tr"),
            "reason_en": ifti_res.get("reason_en"),
        }

        # Pick preferred reduction route
        if syl.figure == Figure.FIRST:
            preferred = "already_figure_1"
        elif direct.get("applicable") and direct.get("modality_preservation", {}).get("status") == "exact":
            preferred = "direct_conversion"
        elif khulf_block["applicable"]:
            preferred = "khulf"
        elif direct.get("applicable"):
            preferred = "direct_conversion"
        elif ifti_block["applicable"]:
            preferred = "iftirad"
        else:
            preferred = base.proof_method

        return {
            "school": self.school.value,
            "school_label": SCHOOL_LABELS[self.school.value],
            "figure": syl.figure.value,
            "mood_name": base.mood_name,
            "is_productive": True,
            "canonical_proof_method": base.proof_method,
            "conclusion": base.conclusion.as_dict(),
            "conclusion_rendered": _render_trilingual_prop(base.conclusion),
            "preferred_route": preferred,
            "direct_conversion": direct,
            "khulf": khulf_block,
            "iftirad": ifti_block,
        }


def compare_syllogism_across_schools(syl: Syllogism) -> dict[str, Any]:
    """Evaluate a syllogism across Shamsiyya/Gelenbevî, Qudamāʾ, and al-Fārābī schools."""
    schools = (
        LogicSchool.SHAMSIYYA_GELENBEVI,
        LogicSchool.QUDAMA,
        LogicSchool.FARABI_IMKAN,
    )
    verdicts: dict[str, dict[str, Any]] = {}
    for sc in schools:
        res = QiyasEngine(school=sc).evaluate(syl)
        verdicts[sc.value] = {
            "school": sc.value,
            "school_label": SCHOOL_LABELS[sc.value],
            "is_productive": res.is_productive,
            "mood_name": res.mood_name,
            "proof_method": res.proof_method,
            "conclusion": res.conclusion.as_dict() if res.conclusion else None,
            "conclusion_rendered": _render_trilingual_prop(res.conclusion),
            "fallacy_code": res.fallacy_code,
            "failure_reason": {
                "ar": res.failure_reason_ar,
                "tr": res.failure_reason_tr,
                "en": res.failure_reason_en,
            },
        }

    prod_flags = {v["is_productive"] for v in verdicts.values()}
    sig_set = {
        (
            v["is_productive"],
            v["conclusion"]["form"] if v["conclusion"] else None,
            v["conclusion"]["modality"] if v["conclusion"] else None,
        )
        for v in verdicts.values()
    }
    unanimous_prod = len(prod_flags) == 1
    unanimous_conc = len(sig_set) == 1

    if unanimous_conc:
        if verdicts[LogicSchool.SHAMSIYYA_GELENBEVI.value]["is_productive"]:
            conc_tr = verdicts[LogicSchool.SHAMSIYYA_GELENBEVI.value]["conclusion_rendered"]["tr"]
            summary = {
                "tr": f"Üç mantık mezhebi de ittifakla müntic saymıştır: {conc_tr}.",
                "en": "All three historical logic schools unanimously agree the syllogism is productive with the same conclusion.",
                "ar": "اتفقت المذاهب الثلاثة على إنتاج القياس ونتيجته.",
            }
        else:
            summary = {
                "tr": "Üç mantık mezhebi de bu kıyâsın akîm (geçersiz) olduğunda müttefiktir.",
                "en": "All three historical logic schools agree this syllogism is sterile (invalid).",
                "ar": "اتفقت المذاهب الثلاثة على عقم هذا القياس.",
            }
    else:
        diffs: list[str] = []
        diffs_en: list[str] = []
        sh = verdicts[LogicSchool.SHAMSIYYA_GELENBEVI.value]
        qu = verdicts[LogicSchool.QUDAMA.value]
        fa = verdicts[LogicSchool.FARABI_IMKAN.value]
        if fa["is_productive"] != sh["is_productive"] or fa["conclusion"] != sh["conclusion"]:
            diffs.append(
                "Fârâbî'nin imkân itibârı sebebiyle Şekl-i Evvel/Sâlis'teki mümkine suğrâsında ayrılık doğmuştur"
            )
            diffs_en.append("Al-Fārābī diverges via his bi-l-imkān minor rule in Figure 1/3")
        if qu["is_productive"] != sh["is_productive"]:
            diffs.append(
                "Kudemâ Şekl-i Râbiʿde yalnızca 5 darbı kabul ederken Müteahhirîn/Gelenbevî hâssa O aksiyle 8 darbı kabul eder"
            )
            diffs_en.append("Qudamāʾ admits only 5 Figure-4 moods whereas Shamsiyya/Gelenbevî admits 8")
        if not diffs:
            diffs.append("Mezhebler netîcenin ciheti veya sıhhati üzerinde farklılaşmaktadır")
            diffs_en.append("Schools diverge on productivity or resulting modal strength")
        summary = {
            "tr": "Mezheb İhtilâfı: " + "; ".join(diffs) + ".",
            "en": "School Divergence: " + "; ".join(diffs_en) + ".",
            "ar": "اختلاف المذاهب المنطقية في الإنتاج أو الجهة (الفارابي / القدماء / المتأخرون).",
        }

    return {
        "figure": syl.figure.value,
        "minor": syl.minor.as_dict(),
        "major": syl.major.as_dict(),
        "unanimous_productivity": unanimous_prod,
        "unanimous_conclusion": unanimous_conc,
        "summary": summary,
        "verdicts": verdicts,
    }
