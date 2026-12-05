"""Conditional uncertainty of fixed development OOF predictions; no model fits.

Run from the repository root:
    python -m src.development_uncertainty --repetitions 1000

Requires the matching local notebook-04 cache and notebook-05 proposal. These
intervals exclude refitting, split variation and model/threshold selection.
They are not independent final-test confidence intervals.
"""
import argparse
import json
from pathlib import Path
import platform

import numpy as np
import pandas as pd

from src.metric_guardrails import operating_point, validate_binary_predictions
from src.step3_evaluation import load_oof
from src.step3_models import sha256_file


def rank_plan(y, probability):
    y, p, _ = validate_binary_predictions(y, probability, 0.5)
    if set(np.unique(y)) != {0, 1}:
        raise ValueError("Ranking metrics require both classes")
    order = np.argsort(-p, kind="stable")
    sorted_p = p[order]
    ends = np.r_[np.flatnonzero(sorted_p[:-1] != sorted_p[1:]), len(y)-1]
    return order, y[order].astype(bool), ends


def weighted_rank_scores(plan, weights):
    order, positive, ends = plan
    w = np.asarray(weights, dtype=float)[order]
    if not np.isfinite(w).all() or (w < 0).any():
        raise ValueError("Bootstrap weights must be finite and nonnegative")
    tp = np.cumsum(w * positive)[ends]
    fp = np.cumsum(w * ~positive)[ends]
    if tp[-1] <= 0 or fp[-1] <= 0:
        raise ValueError("Weighted sample must contain both classes")
    recall = np.r_[0., tp / tp[-1]]
    fpr = np.r_[0., fp / fp[-1]]
    precision = np.divide(tp, tp+fp, out=np.zeros_like(tp), where=(tp+fp)>0)
    auc = np.trapezoid(recall, fpr)
    ap = np.sum(np.diff(recall) * precision)
    return float(auc), float(ap)


def conditional_bootstrap(y, probability, fold, threshold, repetitions=1000, seed=20261205, progress=False):
    y, p, threshold = validate_binary_predictions(y, probability, threshold)
    fold = np.asarray(fold)
    if fold.ndim != 1 or fold.shape != y.shape or set(np.unique(fold)) != {1,2,3,4,5}:
        raise ValueError("Exactly five aligned recorded fold labels are required")
    if not isinstance(repetitions, int) or repetitions < 100:
        raise ValueError("At least 100 bootstrap repetitions are required")
    masks = [np.flatnonzero(fold == f) for f in range(1,6)]
    plans = [rank_plan(y[m],p[m]) for m in masks]
    pooled_plan = rank_plan(y,p)
    strata = [np.flatnonzero((fold == f) & (y == label))
              for f in range(1,6) for label in [0,1]]
    if any(len(s)==0 for s in strata):
        raise ValueError("Each fold must contain both classes")
    uniform = [np.full(len(s),1.0/len(s)) for s in strata]
    alert = p >= threshold
    true_alert = alert & (y==1)
    squared_error = (p-y)**2

    def measures(w):
        auc = np.mean([weighted_rank_scores(plan,w[m])[0] for plan,m in zip(plans,masks)])
        _, ap = weighted_rank_scores(pooled_plan,w)
        alerts = w[alert].sum()
        tp = w[true_alert].sum()
        return [auc,ap,float(np.sum(w*squared_error)/w.sum()),
                float(tp/alerts) if alerts else 0.,float(tp/w[y==1].sum()),float(alerts/w.sum())]

    point = measures(np.ones(len(y)))
    draws = np.empty((repetitions,6),dtype=float)
    rng = np.random.default_rng(seed)
    for r in range(repetitions):
        w = np.zeros(len(y),dtype=float)
        for s, prob in zip(strata,uniform):
            w[s] = rng.multinomial(len(s),prob)
        draws[r] = measures(w)
        if progress and ((r+1)%100==0 or r+1==repetitions):
            print(f"Conditional OOF bootstrap: {r+1}/{repetitions}",flush=True)
    if not np.isfinite(draws).all():
        raise ValueError("Nonfinite bootstrap result; do not report an interval")
    low,high = np.quantile(draws,[0.025,0.975],axis=0)
    names=['mean_fold_roc_auc','pooled_average_precision','pooled_brier',
           'pooled_precision','pooled_recall','pooled_alert_share']
    return pd.DataFrame({'metric':names,'point':point,'lower_95':low,'upper_95':high,
                         'repetitions':repetitions,'scope':'Conditional development OOF; not final-test inference'})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path.cwd())
    parser.add_argument('--repetitions',type=int,default=1000)
    args=parser.parse_args()
    root=args.root.resolve()
    evaluation=root/'results/step3/evaluation'
    proposal=json.loads((evaluation/'development_proposal.json').read_text())
    environment=json.loads((evaluation/'evaluation_environment.json').read_text())
    if proposal.get('final_test_evaluated') is not False or environment.get('final_test_evaluated') is not False:
        raise ValueError('Expected development-only source records')
    if environment['evaluation_implementation_sha256'] != sha256_file(root/'src/step3_evaluation.py'):
        raise ValueError('Recorded evaluation source changed')
    frame,probabilities,index,fingerprints=load_oof(root)
    if fingerprints != environment['source_oof_sha256']:
        raise ValueError('OOF files differ from the notebook-05 source records')
    name=proposal['candidate']
    if name not in probabilities:
        raise ValueError('This entry point expects the proposed original single pipeline')
    y=frame['TARGET'].to_numpy()
    p=probabilities[name]
    threshold=proposal['threshold']
    current=operating_point(y,p,threshold)
    for key in ['tn','fp','fn','tp']:
        if current[key] != proposal['pooled_development_operating_point'][key]:
            raise ValueError('Fixed proposal and predictions disagree')
    table=conditional_bootstrap(y,p,frame['fold'].to_numpy(),threshold,
                                repetitions=args.repetitions,progress=True)
    auc=table.loc[table['metric'].eq('mean_fold_roc_auc'),'point'].iloc[0]
    if not np.isclose(auc,proposal['mean_cv_roc_auc'],atol=1e-10,rtol=1e-10):
        raise ValueError('Mean AUC differs from the recorded proposal')
    destination=root/'results/step3/uncertainty'
    destination.mkdir(parents=True,exist_ok=True)
    table.to_csv(destination/'conditional_oof_intervals.csv',index=False)
    metadata={'candidate':name,'threshold':threshold,'repetitions':args.repetitions,'seed':20261205,
              'resampling':'Multinomial applicant weights within each recorded fold and target class',
              'interval':'2.5th and 97.5th percentiles; nominal conditional 95% intervals',
              'fixed_prevalence_and_fold_sizes':True,'new_model_fits':0,'final_test_evaluated':False,
              'source_context_key':index['context_key'],'source_oof_sha256':fingerprints,
              'implementation_sha256':sha256_file(Path(__file__)),
              'python':platform.python_version(),
              'limitations':['Conditions on the already-trained cross-validation models and fixed OOF scores',
                             'Does not capture training-set, fold-assignment or model-selection uncertainty',
                             'Does not correct selection/description of the threshold on the same OOF outcomes',
                             'Dependent OOF predictions prevent a universal generalisation-coverage claim',
                             'Not a substitute for independent final-test uncertainty after freezing choices']}
    (destination/'conditional_oof_environment.json').write_text(json.dumps(metadata,indent=2)+'\n')
    print(table.to_string(index=False))
    print('No refit. Internal final test not loaded. Report these as conditional development diagnostics only.')


if __name__=='__main__':
    main()
