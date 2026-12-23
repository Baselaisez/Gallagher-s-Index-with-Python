"""Exhaustive 14,400-Mood Qiyās Sweep, Fallacy Code Export & Cross-School Diff Analytics."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
import sys

from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .propositions import Form, Proposition
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism


def _resolve_data_dir() -> Path:
    if getattr(sys, "frozen", False):
        exe_data = Path(sys.executable).resolve().parent / "data"
        if exe_data.exists():
            return exe_data
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent)) / "data"
    return Path(__file__).resolve().parents[2] / "data"


DEFAULT_DATA_DIR = _resolve_data_dir()
DEFAULT_DATASET_PATH = DEFAULT_DATA_DIR / "qiyas_14400_dataset.csv"
DEFAULT_SUMMARY_PATH = DEFAULT_DATA_DIR / "qiyas_14400_summary.json"
DEFAULT_SCHOOL_DIFF_PATH = DEFAULT_DATA_DIR / "school_comparison.json"


def _extract_features(
    figure: Figure,
    minor_form: Form,
    major_form: Form,
    minor_mod_id: str,
    major_mod_id: str,
) -> dict[str, int]:
    """Extract logical & modal features for ML interpretability and classical rule comparison."""
    mm = MODALITIES[minor_mod_id]
    mj = MODALITIES[major_mod_id]
    opposite_quality = int(minor_form.quality != major_form.quality)
    return {
        "figure": figure.value,
        "fig_1": int(figure == Figure.FIRST),
        "fig_2": int(figure == Figure.SECOND),
        "fig_3": int(figure == Figure.THIRD),
        "fig_4": int(figure == Figure.FOURTH),
        "minor_universal": int(minor_form.is_universal),
        "minor_affirmative": int(minor_form.is_affirmative),
        "major_universal": int(major_form.is_universal),
        "major_affirmative": int(major_form.is_affirmative),
        "opposite_quality": opposite_quality,
        "at_least_one_universal": int(minor_form.is_universal or major_form.is_universal),
        "minor_fiiliyya": int(mm.is_fiiliyya),
        "major_fiiliyya": int(mj.is_fiiliyya),
        "both_fiiliyya": int(mm.is_fiiliyya and mj.is_fiiliyya),
        "minor_wasfi": int(mm.is_wasfi),
        "major_wasfi": int(mj.is_wasfi),
        "minor_daruri": int(mm.is_daruri),
        "major_daruri": int(mj.is_daruri),
        "minor_daimi": int(mm.is_daimi),
        "major_daimi": int(mj.is_daimi),
        "either_dhati_daimi": int(
            (mm.is_daimi and not mm.is_wasfi) or (mj.is_daimi and not mj.is_wasfi)
        ),
        "minor_la_dawam": int(mm.has_la_dawam),
        "major_la_dawam": int(mj.has_la_dawam),
        "minor_la_darura": int(mm.has_la_darura),
        "major_la_darura": int(mj.has_la_darura),
        "minor_e_converts": int(minor_form == Form.E and minor_mod_id in (
            "daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma", "mashruta_khassa", "urfiyya_khassa"
        )),
        "major_e_converts": int(major_form == Form.E and major_mod_id in (
            "daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma", "mashruta_khassa", "urfiyya_khassa"
        )),
        "minor_o_converts": int(minor_form == Form.O and minor_mod_id in ("mashruta_khassa", "urfiyya_khassa")),
        "major_o_converts": int(major_form == Form.O and major_mod_id in ("mashruta_khassa", "urfiyya_khassa")),
        "minor_e_khassa": int(minor_form == Form.E and minor_mod_id in ("mashruta_khassa", "urfiyya_khassa")),
        "minor_strength": mm.strength_rank,
        "major_strength": mj.strength_rank,
    }


def _build_canonical_syl(
    fig: Figure, mf: Form, mjf: Form, m_mod: str, mj_mod: str
) -> Syllogism:
    if fig == Figure.FIRST:
        minor = Proposition.make("S", "M", mf, m_mod)
        major = Proposition.make("M", "P", mjf, mj_mod)
    elif fig == Figure.SECOND:
        minor = Proposition.make("S", "M", mf, m_mod)
        major = Proposition.make("P", "M", mjf, mj_mod)
    elif fig == Figure.THIRD:
        minor = Proposition.make("M", "S", mf, m_mod)
        major = Proposition.make("M", "P", mjf, mj_mod)
    else:
        minor = Proposition.make("M", "S", mf, m_mod)
        major = Proposition.make("P", "M", mjf, mj_mod)
    return Syllogism(fig, minor, major)


def run_exhaustive_sweep(
    dataset_path: Path = DEFAULT_DATASET_PATH,
    summary_path: Path = DEFAULT_SUMMARY_PATH,
    *,
    school: LogicSchool | str = LogicSchool.SHAMSIYYA_GELENBEVI,
    include_mutaakhkhirin_f4: bool | None = None,
) -> dict:
    """Loop through all 4 figures x 16 raw form pairs x 15 minor x 15 major modalities = 14,400 syllogisms."""
    engine = QiyasEngine(school=school, include_mutaakhkhirin_f4=include_mutaakhkhirin_f4)
    forms = (Form.A, Form.E, Form.I, Form.O)

    rows: list[dict] = []
    fig_counts: dict[int, dict[str, int]] = {f.value: {"total": 0, "productive": 0} for f in Figure}
    proof_counts: Counter[str] = Counter()
    conc_mod_counts: Counter[str] = Counter()
    fallacy_counts: Counter[str] = Counter()
    mood_counts: dict[str, dict[str, int]] = {}

    for fig in Figure:
        for mf in forms:
            for mjf in forms:
                mood_key = f"F{fig.value}:{mf.value}{mjf.value}"
                mood_counts[mood_key] = {"total": 0, "productive": 0}
                for m_mod in ALL_CORE_MODALITY_IDS:
                    for mj_mod in ALL_CORE_MODALITY_IDS:
                        syl = _build_canonical_syl(fig, mf, mjf, m_mod, mj_mod)
                        res = engine.evaluate(syl)

                        fig_counts[fig.value]["total"] += 1
                        mood_counts[mood_key]["total"] += 1
                        if res.is_productive:
                            fig_counts[fig.value]["productive"] += 1
                            mood_counts[mood_key]["productive"] += 1
                            proof_counts[res.proof_method] += 1
                            assert res.conclusion is not None
                            conc_mod_counts[res.conclusion.modality.id] += 1
                        else:
                            proof_counts["sterile"] += 1
                            fallacy_counts[res.fallacy_code or "UNKNOWN"] += 1

                        feats = _extract_features(fig, mf, mjf, m_mod, mj_mod)
                        row = {
                            **feats,
                            "minor_form": mf.value,
                            "major_form": mjf.value,
                            "minor_modality": m_mod,
                            "major_modality": mj_mod,
                            "is_productive": int(res.is_productive),
                            "conclusion_form": res.conclusion.form.value if res.conclusion else "",
                            "conclusion_modality": res.conclusion.modality.id if res.conclusion else "",
                            "proof_method": res.proof_method,
                            "fallacy_code": res.fallacy_code,
                        }
                        rows.append(row)

    dataset_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with dataset_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    total_evaluated = len(rows)
    total_productive = sum(r["is_productive"] for r in rows)
    summary = {
        "school": engine.school.value,
        "total_syllogisms": total_evaluated,
        "total_productive": total_productive,
        "total_sterile": total_evaluated - total_productive,
        "productivity_rate": round(total_productive / total_evaluated, 4),
        "by_figure": {
            str(k): {
                **v,
                "rate": round(v["productive"] / v["total"], 4),
            }
            for k, v in fig_counts.items()
        },
        "by_mood": {k: v for k, v in mood_counts.items() if v["productive"] > 0},
        "by_proof_method": dict(proof_counts),
        "by_fallacy_code": dict(fallacy_counts.most_common()),
        "by_conclusion_modality": dict(conc_mod_counts.most_common()),
        "dataset_path": str(dataset_path),
    }
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def run_school_comparison(output_path: Path = DEFAULT_SCHOOL_DIFF_PATH) -> dict:
    """Compare all 14,400 syllogisms across Shamsiyya/Gelenbevî, Qudamāʾ, and Al-Fārābī bi-l-Imkān."""
    schools = (
        LogicSchool.SHAMSIYYA_GELENBEVI,
        LogicSchool.QUDAMA,
        LogicSchool.FARABI_IMKAN,
    )
    engines = {s.value: QiyasEngine(school=s) for s in schools}
    forms = (Form.A, Form.E, Form.I, Form.O)

    per_school_fig: dict[str, dict[str, int]] = {
        s.value: {str(f.value): 0 for f in Figure} for s in schools
    }
    per_school_total: dict[str, int] = {s.value: 0 for s in schools}
    diffs_shamsiyya_vs_qudama: list[dict] = []
    diffs_farabi_vs_shamsiyya: list[dict] = []

    for fig in Figure:
        for mf in forms:
            for mjf in forms:
                for m_mod in ALL_CORE_MODALITY_IDS:
                    for mj_mod in ALL_CORE_MODALITY_IDS:
                        syl = _build_canonical_syl(fig, mf, mjf, m_mod, mj_mod)
                        res_sg = engines[LogicSchool.SHAMSIYYA_GELENBEVI.value].evaluate(syl)
                        res_qd = engines[LogicSchool.QUDAMA.value].evaluate(syl)
                        res_fb = engines[LogicSchool.FARABI_IMKAN.value].evaluate(syl)

                        for sname, res in (
                            (LogicSchool.SHAMSIYYA_GELENBEVI.value, res_sg),
                            (LogicSchool.QUDAMA.value, res_qd),
                            (LogicSchool.FARABI_IMKAN.value, res_fb),
                        ):
                            if res.is_productive:
                                per_school_fig[sname][str(fig.value)] += 1
                                per_school_total[sname] += 1

                        if res_sg.is_productive != res_qd.is_productive:
                            diffs_shamsiyya_vs_qudama.append({
                                "figure": fig.value,
                                "mood": f"{mf.value}{mjf.value}",
                                "minor_mod": m_mod,
                                "major_mod": mj_mod,
                                "shamsiyya_gelenbevi": res_sg.conclusion.short_code() if res_sg.conclusion else "STERILE",
                                "qudama": res_qd.conclusion.short_code() if res_qd.conclusion else "STERILE",
                            })
                        if res_fb.is_productive != res_sg.is_productive:
                            diffs_farabi_vs_shamsiyya.append({
                                "figure": fig.value,
                                "mood": f"{mf.value}{mjf.value}",
                                "minor_mod": m_mod,
                                "major_mod": mj_mod,
                                "farabi_imkan": res_fb.conclusion.short_code() if res_fb.conclusion else "STERILE",
                                "shamsiyya_gelenbevi": res_sg.conclusion.short_code() if res_sg.conclusion else "STERILE",
                            })

    report = {
        "total_per_school": 14400,
        "schools": {
            s.value: {
                "total_productive": per_school_total[s.value],
                "rate": round(per_school_total[s.value] / 14400, 4),
                "by_figure": per_school_fig[s.value],
            }
            for s in schools
        },
        "shamsiyya_vs_qudama_diff_count": len(diffs_shamsiyya_vs_qudama),
        "shamsiyya_vs_qudama_samples": diffs_shamsiyya_vs_qudama[:12],
        "farabi_vs_shamsiyya_diff_count": len(diffs_farabi_vs_shamsiyya),
        "farabi_vs_shamsiyya_samples": diffs_farabi_vs_shamsiyya[:12],
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report
