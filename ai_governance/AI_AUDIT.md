# AI error audit

## Current status

Confirmed AI-draft flaws documented: 1.

Local reproduction of corrected case A1: completed by Anaïs Berkowicz on Windows on 2026-11-27. Independent student discovery and a student-written explanation have not been recorded.

A flaw in the initial AI-generated EDA was identified during AI-assisted reference review and corrected below. Anaïs subsequently executed the corrected notebook and shared its output. This records local reproduction, not an independent student discovery or a completed conceptual review by both members.

The detailed project brief requires at least four substantive caught-and-corrected AI flaws in total, with individual participation. For this two-person team, plan at least two genuine audited cases per member. Errors in course slides and demonstration exercises are recorded separately from flaws in AI outputs used for the project.

## Checks to perform as implementation progresses

- Review and explain the initial dataset counts and special-value checks; Anaïs has reproduced their execution locally.
- Review the specification against the Moodle instructions and supplied project documents.
- Review each future preprocessing, validation and metric implementation.
- Check that all transformations learned from data are fitted within training folds.
- Check target semantics and ensure ROC-AUC/AP use continuous scores rather than thresholded predictions.
- Check that historical joins preserve one row per application and use only information available at the application date.

These are planned checks, not completed error cases.

## Entry format for a real case

When an actual flaw is found, add an entry with:

1. Date, reviewer and related prompt-log entry.
2. Exact flawed AI claim or code excerpt.
3. Why it is incorrect, including root cause and impact.
4. Correction and affected file/commit.
5. Verification actually performed and observed result.
6. Remaining limitations, if any.

Do not mark a case as fixed until the correction has been checked. Trivial spelling changes do not constitute substantive methodological audits.


## A1 - Class-specific histogram boundaries prevented a consistent comparison

- Date: 2026-11-27
- Source: initial AI-generated `01_exploration.ipynb`, distribution cell.
- Related interaction: 2.
- Detection: AI-assisted visual and numerical review during reference execution.
- Local reproduction: Anaïs Berkowicz, Windows/Python 3.13.7, 2026-11-27.
- Independent student discovery / student-written conceptual review: not yet recorded.

### Flawed draft

```python
for label in [0, 1]:
    # Each group supplies different observations.
    axes[0].hist(age, bins=30, density=True, histtype="step")
    axes[1].hist(log_income, bins=40, density=True, histtype="step")
```

The exact original cell is retained in `results/histogram_audit_evidence.json`.

### Root cause and impact

An integer `bins` argument chooses boundaries independently from the values in each call. Although both groups used the same number of bins, the bin ranges and widths differed. For example, development age endpoints were approximately 20.504-69.073 years for target 0 and 21.021-68.906 for target 1. Log-income endpoints differed more substantially: approximately 10.152-16.706 versus 10.204-18.578.

Overlaying these density histograms can make local differences appear stronger or weaker because the displayed intervals are not the same. It weakens a class-comparison figure and any interpretation based on it. It is not a data-leakage finding and does not change the logistic model scores.

### Correction

Compute one age-bin array and one log-income-bin array from the development data only, then pass those explicit arrays to both classes. Do not use the final internal test to select the boundaries.

```python
age_edges = np.linspace(all_age.min(), all_age.max(), 31)
income_edges = np.linspace(all_log_income.min(), all_log_income.max(), 41)
# Both groups receive these same explicit arrays.
```

### Verification

The corrected notebook asserts exact equality of the bin arrays used for both outcome groups and regenerates the distribution figure. The final reference run and visual check are recorded with the execution results. Anaïs subsequently ran the corrected EDA on Windows and supplied the two distributions together with the successful message `Both groups use shared histogram bins.` This confirms local execution of the correction and its assertions. It does not show that Anaïs independently found the original flaw or has already written an explanation of its statistical impact.

### Status

Correction implemented; reference verification and Anaïs's local reproduction recorded. A student-written explanation of A1 and independent student discovery are not recorded. Anaïs reports that Clémence participates in the shared work, data understanding and document checks; this does not by itself establish a completed specific audit of A1. The new structure is staged locally; the commit identifier for this correction is not available yet.
