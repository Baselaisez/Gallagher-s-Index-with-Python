"""Multi-Paragraph Kalām & Philosophy Treatise Auditor (v1.5).

Parses full Turkish, Arabic, or English philosophical/theological passages into
categorical modal propositions, evaluates 2-premise syllogisms or multi-step
Qiyās Murakkab chains, audits claimed conclusions for modal overreach (Overclaim),
runs 14-fallacy Mugâlata diagnostics, and renders Proof Tree / Countermodel SVGs.
"""

from __future__ import annotations

import re
from typing import Any

from .art_studio import (
    AvicennianCountermodelArtist,
    ModalOppositionPolygonArtist,
    ProofTreeArtist,
)
from .chain_prover import QiyasMurakkabProver, _detect_figure
from .immediate import ImmediateInferenceEngine
from .modalities import ModalityLattice
from .modern_bridge import ModernModalBridge
from .mugalata import MugalataDetector
from .parser import ArgumentParser
from .propositions import Proposition
from .syllogism import LogicSchool, QiyasEngine, Syllogism

TREATISE_PRESETS: list[dict[str, str]] = [
    {
        "id": "gelenbevi_huduth_chain",
        "title_tr": "Gelenbevî & Kelâm: 4 Öncüllü Hudûs-i Âlem Zinciri (Şecere-i İstidlâl)",
        "title_en": "Gelenbevî & Kalām: 4-Premise Contingency & Creation Chain",
        "lang": "tr",
        "text": (
            "# Âlemin Hâdis ve Sâni‘e Muhtaç Oluşu (Kıyâs-ı Mürekkeb)\n"
            "Her alem bil-zarûre mütegayyirdir.\n"
            "Her mütegayyir bil-zarûre hadistir.\n"
            "Her hadis dâimâ mümkindir.\n"
            "Her mümkin bil-zarûre muhtaçtır.\n"
            "O halde her alem dâimâ muhtaçtır."
        ),
    },
    {
        "id": "hume_ghazali_overclaim",
        "title_tr": "Gazzâlî & Hume: Âdet/İktirân'dan Zarûrete Geçiş Hatâsı (Modal Overclaim)",
        "title_en": "Al-Ghazālī & Hume: Empirical Habit vs. Metaphysical Necessity (Overclaim)",
        "lang": "tr",
        "text": (
            "# Ateş ve Pamuk İktirânı (Vücûdiyye-i Lâ-Zarûriyye vs. Zarûret)\n"
            "Her temas bilfiil yanmadır.\n"
            "Her yanma fiilen ama zorunlu değil külleşmedir.\n"
            "O halde her temas zorunlu olarak külleşmedir."
        ),
    },
    {
        "id": "nasafi_ruyatullah_audit",
        "title_tr": "Nesefî Ru'yetullah Kıyâsı: İmkân / Fi‘liyyet Ayrışması",
        "title_en": "Al-Nasafī Vision of God: Actuality vs. Possibility Modal Audit",
        "lang": "en",
        "text": (
            "# Al-Nasafī Visibility Syllogism\n"
            "Every existent is possibly seen.\n"
            "Every deity is necessarily existent.\n"
            "Therefore: Every deity is necessarily seen."
        ),
    },
]

_CONC_MARKER_RE = re.compile(
    r"^(?:therefore|thus|so|hence|ergo|o\s+halde|öyleyse|oyleyse|demek\s+ki|"
    r"dolayısıyla|dolayisiyla|sonuç\s+olarak|netice|إذن|فالنتيجة|فإذن)\s*[:,-]?\s*(.+)$",
    flags=re.IGNORECASE,
)


class TreatiseAuditor:
    """Audits full multi-sentence arguments and generates SVG proof/countermodel reports."""

    def __init__(self, school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI) -> None:
        self.school = LogicSchool(school)
        self.parser = ArgumentParser()
        self.lattice = ModalityLattice()
        self.detector = MugalataDetector()

    @staticmethod
    def get_presets() -> list[dict[str, str]]:
        return list(TREATISE_PRESETS)

    def _audit_claimed_against_proved(
        self, claimed: Proposition, proved: Proposition
    ) -> dict[str, Any]:
        if claimed.subject != proved.subject or claimed.predicate != proved.predicate:
            return {
                "status": "term_mismatch",
                "claim_verified": False,
                "tr": f"İddia edilen terimler ({claimed.subject.name}–{claimed.predicate.name}) ispat edilen netîceyle ({proved.subject.name}–{proved.predicate.name}) uyuşmuyor.",
                "en": f"Claimed terms ({claimed.subject.name}–{claimed.predicate.name}) do not match proved conclusion ({proved.subject.name}–{proved.predicate.name}).",
            }
        if claimed.form != proved.form:
            return {
                "status": "form_mismatch",
                "claim_verified": False,
                "tr": f"Kemiyet/keyfiyet farkı: İddia {claimed.form.value}, çıkarılan netîce {proved.form.value}.",
                "en": f"Form mismatch: claimed {claimed.form.value}, whereas proof yields {proved.form.value}.",
            }
        if claimed.modality.id == proved.modality.id:
            return {
                "status": "exact",
                "claim_verified": True,
                "tr": f"Tam mutâbakat: İddia edilen netîce ({claimed.render('tr')}) birebir ispat edildi.",
                "en": f"Exact verification: claimed conclusion ({claimed.render('en')}) is proved verbatim.",
            }
        if self.lattice.entails(proved.modality, claimed.modality):
            return {
                "status": "sound_weaker",
                "claim_verified": True,
                "tr": f"Sahîh (mündemic): İspât daha güçlü olan ({proved.modality.label.tr}) cihetini verir; iddia edilen ({claimed.modality.label.tr}) onun altında sâdıktır.",
                "en": f"Sound (entailed): Proof yields stronger ({proved.modality.label.en}), entailing claimed ({claimed.modality.label.en}).",
            }
        return {
            "status": "modal_overclaim",
            "claim_verified": False,
            "tr": (
                f"Cihet Taşkınlığı (Modal Overclaim): Öncüller en fazla ({proved.modality.label.tr}) netîce verirken, "
                f"metin daha güçlü ({claimed.modality.label.tr}) iddiasında bulunmuştur!"
            ),
            "en": (
                f"Modal Overclaim: Premises only warrant ({proved.modality.label.en}), "
                f"yet the treatise leaps to ({claimed.modality.label.en})."
            ),
        }

    def analyze(self, text: str, *, lang: str = "tr") -> dict[str, Any]:
        raw_segments = [ln.strip() for ln in re.split(r"[\n;\.]+", text) if ln.strip()]
        commentary: list[str] = []
        premises: list[Proposition] = []
        claimed_conclusion: Proposition | None = None
        unparsed_lines: list[str] = []

        for idx, seg in enumerate(raw_segments):
            if seg.startswith("#") or seg.startswith("//"):
                commentary.append(seg.lstrip("#/ ").strip())
                continue
            m_conc = _CONC_MARKER_RE.match(seg)
            if m_conc and idx >= len(raw_segments) - 2 and len(premises) >= 1:
                try:
                    claimed_conclusion = self.parser.parse_proposition(m_conc.group(1))
                    continue
                except ValueError:
                    unparsed_lines.append(seg)
                    continue
            try:
                premises.append(self.parser.parse_proposition(seg))
            except ValueError:
                unparsed_lines.append(seg)

        if not premises:
            raise ValueError("Risâlede çözümlenebilir mantıkî kaziyye bulunamadı / No valid propositions parsed.")

        clean_text = "\n".join(
            ln for ln in raw_segments if not (ln.startswith("#") or ln.startswith("//"))
        )
        mugalata = self.detector.diagnose_text(clean_text, school=self.school)

        # Case A: Single proposition -> Immediate inference + Square Polygon SVG
        if len(premises) == 1:
            p = premises[0]
            imm = ImmediateInferenceEngine()
            sq = ModalOppositionPolygonArtist.render_svg(
                p.modality.id, subject=p.subject.name, predicate=p.predicate.name, lang=lang
            )
            return {
                "mode": "single_proposition",
                "school": self.school.value,
                "commentary": commentary,
                "parsed_premises": [p.as_dict()],
                "claimed_conclusion": None,
                "unparsed_lines": unparsed_lines,
                "is_productive": True,
                "claim_audit": None,
                "tanaqud": imm.contradict(p).as_dict(),
                "aks_mustawi": imm.convert_simple(p).as_dict(),
                "mugalata": mugalata,
                "svg_kind": "opposition_square",
                "svg": sq["svg"],
            }

        # Case B: Two premises -> Categorical Syllogism + Countermodel / Sharpness SVG
        if len(premises) == 2:
            p1, p2 = premises
            fig = _detect_figure(p1, p2)
            if fig is None:
                fig_rev = _detect_figure(p2, p1)
                if fig_rev is not None:
                    p1, p2, fig = p2, p1, fig_rev
            if fig is None:
                # Fallback to chain/error description cleanly
                raise ValueError("İki öncül arasında müşterek hadd-i evsat bulunamadı / No shared middle term.")

            eng = QiyasEngine(school=self.school)
            syl = Syllogism(fig, p1, p2)
            res = eng.evaluate(syl)
            bridge = ModernModalBridge().analyze_syllogism(syl)

            claim_audit = None
            if claimed_conclusion is not None:
                if res.is_productive and res.conclusion is not None:
                    claim_audit = self._audit_claimed_against_proved(claimed_conclusion, res.conclusion)
                else:
                    claim_audit = {
                        "status": "sterile_claim",
                        "claim_verified": False,
                        "tr": f"Kıyâs akîm ({res.fallacy_code}) olduğundan iddia edilen netîce ({claimed_conclusion.render('tr')}) çıkmaz.",
                        "en": f"Syllogism is sterile ({res.fallacy_code}); claimed conclusion ({claimed_conclusion.render('en')}) fails.",
                    }

            cm_art = AvicennianCountermodelArtist.analyze_and_render(
                syl,
                school=self.school,
                claimed_form=claimed_conclusion.form.value if claimed_conclusion else None,
                claimed_modality=claimed_conclusion.modality.id if claimed_conclusion else None,
                lang=lang,
            )

            return {
                "mode": "syllogism",
                "school": self.school.value,
                "commentary": commentary,
                "parsed_premises": [p1.as_dict(), p2.as_dict()],
                "claimed_conclusion": claimed_conclusion.as_dict() if claimed_conclusion else None,
                "unparsed_lines": unparsed_lines,
                "is_productive": res.is_productive,
                "syllogism_result": res.as_dict(),
                "claim_audit": claim_audit,
                "modern_bridge": bridge,
                "mugalata": mugalata,
                "svg_kind": "countermodel",
                "svg": cm_art["svg"],
                "countermodel_explanation": cm_art["explanation"],
            }

        # Case C: 3+ premises -> Qiyās Murakkab Chain Prover + Proof Tree SVG
        prover = QiyasMurakkabProver(QiyasEngine(school=self.school))
        # First derive full closure (target=None) or prove claimed target
        chain_res = prover.prove(premises, claimed_conclusion, max_depth=max(5, len(premises) + 1))

        # Epistemic weakest link across used premises
        weakest = min(premises, key=lambda pr: pr.modality.strength_rank)
        claim_audit = None
        proved_prop = None
        if chain_res.found and chain_res.target_node_id is not None:
            proved_prop = chain_res.nodes[chain_res.target_node_id].prop
        elif not chain_res.found and claimed_conclusion is not None:
            # Try finding strongest derivable proposition between same S and P to diagnose Modal Overclaim!
            closure = prover.prove(premises, None, max_depth=max(5, len(premises) + 1))
            same_sp = [
                n.prop
                for n in closure.nodes
                if n.prop.subject == claimed_conclusion.subject and n.prop.predicate == claimed_conclusion.predicate
            ]
            if same_sp:
                best_sp = max(same_sp, key=lambda pr: pr.modality.strength_rank)
                proved_prop = best_sp
                chain_res = prover.prove(premises, best_sp, max_depth=max(5, len(premises) + 1))

        if claimed_conclusion is not None:
            if proved_prop is not None:
                claim_audit = self._audit_claimed_against_proved(claimed_conclusion, proved_prop)
            else:
                claim_audit = {
                    "status": "unproved_claim",
                    "claim_verified": False,
                    "tr": f"Öncül zincirinden iddia edilen ({claimed_conclusion.render('tr')}) netîcesine ulaşılamadı.",
                    "en": f"Claimed conclusion ({claimed_conclusion.render('en')}) could not be derived from premise chain.",
                }

        tree_svg = ProofTreeArtist.render_chain_svg(chain_res, lang=lang)
        return {
            "mode": "chain_treatise",
            "school": self.school.value,
            "commentary": commentary,
            "parsed_premises": [p.as_dict() for p in premises],
            "claimed_conclusion": claimed_conclusion.as_dict() if claimed_conclusion else None,
            "unparsed_lines": unparsed_lines,
            "is_productive": bool(chain_res.found or chain_res.all_derived_count > 0),
            "chain_result": chain_res.as_dict(),
            "weakest_premise_modality": weakest.modality.label.as_dict(),
            "claim_audit": claim_audit,
            "mugalata": mugalata,
            "svg_kind": "proof_tree",
            "svg": tree_svg,
        }
