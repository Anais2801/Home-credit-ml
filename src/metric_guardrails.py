"""Strict metric entry point; leaves the recorded experiment source intact."""
import numpy as np
from src.step3_evaluation import operating_point as recorded_operating_point


def validate_binary_predictions(y, probability, threshold):
    y = np.asarray(y)
    p = np.asarray(probability, dtype=float)
    if y.ndim != 1 or p.ndim != 1 or y.shape != p.shape or not len(y):
        raise ValueError("Labels and probabilities must be nonempty aligned 1-D vectors")
    if not np.isin(y, [0, 1]).all():
        raise ValueError("Labels must contain only binary 0/1 values")
    if not np.isfinite(p).all() or ((p < 0) | (p > 1)).any():
        raise ValueError("Probabilities must be finite values in [0,1]")
    t = np.asarray(threshold)
    if t.ndim != 0:
        raise ValueError("Threshold must be a scalar")
    try:
        value = float(t)
    except (TypeError, ValueError) as exc:
        raise ValueError("Threshold must be a finite number in [0,1]") from exc
    if not np.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("Threshold must be a finite number in [0,1]")
    return y.astype(int), p, value


def operating_point(y, probability, threshold):
    y, p, threshold = validate_binary_predictions(y, probability, threshold)
    return recorded_operating_point(y, p, threshold)
