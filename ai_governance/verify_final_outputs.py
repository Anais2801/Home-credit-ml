"""Read-only consistency checks for the selected final-run aggregates."""
from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd


def verify(root):
    p=json.loads((root/'results/final/protocol.json').read_text())
    digest=lambda v:hashlib.sha256(json.dumps(v,sort_keys=True,allow_nan=False).encode()).hexdigest()
    active=json.loads((root/'results/final/active_run.json').read_text())
    run=root/'results/final/runs'/active['primary_run']
    checks=[]
    def check(label,condition):
        if not condition:raise AssertionError(label)
        checks.append(label)
    freeze=json.loads((root/'results/final/freeze_record.json').read_text())
    evaluation=json.loads((run/'evaluation.json').read_text())
    start=json.loads((run/'evaluation_started.json').read_text())
    training=json.loads((run/'training_complete.json').read_text())
    check('frozen protocol identity',digest(p)==freeze['protocol_digest']==evaluation['protocol_digest'])
    for name,value in p['source_hashes'].items():
        check('frozen source '+name,hashlib.sha256((root/'src'/name).read_bytes()).hexdigest()==value)
    check('freeze before evaluation',freeze['created_at_utc']<start['started_at_utc'])
    check('all final fits before evaluation',all(r['completed_at_utc']<start['started_at_utc'] for r in training['records'].values()))
    check('development-only fit records',all(r['trained_rows']==p['development_rows'] and r['test_outcomes_used'] is False for r in training['records'].values()))
    check('evaluation population',evaluation['final_test_rows']==p['final_test_rows']==61503 and evaluation['positive_rows']==4965)
    check('no recorded test tuning',evaluation['test_used_for_tuning'] is False)
    scores=pd.read_csv(run/'ranking_scores.csv').set_index('candidate')
    points=pd.read_csv(run/'operating_points.csv')
    for i,r in points.iterrows():
        prefix=r['candidate']+'/'+r['rule']
        check(prefix+' confusion total',r.tn+r.fp+r.fn+r.tp==61503)
        check(prefix+' class totals',r.tp+r.fn==4965 and r.tn+r.fp==56538)
        check(prefix+' alert count',r.alert_count==r.tp+r.fp)
        check(prefix+' recall',np.isclose(r.recall,r.tp/(r.tp+r.fn)))
        check(prefix+' precision',np.isclose(r.precision,r.tp/(r.tp+r.fp) if r.tp+r.fp else 0))
        check(prefix+' alert share',np.isclose(r.alert_share,(r.tp+r.fp)/61503))
        expected=[v for v in p['operating_rules'] if v['candidate']==r['candidate'] and v['rule']==r['rule']][0]
        check(prefix+' frozen threshold',np.isclose(r.threshold,expected['threshold'],rtol=0,atol=1e-16))
    ci=pd.read_csv(run/'metrics_with_ci.csv')
    check('all interval estimates enclosed',((ci.lower_95<=ci.estimate+1e-14)&(ci.estimate<=ci.upper_95+1e-14)).all())
    pairs=pd.read_csv(run/'paired_comparison_ci.csv')
    for _,r in pairs.iterrows():
        check('paired point '+r.metric,np.isclose(r.estimate,scores.loc['cat_depth_6',r.metric]-scores.loc['lr_reference',r.metric]))
    check('constant AUC/AP',scores.loc['constant','roc_auc']==.5 and np.isclose(scores.loc['constant','average_precision'],4965/61503))
    visual=json.loads((root/'results/final/visual_review.json').read_text())
    check('separate corrected renderer identity',hashlib.sha256((root/'src/final_figures.py').read_bytes()).hexdigest()==visual['renderer_sha256'])
    check('recorded visual correction leaves metrics unchanged',visual['metrics_or_models_changed'] is False)
    # Deliberately excludes a Windows reproduction or student oral assessment.
    return {'checks_passed':len(checks),'checks':checks,'scope':'Read-only selected final-run aggregate/source consistency; no fitting or applicant loading'}


if __name__=='__main__':
    result=verify(Path(__file__).resolve().parents[1])
    print(json.dumps(result,indent=2))
