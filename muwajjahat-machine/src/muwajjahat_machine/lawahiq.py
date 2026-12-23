"""Lawāḥiq al-Qiyās — Enthymeme (Kıyâs-ı Muzmar), Juridical Analogy (Temsîl-i Usûlî) & Exclusive Propositions (Hasriyye).

Grounded in Burhān-ı Gelenbevî (pp. 590–614), Taḥrīr al-Qawāʿid al-Manṭiqiyya, and Tahdhīb al-Manṭiq:
1. MudmarEnthymemeEngine: Reconstructs the exact missing/suppressed premise (al-muqaddima al-maṭwiyya)
   given one stated premise and a target conclusion, ranked by minimal modal strength & Figure 1 elegance.
2. TamthilUsuliEngine: Formalizes classical analogy (aṣl, farʿ, ʿilla, ḥukm), reduces it to a canonical
   Figure 1 syllogism, and audits the 5 classical refutations (qawādiḥ: naqḍ, farq, ʿadam taʾthīr, qalb, muʿāraḍa).
3. HasriyyaExclusiveEngine: Analyzes exclusive propositions (innamā / illā / "yalnızca" / "ancak ve ancak"),
   returning manṭūq, mafhūm al-mukhālafa, disjunctive tanāquḍ, and upgraded universal ʿaks mustawī.
"""

from __future__ import annotations

import html
from typing import Any

from .immediate import ImmediateInferenceEngine
from .modalities import ALL_CORE_MODALITY_IDS, ModalityLattice, get_modality
from .propositions import Form, Proposition, Term
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism

ENTHYMEME_PRESETS: list[dict[str, Any]] = [
    {
        "id": "zeyd_hadis",
        "title_tr": "Kelâm: «Zeyd mütegayyirdir; o halde Zeyd hâdistir» (Gizli Kübrâ)",
        "title_en": "Kalām: «Zayd is mutable; therefore Zayd is originated» (Missing Major)",
        "stated": {"subject": "Zeyd", "predicate": "Mütegayyir", "form": "A", "modality": "mutlaqa_amma"},
        "conclusion": {"subject": "Zeyd", "predicate": "Hâdis", "form": "A", "modality": "daruriyya_mutlaqa"},
    },
    {
        "id": "alem_cisim",
        "title_tr": "Kozmoloji: «Her cisim mütegayyirdir; o halde her âlem hâdistir?» (Örnek: Her âlem cisimdir)",
        "title_en": "Cosmology: «Every body is originated; therefore every cosmos is originated» (Missing Minor)",
        "stated": {"subject": "Cisim", "predicate": "Hâdis", "form": "A", "modality": "daruriyya_mutlaqa"},
        "conclusion": {"subject": "Âlem", "predicate": "Hâdis", "form": "A", "modality": "daruriyya_mutlaqa"},
    },
    {
        "id": "ruh_bolunmez",
        "title_tr": "İbn Sînâ Nefs: «Her cisim bölünür; o halde hiçbir ruh cisim değildir» (Gizli Suğrâ: Sâlibe)",
        "title_en": "Avicennian Soul: «Every body is divisible; therefore no soul is body» (Missing Minor)",
        "stated": {"subject": "Ruh", "predicate": "Bölünür", "form": "E", "modality": "daruriyya_mutlaqa"},
        "conclusion": {"subject": "Ruh", "predicate": "Cisim", "form": "E", "modality": "daima_mutlaqa"},
    },
]

TAMTHIL_PRESETS: list[dict[str, Any]] = [
    {
        "id": "hamr_nebiz",
        "title_tr": "Usûl-i Fıkıh: Hamr → Nebîz (İllet: İskâr / Sarhoş Edicilik)",
        "title_en": "Uṣūl al-Fiqh: Wine → Date-Liquor (ʿIlla: Intoxication)",
        "asl": "Hamr (Üzüm Şarabı)",
        "far": "Nebîz (Hurma/Arpa İçkisi)",
        "illa": "Müskir (Sarhoş Edici)",
        "hukm": "Haram",
        "illa_proven_by": "dawaran",
        "qawadih": [],
    },
    {
        "id": "shahid_ghaib",
        "title_tr": "Kelâm: Kıyasü'l-Gâib ale'ş-Şâhid (İllet: Fiil/İtkân — Fark İtirazı)",
        "title_en": "Kalām: Inferring the Unseen from the Seen (Difference Objection)",
        "asl": "İnsan (Şâhid Fâil)",
        "far": "Sâni‘-i Âlem (Gâib)",
        "illa": "Muhkem Fiil Sahibi",
        "hukm": "Âlim ve Kâdir",
        "illa_proven_by": "burhan_qati",
        "qawadih": ["farq"],
    },
    {
        "id": "ai_mind_analogy",
        "title_tr": "Modern Felsefe: İnsan Beyni → Büyük Dil Modeli (Şuur Analojisi — Nakz)",
        "title_en": "Modern Philosophy: Human Brain → LLM (Consciousness Analogy — Naqḍ)",
        "asl": "İnsan Beyni",
        "far": "Yapay Zekâ Modeli",
        "illa": "Dilsel Örüntü Üretimi",
        "hukm": "Şuurlu/Öznel Deneyim Sahibi",
        "illa_proven_by": "dawaran",
        "qawadih": ["naqd", "farq"],
    },
]

QAWADIH_CATALOG: dict[str, dict[str, str]] = {
    "naqd": {
        "ar": "النقض",
        "tr": "Nakz (İllet mevcutken hükmün bulunmaması / Takhalluf)",
        "en": "Naqḍ (The alleged ʿilla obtains without the ruling)",
    },
    "farq": {
        "ar": "الفرق (إبداء الفارق)",
        "tr": "Fark (Asl'da bulunan fakat Fer‘de bulunmayan müessir vasıf)",
        "en": "Farq (A relevant difference distinguishes aṣl from farʿ)",
    },
    "adam_tathir": {
        "ar": "عدم التأثير",
        "tr": "Adem-i Te'sîr (Öne sürülen vasfın hükme hakikî etkisinin olmaması)",
        "en": "ʿAdam al-Taʾthīr (The claimed factor is causally irrelevant)",
    },
    "qalb": {
        "ar": "القلب",
        "tr": "Kalb (Aynı illeti hasmın aleyhine çevirme)",
        "en": "Qalb (Turning the proponent's own ʿilla against their conclusion)",
    },
    "muarada": {
        "ar": "المعارضة",
        "tr": "Mu‘âraza (Fer‘de zıt hükmü doğuran başka bir illet gösterme)",
        "en": "Muʿāraḍa (Positing a rival ʿilla yielding the opposite ruling in farʿ)",
    },
}


def _render_enthymeme_svg(
    stated: Proposition,
    hidden: Proposition | None,
    conclusion: Proposition,
    figure: int | None,
    stated_role: str,
    lang: str = "tr",
) -> str:
    """Render an illuminated SVG showing [Stated] + [Gizli Öncül (Matviyye)] ==> [Conclusion]."""
    esc = html.escape
    L = lang if lang in ("tr", "en") else "tr"
    title = (
        f"Kıyâs-ı Muzmar Rekonstrüksiyonu (Şekl-{figure})"
        if (L == "tr" and figure)
        else (f"Enthymeme Reconstruction (Figure {figure})" if figure else "Kıyâs-ı Muzmar — Çözümsüz")
    )

    stated_lbl = "SUĞRÂ (VERİLEN)" if stated_role == "minor" else "KÜBRÂ (VERİLEN)"
    hidden_lbl = "⚡ KÜBRÂ (GİZLİ / MATVİYYE)" if stated_role == "minor" else "⚡ SUĞRÂ (GİZLİ / MATVİYYE)"
    conc_lbl = "MATLÛB (NETÎCE)"

    def _trim(txt: str, n: int = 34) -> str:
        return txt if len(txt) <= n else txt[: n - 3] + "..."

    s_txt = _trim(stated.render(L))
    h_txt = _trim(hidden.render(L)) if hidden else ("Uygun gizli öncül yok" if L == "tr" else "No valid hidden premise")
    c_txt = _trim(conclusion.render(L))

    left_card = (stated_lbl, s_txt, "#d4a853", "#1d1a12", False)
    right_card = (hidden_lbl, h_txt, "#5dade2", "#121f2d", True)
    if stated_role == "major":
        left_card, right_card = right_card, left_card

    cards = [
        (22, left_card),
        (244, right_card),
        (466, (conc_lbl, c_txt, "#2ecc71", "#10231c", False)),
    ]

    card_svgs: list[str] = []
    for cx, (lbl, body, col, fill, dashed) in cards:
        dash_attr = ' stroke-dasharray="6,4"' if dashed else ""
        card_svgs.append(
            f'<rect x="{cx}" y="58" width="194" height="86" rx="11" fill="{fill}" stroke="{col}" stroke-width="2"{dash_attr} />'
            f'<text x="{cx + 97}" y="80" text-anchor="middle" fill="{col}" font-size="9.5" font-weight="800">{esc(lbl)}</text>'
            f'<text x="{cx + 97}" y="112" text-anchor="middle" fill="#f1f5f9" font-size="10.2" font-weight="600">{esc(body)}</text>'
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 682 184" '
        'style="width:100%;max-width:740px;background:#0c131c;border-radius:12px;border:1px solid #334357;">'
        f'<text x="341" y="30" text-anchor="middle" fill="#d4a853" font-size="13" font-weight="700">{esc(title)}</text>'
        + "".join(card_svgs)
        + '<text x="230" y="106" text-anchor="middle" fill="#d4a853" font-size="18" font-weight="800">+</text>'
        + '<text x="452" y="106" text-anchor="middle" fill="#2ecc71" font-size="18" font-weight="800">⇒</text>'
        + '<text x="341" y="168" text-anchor="middle" fill="#94a3b8" font-size="9.5">'
        + esc("Kesik çerçeveli öncül, en zayıf yeterli ontolojik yük (Ecved-i Matviyye) kuralıyla otomatik çıkarılmıştır." if L == "tr" else "Dashed premise is reconstructed with minimal modal strength.")
        + "</text></svg>"
    )


class MudmarEnthymemeEngine:
    """Reconstructs suppressed premises in enthymemes (Kıyâs-ı Muzmar / al-Muqaddima al-Maṭwiyya)."""

    @staticmethod
    def get_presets() -> list[dict[str, Any]]:
        return list(ENTHYMEME_PRESETS)

    def reconstruct(
        self,
        stated: Proposition,
        conclusion: Proposition,
        *,
        school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI,
        exact_modality: bool = False,
        max_results: int = 12,
        lang: str = "tr",
    ) -> dict[str, Any]:
        sc = LogicSchool(school)
        engine = QiyasEngine(school=sc)
        lattice = ModalityLattice()

        s_cf = conclusion.subject.name.casefold()
        p_cf = conclusion.predicate.name.casefold()
        st_s_cf = stated.subject.name.casefold()
        st_p_cf = stated.predicate.name.casefold()

        has_s = st_s_cf == s_cf or st_p_cf == s_cf
        has_p = st_s_cf == p_cf or st_p_cf == p_cf

        if has_s == has_p:
            raise ValueError(
                "Verilen öncül netîcenin tam olarak bir terimini (ya Asgar S ya da Ekber P) paylaşmalıdır / "
                "Stated premise must share exactly one term (either S or P) with the conclusion."
            )

        s_term = conclusion.subject
        p_term = conclusion.predicate
        candidates_spec: list[tuple[Figure, str]] = []

        if has_s:
            stated_role = "minor"
            if st_s_cf == s_cf:
                middle_term = stated.predicate
                # Minor is S–M -> Fig 1 (M–P) or Fig 2 (P–M)
                candidates_spec = [(Figure.FIRST, "MP"), (Figure.SECOND, "PM")]
            else:
                middle_term = stated.subject
                # Minor is M–S -> Fig 3 (M–P) or Fig 4 (P–M)
                candidates_spec = [(Figure.THIRD, "MP"), (Figure.FOURTH, "PM")]
        else:
            stated_role = "major"
            if st_p_cf == p_cf:
                middle_term = stated.subject
                # Major is M–P -> Fig 1 (S–M) or Fig 3 (M–S)
                candidates_spec = [(Figure.FIRST, "SM"), (Figure.THIRD, "MS")]
            else:
                middle_term = stated.predicate
                # Major is P–M -> Fig 2 (S–M) or Fig 4 (M–S)
                candidates_spec = [(Figure.SECOND, "SM"), (Figure.FOURTH, "MS")]

        solutions: list[dict[str, Any]] = []
        forms = (Form.A, Form.E, Form.I, Form.O)

        for fig, order in candidates_spec:
            if order == "MP":
                h_subj, h_pred = middle_term, p_term
            elif order == "PM":
                h_subj, h_pred = p_term, middle_term
            elif order == "SM":
                h_subj, h_pred = s_term, middle_term
            else:
                h_subj, h_pred = middle_term, s_term

            for f in forms:
                for mid in ALL_CORE_MODALITY_IDS:
                    hidden = Proposition(h_subj, h_pred, f, get_modality(mid))
                    syl = (
                        Syllogism(fig, stated, hidden)
                        if stated_role == "minor"
                        else Syllogism(fig, hidden, stated)
                    )
                    res = engine.evaluate(syl)
                    if not res.is_productive or res.conclusion is None:
                        continue
                    if res.conclusion.form != conclusion.form:
                        continue
                    is_exact = res.conclusion.modality.id == conclusion.modality.id
                    if exact_modality and not is_exact:
                        continue
                    if not lattice.entails(res.conclusion.modality, conclusion.modality):
                        continue

                    solutions.append(
                        {
                            "figure": fig.value,
                            "mood_name": res.mood_name,
                            "hidden_role": "major" if stated_role == "minor" else "minor",
                            "hidden_premise": hidden.as_dict(),
                            "derived_conclusion": res.conclusion.as_dict(),
                            "exact_modality": is_exact,
                            "proof_method": res.proof_method,
                            "_sort_key": (
                                hidden.modality.strength_rank,
                                0 if is_exact else 1,
                                fig.value,
                                0 if f.is_universal else 1,
                            ),
                        }
                    )

        solutions.sort(key=lambda d: d["_sort_key"])
        for d in solutions:
            d.pop("_sort_key", None)

        top_hidden = (
            Proposition.make(
                solutions[0]["hidden_premise"]["subject"]["name"],
                solutions[0]["hidden_premise"]["predicate"]["name"],
                solutions[0]["hidden_premise"]["form"],
                solutions[0]["hidden_premise"]["modality"],
            )
            if solutions
            else None
        )
        top_fig = solutions[0]["figure"] if solutions else None
        svg = _render_enthymeme_svg(stated, top_hidden, conclusion, top_fig, stated_role, lang=lang)

        return {
            "school": sc.value,
            "stated_role": stated_role,
            "middle_term": middle_term.name,
            "stated_premise": stated.as_dict(),
            "target_conclusion": conclusion.as_dict(),
            "total_solutions": len(solutions),
            "best_hidden_premise": solutions[0] if solutions else None,
            "solutions": solutions[:max_results],
            "svg": svg,
            "summary": {
                "tr": (
                    f"{len(solutions)} adet geçerli gizli öncül (mukaddime-i matviyye) bulundu; en zayıf yeterli öncül: {top_hidden.render('tr')} (Şekl-{top_fig})."
                    if top_hidden
                    else "Seçilen öncül ve netîceyi geçerli kılacak hiçbir gizli öncül (matviyye) bulunamadı."
                ),
                "en": (
                    f"Found {len(solutions)} valid suppressed premise(s); weakest sufficient premise: {top_hidden.render('en')} (Figure {top_fig})."
                    if top_hidden
                    else "No valid suppressed premise bridges the stated premise to the target conclusion."
                ),
            },
        }


class TamthilUsuliEngine:
    """Classical Juridical/Theological Analogy (Kıyâs-ı Temsîlî) & 5 Qawādiḥ Refutation Engine."""

    @staticmethod
    def get_presets() -> list[dict[str, Any]]:
        return list(TAMTHIL_PRESETS)

    @staticmethod
    def get_qawadih_catalog() -> dict[str, dict[str, str]]:
        return QAWADIH_CATALOG

    def evaluate(
        self,
        asl: str,
        far: str,
        illa: str,
        hukm: str,
        *,
        illa_proven_by: str = "dawaran",
        qawadih: list[str] | None = None,
        lang: str = "tr",
    ) -> dict[str, Any]:
        active_q = [q for q in (qawadih or []) if q in QAWADIH_CATALOG]
        mod_id = "daruriyya_mutlaqa" if illa_proven_by == "burhan_qati" else "mutlaqa_amma"

        minor = Proposition.make(far, illa, Form.A, mod_id)
        major = Proposition.make(illa, hukm, Form.A, mod_id)
        res = QiyasEngine().evaluate(Syllogism(Figure.FIRST, minor, major))

        if active_q:
            status = "refuted"
            epistemic_level = "merdud"
            ref_tr = "; ".join(QAWADIH_CATALOG[q]["tr"] for q in active_q)
            ref_en = "; ".join(QAWADIH_CATALOG[q]["en"] for q in active_q)
            verdict = {
                "tr": f"Temsîl çürütüldü (Kavâdih vârid oldu): {ref_tr}.",
                "en": f"Analogy refuted by classical Qawādiḥ: {ref_en}.",
                "ar": "التمثيل مردود لورود القوادح العلية عليه.",
            }
        elif illa_proven_by == "burhan_qati":
            status = "valid_certain"
            epistemic_level = "yaqin"
            verdict = {
                "tr": f"İllet kat‘î burhânla sâbit olduğundan Temsîl, Şekl-i Evvel Burhânına yükseldi: Her {far}, {hukm}'dir [Zarûriyye-i Mutlaka].",
                "en": f"Because the ʿilla is established by demonstrative Burhān, the analogy upgrades to Figure 1 certainty: Every {far} is {hukm}.",
                "ar": "إذ ثبتت العلة بالبرهان القطعي ارتقى التمثيل إلى القياس البرهاني اليقيني.",
            }
        else:
            status = "valid_probable"
            epistemic_level = "zann_galib"
            verdict = {
                "tr": f"Temsîl zann-ı gâlip (fıkhî/tecrübî hüccet) verir ({illa_proven_by}); kavâdih bulunamadı.",
                "en": f"Analogy yields probable warrant (ẓann ghālib) via {illa_proven_by}; no active Qawādiḥ.",
                "ar": "التمثيل يفيد الظن الغالب (حجة أصولية) ما لم يرد عليه قادح.",
            }

        return {
            "asl": asl,
            "far": far,
            "illa": illa,
            "hukm": hukm,
            "illa_proven_by": illa_proven_by,
            "status": status,
            "epistemic_level": epistemic_level,
            "active_qawadih": [
                {"code": q, **QAWADIH_CATALOG[q]} for q in active_q
            ],
            "figure1_reduction": {
                "minor": minor.as_dict(),
                "major": major.as_dict(),
                "conclusion": res.conclusion.as_dict() if res.conclusion else None,
            },
            "verdict": verdict,
        }


class HasriyyaExclusiveEngine:
    """Analyzes exclusive propositions (Kaziyye-i Hasriyye: İnnemâ / İllâ / "Yalnızca" / "Ancak ve Ancak")."""

    def analyze(
        self,
        subject: str,
        predicate: str,
        *,
        kind: str = "only_subject",
        modality: str = "daruriyya_mutlaqa",
    ) -> dict[str, Any]:
        mod = get_modality(modality)
        imm = ImmediateInferenceEngine()

        if kind == "only_subject":
            # "Yalnızca S, P'dir" (Only S is P) === Every P is S AND No non-S is P
            mantuq = Proposition.make(predicate, subject, Form.A, mod)
            mafhum = Proposition.make(Term(subject, negated=True), predicate, Form.E, mod)
            stmt_tr = f"Yalnızca {subject}, {predicate}'dir"
            stmt_en = f"Only {subject} is {predicate}"
            stmt_ar = f"إنما {predicate} {subject} (لا {predicate} إلا {subject})"
            upgraded_aks = Proposition.make(subject, predicate, Form.A, mod)
            note_tr = "Meşhûr A kaziyyesi yalnız I olarak aksederken, hasr (yalnızca) kaydı 'Her P, S'dir' ve 'Hiçbir lâ-S, P değildir' çiftini birlikte doğurur."
            note_en = "Exclusivity decomposes 'Only S is P' into universal inclusion (All P are S) plus negative contraposition (No non-S is P)."
        elif kind == "only_predicate":
            # "S ancak P'dir" (S is only P) === Every S is P AND No S is non-P
            mantuq = Proposition.make(subject, predicate, Form.A, mod)
            mafhum = Proposition.make(subject, Term(predicate, negated=True), Form.E, mod)
            stmt_tr = f"{subject} ancak {predicate}'dir"
            stmt_en = f"{subject} is only {predicate}"
            stmt_ar = f"ما {subject} إلا {predicate}"
            upgraded_aks = Proposition.make(predicate, subject, Form.A, mod)
            note_tr = "Hasr-ı mahmûl: Müspet mantûk (Her S, P'dir) ile menfî mefhûm-ı muhâlefet (Hiçbir S, lâ-P değildir) mecmuudur."
            note_en = "Predicate-exclusive decomposes 'S is only P' into 'Every S is P' and 'No S is non-P'."
        elif kind == "biconditional":
            # "S ancak ve ancak P'dir" === Every S is P AND Every P is S (Müsâvî / Full Aks!)
            mantuq = Proposition.make(subject, predicate, Form.A, mod)
            mafhum = Proposition.make(predicate, subject, Form.A, mod)
            stmt_tr = f"{subject} ancak ve ancak {predicate}'dir"
            stmt_en = f"{subject} if and only if {predicate}"
            stmt_ar = f"كل {subject} هو {predicate} وبالعكس (حصر حقيقي)"
            upgraded_aks = mafhum
            note_tr = "Hasr-ı hakîkî (tam müsâvât): A kaziyyesinin aks-i müstevîsi cüz'î I'den küllî A'ya terfî eder!"
            note_en = "Biconditional exclusivity upgrades Form A's simple conversion from particular (I) to universal (A)!"
        else:
            raise ValueError(f"Unknown hasriyya kind: {kind!r}")

        tan_1 = imm.contradict(mantuq).contradictory
        tan_2 = imm.contradict(mafhum).contradictory

        return {
            "kind": kind,
            "modality": mod.id,
            "statement": {"tr": stmt_tr, "en": stmt_en, "ar": stmt_ar},
            "mantuq": mantuq.as_dict(),
            "mafhum_mukhalafa": mafhum.as_dict(),
            "disjunctive_tanaqud": {
                "tr": f"Ya ({tan_1.render('tr')}) yahut ({tan_2.render('tr')})",
                "en": f"Either ({tan_1.render('en')}) OR ({tan_2.render('en')})",
                "ar": f"إما ({tan_1.render('ar')}) أو ({tan_2.render('ar')})",
            },
            "upgraded_aks_mustawi": {
                "standard_aks": imm.convert_simple(mantuq).as_dict(),
                "exclusive_aks": upgraded_aks.as_dict(),
                "note_tr": note_tr,
                "note_en": note_en,
            },
        }
