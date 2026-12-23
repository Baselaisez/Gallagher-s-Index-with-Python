"""Interactive Classical Islamic Logic Exam & Proof Tutor (İmtihân-ı Mantık).

Procedurally generates graded problems across Muwajjahāt, Tanāquḍ, ʿAks Mustawī,
Mukhtaliṭāt (Figures 1–4), Nisab-ı Erba‘a, and Sharṭiyyāt, and evaluates user answers.
"""

from __future__ import annotations

import random
import uuid

from .classical_mantiq import MadulaEngine, MadulaProposition, TermStatus
from .immediate import ImmediateInferenceEngine
from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .mugalata import MUGALATA_BY_CODE, MUGALATA_CATALOG
from .propositions import Form, Proposition
from .shartiyyat import ConditionalProposition, ConditionalRelation, DisjunctionType, DisjunctiveHypothetical, IstithnaiEngine
from .syllogism import Figure, QiyasEngine, Syllogism
from .zabt import ZabtNode, ZabtVecihleriEngine


class LogicExamEngine:
    """Procedural quiz generator and grader for classical Islamic logic."""

    def __init__(self) -> None:
        self._qiyas = QiyasEngine()
        self._imm = ImmediateInferenceEngine()
        self._ist = IstithnaiEngine()
        self._zabt = ZabtVecihleriEngine()
        self._active: dict[str, dict] = {}

    def generate_question(self, category: str = "mixed", seed: int | None = None) -> dict:
        rng = random.Random(seed)
        cats = ["mukhtalitat", "aks_mustawi", "tanaqud", "shartiyyat", "madula", "mugalata", "zabt", "lawahiq"]
        chosen = category if category in cats else rng.choice(cats)
        qid = str(uuid.uuid4())[:8]

        if chosen == "aks_mustawi":
            mid = rng.choice(ALL_CORE_MODALITY_IDS)
            form = rng.choice([Form.A, Form.E, Form.I, Form.O])
            prop = Proposition.make("S", "P", form, mid)
            res = self._imm.convert_simple(prop)
            correct = f"{res.converse.form.value}:{res.converse.modality.id}" if res.converts and res.converse else "NO_CONVERT"
            distractors = self._build_aks_distractors(correct, rng)
            options = [correct] + distractors
            rng.shuffle(options)
            q = {
                "question_id": qid,
                "category": "aks_mustawi",
                "prompt_en": f"What is the exact ʿAks Mustawī (Simple Conversion) of: {prop.render('en')}?",
                "prompt_tr": f"Aşağıdaki kaziyyenin Aks-i Müstevîsi nedir? {prop.render('tr')}",
                "prompt_ar": f"ما هو العكس المستوي للقضية: {prop.render('ar')}؟",
                "options": [{"id": o, "label": self._format_aks_option(o)} for o in options],
                "answer_id": correct,
                "explanation": {"en": res.rule_en, "tr": res.rule_tr, "ar": res.rule_ar},
            }
        elif chosen == "tanaqud":
            basita = [m for m in ALL_CORE_MODALITY_IDS if MODALITIES[m].kind.value == "basita"]
            mid = rng.choice(basita)
            form = rng.choice([Form.A, Form.E, Form.I, Form.O])
            prop = Proposition.make("S", "P", form, mid)
            res = self._imm.contradict(prop)
            c = res.contradictory
            assert isinstance(c, Proposition)
            correct = f"{c.form.value}:{c.modality.id}"
            pool = ["daruriyya_mutlaqa", "daima_mutlaqa", "mutlaqa_amma", "mumkina_amma", "hiniyya_mutlaqa", "hiniyya_mumkina"]
            distractors = []
            for p_m in pool:
                cand = f"{c.form.value}:{p_m}"
                if cand != correct and cand not in distractors:
                    distractors.append(cand)
                if len(distractors) == 3:
                    break
            options = [correct] + distractors
            rng.shuffle(options)
            q = {
                "question_id": qid,
                "category": "tanaqud",
                "prompt_en": f"What is the exact Tanāquḍ (Contradictory) of: {prop.render('en')}?",
                "prompt_tr": f"Aşağıdaki kaziyyenin nakîzi nedir? {prop.render('tr')}",
                "prompt_ar": f"ما هو نقيض القضية: {prop.render('ar')}؟",
                "options": [{"id": o, "label": self._format_aks_option(o)} for o in options],
                "answer_id": correct,
                "explanation": {"en": res.rule_en, "tr": res.rule_tr, "ar": res.rule_ar},
            }
        elif chosen == "shartiyyat":
            disj_type = rng.choice([DisjunctionType.HAQIQIYYA, DisjunctionType.MANIAT_AL_JAM, DisjunctionType.MANIAT_AL_KHULUWW])
            asserted = rng.choice([True, False])
            disj = DisjunctiveHypothetical(("A", "B"), Form.A, disj_type)
            res = self._ist.evaluate_disjunctive(disj, 0, asserted)
            correct = "PRODUCTIVE" if res["is_productive"] else "STERILE"
            act_en = "assert A" if asserted else "deny A"
            act_tr = "A'yı ispat (vaz‘-ı ayn)" if asserted else "A'yı nefy (ref‘-i ayn)"
            act_ar = "وضع عين المقدم (أ)" if asserted else "رفع عين المقدم (أ)"
            q = {
                "question_id": qid,
                "category": "shartiyyat",
                "prompt_en": f"Given '{disj.render('en')}' and we {act_en}: is the Istithnāʾī syllogism Productive or Sterile?",
                "prompt_tr": f"'{disj.render('tr')}' öncülünden sonra '{act_tr}' istisnâsı yapılırsa netîce çıkar mı?",
                "prompt_ar": f"في المنفصلة '{disj.render('ar')}' عند استثناء ({act_ar}): هل القياس منتج أم عقيم؟",
                "options": [
                    {"id": "PRODUCTIVE", "label": "Müntic / Productive (مُنتِج)"},
                    {"id": "STERILE", "label": "Akîm / Sterile (عقيم)"},
                ],
                "answer_id": correct,
                "explanation": res["explanation"],
            }
        elif chosen == "madula":
            is_affirm = rng.choice([True, False])
            pred_status = TermStatus.MADUL if is_affirm else TermStatus.MUHASSAL
            subj_name = rng.choice(["Ankâ", "Zümrüdüankâ"])
            prop = MadulaProposition(subj_name, "gören", affirmative=is_affirm, predicate_status=pred_status)
            eval_res = MadulaEngine.evaluate_truth(prop, subject_exists=False, subject_has_pred=False)
            correct = "TRUE" if eval_res["truth_value"] else "FALSE"
            q = {
                "question_id": qid,
                "category": "madula",
                "prompt_en": f"Empty-subject Khārijiyya test ({subj_name} does not exist): Is '{prop.render('en')}' True or False?",
                "prompt_tr": f"Boş mevzû / Hâricî vücûd testi ({subj_name} dış dünyada mevcut değildir): '{prop.render('tr')}' kaziyyesi doğru mu yanlış mı?",
                "prompt_ar": f"اختبار الموضوع المعدوم ({subj_name} غير موجود خارجاً): هل '{prop.render('ar')}' صادقة أم كاذبة؟",
                "options": [
                    {"id": "TRUE", "label": "Doğru / Sâdık (صادق · True)"},
                    {"id": "FALSE", "label": "Yanlış / Kâzib (كاذب · False)"},
                ],
                "answer_id": correct,
                "explanation": {
                    "en": eval_res["reason"]["en"],
                    "tr": eval_res["reason"]["tr"],
                    "ar": f"{eval_res['citation']}: {eval_res['reason']['tr']}",
                },
            }
        elif chosen == "mugalata":
            target_entry = rng.choice(MUGALATA_CATALOG)
            others = [e for e in MUGALATA_CATALOG if e.code != target_entry.code]
            rng.shuffle(others)
            opts = [target_entry] + others[:3]
            rng.shuffle(opts)
            q = {
                "question_id": qid,
                "category": "mugalata",
                "prompt_en": f"Identify the classical fallacy (Mughālaṭa) in: {target_entry.example_en}",
                "prompt_tr": f"Aşağıdaki kıyâs/istidlâlde hangi mugâlata (safsata) işlenmiştir? {target_entry.example_tr}",
                "prompt_ar": f"ما نوع المغالطة في المثال التالي: {target_entry.example_tr}؟",
                "options": [
                    {"id": f"MUG:{e.code}", "label": f"{e.tr} · {e.ar} ({e.en})"}
                    for e in opts
                ],
                "answer_id": f"MUG:{target_entry.code}",
                "explanation": {
                    "en": f"{target_entry.desc_en} Remedy: {target_entry.remedy_en}",
                    "tr": f"{target_entry.desc_tr} Çâre: {target_entry.remedy_tr}",
                    "ar": f"{target_entry.desc_tr} ({target_entry.source})",
                },
            }
        elif chosen == "zabt":
            tree_id = rng.choice(["yakiniyyat_6", "kulliyat_5", "shartiyyat_5", "muwajjahat_15"])
            tree = self._zabt.get_tree(tree_id)
            leaves = tree.collect_leaves()
            target_leaf = rng.choice(leaves)
            others = [lf for lf in leaves if lf.id != target_leaf.id]
            rng.shuffle(others)
            opts = [target_leaf] + others[:3]
            rng.shuffle(opts)

            def _path_nodes(node: ZabtNode, tid: str) -> list[ZabtNode]:
                if node.id == tid:
                    return [node]
                for c in node.children:
                    sub = _path_nodes(c, tid)
                    if sub:
                        return [node] + sub
                return []

            chain = _path_nodes(tree.root, target_leaf.id)
            # Exclude final leaf's label so question tests reasoning over branch criteria (using ancestor nodes + leaf question clues)
            steps_tr = " → ".join(n.label_tr for n in chain[1:-1]) or target_leaf.leaf_desc_tr
            steps_en = " → ".join(n.label_en for n in chain[1:-1]) or target_leaf.leaf_desc_en
            steps_ar = " ← ".join(n.label_ar for n in chain[1:-1]) or target_leaf.label_ar
            q = {
                "question_id": qid,
                "category": "zabt",
                "prompt_en": f"In '{tree.title_en}', follow this Zabt division chain ({steps_en}) with example '{target_leaf.example_en}': which terminal category results?",
                "prompt_tr": f"'{tree.title_tr}' ağacında [{steps_tr}] zabt taksîmi ve '{target_leaf.example_tr}' misâli hangi terime çıkar?",
                "prompt_ar": f"في '{tree.title_ar}' بناءً على السلسلة ({steps_ar}) والمثال '{target_leaf.example_tr}': ما القسم المنتهى إليه؟",
                "options": [
                    {"id": f"ZABT:{tree_id}:{lf.id}", "label": f"{lf.leaf_code} — {lf.label_tr} · {lf.label_ar} ({lf.label_en})"}
                    for lf in opts
                ],
                "answer_id": f"ZABT:{tree_id}:{target_leaf.id}",
                "explanation": {
                    "en": f"{target_leaf.leaf_desc_en} ({tree.source})",
                    "tr": f"{target_leaf.leaf_desc_tr} ({tree.source})",
                    "ar": f"{target_leaf.label_ar} — {target_leaf.leaf_desc_tr} ({tree.source})",
                },
            }
        elif chosen == "lawahiq":
            subkind = rng.choice(["mudmar", "tamthil", "hasr"])
            if subkind == "mudmar":
                q = {
                    "question_id": qid,
                    "category": "lawahiq",
                    "prompt_en": "In an enthymeme (Kıyâs-ı Muzmar): 'Zayd is mutable; therefore Zayd is originated.' Which suppressed major premise (mukaddime-i matviyye) completes Figure 1?",
                    "prompt_tr": "Kıyâs-ı Muzmar'da «Zeyd mütegayyirdir; o halde Zeyd hâdistir» istidlâlinde Şekl-i Evvel'i tamamlayan gizli Kübrâ (matviyye) hangisidir?",
                    "prompt_ar": "في القياس المضمر «زيد متغير، إذن زيد حادث»: ما الكبرى المطوية المتممة للشكل الأول؟",
                    "options": [
                        {"id": "MAJ_POS", "label": "Her mütegayyir hâdistir (Every mutable is originated)"},
                        {"id": "MAJ_REV", "label": "Her hâdis mütegayyirdir (Every originated is mutable)"},
                        {"id": "MAJ_NEG", "label": "Hiçbir mütegayyir hâdis değildir (No mutable is originated)"},
                        {"id": "MAJ_PART", "label": "Bazı hâdis mütegayyirdir (Some originated is mutable)"},
                    ],
                    "answer_id": "MAJ_POS",
                    "explanation": {
                        "tr": "Suğrâ 'Zeyd mütegayyirdir' olduğundan Şekl-i Evvel'de Kübrâ 'Her mütegayyir hâdistir' (küllî mûcebe) olmalıdır.",
                        "en": "To complete Figure 1 from 'Zayd is mutable', the major must be universal affirmative: 'Every mutable is originated'.",
                        "ar": "يشترط في الشكل الأول كلية الكبرى وإيجاب الصغرى: كل متغير حادث.",
                    },
                }
            elif subkind == "tamthil":
                q = {
                    "question_id": qid,
                    "category": "lawahiq",
                    "prompt_en": "In Usūl al-Fiqh analogy (Temsîl), what is the name of the refutation showing that the claimed ʿilla exists WITHOUT the ruling?",
                    "prompt_tr": "Kıyâs-ı Temsîlî'de (Usûl-i Fıkıh) iddia edilen illetin bulunduğu halde hükmün bulunmadığını (takhalluf) gösteren kadh hangisidir?",
                    "prompt_ar": "في القياس التمثيلي: ما اسم القادح الدال على وجود العلة مع تخلف الحكم؟",
                    "options": [
                        {"id": "Q_NAQD", "label": "Nakz (النقض — Takhalluf)"},
                        {"id": "Q_FARQ", "label": "Fark (الفرق — Separating Difference)"},
                        {"id": "Q_QALB", "label": "Kalb (القلب — Reversal)"},
                        {"id": "Q_MUAR", "label": "Mu‘âraza (المعارضة — Rival Cause)"},
                    ],
                    "answer_id": "Q_NAQD",
                    "explanation": {
                        "tr": "İllet mevcutken hükmün düşmesine Nakz / Takhalluf denir (Gelenbevî s. 606).",
                        "en": "Naqḍ (takhalluf) refutes an analogy by exhibiting a case where the ʿilla holds but the ruling fails.",
                        "ar": "النقض هو تخلف الحكم عن العلة المدعاة.",
                    },
                }
            else:
                q = {
                    "question_id": qid,
                    "category": "lawahiq",
                    "prompt_en": "What does the exclusive proposition (Kaziyye-i Hasriyye) 'Only S is P' (Yalnızca S, P'dir) entail in classical logic?",
                    "prompt_tr": "'Yalnızca S, P'dir' (Kaziyye-i Hasriyye) önermesinin tam mantıkî açılımı hangisidir?",
                    "prompt_ar": "ما حاصل القضية الحصرية «إنما P هو S» (لا P إلا S)؟",
                    "options": [
                        {"id": "H_PS", "label": "Her P, S'dir VE Hiçbir lâ-S, P değildir (Every P is S ∧ No non-S is P)"},
                        {"id": "H_SP", "label": "Yalnızca Her S, P'dir (Only Every S is P)"},
                        {"id": "H_PART", "label": "Bazı S, P'dir (Some S is P)"},
                        {"id": "H_NEG", "label": "Hiçbir S, P değildir (No S is P)"},
                    ],
                    "answer_id": "H_PS",
                    "explanation": {
                        "tr": "Hasr-ı mevzû ('Yalnızca S, P'dir'), 'Her P, S'dir' (mantûk) ve 'Hiçbir lâ-S, P değildir' (mefhûm-ı muhâlefet) bileşimidir.",
                        "en": "'Only S is P' decomposes into 'Every P is S' plus 'No non-S is P'.",
                        "ar": "المحصور الموضوع ينحل إلى: كل P هو S ولا شيء من لا-S بـP.",
                    },
                }
        else:
            # mukhtalitat
            fig = Figure(rng.choice([1, 2, 3, 4]))
            mf = rng.choice([Form.A, Form.E, Form.I, Form.O])
            mjf = rng.choice([Form.A, Form.E, Form.I, Form.O])
            mm = rng.choice(ALL_CORE_MODALITY_IDS)
            mjm = rng.choice(ALL_CORE_MODALITY_IDS)
            if fig == Figure.FIRST:
                minor, major = Proposition.make("S", "M", mf, mm), Proposition.make("M", "P", mjf, mjm)
            elif fig == Figure.SECOND:
                minor, major = Proposition.make("S", "M", mf, mm), Proposition.make("P", "M", mjf, mjm)
            elif fig == Figure.THIRD:
                minor, major = Proposition.make("M", "S", mf, mm), Proposition.make("M", "P", mjf, mjm)
            else:
                minor, major = Proposition.make("M", "S", mf, mm), Proposition.make("P", "M", mjf, mjm)

            res = self._qiyas.evaluate(Syllogism(fig, minor, major))
            correct = f"{res.conclusion.form.value}:{res.conclusion.modality.id}" if res.is_productive and res.conclusion else "STERILE"
            distractors = ["STERILE", "A:mutlaqa_amma", "E:daima_mutlaqa", "I:hiniyya_mutlaqa", "O:urfiyya_amma"]
            opts = [correct]
            for d in distractors:
                if d != correct and d not in opts:
                    opts.append(d)
                if len(opts) == 4:
                    break
            rng.shuffle(opts)
            q = {
                "question_id": qid,
                "category": "mukhtalitat",
                "prompt_en": f"Figure {fig.value}: Minor = {minor.render('en')} | Major = {major.render('en')}. What follows?",
                "prompt_tr": f"Şekl {fig.value}: Suğrâ = {minor.render('tr')} | Kübrâ = {major.render('tr')}. Netîce nedir?",
                "prompt_ar": f"الشكل {fig.value}: الصغرى = {minor.render('ar')} | الكبرى = {major.render('ar')}. ما النتيجة؟",
                "options": [{"id": o, "label": self._format_aks_option(o)} for o in opts],
                "answer_id": correct,
                "explanation": {
                    "en": res.proof_steps[-1].en if res.proof_steps else res.failure_reason_en,
                    "tr": res.proof_steps[-1].tr if res.proof_steps else res.failure_reason_tr,
                    "ar": res.proof_steps[-1].ar if res.proof_steps else res.failure_reason_ar,
                },
            }

        self._active[qid] = q
        return {k: v for k, v in q.items() if k != "answer_id"}

    def check_answer(self, question_id: str, selected_id: str) -> dict:
        if question_id not in self._active:
            raise KeyError(f"Unknown question_id: {question_id}")
        q = self._active[question_id]
        is_correct = selected_id == q["answer_id"]
        return {
            "question_id": question_id,
            "is_correct": is_correct,
            "selected_id": selected_id,
            "correct_id": q["answer_id"],
            "correct_label": self._format_aks_option(q["answer_id"]),
            "explanation": q["explanation"],
        }

    def _build_aks_distractors(self, correct: str, rng: random.Random) -> list[str]:
        candidates = [
            "NO_CONVERT", "I:mutlaqa_amma", "I:hiniyya_mutlaqa", "I:hiniyya_la_daima",
            "E:daruriyya_mutlaqa", "E:daima_mutlaqa", "E:urfiyya_amma", "O:urfiyya_khassa",
        ]
        out = [c for c in candidates if c != correct]
        rng.shuffle(out)
        return out[:3]

    def _format_aks_option(self, code: str) -> str:
        if code in ("NO_CONVERT", "STERILE", "PRODUCTIVE", "TRUE", "FALSE"):
            return {
                "NO_CONVERT": "Mün‘akis Olmaz / Does not convert (لا تنعكس)",
                "STERILE": "Akîm / Sterile (عقيم)",
                "PRODUCTIVE": "Müntic / Productive (مُنتِج)",
                "TRUE": "Doğru / Sâdık (صادق · True)",
                "FALSE": "Yanlış / Kâzib (كاذب · False)",
            }[code]
        if code.startswith("MUG:"):
            mcode = code.split(":", 1)[1]
            e = MUGALATA_BY_CODE[mcode]
            return f"{e.tr} · {e.ar} ({e.en})"
        if code.startswith("ZABT:"):
            _, tid, lid = code.split(":", 2)
            tree = self._zabt.get_tree(tid)
            lf = next(x for x in tree.collect_leaves() if x.id == lid)
            return f"{lf.leaf_code} — {lf.label_tr} · {lf.label_ar} ({lf.label_en})"
        if ":" not in code:
            return {
                "MAJ_POS": "Her mütegayyir hâdistir (Every mutable is originated)",
                "Q_NAQD": "Nakz (النقض — Takhalluf)",
                "H_PS": "Her P, S'dir VE Hiçbir lâ-S, P değildir (Every P is S ∧ No non-S is P)",
            }.get(code, code)
        form_s, mod_id = code.split(":", 1)
        m = MODALITIES[mod_id]
        return f"{form_s} — {m.label.tr} · {m.label.ar} ({m.label.en})"
