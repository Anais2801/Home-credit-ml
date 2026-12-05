"""Reproduce audit A5 on synthetic rows; no model fit or source modification.

Run from the repository root: python ai_governance/check_cleaning_reuse.py
The guarded alternative below is not used by the recorded experiments.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from pandas.testing import assert_frame_equal

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.preprocessing import clean_features


def guarded_clean_features(frame):
    """Preserve a previously established special-code flag, checking its meaning."""
    x = frame.copy()
    sentinel = x["DAYS_EMPLOYED"].eq(365243)
    if "employment_code_missing" in x:
        flag = x["employment_code_missing"]
        if flag.isna().any() or not flag.isin([0, 1]).all():
            raise ValueError("Employment indicator must contain only 0 or 1")
        if (flag.eq(1) & x["DAYS_EMPLOYED"].notna() & ~sentinel).any():
            raise ValueError("Special-code indicator conflicts with an ordinary duration")
        sentinel = sentinel | flag.eq(1)
    x["employment_code_missing"] = sentinel.astype(int)
    x.loc[sentinel, "DAYS_EMPLOYED"] = np.nan
    x["CODE_GENDER"] = x["CODE_GENDER"].replace("XNA", np.nan)
    return x


if __name__ == "__main__":
    raw = pd.DataFrame({"DAYS_EMPLOYED": [365243.0, -100.0, np.nan],
                        "CODE_GENDER": ["XNA", "F", "M"]})
    untouched = raw.copy(deep=True)
    once = clean_features(raw)
    twice = clean_features(once)
    assert once["employment_code_missing"].tolist() == [1, 0, 0]
    assert twice["employment_code_missing"].tolist() == [0, 0, 0]
    fixed = guarded_clean_features(raw)
    assert_frame_equal(once, fixed)
    assert_frame_equal(fixed, guarded_clean_features(fixed))
    assert_frame_equal(raw, untouched)
    for flag in [2, np.nan, 1]:
        malformed = pd.DataFrame({"DAYS_EMPLOYED": [-100.0], "CODE_GENDER": ["F"],
                                  "employment_code_missing": [flag]})
        try:
            guarded_clean_features(malformed)
        except ValueError:
            continue
        raise AssertionError("Malformed indicator was accepted")
    print("A5 reproduced: original second pass resets [1, 0, 0] to [0, 0, 0].")
    print("Guarded alternative: raw equivalence, idempotence, input preservation and rejection checks passed.")
