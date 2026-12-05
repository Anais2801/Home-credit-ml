"""Development-only model comparisons with fold-level checkpoints."""

from pathlib import Path
import gc
import hashlib
import importlib.metadata as metadata
import json
import platform
import time
import warnings

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.feature_selection import SelectFromModel
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, brier_score_loss,
                             f1_score, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import ParameterGrid, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits

from src.preprocessing import clean_features


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")
    temporary.replace(path)


def load_development(root):
    """Verify the original source, then retain development rows in saved order."""
    root = Path(root)
    split_dir = root / "data/splits"
    manifest = json.loads((split_dir / "manifest.json").read_text())
    if manifest["seed"] != 42 or manifest["test_fraction"] != 0.2:
        raise ValueError("The recorded split differs from notebooks 01-03.")
    path = root / "data/raw/application_train.csv"
    if sha256_file(path) != manifest["sha256"]:
        raise ValueError("Raw input fingerprint differs from the recorded split.")
    ids = pd.read_csv(split_dir / "development_ids.csv")["SK_ID_CURR"]
    final_ids = pd.read_csv(split_dir / "final_test_ids.csv")["SK_ID_CURR"]
    if not ids.is_unique or not final_ids.is_unique or not set(ids).isdisjoint(final_ids):
        raise ValueError("Partition identifiers are duplicated or overlap.")
    if len(ids) + len(final_ids) != manifest["rows"]:
        raise ValueError("Partition sizes disagree with the source manifest.")
    if len(final_ids) != int(np.ceil(manifest["rows"] * manifest["test_fraction"])):
        raise ValueError("The final-test size differs from the recorded split fraction.")
    parts = []
    source_ids = set()
    for chunk in pd.read_csv(path, chunksize=50000):
        source_ids.update(chunk["SK_ID_CURR"].tolist())
        parts.append(chunk.loc[chunk["SK_ID_CURR"].isin(ids)].copy())
    if source_ids != set(ids).union(final_ids):
        raise ValueError("Saved partitions do not cover the original source identifiers.")
    development = pd.concat(parts, ignore_index=True).set_index("SK_ID_CURR").loc[ids].reset_index()
    if len(development) != len(ids) or not development["SK_ID_CURR"].is_unique:
        raise ValueError("Development rows do not match their recorded identifiers.")
    x = development.drop(columns=["SK_ID_CURR", "TARGET"])
    y = development["TARGET"].astype(int).reset_index(drop=True)
    if x.shape[1] != 120 or set(y.unique()) != {0, 1}:
        raise ValueError("Unexpected application-table schema or labels.")
    return x.reset_index(drop=True), y, ids.reset_index(drop=True), manifest


def _ratio(numerator, denominator):
    return numerator.div(denominator.where(denominator > 0)).replace([np.inf, -np.inf], np.nan)


class ApplicationFeatures(TransformerMixin, BaseEstimator):
    """Fixed row-wise rules; no target statistics or cross-row estimates."""

    def __init__(self, enriched=False):
        self.enriched = enriched

    def fit(self, x, y=None):
        if {"TARGET", "SK_ID_CURR"}.intersection(x.columns):
            raise ValueError("Identifiers and target must not enter the feature pipeline.")
        self.n_features_in_ = x.shape[1]
        return self

    def transform(self, x):
        out = clean_features(x)
        if self.enriched:
            out["missing_input_count"] = out.isna().sum(axis=1)
            out["age_years"] = -out["DAYS_BIRTH"] / 365.25
            out["income_credit_ratio"] = _ratio(out["AMT_INCOME_TOTAL"], out["AMT_CREDIT"])
            out["annuity_income_ratio"] = _ratio(out["AMT_ANNUITY"], out["AMT_INCOME_TOTAL"])
            out["credit_annuity_ratio"] = _ratio(out["AMT_CREDIT"], out["AMT_ANNUITY"])
            out["employment_age_ratio"] = _ratio(-out["DAYS_EMPLOYED"], -out["DAYS_BIRTH"])
            external = out[["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]]
            out["external_score_mean"] = external.mean(axis=1)
            out["external_score_missing"] = external.isna().sum(axis=1)
        return out


class NativeCategories(TransformerMixin, BaseEstimator):
    """Give CatBoost strings for categories and preserve numerical NaNs."""

    def __init__(self, categorical_columns):
        self.categorical_columns = categorical_columns

    def fit(self, x, y=None):
        self.n_features_in_ = x.shape[1]
        return self

    def transform(self, x):
        out = x.copy()
        for column in self.categorical_columns:
            out[column] = out[column].astype(object).where(out[column].notna(), "missing").astype(str)
        numeric = out.columns.difference(self.categorical_columns)
        out[numeric] = out[numeric].replace([np.inf, -np.inf], np.nan)
        return out


def to_float32(x):
    return x.astype(np.float32)


def max_100_features(x):
    return min(100, x.shape[1])


def specifications():
    """Eight predeclared configurations, five folds each (40 fits maximum)."""
    specs = [
        {"name": "lr_reference", "family": "logistic", "enriched": False, "selected": False, "balanced": False},
        {"name": "lr_features", "family": "logistic", "enriched": True, "selected": False, "balanced": False},
        {"name": "lr_selected", "family": "logistic", "enriched": True, "selected": True, "balanced": False},
        {"name": "lr_balanced", "family": "logistic", "enriched": True, "selected": False, "balanced": True},
    ]
    for setting in ParameterGrid({"max_depth": [12, 18]}):
        specs.append({"name": f"rf_depth_{setting['max_depth']}", "family": "forest", "enriched": True, **setting})
    for setting in ParameterGrid({"depth": [4, 6]}):
        specs.append({"name": f"cat_depth_{setting['depth']}", "family": "catboost", "enriched": True, **setting})
    return specs


def make_model(spec, categorical_columns, threads=2, smoke=False):
    feature_step = ApplicationFeatures(enriched=spec["enriched"])
    if spec["family"] == "catboost":
        from catboost import CatBoostClassifier
        model = CatBoostClassifier(
            iterations=12 if smoke else 250, depth=spec["depth"], learning_rate=0.05,
            l2_leaf_reg=5, loss_function="Logloss", boosting_type="Plain",
            cat_features=list(categorical_columns), random_seed=42, thread_count=threads,
            allow_writing_files=False, verbose=False,
        )
        return Pipeline([("features", feature_step), ("categories", NativeCategories(categorical_columns)),
                         ("model", model)])
    numeric_steps = [("imputer", SimpleImputer(strategy="median", keep_empty_features=True))]
    if spec["family"] == "logistic":
        numeric_steps.append(("scaler", StandardScaler()))
    preprocess = ColumnTransformer([
        ("numeric", Pipeline(numeric_steps), make_column_selector(dtype_include=np.number)),
        ("categorical", Pipeline([
            ("imputer", SimpleImputer(strategy="constant", fill_value="missing", keep_empty_features=True)),
            ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=True)),
        ]), make_column_selector(dtype_include=object)),
    ], sparse_threshold=1.0)
    steps = [("features", feature_step), ("preprocess", preprocess)]
    if spec["family"] == "forest":
        steps.append(("float32", FunctionTransformer(to_float32, validate=False)))
        model = RandomForestClassifier(n_estimators=8 if smoke else 100, max_depth=spec["max_depth"],
                                       min_samples_leaf=50, max_features="sqrt", n_jobs=threads, random_state=42)
    else:
        if spec.get("selected"):
            selector_model = LogisticRegression(C=0.05, l1_ratio=1.0, solver="liblinear",
                                                max_iter=1000, random_state=42)
            steps.append(("select", SelectFromModel(selector_model, threshold=-np.inf,
                                                    max_features=max_100_features)))
        model = LogisticRegression(C=1, solver="liblinear", max_iter=1000, random_state=42,
                                   class_weight="balanced" if spec.get("balanced") else None)
    return Pipeline(steps + [("model", model)])


def evaluate(y, probability, threshold=0.5):
    probability = np.asarray(probability)
    if probability.shape != (len(y),) or not np.isfinite(probability).all():
        raise ValueError("Missing or invalid predictions.")
    if ((probability < 0) | (probability > 1)).any():
        raise ValueError("Scores must be probabilities in [0, 1].")
    predicted = (probability >= threshold).astype(int)
    return {"roc_auc": float(roc_auc_score(y, probability)),
            "average_precision": float(average_precision_score(y, probability)),
            "precision": float(precision_score(y, predicted, zero_division=0)),
            "recall": float(recall_score(y, predicted, zero_division=0)),
            "f1": float(f1_score(y, predicted, zero_division=0)),
            "accuracy": float(accuracy_score(y, predicted)),
            "brier": float(brier_score_loss(y, probability))}


def _positive_probability(model, x):
    if list(model.classes_) != [0, 1]:
        raise ValueError("Unexpected class order.")
    return model.predict_proba(x)[:, 1]


def smoke_check(x, y, specs, threads=2):
    """Small mechanical test; its scores are not project benchmark estimates."""
    index = np.arange(len(y))
    if len(index) > 4000:
        index, _ = train_test_split(index, train_size=4000, stratify=y, random_state=123)
    train, valid = train_test_split(index, test_size=0.25, stratify=y.iloc[index], random_state=123)
    categories = x.select_dtypes(include=object).columns.tolist()
    for spec in specs:
        start = time.perf_counter()
        model = make_model(spec, categories, threads=threads, smoke=True)
        with warnings.catch_warnings(), threadpool_limits(limits=threads):
            warnings.simplefilter("error", ConvergenceWarning)
            model.fit(x.iloc[train], y.iloc[train])
        evaluate(y.iloc[valid], _positive_probability(model, x.iloc[valid]))
        print(f"{spec['name']}: mechanical check passed ({time.perf_counter()-start:.1f}s)", flush=True)
        del model
        gc.collect()
    print("Smoke checks only. Full five-fold results have not been generated by this cell.")


def feature_digest(x):
    schema = [(column, str(dtype)) for column, dtype in x.dtypes.items()]
    rows = pd.util.hash_pandas_object(x, index=True).to_numpy().tobytes()
    return hashlib.sha256(_digest(schema).encode() + rows).hexdigest()


def run_context(root, manifest, ids, y, x):
    packages = ["numpy", "pandas", "scipy", "scikit-learn", "matplotlib", "threadpoolctl", "catboost"]
    return {"source_sha256": manifest["sha256"], "ids_sha256": _digest(ids.astype(int).tolist()),
            "target_sha256": _digest(y.astype(int).tolist()), "features_sha256": feature_digest(x), "rows": len(ids),
            "implementation_sha256": sha256_file(__file__),
            "cleaning_sha256": sha256_file(Path(root) / "src/preprocessing.py"),
            "python": platform.python_version(), "platform": platform.platform(),
            "packages": {p: metadata.version(p) for p in packages},
            "seed": 42, "folds": 5, "threshold": 0.5,
            "scope": "Development comparisons only; final test not evaluated"}


def run_models(root, x, y, ids, specs, context, threads=2):
    """Resume only checkpoints with matching data, code, environment and parameters."""
    root = Path(root)
    if context["rows"] != len(y) or len(x) != len(y) or len(ids) != len(y):
        raise ValueError("Run context and input lengths differ.")
    if context["ids_sha256"] != _digest(ids.astype(int).tolist()) or context["target_sha256"] != _digest(y.astype(int).tolist()):
        raise ValueError("Identifiers or labels changed after the run context was created.")
    if context["features_sha256"] != feature_digest(x):
        raise ValueError("Features changed after the run context was created. Recreate the context.")
    if len({s["name"] for s in specs}) != len(specs):
        raise ValueError("Candidate names must be unique.")
    cv = list(StratifiedKFold(n_splits=5, shuffle=True, random_state=42).split(x, y))
    context_key = _digest({"context": context, "threads": threads})[:20]
    cache = root / "data/processed/step3_cache" / context_key
    cache.mkdir(parents=True, exist_ok=True)
    write_json(cache / "context.json", context)
    destination = root / "results/step3"
    destination.mkdir(parents=True, exist_ok=True)
    categories = x.select_dtypes(include=object).columns.tolist()
    all_rows = []
    for spec in specs:
        key = _digest(spec)[:12]
        probabilities = np.full(len(y), np.nan)
        coverage = np.zeros(len(y), dtype=int)
        fold_ids = np.zeros(len(y), dtype=int)
        rows = []
        for fold, (train, valid) in enumerate(cv, 1):
            prefix = cache / f"{spec['name']}_{key}_fold{fold}"
            numeric_path = prefix.with_suffix(".npz")
            metrics_path = prefix.with_suffix(".json")
            reused = numeric_path.is_file() and metrics_path.is_file()
            if reused:
                row = json.loads(metrics_path.read_text())
                if row["context_key"] != context_key or row["specification"] != spec:
                    raise ValueError("Checkpoint metadata mismatch.")
                with np.load(numeric_path, allow_pickle=False) as saved:
                    if not np.array_equal(saved["validation_index"], valid):
                        raise ValueError("Checkpoint validation rows differ.")
                    probability = saved["probability"]
                measured = evaluate(y.iloc[valid], probability)
                if any(not np.isclose(measured[m], row[m], atol=1e-12, rtol=1e-12) for m in measured):
                    raise ValueError("Checkpoint probabilities and metrics disagree.")
            else:
                model = make_model(spec, categories, threads=threads)
                start = time.perf_counter()
                with warnings.catch_warnings(), threadpool_limits(limits=threads):
                    warnings.simplefilter("error", ConvergenceWarning)
                    model.fit(x.iloc[train], y.iloc[train])
                fit_seconds = time.perf_counter() - start
                start = time.perf_counter()
                probability = _positive_probability(model, x.iloc[valid])
                predict_seconds = time.perf_counter() - start
                train_auc = roc_auc_score(y.iloc[train], _positive_probability(model, x.iloc[train]))
                row = {"candidate": spec["name"], "family": spec["family"], "fold": fold,
                       **evaluate(y.iloc[valid], probability), "train_roc_auc": float(train_auc),
                       "fit_seconds": fit_seconds, "predict_seconds": predict_seconds,
                       "context_key": context_key, "specification": spec}
                temporary = prefix.with_suffix(".tmp.npz")
                np.savez_compressed(temporary, validation_index=valid, probability=probability)
                temporary.replace(numeric_path)
                write_json(metrics_path, row)
                del model
                gc.collect()
            probabilities[valid] = probability
            coverage[valid] += 1
            fold_ids[valid] = fold
            rows.append(row)
            state = "cached" if reused else "computed"
            print(f"{spec['name']} | fold {fold}/5 | {state} | AUC={row['roc_auc']:.4f} "
                  f"AP={row['average_precision']:.4f} | fit={row['fit_seconds']:.1f}s", flush=True)
        if not (coverage == 1).all() or not np.isfinite(probabilities).all():
            raise ValueError("Incomplete OOF coverage.")
        pd.DataFrame({"SK_ID_CURR": ids, "TARGET": y, "fold": fold_ids,
                      "probability": probabilities}).to_csv(cache / f"{spec['name']}_oof.csv", index=False)
        public = [{k: v for k, v in row.items() if k != "specification"} for row in rows]
        pd.DataFrame(public).to_csv(destination / f"{spec['name']}_folds.csv", index=False)
        write_json(destination / f"{spec['name']}_run.json",
                   {"context": context, "context_key": context_key, "specification": spec,
                    "completed_folds": 5, "threads": threads, "final_test_evaluated": False})
        all_rows.extend(public)
    return pd.DataFrame(all_rows), cache


def summarize(scores):
    metrics = ["roc_auc", "average_precision", "precision", "recall", "f1", "accuracy", "brier",
               "train_roc_auc", "fit_seconds", "predict_seconds"]
    summary = scores.groupby("candidate")[metrics].agg(["mean", "std"])
    summary.columns = [f"{m}_{stat}" for m, stat in summary.columns]
    summary["train_validation_auc_gap"] = summary["train_roc_auc_mean"] - summary["roc_auc_mean"]
    return summary.sort_values("roc_auc_mean", ascending=False)
