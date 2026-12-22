"""Draw report views from saved aggregate CSVs; no fitting or metric selection."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / 'figures'
NAMES = {
    'cat_depth_6': 'CatBoost depth 6', 'cat_depth_4': 'CatBoost depth 4',
    'lr_selected': 'Logistic + selection', 'lr_balanced': 'Logistic + weighting',
    'lr_features': 'Logistic + features', 'rf_depth_18': 'Forest depth 18',
    'lr_reference': 'Original logistic', 'rf_depth_12': 'Forest depth 12',
}


def render():
    OUT.mkdir(exist_ok=True)
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'savefig.facecolor': 'white'})
    summary = pd.read_csv(ROOT / 'results/step3/model_cv_summary.csv')
    summary = summary.sort_values('roc_auc_mean', ascending=False, kind='stable')
    if set(summary.candidate) != set(NAMES):
        raise ValueError('Unexpected model comparison table')
    fig, ax = plt.subplots(figsize=(8.5, 4.3))
    ax.errorbar(summary.roc_auc_mean, range(len(summary)), xerr=summary.roc_auc_std,
                fmt='o', color='#2e6e9e', ecolor='#91b6cf', markersize=5,
                elinewidth=1.5, capsize=3)
    ax.set_yticks(range(len(summary)), [NAMES[x] for x in summary.candidate])
    ax.invert_yaxis()
    ax.set_xlabel('Mean development ROC-AUC (five folds)')
    ax.set_title('Development model comparison', pad=12)
    ax.xaxis.set_major_locator(MultipleLocator(0.005))
    ax.xaxis.set_major_formatter(FormatStrFormatter('%.3f'))
    ax.grid(axis='x', color='#e8edf0', linewidth=0.8)
    ax.set_axisbelow(True)
    fig.tight_layout(pad=1.2)
    fig.savefig(OUT / 'model_comparison_readable.png', dpi=220)
    plt.close(fig)

    points = pd.read_csv(ROOT / 'results/final/runs/cd613bc7b996042b/reliability_points.csv')
    columns = ['mean_probability', 'positive_share']
    if not ((points[columns] >= 0) & (points[columns] <= 0.35)).all().all():
        raise ValueError('The selected view would clip a recorded calibration point')
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    ax.plot([0, .35], [0, .35], '--', color='#929ba3', linewidth=1.4,
            label='Perfect agreement')
    for candidate, label, colour in [
        ('lr_reference', 'Original logistic', '#2e6e9e'),
        ('cat_depth_6', 'CatBoost depth 6', '#d48535'),
    ]:
        part = points[points.candidate == candidate].sort_values('mean_probability')
        if len(part) != 10:
            raise ValueError('Expected ten saved quantile-bin points per model')
        ax.plot(part.mean_probability, part.positive_share, 'o-', color=colour,
                label=label, linewidth=1.5, markersize=4)
    ax.set(xlim=(0, .35), ylim=(0, .35),
           xlabel='Mean predicted probability', ylabel='Observed positive share',
           title='Final-test reliability (quantile bins)')
    ax.set_aspect('equal', adjustable='box')
    ax.xaxis.set_major_locator(MultipleLocator(.05))
    ax.yaxis.set_major_locator(MultipleLocator(.05))
    ax.grid(color='#e8edf0', linewidth=.8)
    ax.legend(loc='upper left', fontsize=9.5, frameon=False)
    fig.tight_layout(pad=1.1)
    fig.savefig(OUT / 'final_reliability_zoomed.png', dpi=220)
    plt.close(fig)


if __name__ == '__main__':
    render()
