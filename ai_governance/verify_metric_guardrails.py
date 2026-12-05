"""Reproduce audit A6 and check the strict correction on synthetic inputs."""
from pathlib import Path
import sys
import json
import numpy as np
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, accuracy_score

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from src.step3_evaluation import operating_point as original
from src.metric_guardrails import operating_point as strict


def run_checks():
    checks = 0
    cases = [([0,1],[-0.2,1.2]), ([0,2],[0.1,0.9]),
             ([[0,1],[0,1]],[[0.1,0.9],[0.1,0.9]])]
    reproduced = [original(np.asarray(y),np.asarray(p),0.5) for y,p in cases]
    assert reproduced[2]['accuracy'] == 2.0
    for y,p in cases + [([],[]),([0,1],[0.2]),([0,1],[np.nan,0.9])]:
        try:
            strict(y,p,0.5)
        except ValueError:
            checks += 1
        else:
            raise AssertionError('Invalid inputs were accepted')
    rng = np.random.default_rng(42)
    valid = [([0,0],[0.,0.]),([1,1],[1.,1.]),([0,1],[0.5,0.5])]
    valid += [(rng.integers(0,2,100),rng.random(100)) for _ in range(10)]
    for y,p in valid:
        y,p=np.asarray(y),np.asarray(p)
        for threshold in [0.,0.5,1.]:
            measured = strict(y,p,threshold)
            predicted=p>=threshold
            counts=confusion_matrix(y,predicted,labels=[0,1]).ravel()
            assert tuple(measured[k] for k in ['tn','fp','fn','tp'])==tuple(counts)
            for key,metric in [('precision',precision_score),('recall',recall_score),('f1',f1_score)]:
                assert np.isclose(measured[key],metric(y,predicted,zero_division=0))
            assert np.isclose(measured['accuracy'],accuracy_score(y,predicted))
            assert measured == original(y,p,threshold)
            checks += 6
    for threshold in [-0.1,1.1,np.nan,[0.5],None]:
        try:
            strict([0,1],[0.1,0.9],threshold)
        except ValueError:
            checks += 1
        else:
            raise AssertionError('Invalid threshold accepted')
    return {'date':'2026-12-05','synthetic_fixtures_only':True,
            'recorded_model_metrics_changed':False,'original_failure_examples':reproduced,
            'checks_passed':checks,'strict_correction_verified':True}


if __name__ == '__main__':
    result=run_checks()
    folder=root/'results/policy_review'
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'metric_guardrails_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
