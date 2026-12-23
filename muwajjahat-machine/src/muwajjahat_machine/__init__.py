"""Muwajjahāt / Müveccehât Machine: Complete Post-Classical Islamic Modal Logic Engine."""

from .terminology import TrilingualLabel, FIGURES, FORMS, PROOF_METHODS
from .modalities import Modality, ModalityKind, ModalityLattice, MODALITIES, ALL_CORE_MODALITY_IDS
from .propositions import Term, Quantity, Quality, Form, Proposition, DisjunctiveProposition
from .immediate import ImmediateInferenceEngine, ConversionResult, ContradictionResult
from .syllogism import Figure, LogicSchool, Syllogism, ProofStep, SyllogismResult, QiyasEngine
from .shartiyyat import (
    ConditionalRelation,
    DisjunctionType,
    ConditionalProposition,
    DisjunctiveHypothetical,
    IstithnaiEngine,
    IqtiraniShartiEngine,
    ShartiyyatImmediateEngine,
)
from .chain_prover import DerivationNode, ChainProofResult, QiyasMurakkabProver, get_chain_presets
from .epistemology import EpistemicMatter, FiveArt, CausalRole, MATTER_REGISTRY, BurhanAnalyzer
from .proof_engines import KhulfProver, MusawatEngine
from .parser import ArgumentParser, get_parser_samples
from .exporter import (
    export_syllogism_latex,
    export_syllogism_markdown,
    export_heatmap_latex,
    export_chain_markdown,
)
from .tasavvurat import ConceptTerm, DefinitionKind, FourRelation, Predicable, TasavvuratEngine
from .exam import LogicExamEngine
from .corpus import Citation, SourceCorpus
from .kalam_critique import CASE_CATEGORIES, ClassicalCaseStudy, CLASSICAL_CASES, DeepMuwajjahatCritic, get_classical_cases
from .modern_bridge import ModernModalBridge
from .munazara import MunazaraEngine, MunazaraMoveKind, MunazaraTurn
from .classical_mantiq import (
    CopulaForm,
    DalalaAndOppositionsEngine,
    ExistenceReading,
    IftiradProver,
    MadulaEngine,
    MadulaProposition,
    ShartiAlgebraEngine,
    TamthilIstiqraEngine,
    TermStatus,
)
from .ml_engine import explain_syllogism_ml_path, extract_ml_qanuns
from .exporter import export_full_compendium_markdown, export_syllogism_html_dossier
from .mugalata import (
    MUGALATA_CATALOG,
    MUGALATA_BY_CODE,
    MugalataEntry,
    MugalataDetector,
    LOGIC_GLOSSARY,
    search_glossary,
)
from .zabt import ZabtNode, ZabtTree, ZabtVecihleriEngine
from .sahaif_and_risaleler import (
    CurcaniMunazaraAndNisabEngine,
    DawrTasalsulEngine,
    SAHAIF_AND_RISALELER_CASES,
    SahaifOntologyEngine,
)
from .treatise import TREATISE_PRESETS, TreatiseAuditor
from .lawahiq import (
    ENTHYMEME_PRESETS,
    TAMTHIL_PRESETS,
    HasriyyaExclusiveEngine,
    MudmarEnthymemeEngine,
    TamthilUsuliEngine,
)
from .packager import MachinePackager
from .reduction import FigureReductionEngine, compare_syllogism_across_schools
from .art_studio import (
    CLASSICAL_NAQZ_GALLERY,
    AvicennianCountermodelArtist,
    MLAnalyticsArtist,
    ModalOppositionPolygonArtist,
    ProofTreeArtist,
)
from .vahdet_and_tahlil import (
    VAHDET_PRESETS,
    SyllogismDiagramEngine,
    TahlilEngine,
    VahdetiSemaniyeEngine,
)

__all__ = [
    "TrilingualLabel",
    "FIGURES",
    "FORMS",
    "PROOF_METHODS",
    "Modality",
    "ModalityKind",
    "ModalityLattice",
    "MODALITIES",
    "ALL_CORE_MODALITY_IDS",
    "Term",
    "Quantity",
    "Quality",
    "Form",
    "Proposition",
    "DisjunctiveProposition",
    "ImmediateInferenceEngine",
    "ConversionResult",
    "ContradictionResult",
    "Figure",
    "LogicSchool",
    "Syllogism",
    "ProofStep",
    "SyllogismResult",
    "QiyasEngine",
    "ConditionalRelation",
    "DisjunctionType",
    "ConditionalProposition",
    "DisjunctiveHypothetical",
    "IstithnaiEngine",
    "IqtiraniShartiEngine",
    "ShartiyyatImmediateEngine",
    "DerivationNode",
    "ChainProofResult",
    "QiyasMurakkabProver",
    "get_chain_presets",
    "EpistemicMatter",
    "FiveArt",
    "CausalRole",
    "MATTER_REGISTRY",
    "BurhanAnalyzer",
    "KhulfProver",
    "MusawatEngine",
    "ArgumentParser",
    "get_parser_samples",
    "export_syllogism_latex",
    "export_syllogism_markdown",
    "export_heatmap_latex",
    "export_chain_markdown",
    "ConceptTerm",
    "DefinitionKind",
    "FourRelation",
    "Predicable",
    "TasavvuratEngine",
    "LogicExamEngine",
    "CASE_CATEGORIES",
    "ClassicalCaseStudy",
    "CLASSICAL_CASES",
    "DeepMuwajjahatCritic",
    "get_classical_cases",
    "ModernModalBridge",
    "MunazaraEngine",
    "MunazaraMoveKind",
    "MunazaraTurn",
    "explain_syllogism_ml_path",
    "extract_ml_qanuns",
    "export_full_compendium_markdown",
    "export_syllogism_html_dossier",
    "CopulaForm",
    "DalalaAndOppositionsEngine",
    "ExistenceReading",
    "IftiradProver",
    "MadulaEngine",
    "MadulaProposition",
    "ShartiAlgebraEngine",
    "TamthilIstiqraEngine",
    "TermStatus",
    "Citation",
    "SourceCorpus",
    "MUGALATA_CATALOG",
    "MUGALATA_BY_CODE",
    "MugalataEntry",
    "MugalataDetector",
    "LOGIC_GLOSSARY",
    "search_glossary",
    "ZabtNode",
    "ZabtTree",
    "ZabtVecihleriEngine",
    "DawrTasalsulEngine",
    "SahaifOntologyEngine",
    "CurcaniMunazaraAndNisabEngine",
    "SAHAIF_AND_RISALELER_CASES",
    "MachinePackager",
    "VAHDET_PRESETS",
    "VahdetiSemaniyeEngine",
    "TahlilEngine",
    "SyllogismDiagramEngine",
    "FigureReductionEngine",
    "compare_syllogism_across_schools",
    "CLASSICAL_NAQZ_GALLERY",
    "AvicennianCountermodelArtist",
    "MLAnalyticsArtist",
    "ModalOppositionPolygonArtist",
    "ProofTreeArtist",
    "TREATISE_PRESETS",
    "TreatiseAuditor",
    "ENTHYMEME_PRESETS",
    "TAMTHIL_PRESETS",
    "MudmarEnthymemeEngine",
    "TamthilUsuliEngine",
    "HasriyyaExclusiveEngine",
]
