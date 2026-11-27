# AI error audit

## Current status

Completed, evidenced AI error cases: 0.

No substantive AI error has yet been confirmed and documented by the team in this file. This does not establish that the AI outputs are error-free. Review is ongoing.

The detailed project brief requires at least four substantive caught-and-corrected AI flaws in total, with individual participation. For this two-person team, plan at least two genuine audited cases per member. Errors in course slides and demonstration exercises are recorded separately from flaws in AI outputs used for the project.

## Checks to perform as implementation progresses

- Reproduce the initial dataset counts and special-value checks.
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
