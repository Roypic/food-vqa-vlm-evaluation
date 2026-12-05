"""Figures of the report: meal photos, forest plot (results/v2/metrics.json) and portion-weight error (raw v2 answers)."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
R = Path(__file__).resolve().parents[1]; O = R / 'outputs/report/fig'; O.mkdir(parents=True, exist_ok=True)
D = Path(os.environ.get('FOODVQA_DATA', R / 'data/raw'))                         # supplied course data (not in the repository)
PRED = Path(os.environ.get('FOODVQA_PRED', R / 'results/predictions/v2'))         # raw v2 answers
from matplotlib import font_manager as fm
AF = os.environ.get('ARIMO_DIR', '')                                               # optional: folder with Arimo-Regular.ttf / Arimo-Bold.ttf
for f in ('Arimo-Regular.ttf', 'Arimo-Bold.ttf'):
    if AF and os.path.exists(f'{AF}/{f}'): fm.fontManager.addfont(f'{AF}/{f}')
plt.rcParams.update({'font.family': ['Arimo', 'DejaVu Sans'], 'pdf.fonttype': 42, 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#888888', 'xtick.color': '#444444', 'ytick.color': '#444444', 'axes.labelcolor': '#222222'})
M = [('qwen3_vl_4b', 'Qwen3-VL-4B'), ('qwen2_5_vl_7b', 'Qwen2.5-VL-7B'), ('internvl35_4b', 'InternVL3.5-4B'), ('phi4_multimodal_5_6b', 'Phi-4-multimodal'), ('smolvlm2_2_2b', 'SmolVLM2-2.2B')]
COL = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac']; MK = ['o', 's', 'D', '^', 'v']
# 1. meal photos (reduced resolution)
for f in ['MEAL08_IMG_7194.png', 'MEAL05_IMG_7183.png']:
    im = Image.open(D / 'Meal Images' / f).convert('RGB'); im.thumbnail((700, 700)); im.save(O / (f.split('_')[0].lower() + '.jpg'), quality=85)
# 2. forest plot, totals output energy vs baseline
m = json.load(open(R / 'results/v2/metrics.json'))
P = {(p['model'], p['task'], p['cond']): p for p in m['paired'] if p.get('level') == 'totals' and p['nutrient'] == 'energy_kcal' and p['ref'] == 'baseline'}
C = [('zero_cot', 'Zero-shot CoT'), ('cot', 'Structured CoT'), ('oneshot_cot', 'One-shot CoT'), ('least_to_most', 'Least-to-most'), ('mm_cot', 'Multimodal CoT'), ('rag', 'RAG only'), ('cot_rag', 'CoT + RAG')]
fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0), sharey=True)
for ax, (t, title) in zip(axs, [('image_nutrition', 'Images (20 meals, names given)'), ('text_nutrition', 'Text (50 questions)')]):
    for i, (c, _) in enumerate(C):
        if i % 2 == 0: ax.axhspan(i - .5, i + .5, color='#f3f3f3', zorder=0, lw=0)
        for j, ((mk, _), col, sh) in enumerate(zip(M, COL, MK)):
            p = P.get((mk, t, c))
            if p is None: continue
            y = i + (j - 2) * 0.15; lo, hi = p['ci']; sig = lo > 0 or hi < 0
            ax.plot([lo, hi], [y, y], color=col, lw=1.2, zorder=2)
            ax.plot(p['delta'], y, sh, ms=5, mec=col, mfc=col if sig else 'white', mew=1.2, zorder=3)
        if t == 'text_nutrition' and c == 'mm_cot': ax.text(0, i, 'image only', ha='center', va='center', color='#777777', fontsize=7)
    ax.set_xscale('symlog', linthresh=100); ax.set_xlim(-2000, 20000); ax.plot([0, 0], [-.5, len(C) - .5], color='#333333', lw=1, zorder=2.5)
    ax.set_xticks([-1000, -100, 0, 100, 1000, 10000]); ax.set_xticklabels(['−1000', '−100', '0', '100', '1000', '10000'])
    ax.set_title(title, fontsize=8.5, loc='left'); ax.set_xlabel('Change in absolute energy error vs baseline (kcal)')
    ax.grid(axis='x', color='#e6e6e6', lw=.6, zorder=0); ax.tick_params(axis='y', length=0)
axs[0].set_yticks(range(len(C))); axs[0].set_yticklabels([n for _, n in C]); axs[0].set_ylim(len(C) - .5, -.5)
h = [plt.Line2D([], [], marker=s, color=c, mfc=c, ls='-', lw=1.2, ms=5, label=n) for (_, n), c, s in zip(M, COL, MK)]
h += [plt.Line2D([], [], marker='o', color='#555555', mfc='white', ls='', ms=5, label='95% CI includes 0'), plt.Line2D([], [], marker='o', color='#555555', mfc='#555555', ls='', ms=5, label='95% CI excludes 0')]
fig.legend(handles=h, loc='lower center', ncol=4, frameon=False, fontsize=7.5, bbox_to_anchor=(.5, -.01))
fig.tight_layout(rect=(0, .1, 1, 1)); fig.savefig(O / 'forest_energy.pdf'); plt.close(fig)
# 3. portion weight: items output, baseline, per-meal predicted minus reference meal weight
gt = pd.read_excel(D / 'Images GT.xlsx', sheet_name='Ground truths'); mw = gt.groupby('Meal_ID')['Weight (g)'].sum()
fig, ax = plt.subplots(figsize=(7.2, 1.85)); out = {}
for j, ((mk, name), col, sh) in enumerate(zip(M, COL, MK)):
    rows = [json.loads(l) for l in open(PRED / f'{mk}.jsonl')]
    rr = [r for r in rows if r['task'] == 'image_nutrition' and r['level'] == 'items' and r['prompt_condition'] == 'baseline']
    e = np.array([sum(x['weight_g'] for x in r['parsed']['items']) - mw[r['example_id']] for r in rr]); out[name] = dict(mae=float(np.abs(e).mean()), mean=float(e.mean()), under=int((e < 0).sum()), n=len(e))
    x = j + np.linspace(-.22, .22, len(e)); ax.scatter(x, e, s=16, marker=sh, color=col, edgecolor='white', linewidth=.5, zorder=3)
    ax.plot([j - .3, j + .3], [e.mean()] * 2, color='#222222', lw=1.6, zorder=4)
    ax.text(j + .33, e.mean(), f'{e.mean():+.0f}'.replace('-', '−'), va='center', fontsize=7, color='#222222')
ax.axhline(0, color='#555555', lw=.8); ax.set_xticks(range(len(M))); ax.set_xticklabels([n for _, n in M]); ax.tick_params(axis='x', length=0)
ax.set_ylabel('Predicted − reference\nmeal weight (g)'); ax.grid(axis='y', color='#e6e6e6', lw=.6, zorder=0)
fig.tight_layout(); fig.savefig(O / 'weight_error.pdf'); plt.close(fig)
json.dump(out, open(O / 'weight_error.json', 'w'), indent=1); print(json.dumps(out, indent=1))
