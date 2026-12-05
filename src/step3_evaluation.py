"""Read verified development OOF predictions; evaluate fixed voting and thresholds.

No estimator is fitted by this module. The internal final test is not loaded.
"""

from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
from sklearn.metrics import precision_recall_curve
from sklearn.model_selection import StratifiedKFold

from src.step3_models import evaluate, sha256_file


ENSEMBLES = {
    "vote_lr_cat": ["lr_features", "cat_depth_6"],
    "vote_lr_rf_cat": ["lr_features", "rf_depth_18", "cat_depth_6"],
}


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def load_oof(root):
    """Reject mixed runs, changed code, identifier/fold errors and stale metrics."""
    root = Path(root).resolve()
    results = root / "results/step3"
    index_path = results / "run_index.json"
    if not index_path.is_file():
        raise FileNotFoundError("Run and save section 7 of notebook 04 on this computer first.")
    index = json.loads(index_path.read_text(encoding="utf-8"))
    context = index["context"]
    if index["final_test_evaluated"] is not False:
        raise ValueError("Expected a development-only model run.")
    if context["seed"] != 42 or context["folds"] != 5:
        raise ValueError("Unexpected cross-validation protocol.")
    for key, path in [("implementation_sha256", root / "src/step3_models.py"),
                      ("cleaning_sha256", root / "src/preprocessing.py")]:
        if sha256_file(path) != context[key]:
            raise ValueError(f"Source changed since notebook 04: {path.name}. Restore the executed source before comparing.")
    cache = (root / index["cache_relative_path"]).resolve()
    allowed = (root / "data/processed/step3_cache").resolve()
    if not cache.is_relative_to(allowed):
        raise ValueError("OOF cache must be inside data/processed/step3_cache.")
    if not cache.is_dir():
        raise FileNotFoundError("Local OOF predictions are missing. They are under data/, not tracked in Git.")
    if json.loads((cache / "context.json").read_text()) != context:
        raise ValueError("Cache context differs from the saved model run.")
    candidates = index["candidates"]
    if len(candidates) != len(set(candidates)) or index["completed_configurations"] != len(candidates):
        raise ValueError("Candidate list is duplicated or incomplete.")
    ids = pd.read_csv(root / "data/splits/development_ids.csv")["SK_ID_CURR"]
    final_ids = pd.read_csv(root / "data/splits/final_test_ids.csv")["SK_ID_CURR"]
    manifest = json.loads((root / "data/splits/manifest.json").read_text())
    if not ids.is_unique or not final_ids.is_unique or not set(ids).isdisjoint(final_ids):
        raise ValueError("Invalid development/final-test identifiers.")
    if context["source_sha256"] != manifest["sha256"] or context["rows"] != len(ids):
        raise ValueError("The source manifest or development size changed.")
    if _digest(ids.astype(int).tolist()) != context["ids_sha256"]:
        raise ValueError("Development identifiers or their order changed.")
    saved_folds = pd.read_csv(results / "model_cv_folds.csv", float_precision="round_trip")
    saved_summary = pd.read_csv(results / "model_cv_summary.csv", index_col=0, float_precision="round_trip")
    probabilities = {}
    fingerprints = {}
    baseline_frame = None
    y = None
    expected_fold = None
    for name in candidates:
        run = json.loads((results / f"{name}_run.json").read_text())
        if run["context"] != context or run["context_key"] != index["context_key"] or run["completed_folds"] != 5:
            raise ValueError(f"Mixed or incomplete run metadata for {name}.")
        if _digest({"context": context, "threads": run["threads"]})[:20] != index["context_key"]:
            raise ValueError("Run identifier and configuration do not agree.")
        path = cache / f"{name}_oof.csv"
        if not path.is_file():
            raise FileNotFoundError(f"Missing local OOF file: {path.name}. Restore the matching local cache or rerun sections 1-7 of notebook 04; matching completed folds will be reused.")
        frame = pd.read_csv(path, float_precision="round_trip")
        if frame.columns.tolist() != ["SK_ID_CURR", "TARGET", "fold", "probability"]:
            raise ValueError(f"Unexpected OOF schema for {name}.")
        if not np.array_equal(frame["SK_ID_CURR"].to_numpy(), ids.to_numpy()):
            raise ValueError(f"OOF identifiers/order differ for {name}.")
        if frame["TARGET"].isna().any() or set(frame["TARGET"].unique()) != {0, 1}:
            raise ValueError(f"Invalid labels for {name}.")
        if baseline_frame is None:
            baseline_frame = frame[["SK_ID_CURR", "TARGET", "fold"]].copy()
            y = frame["TARGET"].astype(int).to_numpy()
            if _digest(y.tolist()) != context["target_sha256"]:
                raise ValueError("OOF labels differ from the original run context.")
            expected_fold = np.zeros(len(y), dtype=int)
            for fold, (_, valid) in enumerate(StratifiedKFold(n_splits=5, shuffle=True, random_state=42).split(np.zeros(len(y)), y), 1):
                expected_fold[valid] = fold
        if not frame[["SK_ID_CURR", "TARGET", "fold"]].equals(baseline_frame):
            raise ValueError(f"OOF labels or folds differ for {name}.")
        if not np.array_equal(frame["fold"].to_numpy(), expected_fold):
            raise ValueError("Stored folds differ from the recorded stratified protocol.")
        probability = frame["probability"].to_numpy()
        evaluate(y, probability)
        reference = saved_folds.loc[saved_folds["candidate"].eq(name)].sort_values("fold")
        if reference["fold"].tolist() != [1, 2, 3, 4, 5] or not reference["context_key"].eq(index["context_key"]).all():
            raise ValueError(f"Invalid aggregate fold records for {name}.")
        aucs = []
        for fold in range(1, 6):
            selected = expected_fold == fold
            measured = evaluate(y[selected], probability[selected])
            row = reference.iloc[fold - 1]
            for metric, value in measured.items():
                if not np.isclose(value, row[metric], atol=1e-10, rtol=1e-10):
                    raise ValueError(f"OOF scores disagree with saved {metric}: {name}, fold {fold}.")
            aucs.append(measured["roc_auc"])
        if not np.isclose(np.mean(aucs), saved_summary.loc[name, "roc_auc_mean"], atol=1e-10, rtol=1e-10):
            raise ValueError(f"OOF results and summary disagree for {name}.")
        probabilities[name] = probability
        fingerprints[name] = sha256_file(path)
    return baseline_frame, probabilities, index, fingerprints


def soft_vote(probabilities, definitions=None):
    """Fixed equal-weight probability averages, preserving component arrays."""
    definitions = ENSEMBLES if definitions is None else definitions
    votes = {}
    for name, members in definitions.items():
        if name in probabilities or not members or len(members) != len(set(members)):
            raise ValueError("Ensemble name/membership is invalid.")
        missing = set(members).difference(probabilities)
        if missing:
            raise KeyError(f"Missing ensemble members: {sorted(missing)}")
        arrays = [np.asarray(probabilities[m], dtype=float) for m in members]
        if any(a.ndim != 1 or a.shape != arrays[0].shape or not np.isfinite(a).all() for a in arrays):
            raise ValueError("Ensemble component predictions are not aligned finite vectors.")
        if any(((a < 0) | (a > 1)).any() for a in arrays):
            raise ValueError("Ensembles require probabilities in [0, 1].")
        votes[name] = np.mean(np.stack(arrays), axis=0)
    return votes


def compare_predictions(y, fold_ids, probabilities):
    rows = []
    pooled = []
    y, fold_ids = np.asarray(y), np.asarray(fold_ids)
    if set(np.unique(fold_ids)) != {1, 2, 3, 4, 5}:
        raise ValueError("Five recorded folds are required.")
    for name, probability in probabilities.items():
        for fold in range(1, 6):
            selected = fold_ids == fold
            rows.append({"candidate": name, "fold": fold, **evaluate(y[selected], probability[selected])})
        pooled.append({"candidate": name, **evaluate(y, probability)})
    folds = pd.DataFrame(rows)
    metrics = ["roc_auc", "average_precision", "precision", "recall", "f1", "accuracy", "brier"]
    summary = folds.groupby("candidate")[metrics].agg(["mean", "std"])
    summary.columns = [f"{m}_{stat}" for m, stat in summary.columns]
    return folds, summary.sort_values("roc_auc_mean", ascending=False), pd.DataFrame(pooled).set_index("candidate")


def operating_point(y, probability, threshold):
    """Pooled classification diagnostics; not a mean over folds."""
    y = np.asarray(y)
    probability = np.asarray(probability)
    if probability.shape != y.shape or not np.isfinite(probability).all():
        raise ValueError("Invalid probability vector.")
    if not np.isfinite(threshold) or threshold < 0 or threshold > 1:
        raise ValueError("Threshold must lie in [0, 1].")
    predicted = probability >= threshold
    positive = y == 1
    tp = int(np.sum(predicted & positive))
    fp = int(np.sum(predicted & ~positive))
    fn = int(np.sum(~predicted & positive))
    tn = int(np.sum(~predicted & ~positive))
    alerts = tp + fp
    precision = tp / alerts if alerts else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    return {"threshold": float(threshold), "precision": precision, "recall": recall,
            "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0,
            "accuracy": (tp + tn) / len(y), "alert_count": alerts, "alert_share": alerts / len(y),
            "precision_defined": bool(alerts), "tn": tn, "fp": fp, "fn": fn, "tp": tp}


def recall_threshold(y, probability, target=0.65):
    """Highest observed threshold meeting a pooled development recall target."""
    if not 0 < target <= 1:
        raise ValueError("Recall target must lie in (0, 1].")
    precision, recall, thresholds = precision_recall_curve(y, probability, drop_intermediate=False)
    admissible = np.flatnonzero(recall[:-1] >= target)
    if not len(admissible):
        raise ValueError("No threshold meets the recall target.")
    threshold = float(thresholds[admissible[-1]])
    point = operating_point(y, probability, threshold)
    if point["recall"] + 1e-12 < target:
        raise ValueError("Threshold and curve recall do not agree.")
    return point


def threshold_tables(y, probabilities, target=0.65):
    fixed_rows, target_rows = [], []
    for name, probability in probabilities.items():
        for threshold in [0.05, 0.10, 0.20, 0.30, 0.50]:
            fixed_rows.append({"candidate": name, **operating_point(y, probability, threshold)})
        target_rows.append({"candidate": name, "recall_target": target, **recall_threshold(y, probability, target)})
    return pd.DataFrame(fixed_rows), pd.DataFrame(target_rows).set_index("candidate").sort_values("precision", ascending=False)
