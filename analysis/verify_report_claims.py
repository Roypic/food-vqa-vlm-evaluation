"""Checks numbers quoted in the report against v2 predictions: per-model portion-weight error (items output, images), worst text CoT+RAG answers, totals at the grammar cap.
Usage: python analysis/verify_report_claims.py"""
import json, os, sys, collections
import pandas as pd, numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'src'))
DATA = Path(os.environ.get('FOODVQA_DATA', ROOT / 'data/raw'))                      # supplied course data (not in the repository)
PRED = Path(os.environ.get('FOODVQA_PRED', ROOT / 'results/predictions/v2'))        # raw v2 answers written by src/run_v2_vllm.py
from evaluate_assignment_vlm import aggregate_image_targets, text_targets
D = DATA
gt = pd.read_excel(D/'Images GT.xlsx', sheet_name='Ground truths')
print(gt.columns.tolist())
wcol = [c for c in gt.columns if 'eight' in c or c.lower().startswith('g')]
print('weight cols', wcol)
mw = gt.groupby('Meal_ID')[wcol[0]].sum()
tt = text_targets(D)
for f in sorted(PRED.glob('*.jsonl')):
    rows=[json.loads(l) for l in f.open()]
    # image items baseline weights
    for c in ('baseline','cot','rag','cot_rag'):
        rr=[r for r in rows if r['task']=='image_nutrition' and r['level']=='items' and r['prompt_condition']==c]
        e=[sum(x['weight_g'] for x in r['parsed']['items'])-mw[r['example_id']] for r in rr]
        print(f.stem, 'img-items', c, 'weightMAE %.1f signed %.1f under %d/20'%(np.mean(np.abs(e)), np.mean(e), sum(x<0 for x in e)))
    # text cot_rag totals worst
    rr=[r for r in rows if r['task']=='text_nutrition' and r['level']=='totals' and r['prompt_condition']=='cot_rag']
    w=max(rr,key=lambda r:abs(r['parsed']['totals']['energy_kcal']-tt[r['example_id']]['energy_kcal']))
    print(f.stem,'text cot_rag worst',w['example_id'],w['parsed']['totals']['energy_kcal'],tt[w['example_id']]['energy_kcal'])
    # any total >= 99999
    big=sum(1 for r in rows if r['parsed'] and 'totals' in r['parsed'] and any(v>=99999 for v in r['parsed']['totals'].values()))
    print(f.stem,'totals at >=99999:',big)
# SmolVLM2: reasoning ending with >=6-digit values that the 5-digit grammar shortened
import re
rows = [json.loads(l) for l in open(PRED / 'smolvlm2_2_2b.jsonl')]; hit = tot = 0
for r in rows:
    if r['level'] == 'labels' or not r['parsed']: continue
    tot += 1
    if r['mode'] != 'direct' and r['reasoning']:
        big = [x for x in re.findall(r'\d[\d,]*\.?\d*', r['reasoning'][-400:]) if len(x.replace(',', '').split('.')[0]) >= 6]
        fin = [str(int(v)) for v in r['parsed']['totals'].values()]
        if any(b.replace(',', '').startswith(f) and len(f) == 5 for b in big for f in fin): hit += 1
print('SmolVLM2 grammar-shortened answers:', hit, 'of', tot)
