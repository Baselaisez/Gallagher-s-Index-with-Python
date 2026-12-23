"""Automated Multi-Step Chain Prover (Qiyās Murakkab: Mawṣūl & Mafṣūl al-Natāʾij).

Performs bounded BFS forward-chaining across Figures 1–4 with ModalityLattice
dominance pruning and optional ʿAks Mustawī steps.
"""

from __future__ import annotations

from dataclasses import dataclass

from .immediate import ImmediateInferenceEngine
from .modalities import ModalityLattice
from .propositions import Form, Proposition
from .syllogism import Figure, QiyasEngine, Syllogism


@dataclass(frozen=True, slots=True)
class DerivationNode:
    node_id: int
    prop: Proposition
    depth: int
    parents: tuple[int, ...]
    rule: str
    figure: int | None = None
    mood: str | None = None

    def as_dict(self) -> dict:
        return {
            "node_id": self.node_id,
            "prop": self.prop.as_dict(),
            "depth": self.depth,
            "parents": list(self.parents),
            "rule": self.rule,
            "figure": self.figure,
            "mood": self.mood,
        }


@dataclass(frozen=True, slots=True)
class ChainProofResult:
    premises: list[Proposition]
    target: Proposition | None
    found: bool
    target_node_id: int | None
    mawsul_steps: list[DerivationNode]
    mafsul_summary: dict
    all_derived_count: int
    nodes: list[DerivationNode]

    def as_dict(self) -> dict:
        return {
            "premises": [p.as_dict() for p in self.premises],
            "target": self.target.as_dict() if self.target else None,
            "found": self.found,
            "target_node_id": self.target_node_id,
            "mawsul_steps": [s.as_dict() for s in self.mawsul_steps],
            "mafsul_summary": self.mafsul_summary,
            "all_derived_count": self.all_derived_count,
            "sample_derived": [n.as_dict() for n in self.nodes[:25]],
        }


def _detect_figure(minor: Proposition, major: Proposition) -> Figure | None:
    """Detect which syllogistic figure (1..4) connects minor and major via a shared middle term."""
    ms, mp = minor.subject, minor.predicate
    mjs, mjp = major.subject, major.predicate
    if mp == mjs and ms != mjp:
        return Figure.FIRST
    if mp == mjp and ms != mjs:
        return Figure.SECOND
    if ms == mjs and mp != mjp:
        return Figure.THIRD
    if ms == mjp and mp != mjs:
        return Figure.FOURTH
    return None


def get_chain_presets() -> list[dict]:
    """Return 3 classical scholarly multi-premise Qiyās Murakkab presets."""
    return [
        {
            "id": "avicenna_substance",
            "title": "Avicennian / Gelenbevî Substance Chain (4-step Mawṣūl)",
            "premises": [
                {"subject": "İnsan", "predicate": "Nâtık", "form": "A", "modality": "daruriyya_mutlaqa"},
                {"subject": "Nâtık", "predicate": "Hayevân", "form": "A", "modality": "daruriyya_mutlaqa"},
                {"subject": "Hayevân", "predicate": "Cism", "form": "A", "modality": "daima_mutlaqa"},
                {"subject": "Cism", "predicate": "Hâdis", "form": "A", "modality": "mutlaqa_amma"},
            ],
            "target": {"subject": "İnsan", "predicate": "Hâdis", "form": "A", "modality": "mutlaqa_amma"},
        },
        {
            "id": "lunar_eclipse_wasfi",
            "title": "Gelenbevî Temporal + Waṣfī Eclipse Chain (p. 536)",
            "premises": [
                {"subject": "Kamer", "predicate": "Münkasif", "form": "A", "modality": "waqtiyya"},
                {"subject": "Münkasif", "predicate": "Muzlim", "form": "A", "modality": "mashruta_amma"},
                {"subject": "Muzlim", "predicate": "Gayr-ı Müdî'", "form": "A", "modality": "urfiyya_amma"},
            ],
            "target": {"subject": "Kamer", "predicate": "Gayr-ı Müdî'", "form": "A", "modality": "mutlaqa_amma"},
        },
        {
            "id": "mixed_figures_reduction",
            "title": "Cross-Figure Modal Deduction (Fig 2 + Fig 3 + Conversion)",
            "premises": [
                {"subject": "Kâtib", "predicate": "Müteharrik", "form": "A", "modality": "mashruta_khassa"},
                {"subject": "Sâkin", "predicate": "Müteharrik", "form": "E", "modality": "daruriyya_mutlaqa"},
                {"subject": "Kâtib", "predicate": "İnsan", "form": "A", "modality": "daima_mutlaqa"},
            ],
            "target": {"subject": "İnsan", "predicate": "Sâkin", "form": "O", "modality": "daima_mutlaqa"},
        },
    ]


class QiyasMurakkabProver:
    """Forward-chaining automated theorem prover for compound modal syllogisms."""

    def __init__(self, engine: QiyasEngine | None = None) -> None:
        self.engine = engine or QiyasEngine()
        self.imm = ImmediateInferenceEngine(school=self.engine.school.value)
        self.lattice = ModalityLattice()

    def prove(
        self,
        premises: list[Proposition],
        target: Proposition | None = None,
        *,
        max_depth: int = 4,
        use_aks_mustawi: bool = True,
        max_nodes: int = 250,
    ) -> ChainProofResult:
        nodes: list[DerivationNode] = []
        # Key: (subject, predicate, form) -> best node_id
        best_map: dict[tuple[str, bool, str, bool, Form], int] = {}

        def _key(p: Proposition) -> tuple[str, bool, str, bool, Form]:
            return (p.subject.name, p.subject.negated, p.predicate.name, p.predicate.negated, p.form)

        def _is_dominated(p: Proposition) -> bool:
            k = _key(p)
            if k not in best_map:
                return False
            existing = nodes[best_map[k]].prop
            return self.lattice.entails(existing.modality, p.modality)

        def _add_node(
            prop: Proposition,
            depth: int,
            parents: tuple[int, ...],
            rule: str,
            figure: int | None = None,
            mood: str | None = None,
        ) -> int | None:
            if len(nodes) >= max_nodes or _is_dominated(prop):
                return None
            nid = len(nodes)
            node = DerivationNode(nid, prop, depth, parents, rule, figure, mood)
            nodes.append(node)
            best_map[_key(prop)] = nid
            return nid

        for p in premises:
            _add_node(p, 0, (), "premise")

        def _matches_target(p: Proposition) -> bool:
            if target is None:
                return False
            return (
                p.subject == target.subject
                and p.predicate == target.predicate
                and p.form == target.form
                and self.lattice.entails(p.modality, target.modality)
            )

        target_nid: int | None = None
        for idx, n in enumerate(nodes):
            if _matches_target(n.prop):
                target_nid = idx
                break

        for depth in range(1, max_depth + 1):
            if target_nid is not None or len(nodes) >= max_nodes:
                break
            frontier_snapshot = list(nodes)
            added_any = False

            # 1. Optional ʿAks Mustawī on nodes from previous depth
            if use_aks_mustawi:
                for n in frontier_snapshot:
                    if n.depth != depth - 1:
                        continue
                    conv = self.imm.convert_simple(n.prop)
                    if conv.converts and conv.converse is not None:
                        nid = _add_node(conv.converse, depth, (n.node_id,), "aks_mustawi")
                        if nid is not None:
                            added_any = True
                            if _matches_target(conv.converse):
                                target_nid = nid
                                break
                if target_nid is not None:
                    break

            # 2. Pairwise syllogistic chaining across all 4 Figures
            current_snapshot = list(nodes)
            for n1 in current_snapshot:
                for n2 in current_snapshot:
                    if n1.node_id == n2.node_id:
                        continue
                    if max(n1.depth, n2.depth) != depth - 1:
                        continue
                    fig = _detect_figure(n1.prop, n2.prop)
                    if fig is None:
                        continue
                    res = self.engine.evaluate(Syllogism(fig, n1.prop, n2.prop))
                    if res.is_productive and res.conclusion is not None:
                        nid = _add_node(
                            res.conclusion,
                            depth,
                            (n1.node_id, n2.node_id),
                            f"fig{fig.value}_{res.proof_method}",
                            figure=fig.value,
                            mood=res.mood_name,
                        )
                        if nid is not None:
                            added_any = True
                            if _matches_target(res.conclusion):
                                target_nid = nid
                                break
                if target_nid is not None or len(nodes) >= max_nodes:
                    break

            if not added_any:
                break

        mawsul: list[DerivationNode] = []
        if target_nid is not None:
            needed: set[int] = set()
            stack = [target_nid]
            while stack:
                curr = stack.pop()
                if curr in needed:
                    continue
                needed.add(curr)
                for par in nodes[curr].parents:
                    stack.append(par)
            mawsul = [nodes[i] for i in sorted(needed)]

        used_premises = [n.prop.as_dict() for n in mawsul if n.depth == 0]
        final_conc = nodes[target_nid].prop.as_dict() if target_nid is not None else None
        mafsul_summary = {
            "premise_count": len(used_premises),
            "used_premises": used_premises,
            "final_conclusion": final_conc,
        }

        return ChainProofResult(
            premises=premises,
            target=target,
            found=target_nid is not None,
            target_node_id=target_nid,
            mawsul_steps=mawsul,
            mafsul_summary=mafsul_summary,
            all_derived_count=len(nodes) - len(premises),
            nodes=nodes,
        )
