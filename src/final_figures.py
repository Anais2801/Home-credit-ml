"""Final visual exports: stepwise precision-recall rendering.

Added during final report review, after evaluation. Model choices, metrics and
frozen evaluator bytes remain unchanged. The step rendering avoids suggesting
that a constant classifier has high interpolated precision between endpoints.
"""
import json
import pandas as pd
from sklearn.metrics import roc_curve,precision_recall_curve,roc_auc_score,average_precision_score,ConfusionMatrixDisplay
from sklearn.calibration import calibration_curve
from src.step4_final import execution,sha256_file,MODELS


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
        axes[1].step(recall,precision,where="post",label=f'{labels[name]} (AP {average_precision_score(y,p):.3f})')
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
