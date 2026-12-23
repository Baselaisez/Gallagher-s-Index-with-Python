"""Mīzān & Şecere — Illuminated Logic Art Studio (v1.4).

Generates self-contained publication-grade SVG visualizations grounded strictly in
Avicennian / Post-Classical modal semantics, immediate inference, and forward-chaining proofs:

1. AvicennianCountermodelArtist: Semantic countermodel & modal-sharpness World Atlas SVG (w0/w1 × t0/t1)
   paired with classical *Mâdde-i Nakz* refutation gallery.
2. ModalOppositionPolygonArtist: Illuminated 8-pointed-star Square of Opposition + Aks-i Müstevî
   satellite matrix for any of the 15 Muwajjahāt.
3. ProofTreeArtist: Directed acyclic proof tree SVG for *Qiyās Murakkab* (*Mawṣūl al-Natāʾij*).
"""

from __future__ import annotations

import html
from typing import Any

from .chain_prover import ChainProofResult
from .immediate import ImmediateInferenceEngine
from .modalities import MODALITIES, ModalityKind, ModalityLattice, get_modality
from .propositions import Form, Proposition, Term
from .semantics import AvicennianModel, SemanticModelChecker
from .syllogism import LogicSchool, QiyasEngine, Syllogism

CLASSICAL_NAQZ_GALLERY: dict[str, dict[str, str]] = {
    "SALB_SUGHRA": {
        "tr": "Suğrâ sâlibe olduğunda Asgar terim Evsat'ın dışına çıkar; Evsat üzerinden Ekber'e köprü kurulamaz. Klasik misâl: «Hiçbir insan taş değildir; her taş cisimdir» — sonuç «Hiçbir insan cisim değildir» olmaz!",
        "en": "When the minor premise is negative, the minor term falls outside the middle term; no bridge connects S to P via M. Classical counterexample: «No human is stone; every stone is body» ≠ «No human is body».",
        "ar": "إذا كانت الصغرى سالبة خرج الأصغر عن الأوسط؛ مثال النقض: لا شيء من الإنسان بحجر، وكل حجر جسم.",
        "source": "Taḥrīr al-Qawāʿid al-Manṭiqiyya / Burhān-ı Gelenbevî (Şart-ı Şekl-i Evvel)",
    },
    "JUZIYYAT_KUBRA": {
        "tr": "Kübrâ cüz'î olduğunda suğrânın isabet ettiği Evsat fertleriyle kübrânın hüküm verdiği Evsat fertleri örtüşmeyebilir (İhtimâl-i Teğâyür). Örnek: «Her insan hayvandır; bazı hayvan at'tır» ↛ «Bazı insan at'tır».",
        "en": "When the major premise is particular, the middle-term instances in minor and major need not overlap. Classical counterexample: «Every human is animal; some animal is horse» ↛ «Some human is horse».",
        "ar": "إذا كانت الكبرى جزئية جاز أن يكون البعض المحكوم عليه غير المندرج تحت الأصغر: كل إنسان حيوان وبعض الحيوان فرس.",
        "source": "Burhān-ı Gelenbevî (Külliyyetü'l-Kübrâ) / Tahdhīb al-Manṭiq",
    },
    "ADAM_FILIYYAT_SUGHRA": {
        "tr": "Suğrâ yalnızca imkân (bil-kuvve) bildirirse Evsat sıfatı zâten fiilen sâbit olmayabilir; oysa Şekl-i Evvel/Sâlis'te Kübrâ hükmü fiilen Evsat olanlara sirâyet eder. Örnek: «Her atın uyanık olması mümkindir; her uyanık canlıdır» zarûrî bağlamında imkânsız geçiş.",
        "en": "A merely possible (mumkina) minor premise fails to anchor S within actual M; Cumhûr/Şemsiyye requires actual (fiʿliyya) minor to transmit Major's predicate (contrary to al-Fārābī's bi-l-imkān reading).",
        "ar": "انتفاء فعلية الصغرى يمنع سراية حكم الكبرى الفعلية إلى الأصغر عند الجمهور (خلافاً للفارابي).",
        "source": "Burhān-ı Gelenbevî (Şart-ı Cihet-i Şekl-i Evvel, s. 529–535)",
    },
    "ADAM_DAWAM_AW_INIKAS": {
        "tr": "Şekl-i Sânî'de iki terimin ihtilâf-ı keyfiyetle ayrışabilmesi için ya bir öncülde devâm-ı zâtî bulunmalı ya da Kübrâ altı mün‘akise-i sâlibeden olmalıdır. Aksi halde iki taraf geçici vakitlerde aynı Evsat'ta buluşabilir!",
        "en": "In Figure 2, S and P only separate cleanly if either a premise holds perpetually (dhātī dawām) or the negative major converts. Otherwise both S and P may hold of M at different times without contradiction.",
        "ar": "في الشكل الثاني إذا انتفى الدوام الذاتي وانعكاس السالبة جاز اجتماع الطرفين في الأوسط في وقتين مختلفين.",
        "source": "Burhān-ı Gelenbevî (Şekl-i Sânî İhtilâtât, s. 542–546)",
    },
    "MUMKINA_RESTRICTION_F2": {
        "tr": "Şekl-i Sânî'de mümkine öncülü ancak karşısında Zarûriyye-i Mutlaka (veya suğrâ mümkine iken Meşrûta) varsa ayırıcı güce ulaşır; zira sadece «olabilir» ile «fiilen değil» birleşince tenâkuz doğmaz.",
        "en": "In Figure 2, a mumkina premise can only separate terms against an absolute necessary (darūriyya muṭlaqa) or mashrūṭa foil.",
        "ar": "الممكنة في الشكل الثاني لا تنتج إلا مع الضرورية المطلقة أو المشروطة.",
        "source": "Taḥrīr al-Qawāʿid / Burhān-ı Gelenbevî",
    },
    "SALIBATAYN_OR_INVALID_F4": {
        "tr": "İki sâlibeden veya iki cüz'îden yahut Şekl-i Râbiʿde kemiyet/keyfiyet şartını ihlâl eden ikiliden netîce çıkmaz (Sû-i Te'lîf). Örnek: «Hiçbir taş insan değildir; hiçbir at taş değildir» ↛ at-insan bağı.",
        "en": "Two negative or two particular premises (or invalid F4 quantity/quality pairs) yield no syllogistic bond.",
        "ar": "لا قياس من سالبتين ولا من جزئيتين (سوء التأليف).",
        "source": "Tahdhīb al-Manṭiq / Burhān-ı Gelenbevî",
    },
    "ADAM_FILIYYAT_F4": {
        "tr": "Şekl-i Râbiʿde her iki öncülün de fi‘liyye olması şarttır; mümkine öncül ile ne aks-i tertîb ne de sâlibe in'ikâsı sağlanabilir.",
        "en": "Figure 4 strictly requires both premises to be actual (fiʿliyya); no mumkina premise yields a valid reduction.",
        "ar": "يشترط في الشكل الرابع فعلية المقدمتين معاً.",
        "source": "Burhān-ı Gelenbevî (Şekl-i Râbiʿ, s. 556)",
    },
    "ADAM_INIKAS_SALIBA_F4": {
        "tr": "Şekl-i Râbiʿde küllî sâlibe olan öncülün altı mün‘akise sâlibeden olması gerekir; vücûdiyye/mutlaka sâlibeler aks-i müstevî vermediğinden ircâ zinciri kırılır.",
        "en": "Figure 4 requires universal negative premises to be E-convertible; non-converting temporal E breaks Figure 1 reduction.",
        "ar": "إذا استُعملت السالبة الكلية في الرابع وجب أن تكون من الست المنعكسة.",
        "source": "Burhān-ı Gelenbevî / Taḥrīr (Şekl-i Râbiʿ)",
    },
    "JUZIYYATAYN": {
        "tr": "İki cüz'î öncülden kıyâs kurulmaz (Lâ intâce min cüz'iyyeteyn): biri «bazı A», diğeri «bazı B» derken tamâmen ayrık fertlere işâret edebilir.",
        "en": "Two particular premises cannot guarantee an overlap on the middle term.",
        "ar": "لا إنتاج من جزئيتين لاحتمال تغاير البعضين.",
        "source": "Taḥrīr al-Qawāʿid al-Manṭiqiyya",
    },
    "ITTIHAD_KAYF": {
        "tr": "Şekl-i Sânî'nin baş şartı iki mukaddimenin keyfiyette ihtilâfıdır (biri mûcebe, diğeri sâlibe olmalıdır). İki mûcebe aynı mahmûlde buluşsa bile mevzûlarını özdeşleştirmez!",
        "en": "Figure 2 requires opposite qualities (one affirmative, one negative): sharing a common predicate proves neither identity nor inclusion («Every human is animal; every horse is animal»).",
        "ar": "شرط الشكل الثاني اختلاف المقدمتين في الكيف؛ مثال النقض: كل إنسان حيوان وكل فرس حيوان.",
        "source": "Taḥrīr al-Qawāʿid / Burhān-ı Gelenbevî",
    },
    "DEFAULT": {
        "tr": "Semantik Kripke/İbn Sînâ dünyası (w₀, w₁ × t₀, t₁), seçilen öncülleri doğru kılarken iddia edilen netîceyi çürüten somut bir misâl (Mâdde-i Nakz) inşâ etmiştir.",
        "en": "The Avicennian world-time model (w₀, w₁ × t₀, t₁) makes both premises true while falsifying the tested conclusion (concrete counterexample).",
        "ar": "النموذج الدلالي (العوالم والأزمنة) يُثبت صدق المقدمتين مع كذب النتيجة المدّعاة (مادة النقض).",
        "source": "Muwajjahāt Semantic Auditor (Avicennian Temporal-Modal Model)",
    },
}


def _lookup_naqz_gallery(fallacy_code: str) -> dict[str, str]:
    if fallacy_code in CLASSICAL_NAQZ_GALLERY:
        return CLASSICAL_NAQZ_GALLERY[fallacy_code]
    for key, val in CLASSICAL_NAQZ_GALLERY.items():
        if key != "DEFAULT" and (key in fallacy_code or fallacy_code in key):
            return val
    return CLASSICAL_NAQZ_GALLERY["DEFAULT"]


def _render_world_atlas_svg(
    model: AvicennianModel,
    syl: Syllogism,
    target_prop: Proposition,
    *,
    mode: str,
    lang: str = "tr",
) -> str:
    """Render an illuminated SVG showing worlds (w0, w1) × times (t0, t1) and term badges."""
    esc = html.escape
    s_term, m_term, p_term = syl.minor_term, syl.middle_term, syl.major_term
    s_lbl = esc(s_term.name)
    m_lbl = esc(m_term.name)
    p_lbl = esc(p_term.name)

    if mode == "sharpness":
        title_txt = (
            "Modal Keskinlik Şâhidi (Daha Güçlü Cihet Çürütmesi)"
            if lang == "tr"
            else "Modal Sharpness Countermodel (Stronger Claim Refuted)"
        )
    else:
        title_txt = (
            "İbn Sînâcı / Kripke Mâdde-i Nakz (Karşı-Örnek Dünyası)"
            if lang == "tr"
            else "Avicennian / Kripke Countermodel Atlas (Māddat al-Naqḍ)"
        )

    footer_txt = (
        f"Suğrâ ✓  ·  Kübrâ ✓  ·  İddia ({target_prop.render('tr')}) ✗"
        if lang == "tr"
        else f"Minor ✓  ·  Major ✓  ·  Tested ({target_prop.render('en')}) ✗"
    )
    if len(footer_txt) > 84:
        footer_txt = footer_txt[:81] + "..."

    world_boxes: list[str] = []
    world_meta = [
        (model.actual_world, 24, "w₀ · Âlem-i Hâric (Actual)", "#2ecc71"),
        (
            next((w for w in model.worlds if w != model.actual_world), model.actual_world),
            344,
            "w₁ · Âlem-i Mümkin (Possible)",
            "#5dade2",
        ),
    ]

    for w_val, wx, w_title, w_col in world_meta:
        time_cards: list[str] = []
        for t_idx, t_val in enumerate(model.times[:2]):
            ty = 82 + t_idx * 80
            t_lbl = "t₀ · Vakt-i Muayyen" if t_idx == 0 else "t₁ · Sâir Evkât"
            ind_rows: list[str] = []
            for d_idx, d_val in enumerate(model.domain[:2]):
                dy = ty + 24 + d_idx * 24
                s_has = model.holds_term(s_term, d_val, w_val, t_val)
                m_has = model.holds_term(m_term, d_val, w_val, t_val)
                p_has = model.holds_term(p_term, d_val, w_val, t_val)
                pills = []
                for px_off, t_name, has_flag, active_col in (
                    (46, f"S:{s_lbl[:7]}", s_has, "#d4a853"),
                    (124, f"M:{m_lbl[:7]}", m_has, "#5dade2"),
                    (202, f"P:{p_lbl[:7]}", p_has, "#2ecc71"),
                ):
                    fill = f"rgba({ '212,168,83' if active_col=='#d4a853' else ('93,173,226' if active_col=='#5dade2' else '46,204,113') },0.20)" if has_flag else "rgba(255,255,255,0.03)"
                    stroke = active_col if has_flag else "#334155"
                    t_col = active_col if has_flag else "#64748b"
                    disp = t_name if has_flag else f"¬{t_name}"
                    pills.append(
                        f'<rect x="{wx + px_off}" y="{dy}" width="72" height="19" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1" />'
                        f'<text x="{wx + px_off + 36}" y="{dy + 13}" text-anchor="middle" fill="{t_col}" font-size="9.5" font-weight="600">{esc(disp)}</text>'
                    )
                ind_rows.append(
                    f'<text x="{wx + 20}" y="{dy + 13}" fill="#cbd5e1" font-size="10" font-weight="700">d{d_val}</text>'
                    + "".join(pills)
                )
            time_cards.append(
                f'<rect x="{wx + 10}" y="{ty}" width="252" height="72" rx="8" fill="#111924" stroke="#283546" stroke-width="1" />'
                f'<text x="{wx + 18}" y="{ty + 15}" fill="#94a3b8" font-size="10" font-weight="600">{esc(t_lbl)}</text>'
                + "".join(ind_rows)
            )

        world_boxes.append(
            f'<rect x="{wx}" y="44" width="272" height="202" rx="12" fill="#151f2c" stroke="{w_col}" stroke-width="1.8" />'
            f'<text x="{wx + 136}" y="66" text-anchor="middle" fill="{w_col}" font-size="11.5" font-weight="700">{esc(w_title)}</text>'
            + "".join(time_cards)
        )

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 310" '
        'style="width:100%;max-width:680px;background:#0d141d;border-radius:12px;border:1px solid #334357;">'
        '<defs>'
        '<marker id="cm-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#d4a853" />'
        '</marker>'
        '</defs>'
        f'<text x="320" y="26" text-anchor="middle" fill="#d4a853" font-size="13" font-weight="700">{esc(title_txt)}</text>'
        + "".join(world_boxes)
        + '<line x1="298" y1="145" x2="340" y2="145" stroke="#d4a853" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#cm-arrow)" marker-start="url(#cm-arrow)" />'
        + '<text x="320" y="135" text-anchor="middle" fill="#d4a853" font-size="9.5" font-weight="700">R(w₀,w₁)</text>'
        + '<rect x="24" y="258" width="592" height="36" rx="8" fill="#141d27" stroke="#d4a853" stroke-opacity="0.45" />'
        + f'<text x="320" y="280" text-anchor="middle" fill="#f8fafc" font-size="11" font-weight="600">{esc(footer_txt)}</text>'
        + "</svg>"
    )


def _render_maximal_seal_svg(syl: Syllogism, conclusion: Proposition, lang: str = "tr") -> str:
    """Golden seal SVG when a productive syllogism already reaches Zarûriyye-i Mutlaka (no stronger modal foil)."""
    esc = html.escape
    hdr = "Burhân-ı Katʿî · Aşılamaz Zarûret Mertebesi" if lang == "tr" else "Maximal Necessity Seal (No Stronger Modal Foil)"
    sub = conclusion.render(lang if lang in ("tr", "en") else "tr")
    note = (
        f"Şekl-{syl.figure.value}: Bu netîce en üst cihet olan Zarûriyye-i Mutlaka mertebesindedir; daha güçlü karşı-iddia yoktur."
        if lang == "tr"
        else f"Figure {syl.figure.value}: Conclusion already reaches darūriyya muṭlaqa — maximal modal strength."
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 220" '
        'style="width:100%;max-width:680px;background:#0d141d;border-radius:12px;border:1px solid #d4a853;">'
        '<polygon points="320,26 346,72 398,78 362,116 372,168 320,144 268,168 278,116 242,78 294,72" '
        'fill="rgba(212,168,83,0.10)" stroke="#d4a853" stroke-opacity="0.45" stroke-width="1.5" />'
        '<circle cx="320" cy="108" r="64" fill="none" stroke="#d4a853" stroke-opacity="0.35" stroke-dasharray="4,4" />'
        f'<text x="320" y="54" text-anchor="middle" fill="#d4a853" font-size="13.5" font-weight="700">{esc(hdr)}</text>'
        f'<text x="320" y="114" text-anchor="middle" fill="#2ecc71" font-size="13" font-weight="700">{esc(sub)}</text>'
        f'<text x="320" y="192" text-anchor="middle" fill="#cbd5e1" font-size="10.5">{esc(note)}</text>'
        '</svg>'
    )


class AvicennianCountermodelArtist:
    """Synthesizes minimal finite Avicennian Kripke/Temporal countermodels and renders illuminated SVGs."""

    @staticmethod
    def analyze_and_render(
        syl: Syllogism,
        school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI,
        claimed_form: str | None = None,
        claimed_modality: str | None = None,
        lang: str = "tr",
    ) -> dict[str, Any]:
        sc = LogicSchool(school)
        res = QiyasEngine(school=sc).evaluate(syl)
        lattice = ModalityLattice()
        checker = SemanticModelChecker()
        haq_poss = sc == LogicSchool.FARABI_IMKAN

        s_term, p_term = syl.minor_term, syl.major_term
        candidate_targets: list[Proposition] = []

        if claimed_form and claimed_modality:
            candidate_targets.append(Proposition(s_term, p_term, Form(claimed_form.upper()), get_modality(claimed_modality)))
            mode = "sharpness" if res.is_productive else "sterility"
        elif not res.is_productive:
            mode = "sterility"
            has_neg = syl.minor.form.is_negative or syl.major.form.is_negative
            has_part = syl.minor.form.is_particular or syl.major.form.is_particular
            def_form = (Form.O if has_part else Form.E) if has_neg else (Form.I if has_part else Form.A)
            univ_form = Form.E if has_neg else Form.A
            candidate_targets = [
                Proposition.make(s_term, p_term, def_form, "mutlaqa_amma"),
                Proposition.make(s_term, p_term, def_form, "mumkina_amma"),
                Proposition.make(s_term, p_term, univ_form, "mutlaqa_amma"),
            ]
        else:
            assert res.conclusion is not None
            mode = "sharpness"
            cf = res.conclusion.form
            cm = res.conclusion.modality
            for cand_mid in ("urfiyya_amma", "mashruta_amma", "daima_mutlaqa", "daruriyya_mutlaqa"):
                if cand_mid != cm.id and lattice.entails(cand_mid, cm.id):
                    candidate_targets.append(Proposition(s_term, p_term, cf, get_modality(cand_mid)))
            if not candidate_targets:
                # Already maximal necessity! Return golden seal directly.
                seal_svg = _render_maximal_seal_svg(syl, res.conclusion, lang=lang)
                return {
                    "mode": "maximal_strength",
                    "is_productive": True,
                    "fallacy_code": "",
                    "target_tested": res.conclusion.as_dict(),
                    "counterexample": None,
                    "classical_naqz": _lookup_naqz_gallery("DEFAULT"),
                    "explanation": {
                        "tr": f"Bu kıyâs doğrudan en yüksek cihet olan Zarûriyye-i Mutlaka ({res.conclusion.render('tr')}) netîcesini verir; daha güçlü geçersiz bir iddiaya karşı örnek aranmasına gerek yoktur.",
                        "en": f"This syllogism yields absolute necessity ({res.conclusion.render('en')}); no stronger foil exists to refute.",
                        "ar": f"هذا القياس ينتج الضرورية المطلقة ({res.conclusion.render('ar')}) وهي أعلى المراتب.",
                    },
                    "svg": seal_svg,
                }

        chosen_target = candidate_targets[0]
        found_ce = None
        for tgt in candidate_targets:
            ce = checker.find_syllogism_counterexample(
                syl.minor,
                syl.major,
                tgt,
                haqiqiyya_possible_subject=haq_poss,
                max_models_2ind=14000,
            )
            if ce is not None:
                found_ce = ce
                chosen_target = tgt
                break

        naqz = _lookup_naqz_gallery(res.fallacy_code)
        if found_ce is not None:
            svg = _render_world_atlas_svg(found_ce.model, syl, chosen_target, mode=mode, lang=lang)
            if mode == "sterility":
                exp = {
                    "tr": f"Karşı-Örnek (Mâdde-i Nakz) bulundu: Gösterilen İbn Sînâcı zaman-dünya modelinde Suğrâ ve Kübrâ DOĞRU, ancak iddia edilen netîce ({chosen_target.render('tr')}) YANLIŞTIR.",
                    "en": f"Semantic countermodel found: both premises hold while the claimed conclusion ({chosen_target.render('en')}) is FALSE.",
                    "ar": f"وُجد نموذج نقض دلالي: المقدمتان صادقتان والنتيجة المدعاة ({chosen_target.render('ar')}) كاذبة.",
                }
            else:
                exp = {
                    "tr": f"Modal Keskinlik İspâtı: Bu kıyâs {res.conclusion.render('tr') if res.conclusion else ''} netîcesini verse de, daha güçlü olan «{chosen_target.render('tr')}» iddiası alttaki modelle çürütülmüştür.",
                    "en": f"Modal Sharpness Proof: Although the syllogism yields {res.conclusion.render('en') if res.conclusion else ''}, the stronger claim «{chosen_target.render('en')}» is refuted below.",
                    "ar": f"برهان حدّة الجهة: النموذج يبطل الادعاء الأقوى ({chosen_target.render('ar')}).",
                }
            ce_dict = found_ce.as_dict()
        else:
            svg = _render_maximal_seal_svg(syl, res.conclusion or chosen_target, lang=lang)
            exp = {
                "tr": f"Küçük sonlu model uzayında (1–2 fert) «{chosen_target.render('tr')}» için karşı-örnek bulunamadı; klâsik Nakz kaidesi: {naqz['tr']}",
                "en": f"No small 1–2 individual counterexample found against «{chosen_target.render('en')}» within search bound; classical rule: {naqz['en']}",
                "ar": naqz["ar"],
            }
            ce_dict = None

        return {
            "mode": mode,
            "is_productive": res.is_productive,
            "fallacy_code": res.fallacy_code,
            "target_tested": chosen_target.as_dict(),
            "counterexample": ce_dict,
            "classical_naqz": naqz,
            "explanation": exp,
            "svg": svg,
        }


class ModalOppositionPolygonArtist:
    """Renders an illuminated Ottoman geometric Square of Opposition + Aks satellites SVG."""

    @staticmethod
    def render_svg(
        modality_id: str,
        subject: str = "Kâtib",
        predicate: str = "Müteharrik",
        lang: str = "tr",
    ) -> dict[str, Any]:
        mod = get_modality(modality_id)
        imm = ImmediateInferenceEngine()
        esc = html.escape
        forms = (Form.A, Form.E, Form.I, Form.O)
        corners: dict[str, dict[str, Any]] = {}

        for f in forms:
            p = Proposition.make(subject, predicate, f, mod)
            tan = imm.contradict(p)
            aks = imm.convert_simple(p)
            tan_obj = tan.contradictory
            if isinstance(tan_obj, Proposition):
                tan_code = tan_obj.modality.label.code
                tan_form = tan_obj.form.value
                tan_rendered = tan_obj.render("tr" if lang == "tr" else "en")
            else:
                tan_code = "Münfasıla"
                tan_form = f"{tan_obj.left.form.value}∨{tan_obj.right.form.value}"
                tan_rendered = tan_obj.render("tr" if lang == "tr" else "en")

            corners[f.value] = {
                "form": f.value,
                "prop_tr": p.render("tr"),
                "prop_en": p.render("en"),
                "prop_ar": p.render("ar"),
                "tanaqud": {
                    "form": tan_form,
                    "code": tan_code,
                    "rendered": tan_rendered,
                },
                "aks": {
                    "converts": aks.converts,
                    "converse_form": aks.converse.form.value if aks.converse else None,
                    "converse_code": aks.converse.modality.label.code if aks.converse else None,
                    "converse_tr": aks.converse.render("tr") if aks.converse else "Lâ Ten‘akis",
                    "rule_tr": aks.rule_tr,
                },
            }

        is_mumkina = modality_id in ("mumkina_amma", "mumkina_khassa", "hiniyya_mumkina", "waqtiyya_mumkina", "daima_mumkina")
        top_lbl = "Lâ-Tezâdd (İmkân Birleşebilir)" if is_mumkina else "Tezâdd (A ve E Birlikte Doğru Olamaz)"
        bot_lbl = "Duhûl Tahte't-Tezâdd (İkisi Birden Yanlış Olamaz)"
        diag_lbl = f"Tenâkuz ({corners['A']['tanaqud']['code']} / {corners['E']['tanaqud']['code']})"
        title = f"Muvâzehât / Tenâkuz Karesi & Aks-i Müstevî — {mod.label.tr} [{mod.label.code}]"

        # Corner box positions (A top-left, E top-right, I bottom-left, O bottom-right)
        coords = {
            "A": (92, 66, "#2ecc71", "Küllî Mûcebe"),
            "E": (428, 66, "#e74c3c", "Küllî Sâlibe"),
            "I": (92, 274, "#5dade2", "Cüz'î Mûcebe"),
            "O": (428, 274, "#f39c12", "Cüz'î Sâlibe"),
        }
        corner_cards: list[str] = []
        aks_badges: list[str] = []

        for fkey, (bx, by, bcol, qname) in coords.items():
            cd = corners[fkey]
            prop_txt = cd["prop_tr"] if lang == "tr" else cd["prop_en"]
            if len(prop_txt) > 30:
                prop_txt = prop_txt[:27] + "..."
            corner_cards.append(
                f'<rect x="{bx}" y="{by}" width="160" height="72" rx="10" fill="#141e29" stroke="{bcol}" stroke-width="2" />'
                f'<text x="{bx + 12}" y="{by + 20}" fill="{bcol}" font-size="13" font-weight="800">{fkey} · {esc(mod.label.code)}</text>'
                f'<text x="{bx + 148}" y="{by + 20}" text-anchor="end" fill="#94a3b8" font-size="9.5">{esc(qname)}</text>'
                f'<text x="{bx + 80}" y="{by + 42}" text-anchor="middle" fill="#eef3f8" font-size="9.5" font-weight="600">{esc(prop_txt)}</text>'
                f'<text x="{bx + 80}" y="{by + 60}" text-anchor="middle" fill="#d4a853" font-size="9">Nakîz: {esc(cd["tanaqud"]["form"])} [{esc(cd["tanaqud"]["code"])}]</text>'
            )

            # Outer Aks badge
            ax = 12 if fkey in ("A", "I") else 598
            ay = by + 16
            ok = cd["aks"]["converts"]
            acol = "#2ecc71" if ok else "#e74c3c"
            albl = f"Aks ✓ {cd['aks']['converse_form']}:{cd['aks']['converse_code']}" if ok else "Aks ×"
            aks_badges.append(
                f'<rect x="{ax}" y="{ay}" width="70" height="36" rx="8" fill="#101822" stroke="{acol}" stroke-width="1.3" />'
                f'<text x="{ax + 35}" y="{ay + 22}" text-anchor="middle" fill="{acol}" font-size="9.5" font-weight="700">{esc(albl)}</text>'
            )

        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 410" '
            'style="width:100%;max-width:720px;background:#0c131c;border-radius:12px;border:1px solid #334357;">'
            # Subtle 8-pointed Rub al-Hizb geometric star at center (340, 206)
            '<g opacity="0.16" stroke="#d4a853" fill="none" stroke-width="1.3">'
            '<rect x="296" y="162" width="88" height="88" />'
            '<rect x="296" y="162" width="88" height="88" transform="rotate(45 340 206)" />'
            '<circle cx="340" cy="206" r="58" stroke-dasharray="3,3" />'
            '</g>'
            # Top & Bottom horizontal bars
            '<line x1="252" y1="102" x2="428" y2="102" stroke="#e74c3c" stroke-width="2" '
            + ('stroke-dasharray="5,4" ' if is_mumkina else "")
            + '/>'
            '<line x1="252" y1="310" x2="428" y2="310" stroke="#5dade2" stroke-width="2" stroke-dasharray="6,3" />'
            # Side Tedahul bars
            '<line x1="172" y1="138" x2="172" y2="274" stroke="#2ecc71" stroke-width="2" />'
            '<line x1="508" y1="138" x2="508" y2="274" stroke="#f39c12" stroke-width="2" />'
            # Crossing Tanaqud diagonals
            '<line x1="252" y1="132" x2="428" y2="280" stroke="#d4a853" stroke-width="2.2" />'
            '<line x1="428" y1="132" x2="252" y2="280" stroke="#d4a853" stroke-width="2.2" />'
            # Labels
            f'<text x="340" y="28" text-anchor="middle" fill="#d4a853" font-size="13" font-weight="700">{esc(title)}</text>'
            f'<text x="340" y="92" text-anchor="middle" fill="#f87171" font-size="9.5" font-weight="700">{esc(top_lbl)}</text>'
            f'<text x="340" y="330" text-anchor="middle" fill="#7dd3fc" font-size="9.5" font-weight="700">{esc(bot_lbl)}</text>'
            '<text x="158" y="210" text-anchor="middle" fill="#2ecc71" font-size="9" font-weight="700" transform="rotate(-90 158 210)">Tedâhül (Küll → Cüz)</text>'
            '<text x="522" y="210" text-anchor="middle" fill="#f39c12" font-size="9" font-weight="700" transform="rotate(90 522 210)">Tedâhül (Küll → Cüz)</text>'
            '<rect x="242" y="193" width="196" height="24" rx="12" fill="#0c131c" stroke="#d4a853" stroke-width="1.4" />'
            f'<text x="340" y="209" text-anchor="middle" fill="#d4a853" font-size="10" font-weight="700">{esc(diag_lbl)}</text>'
            + "".join(corner_cards)
            + "".join(aks_badges)
            + f'<text x="340" y="388" text-anchor="middle" fill="#94a3b8" font-size="9.5">Mürekkebe ise Tenâkuz iki cüzlü Münfasıla-i Mâni‘atü\'l-Hulüv olur (Şemsiyye / Gelenbevî s. 432).</text>'
            + "</svg>"
        )

        return {
            "modality_id": modality_id,
            "modality_label": mod.label.as_dict(),
            "is_murakkaba": mod.kind == ModalityKind.MURAKKABA,
            "corners": corners,
            "relations": {
                "tezadd_holds": not is_mumkina,
                "duhul_holds": True,
                "tedahul_holds": True,
            },
            "svg": svg,
        }


class ProofTreeArtist:
    """Renders Qiyās Murakkab (Mawṣūl al-Natāʾij) derivation graphs as crisp layered SVG trees."""

    @staticmethod
    def render_chain_svg(result: ChainProofResult, lang: str = "tr") -> str:
        esc = html.escape
        chosen = list(result.mawsul_steps) if result.mawsul_steps else list(result.nodes[:8])
        if not chosen:
            return (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 120" '
                'style="width:100%;max-width:720px;background:#0d141d;border-radius:10px;border:1px solid #334357;">'
                '<text x="300" y="65" text-anchor="middle" fill="#94a3b8" font-size="12">Zincir istidlâl düğümü yok / No derivation nodes.</text></svg>'
            )

        by_depth: dict[int, list[Any]] = {}
        for n in chosen:
            by_depth.setdefault(n.depth, []).append(n)

        max_depth = max(by_depth.keys())
        max_cols = max(len(v) for v in by_depth.values())
        card_w, card_h = 178, 54
        h_gap, v_gap = 28, 56
        width = max(680, max_cols * (card_w + h_gap) + 60)
        height = max(220, (max_depth + 1) * (card_h + v_gap) + 90)

        pos: dict[int, tuple[float, float]] = {}
        for d in sorted(by_depth.keys()):
            row_nodes = by_depth[d]
            total_row_w = len(row_nodes) * card_w + (len(row_nodes) - 1) * h_gap
            start_x = (width - total_row_w) / 2.0
            y = 54 + d * (card_h + v_gap)
            for idx, node in enumerate(row_nodes):
                x = start_x + idx * (card_w + h_gap)
                pos[node.node_id] = (x, y)

        edges_svg: list[str] = []
        nodes_svg: list[str] = []
        used_ids = set(pos.keys())

        for n in chosen:
            cx, cy = pos[n.node_id]
            for p_idx, pid in enumerate(n.parents):
                if pid not in used_ids:
                    continue
                px, py = pos[pid]
                x1, y1 = px + card_w / 2.0, py + card_h
                x2, y2 = cx + card_w / 2.0, cy
                mid_y = (y1 + y2) / 2.0
                edges_svg.append(
                    f'<path d="M {x1:.1f} {y1:.1f} C {x1:.1f} {mid_y:.1f}, {x2:.1f} {mid_y:.1f}, {x2:.1f} {y2:.1f}" '
                    'fill="none" stroke="#5dade2" stroke-width="1.8" stroke-opacity="0.78" marker-end="url(#pt-arrow)" />'
                )
                if p_idx == 0 and n.rule != "premise":
                    lbl = f"Şekl-{n.figure}" if n.figure else n.rule
                    lx, ly = (x1 + x2) / 2.0, mid_y
                    edges_svg.append(
                        f'<rect x="{lx - 26:.1f}" y="{ly - 9:.1f}" width="52" height="16" rx="8" fill="#0d141d" stroke="#d4a853" stroke-width="1" />'
                        f'<text x="{lx:.1f}" y="{ly + 3:.1f}" text-anchor="middle" fill="#d4a853" font-size="8.5" font-weight="700">{esc(lbl[:12])}</text>'
                    )

        for n in chosen:
            x, y = pos[n.node_id]
            is_target = result.found and result.target_node_id == n.node_id
            if is_target:
                stroke, fill, tag_col, tag = "#2ecc71", "#10231c", "#2ecc71", "MATLÛB (HEDEF)"
            elif n.depth == 0:
                stroke, fill, tag_col, tag = "#d4a853", "#1d1a12", "#d4a853", f"ÖNCÜL #{n.node_id}"
            else:
                stroke, fill, tag_col, tag = "#5dade2", "#131e2c", "#5dade2", f"ARA NETÎCE ({n.rule})"

            text_prop = n.prop.render("tr" if lang == "tr" else "en")
            if len(text_prop) > 29:
                text_prop = text_prop[:26] + "..."
            nodes_svg.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{card_w}" height="{card_h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="{2.2 if is_target else 1.5}" />'
                f'<text x="{x + 9:.1f}" y="{y + 16:.1f}" fill="{tag_col}" font-size="8.5" font-weight="700">{esc(tag[:24])}</text>'
                f'<text x="{x + card_w / 2.0:.1f}" y="{y + 38:.1f}" text-anchor="middle" fill="#f1f5f9" font-size="9.5" font-weight="600">{esc(text_prop)}</text>'
            )

        title = (
            f"Şecere-i İstidlâl (Kıyâs-ı Mürekkeb) — {'HEDEF İSBÂT EDİLDİ' if result.found else 'TÜRETİLEN ZİNCİR'}"
            if lang == "tr"
            else f"Mawṣūl al-Natāʾij Proof Tree — {'TARGET PROVED' if result.found else 'DERIVATION GRAPH'}"
        )

        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            'style="width:100%;max-width:860px;background:#0d141d;border-radius:12px;border:1px solid #334357;">'
            '<defs>'
            '<marker id="pt-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            '<path d="M 0 1 L 10 5 L 0 9 z" fill="#5dade2" />'
            '</marker>'
            '</defs>'
            f'<text x="{width / 2:.1f}" y="28" text-anchor="middle" fill="#d4a853" font-size="13" font-weight="700">{esc(title)}</text>'
            + "".join(edges_svg)
            + "".join(nodes_svg)
            + "</svg>"
        )


class MLAnalyticsArtist:
    """Renders illuminated SVG charts for ML rule discovery (Feature Importance & Benchmark)."""

    @staticmethod
    def render_feature_svg(ml_report: dict[str, Any], lang: str = "tr") -> str:
        esc = html.escape
        gp = ml_report.get("global_productivity", {})
        feats = gp.get("top_features", [])[:8]
        bm = ml_report.get("model_benchmark", {})
        dt_acc = gp.get("decision_tree_test_accuracy", 1.0) * 100
        rf_acc = gp.get("random_forest_test_accuracy", 1.0) * 100
        mlp_acc = gp.get("neural_mlp_test_accuracy", 1.0) * 100

        title = (
            "14.400 Darblı Makine Öğrenmesi Öznitelik Önemi & Başarım Mîzânı"
            if lang == "tr"
            else "14,400-Mood ML Feature Importance & Model Benchmark"
        )
        max_imp = max((float(f.get("importance", 0.01)) for f in feats), default=0.2) or 0.2
        bars: list[str] = []
        for idx, f in enumerate(feats):
            y = 74 + idx * 28
            fname = str(f.get("feature", ""))
            imp = float(f.get("importance", 0.0))
            bw = max(8.0, (imp / max_imp) * 320.0)
            col = "#d4a853" if idx == 0 else ("#2ecc71" if idx < 3 else "#5dade2")
            bars.append(
                f'<text x="210" y="{y + 13}" text-anchor="end" fill="#cbd5e1" font-size="10.5" font-weight="600">{esc(fname)}</text>'
                f'<rect x="220" y="{y}" width="{bw:.1f}" height="17" rx="5" fill="{col}" fill-opacity="0.85" />'
                f'<text x="{226 + bw:.1f}" y="{y + 13}" fill="#eef3f8" font-size="10" font-weight="700">{imp * 100:.1f}%</text>'
            )

        pill_y = 74 + max(len(feats), 1) * 28 + 14
        height = pill_y + 52
        fal = bm.get("fallacy_classification", {})
        conc = bm.get("conclusion_modality", {})
        summary = (
            f"Üretkenlik DT/RF/MLP: {dt_acc:.1f}% / {rf_acc:.1f}% / {mlp_acc:.1f}% · "
            f"Cihet RF: {conc.get('random_forest', 0)*100:.1f}% · Fesâd RF: {fal.get('random_forest', 0)*100:.1f}%"
            if lang == "tr"
            else f"Productivity DT/RF/MLP: {dt_acc:.1f}% / {rf_acc:.1f}% / {mlp_acc:.1f}% · "
                 f"Conclusion RF: {conc.get('random_forest', 0)*100:.1f}% · Fallacy RF: {fal.get('random_forest', 0)*100:.1f}%"
        )

        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {height}" '
            'style="width:100%;max-width:720px;background:#0c131c;border-radius:12px;border:1px solid #334357;">'
            f'<text x="320" y="28" text-anchor="middle" fill="#d4a853" font-size="13" font-weight="700">{esc(title)}</text>'
            '<text x="320" y="48" text-anchor="middle" fill="#94a3b8" font-size="10">Random Forest / Decision Tree Split Relevance across 14,400 Modal Syllogisms</text>'
            + "".join(bars)
            + f'<rect x="24" y="{pill_y}" width="592" height="32" rx="8" fill="#131c26" stroke="#d4a853" stroke-opacity="0.45" />'
            + f'<text x="320" y="{pill_y + 20}" text-anchor="middle" fill="#2ecc71" font-size="10.5" font-weight="700">{esc(summary)}</text>'
            + "</svg>"
        )
