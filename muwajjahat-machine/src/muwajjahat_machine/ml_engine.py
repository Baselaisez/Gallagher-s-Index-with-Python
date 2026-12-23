"""Interpretable Machine Learning Rule-Discovery, Behavioral Embeddings & Fallacy Classifier."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

from .analytics import DEFAULT_DATASET_PATH, DEFAULT_DATA_DIR, _extract_features, run_exhaustive_sweep
from .modalities import ALL_CORE_MODALITY_IDS, MODALITIES
from .propositions import Form
from .syllogism import Figure

DEFAULT_ML_REPORT_PATH = DEFAULT_DATA_DIR / "ml_report.json"

FEATURE_COLS: list[str] = [
    "fig_1",
    "fig_2",
    "fig_3",
    "fig_4",
    "minor_universal",
    "minor_affirmative",
    "major_universal",
    "major_affirmative",
    "opposite_quality",
    "at_least_one_universal",
    "minor_fiiliyya",
    "major_fiiliyya",
    "both_fiiliyya",
    "minor_wasfi",
    "major_wasfi",
    "minor_daruri",
    "major_daruri",
    "minor_daimi",
    "major_daimi",
    "either_dhati_daimi",
    "minor_la_dawam",
    "major_la_dawam",
    "minor_la_darura",
    "major_la_darura",
    "minor_e_converts",
    "major_e_converts",
    "minor_o_converts",
    "major_o_converts",
    "minor_e_khassa",
    "minor_strength",
    "major_strength",
]

CLASSICAL_COMPARISON_NOTES: dict[int, dict[str, str]] = {
    1: {
        "ar": "شروط الشكل الأول في التحرير والكلنبوي: إيجاب الصغرى، وكلية الكبرى، وفعلية الصغرى.",
        "tr": "Şekl-i Evvel şerâiti: Suğrânın îcâbı, kübrânın külliyeti ve suğrânın fi‘liyyeti.",
        "en": "Figure 1 conditions: Affirmative minor (minor_affirmative), universal major (major_universal), actual minor (minor_fiiliyya).",
    },
    2: {
        "ar": "شروط الشكل الثاني: اختلاف المقدمتين في الكيف، وكلية الكبرى، مع دوام إحدى المقدمتين أو انعكاس السالبة وكونهما فعليتين.",
        "tr": "Şekl-i Sânî şerâiti: Keyfiyette ihtilâf, kübrânın külliyeti ve cihet şartı (ikisi de fi‘lî + biri dâimî veya sâlibenin in‘ikâsı).",
        "en": "Figure 2 conditions: Opposite quality, universal major, plus modal durability/convertibility (both fiʿliyya + either dhātī dāʾimī or E-convertibility).",
    },
    3: {
        "ar": "شروط الشكل الثالث: إيجاب الصغرى، وكلية إحدى المقدمتين، وفعلية الصغرى.",
        "tr": "Şekl-i Sâlis şerâiti: Suğrânın îcâbı, mukaddimeteynden birinin külliyeti ve suğrânın fi‘liyyeti.",
        "en": "Figure 3 conditions: Affirmative minor, at least one universal premise, actual minor (minor_fiiliyya).",
    },
    4: {
        "ar": "شروط الشكل الرابع: عدم اجتماع السالبتين والجزئيتين، مع الشرائط الجهية (أو الضروب الثمانية في الموجهات عند المتأخرين).",
        "tr": "Şekl-i Râbi‘ şerâiti: İki sâlibe ve iki cüz'iyyenin içtimâ etmemesi ile muhtelitât şartları (Müteahhirînin 8 darbı dâhil).",
        "en": "Figure 4 conditions: Assertoric pairings (5 classical + 3 Mutaʾakhkhirīn special moods) combined with modal convertibility & fiʿliyya constraints.",
    },
}


def compute_modality_embeddings(df: pd.DataFrame) -> dict:
    """Unsupervised PCA (2D) + Agglomerative Clustering over each modality's syllogistic behavior.

    For each of the 15 core modalities, builds a behavioral vector encoding:
      - Productivity and conclusion-strength rank when used as Minor across 4×16×15 contexts
      - Productivity and conclusion-strength rank when used as Major across 4×16×15 contexts
    """
    rank_map = {mid: mod.strength_rank for mid, mod in MODALITIES.items()}
    df_work = df.copy()
    df_work["conc_rank"] = df_work["conclusion_modality"].map(rank_map).fillna(0.0)

    vectors: list[np.ndarray] = []
    for mid in ALL_CORE_MODALITY_IDS:
        as_min = df_work[df_work["minor_modality"] == mid].sort_values(
            ["figure", "minor_form", "major_form", "major_modality"]
        )
        as_maj = df_work[df_work["major_modality"] == mid].sort_values(
            ["figure", "minor_form", "major_form", "minor_modality"]
        )
        vec = np.concatenate([
            as_min["is_productive"].to_numpy(dtype=float),
            as_min["conc_rank"].to_numpy(dtype=float) / 100.0,
            as_maj["is_productive"].to_numpy(dtype=float),
            as_maj["conc_rank"].to_numpy(dtype=float) / 100.0,
        ])
        vectors.append(vec)

    X_emb = np.vstack(vectors)
    X_scaled = StandardScaler().fit_transform(X_emb)
    pca = PCA(n_components=2, random_state=42)
    coords = pca.fit_transform(X_scaled)

    clustering = AgglomerativeClustering(n_clusters=5)
    clusters = clustering.fit_predict(X_scaled)

    points = []
    for idx, mid in enumerate(ALL_CORE_MODALITY_IDS):
        mod = MODALITIES[mid]
        points.append({
            "id": mid,
            "code": mod.label.code,
            "ar": mod.label.ar,
            "tr": mod.label.tr,
            "en": mod.label.en,
            "kind": mod.kind.value,
            "x": round(float(coords[idx, 0]), 4),
            "y": round(float(coords[idx, 1]), 4),
            "cluster": int(clusters[idx]),
            "minor_prod_rate": round(float(df_work[df_work["minor_modality"] == mid]["is_productive"].mean()), 4),
            "major_prod_rate": round(float(df_work[df_work["major_modality"] == mid]["is_productive"].mean()), 4),
        })

    return {
        "n_modalities": len(points),
        "behavior_dim": int(X_emb.shape[1]),
        "pca_explained_variance_ratio": [round(float(v), 4) for v in pca.explained_variance_ratio_],
        "n_clusters": 5,
        "points": points,
    }


def unseen_modality_test(df: pd.DataFrame) -> dict:
    """Hide one modality completely, train on the other fourteen, then predict its moods.

    A random split leaves near-copies of every test mood in the training set. This asks whether
    the tree learned a rule it can carry over to a modality it never met.
    """
    rows = []
    for mod in sorted(df["minor_modality"].unique()):
        hidden = (df["minor_modality"] == mod) | (df["major_modality"] == mod)
        train, test = df[~hidden], df[hidden]
        tree = DecisionTreeClassifier(max_depth=12, random_state=42).fit(train[FEATURE_COLS], train["is_productive"])
        pred = tree.predict(test[FEATURE_COLS])
        truth = test["is_productive"].to_numpy()
        found = int(((pred == 1) & (truth == 1)).sum())
        rows.append({
            "modality": mod,
            "accuracy": round(float((pred == truth).mean()), 4),
            "always_sterile_baseline": round(float((truth == 0).mean()), 4),
            "productive_found": found,
            "productive_total": int(truth.sum()),
        })
    return {
        "mean_accuracy": round(float(np.mean([r["accuracy"] for r in rows])), 4),
        "mean_baseline": round(float(np.mean([r["always_sterile_baseline"] for r in rows])), 4),
        "worst": min(rows, key=lambda r: r["accuracy"]),
        "by_modality": rows,
    }


ML_CAVEAT = {
    "tr": "Bu modeller makinenin kendi hükümleriyle eğitilir. Yüksek isabet, kuralların öğrenildiğini gösterir; "
          "mantığın doğruluğunu göstermez. Doğruluk için Bağımsız Denetim sekmesine bakınız.",
    "en": "These models are trained on the machine's own verdicts. High accuracy shows the rules were learned, "
          "not that the logic is right. For correctness see the Independent Audit tab.",
}


def train_and_analyze(
    dataset_path: Path = DEFAULT_DATASET_PATH,
    report_path: Path = DEFAULT_ML_REPORT_PATH,
) -> dict:
    """Train interpretable Decision Trees, Random Forests, Fallacy Classifier & Modality Embeddings."""
    if not dataset_path.exists() or "fallacy_code" not in pd.read_csv(dataset_path, nrows=1).columns:
        run_exhaustive_sweep(dataset_path=dataset_path)

    df = pd.read_csv(dataset_path)
    X = df[FEATURE_COLS]
    y_prod = df["is_productive"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y_prod, test_size=0.2, random_state=42, stratify=y_prod
    )

    dt_global = DecisionTreeClassifier(max_depth=12, random_state=42)
    dt_global.fit(X_train, y_train)
    dt_test_acc = float(accuracy_score(y_test, dt_global.predict(X_test)))

    rf_global = RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=-1)
    rf_global.fit(X_train, y_train)
    rf_test_acc = float(accuracy_score(y_test, rf_global.predict(X_test)))
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    rf_cv_acc = float(np.mean(cross_val_score(rf_global, X, y_prod, cv=skf)))

    global_importances = sorted(
        [
            {"feature": col, "importance": round(float(imp), 4)}
            for col, imp in zip(FEATURE_COLS, rf_global.feature_importances_)
        ],
        key=lambda d: d["importance"],
        reverse=True,
    )

    per_figure_reports: dict[str, dict] = {}
    fig_features = [c for c in FEATURE_COLS if not c.startswith("fig_")]
    for fig_num in (1, 2, 3, 4):
        sub = df[df["figure"] == fig_num]
        Xf = sub[fig_features]
        yf = sub["is_productive"]
        dt_f = DecisionTreeClassifier(max_depth=8, random_state=42)
        dt_f.fit(Xf, yf)
        acc_f = float(accuracy_score(yf, dt_f.predict(Xf)))
        rules_text = export_text(dt_f, feature_names=fig_features, decimals=2)

        rf_f = RandomForestClassifier(n_estimators=80, random_state=42, n_jobs=-1)
        rf_f.fit(Xf, yf)
        top_feats = sorted(
            [
                {"feature": c, "importance": round(float(imp), 4)}
                for c, imp in zip(fig_features, rf_f.feature_importances_)
            ],
            key=lambda d: d["importance"],
            reverse=True,
        )[:6]

        per_figure_reports[str(fig_num)] = {
            "total_cases": int(len(sub)),
            "productive_cases": int(yf.sum()),
            "decision_tree_accuracy": round(acc_f, 4),
            "decision_tree_rules": rules_text,
            "top_features": top_feats,
            "classical_rule": CLASSICAL_COMPARISON_NOTES[fig_num],
        }

    # Conclusion Modality Predictor (productive rows only)
    prod_df = df[df["is_productive"] == 1].copy()
    Xp = prod_df[FEATURE_COLS]
    yp = prod_df["conclusion_modality"]
    Xp_tr, Xp_te, yp_tr, yp_te = train_test_split(Xp, yp, test_size=0.2, random_state=42)
    rf_conc = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1)
    rf_conc.fit(Xp_tr, yp_tr)
    conc_acc = float(accuracy_score(yp_te, rf_conc.predict(Xp_te)))
    conc_importances = sorted(
        [
            {"feature": col, "importance": round(float(imp), 4)}
            for col, imp in zip(FEATURE_COLS, rf_conc.feature_importances_)
        ],
        key=lambda d: d["importance"],
        reverse=True,
    )[:8]

    # Multi-Class Fallacy Classifier (sterile rows only)
    sterile_df = df[df["is_productive"] == 0].copy()
    Xs = sterile_df[FEATURE_COLS]
    ys = sterile_df["fallacy_code"].fillna("UNKNOWN")
    Xs_tr, Xs_te, ys_tr, ys_te = train_test_split(Xs, ys, test_size=0.2, random_state=42, stratify=ys)
    dt_fal = DecisionTreeClassifier(max_depth=12, random_state=42)
    dt_fal.fit(Xs_tr, ys_tr)
    rf_fal = RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=-1)
    rf_fal.fit(Xs_tr, ys_tr)
    fal_dt_acc = float(accuracy_score(ys_te, dt_fal.predict(Xs_te)))
    fal_rf_acc = float(accuracy_score(ys_te, rf_fal.predict(Xs_te)))
    fal_importances = sorted(
        [
            {"feature": col, "importance": round(float(imp), 4)}
            for col, imp in zip(FEATURE_COLS, rf_fal.feature_importances_)
        ],
        key=lambda d: d["importance"],
        reverse=True,
    )[:8]

    embeddings = compute_modality_embeddings(df)

    # Neural MLP Benchmark across all 3 tasks (with StandardScaler + early stopping)
    mlp_prod = make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=60, early_stopping=True, random_state=42),
    )
    mlp_prod.fit(X_train, y_train)
    mlp_prod_acc = float(accuracy_score(y_test, mlp_prod.predict(X_test)))

    mlp_conc = make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=80, early_stopping=True, random_state=42),
    )
    mlp_conc.fit(Xp_tr, yp_tr)
    mlp_conc_acc = float(accuracy_score(yp_te, mlp_conc.predict(Xp_te)))

    mlp_fal = make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=80, early_stopping=True, random_state=42),
    )
    mlp_fal.fit(Xs_tr, ys_tr)
    mlp_fal_acc = float(accuracy_score(ys_te, mlp_fal.predict(Xs_te)))

    dt_conc = DecisionTreeClassifier(max_depth=14, random_state=42)
    dt_conc.fit(Xp_tr, yp_tr)
    dt_conc_acc = float(accuracy_score(yp_te, dt_conc.predict(Xp_te)))

    model_benchmark = {
        "productivity": {
            "decision_tree": round(dt_test_acc, 4),
            "random_forest": round(rf_test_acc, 4),
            "neural_mlp": round(mlp_prod_acc, 4),
        },
        "conclusion_modality": {
            "decision_tree": round(dt_conc_acc, 4),
            "random_forest": round(conc_acc, 4),
            "neural_mlp": round(mlp_conc_acc, 4),
        },
        "fallacy_classification": {
            "decision_tree": round(fal_dt_acc, 4),
            "random_forest": round(fal_rf_acc, 4),
            "neural_mlp": round(mlp_fal_acc, 4),
        },
    }

    report = {
        "caveat": ML_CAVEAT,
        "unseen_modality_test": unseen_modality_test(df),
        "dataset_rows": int(len(df)),
        "productive_rows": int(len(prod_df)),
        "sterile_rows": int(len(sterile_df)),
        "global_productivity": {
            "decision_tree_test_accuracy": round(dt_test_acc, 4),
            "random_forest_test_accuracy": round(rf_test_acc, 4),
            "random_forest_5fold_cv_accuracy": round(rf_cv_acc, 4),
            "neural_mlp_test_accuracy": round(mlp_prod_acc, 4),
            "top_features": global_importances[:10],
            "decision_tree_rules_preview": export_text(dt_global, feature_names=FEATURE_COLS, max_depth=4, decimals=2),
        },
        "conclusion_modality_prediction": {
            "test_accuracy": round(conc_acc, 4),
            "neural_mlp_test_accuracy": round(mlp_conc_acc, 4),
            "num_classes": int(yp.nunique()),
            "top_features": conc_importances,
        },
        "fallacy_classification": {
            "num_fallacy_classes": int(ys.nunique()),
            "decision_tree_test_accuracy": round(fal_dt_acc, 4),
            "random_forest_test_accuracy": round(fal_rf_acc, 4),
            "neural_mlp_test_accuracy": round(mlp_fal_acc, 4),
            "class_counts": ys.value_counts().to_dict(),
            "top_features": fal_importances,
        },
        "model_benchmark": model_benchmark,
        "modality_embeddings": embeddings,
        "by_figure": per_figure_reports,
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


_FIGURE_TREE_CACHE: dict[int, tuple[DecisionTreeClassifier, list[str]]] = {}


FEATURE_DESCRIPTIONS: dict[str, dict[str, str]] = {
    "minor_universal": {"tr": "Suğrâ küllî mi?", "en": "Minor is universal"},
    "minor_affirmative": {"tr": "Suğrâ mûcebe mi?", "en": "Minor is affirmative"},
    "major_universal": {"tr": "Kübrâ küllî mi?", "en": "Major is universal"},
    "major_affirmative": {"tr": "Kübrâ mûcebe mi?", "en": "Major is affirmative"},
    "opposite_quality": {"tr": "Mukaddimeler keyfiyette muhâlif mi?", "en": "Opposite qualities"},
    "at_least_one_universal": {"tr": "En az bir mukaddime küllî mi?", "en": "At least one universal"},
    "minor_fiiliyya": {"tr": "Suğrâ fi‘liyye mi?", "en": "Minor is actual (fiʿliyya)"},
    "major_fiiliyya": {"tr": "Kübrâ fi‘liyye mi?", "en": "Major is actual (fiʿliyya)"},
    "both_fiiliyya": {"tr": "Her iki mukaddime fi‘liyye mi?", "en": "Both premises fiʿliyya"},
    "minor_wasfi": {"tr": "Suğrâ vasfiyye mi?", "en": "Minor is waṣfiyya"},
    "major_wasfi": {"tr": "Kübrâ vasfiyye mi?", "en": "Major is waṣfiyya"},
    "minor_daruri": {"tr": "Suğrâ zarûrî mi?", "en": "Minor is necessary"},
    "major_daruri": {"tr": "Kübrâ zarûrî mi?", "en": "Major is necessary"},
    "minor_daimi": {"tr": "Suğrâ dâimî mi?", "en": "Minor is perpetual"},
    "major_daimi": {"tr": "Kübrâ dâimî mi?", "en": "Major is perpetual"},
    "either_dhati_daimi": {"tr": "En az biri zâtî-dâimî (D1/D2) mi?", "en": "Either has dhātī dawām (D1/D2)"},
    "minor_la_dawam": {"tr": "Suğrâda lâ-devâm var mı?", "en": "Minor carries lā-dawām"},
    "major_la_dawam": {"tr": "Kübrâda lâ-devâm var mı?", "en": "Major carries lā-dawām"},
    "minor_la_darura": {"tr": "Suğrâda lâ-zarûret var mı?", "en": "Minor carries lā-ḍarūra"},
    "major_la_darura": {"tr": "Kübrâda lâ-zarûret var mı?", "en": "Major carries lā-ḍarūra"},
    "minor_e_converts": {"tr": "Suğrâ E aksedebilir mi (Altı/Yedi mün‘akise)?", "en": "Minor modality allows E-conversion"},
    "major_e_converts": {"tr": "Kübrâ E aksedebilir mi (Altı/Yedi mün‘akise)?", "en": "Major modality allows E-conversion"},
    "minor_o_converts": {"tr": "Suğrâ O aksedebilir mi (Hâssa)?", "en": "Minor modality allows O-conversion (Khāṣṣa)"},
    "major_o_converts": {"tr": "Kübrâ O aksedebilir mi (Hâssa)?", "en": "Major modality allows O-conversion (Khāṣṣa)"},
    "minor_e_khassa": {"tr": "Suğrâ E-hâssa mı?", "en": "Minor E-modality is khāṣṣa"},
    "minor_strength": {"tr": "Suğrâ cihet kuvvet skoru", "en": "Minor modal strength"},
    "major_strength": {"tr": "Kübrâ cihet kuvvet skoru", "en": "Major modal strength"},
}


def _get_figure_tree(fig_num: int, dataset_path: Path = DEFAULT_DATASET_PATH) -> tuple[DecisionTreeClassifier, list[str]]:
    if fig_num in _FIGURE_TREE_CACHE:
        return _FIGURE_TREE_CACHE[fig_num]
    if not dataset_path.exists():
        run_exhaustive_sweep(dataset_path=dataset_path)
    df = pd.read_csv(dataset_path)
    fig_features = [c for c in FEATURE_COLS if not c.startswith("fig_")]
    sub = df[df["figure"] == fig_num]
    clf = DecisionTreeClassifier(max_depth=10, random_state=42)
    clf.fit(sub[fig_features], sub["is_productive"])
    _FIGURE_TREE_CACHE[fig_num] = (clf, fig_features)
    return clf, fig_features


def explain_syllogism_ml_path(
    figure: int,
    minor_form: str,
    minor_modality: str,
    major_form: str,
    major_modality: str,
    *,
    dataset_path: Path = DEFAULT_DATASET_PATH,
) -> dict:
    """Trace exact DecisionTree split rules on a syllogism and compare with Burhān-ı Gelenbevî canon."""
    fig = Figure(figure)
    mf = Form(minor_form.upper())
    mjf = Form(major_form.upper())
    feat_dict = _extract_features(fig, mf, mjf, minor_modality, major_modality)

    clf, fig_features = _get_figure_tree(fig.value, dataset_path=dataset_path)
    x_df = pd.DataFrame([[feat_dict[c] for c in fig_features]], columns=fig_features)
    pred = int(clf.predict(x_df)[0])
    probs = clf.predict_proba(x_df)[0]
    classes = list(clf.classes_)
    prod_prob = float(probs[classes.index(1)]) if 1 in classes else float(pred)

    tree = clf.tree_
    node_indicator = clf.decision_path(x_df)
    node_index = node_indicator.indices[node_indicator.indptr[0] : node_indicator.indptr[1]]

    path_steps: list[dict] = []
    for node_id in node_index:
        if tree.children_left[node_id] == tree.children_right[node_id]:
            counts = tree.value[node_id][0]
            path_steps.append(
                {
                    "node_id": int(node_id),
                    "is_leaf": True,
                    "predicted_productive": bool(pred),
                    "leaf_counts": [int(c) for c in counts],
                    "rule_en": f"Leaf -> {'Productive' if pred else 'Sterile'} (samples={int(sum(counts))})",
                    "rule_tr": f"Yaprak -> {'Üretken' if pred else 'Akîm'} (örnek={int(sum(counts))})",
                }
            )
            continue

        feat_idx = int(tree.feature[node_id])
        feat_name = fig_features[feat_idx]
        threshold = float(tree.threshold[node_id])
        val = float(feat_dict[feat_name])
        go_left = val <= threshold
        op = "<=" if go_left else ">"
        desc = FEATURE_DESCRIPTIONS.get(feat_name, {"tr": feat_name, "en": feat_name})
        if threshold == 0.5 and feat_name not in ("minor_strength", "major_strength"):
            cond_en = f"{desc['en']} = {'NO' if go_left else 'YES'} ({feat_name} {op} 0.50)"
            cond_tr = f"{desc['tr']} -> {'HAYIR' if go_left else 'EVET'} ({feat_name} {op} 0.50)"
        else:
            cond_en = f"{desc['en']}: {val:.2f} {op} {threshold:.2f}"
            cond_tr = f"{desc['tr']}: {val:.2f} {op} {threshold:.2f}"
        path_steps.append(
            {
                "node_id": int(node_id),
                "is_leaf": False,
                "feature": feat_name,
                "value": val,
                "threshold": threshold,
                "direction": "left" if go_left else "right",
                "rule_en": cond_en,
                "rule_tr": cond_tr,
            }
        )

    return {
        "figure": fig.value,
        "minor_form": mf.value,
        "minor_modality": minor_modality,
        "major_form": mjf.value,
        "major_modality": major_modality,
        "ml_predicted_productive": bool(pred),
        "ml_productive_probability": round(prod_prob, 4),
        "classical_comparison": CLASSICAL_COMPARISON_NOTES.get(fig.value, {}),
        "path_steps": path_steps,
    }


def extract_ml_qanuns(
    dataset_path: Path = DEFAULT_DATASET_PATH,
    *,
    min_support: int = 40,
    max_per_figure: int = 8,
) -> dict:
    """Distill exact pure DecisionTree leaf laws (Kānûn / Şart) per Figure and verify empirically over all 14,400 rows."""
    if not dataset_path.exists():
        run_exhaustive_sweep(dataset_path=dataset_path)
    df = pd.read_csv(dataset_path)

    figures_out: dict[str, list[dict]] = {}
    total_rules = 0
    all_pure = True

    for fig_num in (1, 2, 3, 4):
        clf, fig_features = _get_figure_tree(fig_num, dataset_path=dataset_path)
        sub = df[df["figure"] == fig_num]
        tree = clf.tree_
        extracted: list[dict] = []

        def _dfs(node_id: int, conds: list[tuple[str, str, float]]) -> None:
            left = int(tree.children_left[node_id])
            right = int(tree.children_right[node_id])
            if left == right:
                counts = tree.value[node_id][0]
                total_leaf = int(tree.n_node_samples[node_id])
                if total_leaf < min_support:
                    return
                cls_idx = int(np.argmax(counts))
                is_prod = bool(int(clf.classes_[cls_idx]) == 1)
                purity = float(counts[cls_idx] / max(float(sum(counts)), 1e-9))
                if purity < 0.9999:
                    return

                # Verify empirically directly on sub DataFrame
                mask = pd.Series(True, index=sub.index)
                parts_tr: list[str] = []
                parts_en: list[str] = []
                for fname, op, thresh in conds:
                    if op == "<=":
                        mask &= sub[fname] <= thresh
                    else:
                        mask &= sub[fname] > thresh
                    desc = FEATURE_DESCRIPTIONS.get(fname, {"tr": fname, "en": fname})
                    if abs(thresh - 0.5) < 1e-6 and fname not in ("minor_strength", "major_strength"):
                        parts_tr.append(f"{desc['tr'].rstrip('?')} = {'HAYIR' if op == '<=' else 'EVET'}")
                        parts_en.append(f"{desc['en']} = {'NO' if op == '<=' else 'YES'}")
                    else:
                        parts_tr.append(f"{desc['tr']} {op} {thresh:.2f}")
                        parts_en.append(f"{desc['en']} {op} {thresh:.2f}")

                matched_sub = sub[mask]
                matched_n = int(len(matched_sub))
                if matched_n == 0:
                    return
                emp_acc = float((matched_sub["is_productive"].astype(bool) == is_prod).mean())
                extracted.append(
                    {
                        "figure": fig_num,
                        "verdict": "productive" if is_prod else "sterile",
                        "support": matched_n,
                        "empirical_precision": round(emp_acc, 4),
                        "conditions": [
                            {"feature": fn, "op": op, "threshold": round(th, 4)}
                            for fn, op, th in conds
                        ],
                        "rule_tr": f"Şayet ({' VE '.join(parts_tr)}) → {'MÜNTİC' if is_prod else 'AKÎM'} (n={matched_n}, kesinlik={emp_acc*100:.1f}%)",
                        "rule_en": f"IF ({' AND '.join(parts_en)}) → {'PRODUCTIVE' if is_prod else 'STERILE'} (n={matched_n}, prec={emp_acc*100:.1f}%)",
                    }
                )
                return

            fn = fig_features[int(tree.feature[node_id])]
            th = float(tree.threshold[node_id])
            _dfs(left, conds + [(fn, "<=", th)])
            _dfs(right, conds + [(fn, ">", th)])

        _dfs(0, [])
        extracted.sort(key=lambda r: (0 if r["verdict"] == "productive" else 1, -r["support"]))
        kept = extracted[:max_per_figure]
        for r in kept:
            if r["empirical_precision"] < 1.0:
                all_pure = False
        total_rules += len(kept)
        figures_out[str(fig_num)] = kept

    return {
        "total_extracted_qanuns": total_rules,
        "all_100pct_pure": all_pure,
        "by_figure": figures_out,
        "classical_notes": CLASSICAL_COMPARISON_NOTES,
    }
