"""Row-wise cleaning rules for the initial application-table baseline."""

import numpy as np


def clean_features(x):
    """Apply fixed rules without learning statistics from other applicants."""
    x = x.copy()
    special = x["DAYS_EMPLOYED"].eq(365243)
    x["employment_code_missing"] = special.astype(int)
    x.loc[special, "DAYS_EMPLOYED"] = np.nan
    x["CODE_GENDER"] = x["CODE_GENDER"].replace("XNA", np.nan)
    return x
