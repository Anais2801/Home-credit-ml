"""Frozen Home Credit final evaluation, model checkpoints and conditional inference.

Run only the predeclared pipelines/thresholds. No test-driven tuning is performed.
All individual predictions and fitted models stay under data/ and out of Git.
"""
from pathlib import Path
from datetime import datetime, timezone
import gc
import hashlib
import importlib.metadata as metadata
import json
import platform
import time
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.calibration import calibration_curve
from sklearn.dummy import DummyClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from sklearn.metrics import roc_curve, precision_recall_curve, ConfusionMatrixDisplay
from threadpoolctl import threadpool_limits

from src.step3_models import (load_development, specifications, make_model, feature_digest,
                              sha256_file, write_json)
from src.metric_guardrails import operating_point, validate_binary_predictions
from src.development_uncertainty import rank_plan, weighted_rank_scores


MODELS = ['constant', 'lr_reference', 'cat_depth_6']
PACKAGES = ['numpy','pandas','scipy','scikit-learn','matplotlib','catboost','threadpoolctl','joblib']


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,allow_nan=False).encode()).hexdigest()


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sources(root):
    return {f:sha256_file(Path(root)/'src'/f) for f in
            ['preprocessing.py','step3_models.py','step3_evaluation.py',
             'metric_guardrails.py','development_uncertainty.py','step4_final.py']}


def freeze_protocol(root):
    """Uses only development-derived decisions and saved IDs, never test outcomes."""
    root=Path(root)
    previous=json.loads((root/'results/step3/run_index.json').read_text())
    proposal=json.loads((root/'results/step3/evaluation/development_proposal.json').read_text())
    ctx=previous['context']
    if proposal['candidate']!='cat_depth_6' or proposal['final_test_evaluated'] is not False:
        raise ValueError('Expected the recorded development-only CatBoost proposal')
    if proposal['threshold']!=0.08913700115305918 or proposal['recall_target']!=0.65:
        raise ValueError('The already proposed candidate/threshold changed')
    hashes=sources(root)
    if hashes['step3_models.py']!=ctx['implementation_sha256'] or hashes['preprocessing.py']!=ctx['cleaning_sha256']:
        raise ValueError('Restore the original executed model/cleaning source')
    dev=pd.read_csv(root/'data/splits/development_ids.csv').SK_ID_CURR.astype(int)
    test=pd.read_csv(root/'data/splits/final_test_ids.csv').SK_ID_CURR.astype(int)
    manifest=json.loads((root/'data/splits/manifest.json').read_text())
    if digest(dev.tolist())!=ctx['ids_sha256']:
        raise ValueError('Development IDs differ from the recorded comparison')
    if not dev.is_unique or not test.is_unique or not set(dev).isdisjoint(test):
        raise ValueError('Saved development/test IDs overlap or repeat')
    if len(dev)!=246008 or len(test)!=61503 or manifest['sha256']!=ctx['source_sha256']:
        raise ValueError('Unexpected recorded data partition')
    if manifest['seed']!=42 or manifest['test_fraction']!=0.2 or manifest['rows']!=307511:
        raise ValueError('Original split protocol changed')
    recall=pd.read_csv(root/'results/step3/evaluation/recall_target_pooled.csv',float_precision='round_trip')
    lr_threshold=float(recall.loc[recall.candidate.eq('lr_reference'),'threshold'].iloc[0])
    specs={s['name']:s for s in specifications()}
    protocol={
        'version':1,'freeze_date':'2026-12-08','source_sha256':manifest['sha256'],
        'development_ids_digest':digest(dev.tolist()),'final_test_ids_digest':digest(test.tolist()),
        'development_rows':len(dev),'final_test_rows':len(test),
        'development_target_digest':ctx['target_sha256'],'development_features_digest':ctx['features_sha256'],
        'source_hashes':hashes,'primary_candidate':'cat_depth_6','models':MODELS,
        'specifications':{'constant':{'strategy':'prior'},'lr_reference':specs['lr_reference'],'cat_depth_6':specs['cat_depth_6']},
        'operating_rules':[
            {'candidate':'constant','rule':'initial_0.5','threshold':0.5},
            {'candidate':'lr_reference','rule':'initial_0.5','threshold':0.5},
            {'candidate':'lr_reference','rule':'development_recall_target','threshold':lr_threshold},
            {'candidate':'cat_depth_6','rule':'initial_0.5','threshold':0.5},
            {'candidate':'cat_depth_6','rule':'development_recall_target','threshold':proposal['threshold']}],
        'primary_metric':'Final-test ROC-AUC; paired comparison CatBoost minus logistic reference',
        'confidence_level':0.95,'bootstrap_repetitions':2000,'bootstrap_seed':20261208,
        'bootstrap_method':'Paired applicant bootstrap within final-test target classes; fitted models and thresholds fixed',
        'threads':2,'training_seed':42,
        'test_use':'One frozen-protocol evaluation per execution environment; no tuning after seeing results',
        'decision_scope':'Illustrative risk flag, not a validated loan approval or credit-loss policy',
    }
    destination=root/'results/final/protocol.json'
    if destination.exists():
        stored=json.loads(destination.read_text())
        if stored!=protocol:
            raise ValueError('Frozen protocol differs. Do not silently overwrite it or retune from final-test results.')
    else:
        write_json(destination,protocol)
        write_json(root/'results/final/freeze_record.json',
                   {'protocol_digest':digest(protocol),'created_at_utc':utc_now(),
                    'stage':'Frozen before final training and outcome evaluation',
                    'test_outcomes_loaded_by_step4':False})
    print('Frozen protocol:',digest(protocol)[:16],flush=True)
    print('Model/threshold selection uses recorded development results only.',flush=True)
    return protocol


def check_protocol(root,protocol):
    if json.loads((Path(root)/'results/final/protocol.json').read_text())!=protocol:
        raise ValueError('Frozen protocol file changed')
    if sources(root)!=protocol['source_hashes']:
        raise ValueError('Executed source differs from the frozen protocol')
    for label,filename in [('development','development_ids.csv'),('final_test','final_test_ids.csv')]:
        ids=pd.read_csv(Path(root)/'data/splits'/filename).SK_ID_CURR.astype(int).tolist()
        if digest(ids)!=protocol[label+'_ids_digest']:
            raise ValueError('Partition IDs changed after freezing')


def execution(root,protocol):
    check_protocol(root,protocol)
    environment={'python':platform.python_version(),'platform':platform.platform(),
                 'packages':{p:metadata.version(p) for p in PACKAGES},'threads':protocol['threads']}
    pins={}
    for line in (Path(root)/'requirements.txt').read_text().splitlines():
        if '==' in line and not line.startswith('#'):
            name,version=line.strip().split('==');pins[name]=version
    for name in PACKAGES:
        if name in pins and environment['packages'][name]!=pins[name]:
            raise ValueError(f'Pinned dependency mismatch: {name}')
    key=digest({'protocol_digest':digest(protocol),'environment':environment})[:16]
    local=Path(root)/'data/processed/final_artifacts'/key
    public=Path(root)/'results/final/runs'/key
    local.mkdir(parents=True,exist_ok=True);public.mkdir(parents=True,exist_ok=True)
    write_json(public/'environment.json',{'run_key':key,'protocol_digest':digest(protocol),**environment})
    return key,local,public,environment


def fit_development(root,protocol):
    """Fit only on development rows; checkpoint each finished estimator."""
    key,local,public,environment=execution(root,protocol)
    records={}
    needed=[]
    for name in MODELS:
        path=local/f'{name}.joblib';record_path=local/f'{name}_fit.json'
        if path.exists() and record_path.exists():
            record=json.loads(record_path.read_text())
            if record['model_sha256']!=sha256_file(path) or record['protocol_digest']!=digest(protocol):
                raise ValueError('Model checkpoint hash/protocol mismatch')
            records[name]=record
            print(f'{name}: completed fit reused ({record["fit_seconds"]:.1f}s recorded)',flush=True)
        else:needed.append(name)
    if needed:
        x,y,ids,manifest=load_development(root)
        if digest(y.tolist())!=protocol['development_target_digest'] or feature_digest(x)!=protocol['development_features_digest']:
            raise ValueError('Development features or targets differ from the recorded experiment')
        categories=x.select_dtypes(include=object).columns.tolist()
        for name in needed:
            model=DummyClassifier(strategy='prior') if name=='constant' else make_model(protocol['specifications'][name],categories,threads=protocol['threads'])
            print(f'{name}: fitting on {len(y):,} development rows; no final-test data supplied',flush=True)
            start=time.perf_counter()
            with warnings.catch_warnings(),threadpool_limits(limits=protocol['threads']):
                warnings.simplefilter('error',ConvergenceWarning)
                model.fit(x,y)
            seconds=time.perf_counter()-start
            if list(model.classes_)!=[0,1]:raise ValueError('Unexpected model classes')
            temp=local/f'{name}.tmp.joblib';path=local/f'{name}.joblib'
            joblib.dump(model,temp,compress=3);temp.replace(path)
            record={'candidate':name,'protocol_digest':digest(protocol),'run_key':key,
                    'trained_rows':len(y),'trained_ids_digest':digest(ids.astype(int).tolist()),
                    'fit_seconds':seconds,'model_sha256':sha256_file(path),
                    'completed_at_utc':utc_now(),'test_outcomes_used':False}
            write_json(local/f'{name}_fit.json',record);records[name]=record
            if name=='cat_depth_6':
                fitted=model.named_steps['model']
                importance=pd.DataFrame({'feature':fitted.feature_names_,
                    'importance':fitted.get_feature_importance(type='PredictionValuesChange',thread_count=protocol['threads'])})
                importance.sort_values('importance',ascending=False).to_csv(public/'catboost_training_importance.csv',index=False)
            print(f'{name}: fit completed and saved ({seconds:.1f}s)',flush=True)
            del model;gc.collect()
        del x,y;gc.collect()
    if set(records)!=set(MODELS):raise ValueError('Incomplete training stage')
    write_json(public/'training_complete.json',{'protocol_digest':digest(protocol),'run_key':key,'records':records,
                                               'all_models_fitted_before_test_evaluation':True,'recorded_at_utc':utc_now()})
    return key


def load_final_rows(root,protocol,public):
    complete=json.loads((public/'training_complete.json').read_text())
    if complete['protocol_digest']!=digest(protocol) or set(complete['records'])!=set(MODELS):
        raise ValueError('Fit all frozen models before loading final-test rows')
    path=Path(root)/'data/raw/application_train.csv'
    if sha256_file(path)!=protocol['source_sha256']:raise ValueError('Raw source fingerprint changed')
    ids=pd.read_csv(Path(root)/'data/splits/final_test_ids.csv').SK_ID_CURR
    parts=[]
    for chunk in pd.read_csv(path,chunksize=50000):
        parts.append(chunk.loc[chunk.SK_ID_CURR.isin(ids)].copy())
    final=pd.concat(parts,ignore_index=True).set_index('SK_ID_CURR').loc[ids].reset_index()
    if len(final)!=protocol['final_test_rows'] or not final.SK_ID_CURR.is_unique:
        raise ValueError('Final-test rows do not match frozen IDs')
    y=final.TARGET.to_numpy()
    if set(np.unique(y))!={0,1}:raise ValueError('Invalid final-test target')
    x=final.drop(columns=['SK_ID_CURR','TARGET'])
    return x,y,ids.to_numpy()


def score_predictions(y,probabilities,protocol):
    ranking=[];points=[]
    for name,p in probabilities.items():
        validate_binary_predictions(y,p,0.5)
        ranking.append({'candidate':name,'roc_auc':float(roc_auc_score(y,p)),
                        'average_precision':float(average_precision_score(y,p)),
                        'brier':float(brier_score_loss(y,p))})
    for rule in protocol['operating_rules']:
        points.append({**rule,**operating_point(y,probabilities[rule['candidate']],rule['threshold'])})
    return pd.DataFrame(ranking).set_index('candidate'),pd.DataFrame(points)


def evaluate_final(root,protocol):
    key,local,public,environment=execution(root,protocol)
    trained=json.loads((public/'training_complete.json').read_text())
    if trained['protocol_digest']!=digest(protocol):raise ValueError('Training protocol mismatch')
    prediction_path=local/'final_predictions.csv'
    record_path=public/'evaluation.json'
    if record_path.exists():
        record=json.loads(record_path.read_text())
        if record['protocol_digest']!=digest(protocol) or sha256_file(prediction_path)!=record['prediction_sha256']:
            raise ValueError('Recorded evaluation no longer matches the frozen run')
        print('Reusing the completed frozen evaluation; final source rows are not reloaded.',flush=True)
        return key
    if prediction_path.exists():
        frame=pd.read_csv(prediction_path,float_precision='round_trip')
        print('Recovering aggregate output from saved predictions after an interrupted export.',flush=True)
    else:
        write_json(public/'evaluation_started.json',{'protocol_digest':digest(protocol),'started_at_utc':utc_now(),
                    'all_model_fits_complete':True,'thresholds_fixed_before_test':True})
        x,y,ids=load_final_rows(root,protocol,public)
        frame=pd.DataFrame({'SK_ID_CURR':ids,'TARGET':y})
        for name in MODELS:
            path=local/f'{name}.joblib'
            if sha256_file(path)!=trained['records'][name]['model_sha256']:
                raise ValueError('Fitted model differs from its training checkpoint')
            model=joblib.load(path)
            if list(model.classes_)!=[0,1]:raise ValueError('Unexpected class order')
            start=time.perf_counter()
            with threadpool_limits(limits=protocol['threads']):
                p=model.predict_proba(x)[:,1]
            validate_binary_predictions(y,p,0.5)
            frame[name]=p
            print(f'{name}: final probabilities generated ({time.perf_counter()-start:.1f}s)',flush=True)
            del model;gc.collect()
        temporary=local/'final_predictions.tmp.csv';frame.to_csv(temporary,index=False);temporary.replace(prediction_path)
        del x;gc.collect()
    if digest(frame.SK_ID_CURR.astype(int).tolist())!=protocol['final_test_ids_digest']:
        raise ValueError('Saved prediction rows differ from frozen test IDs')
    y=frame.TARGET.to_numpy();prob={n:frame[n].to_numpy() for n in MODELS}
    ranking,points=score_predictions(y,prob,protocol)
    ranking.to_csv(public/'ranking_scores.csv');points.to_csv(public/'operating_points.csv',index=False)
    write_json(record_path,{'protocol_digest':digest(protocol),'run_key':key,'final_test_rows':len(y),
                           'positive_rows':int(y.sum()),'positive_prevalence':float(y.mean()),
                           'prediction_sha256':sha256_file(prediction_path),'completed_at_utc':utc_now(),
                           'models':MODELS,'test_used_for_tuning':False,'all_fits_on_development_only':True})
    print('Frozen final evaluation saved. Do not revise choices using these results.',flush=True)
    return key


def fixed_statistics(y,probabilities,protocol,weights):
    """Named ranking/operating metrics; resampling never reselects thresholds."""
    results={}
    w=np.asarray(weights,dtype=float);positive=np.asarray(y)==1;total=w.sum()
    for name,p in probabilities.items():
        auc,ap=weighted_rank_scores(rank_plan(y,p),w)
        results[(name,'ranking','', 'roc_auc')]=auc
        results[(name,'ranking','', 'average_precision')]=ap
        results[(name,'ranking','', 'brier')]=float(np.sum(w*(p-y)**2)/total)
    for rule in protocol['operating_rules']:
        name,tag,t=rule['candidate'],rule['rule'],rule['threshold']
        pred=probabilities[name]>=t
        tp=w[pred&positive].sum();fp=w[pred&~positive].sum()
        fn=w[~pred&positive].sum();tn=w[~pred&~positive].sum()
        values={'precision':tp/(tp+fp) if tp+fp else 0.,'recall':tp/(tp+fn),
                'f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0.,'accuracy':(tp+tn)/total,
                'alert_share':(tp+fp)/total}
        for metric,value in values.items():results[(name,'operating',tag,metric)]=float(value)
    return results


def bootstrap_fixed(y,probabilities,protocol,repetitions=None,progress=False):
    """Paired class-stratified test bootstrap, conditional on fitted models/counts."""
    y=np.asarray(y);repetitions=protocol['bootstrap_repetitions'] if repetitions is None else repetitions
    if set(np.unique(y))!={0,1} or repetitions<100:raise ValueError('Both classes and at least 100 resamples required')
    for p in probabilities.values():validate_binary_predictions(y,p,0.5)
    plans={name:rank_plan(y,p) for name,p in probabilities.items()}
    point=fixed_statistics(y,probabilities,protocol,np.ones(len(y)))
    keys=list(point)
    draws=np.empty((repetitions,len(keys)))
    rng=np.random.default_rng(protocol['bootstrap_seed'])
    strata=[np.flatnonzero(y==v) for v in [0,1]]
    uniform=[np.full(len(s),1.0/len(s)) for s in strata]
    for b in range(repetitions):
        w=np.zeros(len(y))
        for s,q in zip(strata,uniform):w[s]=rng.multinomial(len(s),q)
        # Sorted ranks and tie groups are cached; fixed_statistics handles operating counts.
        values={}
        for name,p in probabilities.items():
            auc,ap=weighted_rank_scores(plans[name],w)
            values[(name,'ranking','', 'roc_auc')]=auc
            values[(name,'ranking','', 'average_precision')]=ap
            values[(name,'ranking','', 'brier')]=float(np.sum(w*(p-y)**2)/w.sum())
        for rule in protocol['operating_rules']:
            n,tag,t=rule['candidate'],rule['rule'],rule['threshold'];pred=probabilities[n]>=t;pos=y==1
            tp=w[pred&pos].sum();fp=w[pred&~pos].sum();fn=w[~pred&pos].sum();tn=w[~pred&~pos].sum()
            v={'precision':tp/(tp+fp) if tp+fp else 0.,'recall':tp/(tp+fn),
               'f1':2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0.,'accuracy':(tp+tn)/w.sum(),'alert_share':(tp+fp)/w.sum()}
            for m,value in v.items():values[(n,'operating',tag,m)]=float(value)
        draws[b]=[values[k] for k in keys]
        if progress and ((b+1)%500==0 or b+1==repetitions):print(f'Paired final-test bootstrap: {b+1}/{repetitions}',flush=True)
    low,high=np.quantile(draws,[.025,.975],axis=0)
    table=pd.DataFrame([{'candidate':k[0],'kind':k[1],'rule':k[2],'metric':k[3],
                         'estimate':point[k],'lower_95':low[i],'upper_95':high[i]}
                        for i,k in enumerate(keys)])
    pairs=[]
    for metric in ['roc_auc','average_precision','brier']:
        a=keys.index(('cat_depth_6','ranking','',metric));b=keys.index(('lr_reference','ranking','',metric))
        delta=draws[:,a]-draws[:,b];lower,upper=np.quantile(delta,[.025,.975])
        pairs.append({'comparison':'CatBoost minus logistic reference','metric':metric,
                      'estimate':point[keys[a]]-point[keys[b]],'lower_95':lower,'upper_95':upper})
    return table,pd.DataFrame(pairs)


def final_uncertainty(root,protocol):
    key,local,public,environment=execution(root,protocol)
    evaluation=json.loads((public/'evaluation.json').read_text())
    prediction_path=local/'final_predictions.csv'
    if sha256_file(prediction_path)!=evaluation['prediction_sha256']:
        raise ValueError('Predictions changed before interval calculation')
    completed=public/'uncertainty.json'
    if completed.exists():
        record=json.loads(completed.read_text())
        if record['protocol_digest']!=digest(protocol):raise ValueError('Uncertainty protocol mismatch')
        print('Reusing completed final-test intervals.',flush=True);return key
    frame=pd.read_csv(prediction_path,float_precision='round_trip')
    table,paired=bootstrap_fixed(frame.TARGET.to_numpy(),{n:frame[n].to_numpy() for n in MODELS},protocol,progress=True)
    table.to_csv(public/'metrics_with_ci.csv',index=False);paired.to_csv(public/'paired_comparison_ci.csv',index=False)
    write_json(completed,{'protocol_digest':digest(protocol),'repetitions':protocol['bootstrap_repetitions'],
        'seed':protocol['bootstrap_seed'],'level':.95,'paired_same_applicant_weights':True,
        'stratified_by_test_class':True,'models_and_thresholds_fixed':True,'new_model_fits':0,
        'limitations':['Conditional on this fitted model set, observed class counts and random split',
                       'Does not capture training-set/refitting variability, population drift or subgroup guarantees',
                       'No multiplicity-adjusted familywise claim is made for secondary metrics'],
        'completed_at_utc':utc_now()})
    return key


def make_figures(root,protocol):
    import matplotlib.pyplot as plt
    key,local,public,environment=execution(root,protocol)
    record=json.loads((public/'evaluation.json').read_text())
    if sha256_file(local/'final_predictions.csv')!=record['prediction_sha256']:raise ValueError('Prediction hash changed')
    frame=pd.read_csv(local/'final_predictions.csv',float_precision='round_trip');y=frame.TARGET.to_numpy()
    figures=public/'figures';figures.mkdir(exist_ok=True)
    labels={'constant':'Constant prior','lr_reference':'Logistic reference','cat_depth_6':'CatBoost depth 6'}
    fig,axes=plt.subplots(1,2,figsize=(12,4.5))
    for name in MODELS:
        p=frame[name].to_numpy();fpr,tpr,_=roc_curve(y,p);precision,recall,_=precision_recall_curve(y,p)
        axes[0].plot(fpr,tpr,label=f'{labels[name]} ({roc_auc_score(y,p):.3f})')
        axes[1].plot(recall,precision,label=f'{labels[name]} (AP {average_precision_score(y,p):.3f})')
    axes[0].plot([0,1],[0,1],'--',color='grey');axes[0].set(xlabel='False positive rate',ylabel='True positive rate',title='Reserved final test: ROC')
    axes[1].axhline(y.mean(),linestyle='--',color='grey',label='Test prevalence');axes[1].set(xlabel='Recall',ylabel='Precision',title='Reserved final test: precision-recall')
    for ax in axes:ax.legend(fontsize=8);ax.set_xlim(0,1);ax.set_ylim(0,1.02)
    fig.tight_layout();fig.savefig(figures/'final_curves.png',dpi=180);plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(11,4.5))
    frozen=[r['threshold'] for r in protocol['operating_rules'] if r['candidate']=='cat_depth_6' and r['rule']=='development_recall_target'][0]
    for ax,t,title in zip(axes,[.5,frozen],['Initial threshold 0.5','Development-frozen threshold']):
        ConfusionMatrixDisplay.from_predictions(y,frame.cat_depth_6.to_numpy()>=t,labels=[0,1],
            display_labels=['other cases','payment difficulties'],colorbar=False,ax=ax,values_format='d')
        ax.set_title(f'{title}\nCatBoost; threshold={t:.6f}')
    fig.tight_layout();fig.savefig(figures/'final_confusion.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(6,4.5));reliability=[]
    for name in MODELS[1:]:
        observed,predicted=calibration_curve(y,frame[name],n_bins=10,strategy='quantile')
        ax.plot(predicted,observed,'o-',label=labels[name])
        reliability.extend({'candidate':name,'mean_probability':p,'positive_share':v} for p,v in zip(predicted,observed))
    ax.plot([0,1],[0,1],'--',color='grey');ax.set(xlabel='Mean predicted probability',ylabel='Observed positive share',title='Final-test reliability: quantile bins',xlim=(0,1),ylim=(0,1));ax.legend()
    fig.tight_layout();fig.savefig(figures/'final_reliability.png',dpi=180);plt.close(fig)
    pd.DataFrame(reliability).to_csv(public/'reliability_points.csv',index=False)
    importance=pd.read_csv(public/'catboost_training_importance.csv').head(15).sort_values('importance')
    fig,ax=plt.subplots(figsize=(8,5));ax.barh(importance.feature,importance.importance,color='#346a94')
    ax.set(xlabel='PredictionValuesChange importance (%)',title='CatBoost importance from development training')
    fig.tight_layout();fig.savefig(figures/'training_importance.png',dpi=180);plt.close(fig)
    return figures
