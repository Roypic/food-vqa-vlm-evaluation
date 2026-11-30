#!/usr/bin/env python3
"""Score new harness, frozen CoT+RAG and paired differences without target leakage."""
import json
from pathlib import Path
import numpy as np
from evaluate_assignment_vlm import aggregate_image_targets,text_targets,nutrition_summary,has_valid_totals,number
R=Path('results/trust_harness'); OLD=Path('results/main_assignment_vlm/predictions'); targets={'image_nutrition':aggregate_image_targets(Path('data/raw'),False)[0],'text_nutrition':text_targets(Path('data/raw'))};models=('qwen2_5_vl_7b','qwen3_vl_4b');metrics=('energy_kcal','carb_g','protein_g','fat_g')
def read(p):return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
def interval(a):
 if not len(a):return None
 x=np.asarray(a);rng=np.random.default_rng(20261129); boot=x[rng.integers(0,len(x),size=(10000,len(x)))].mean(axis=1);return [float(np.quantile(boot,.025)),float(np.quantile(boot,.975))]
def fmt(v):return 'NA' if v is None else f'{v:.1f}'
lines=['# Auditable FDC harness: exploratory comparison','','Original CoT + RAG vs auditable single-call record/mass selection and deterministic arithmetic. Both use the same retrieved candidates; prompts and schemas differ. All four nutrient totals must pass numeric checks. Harness rejects invalid responses or non-candidate record IDs and does not fill missing items. These controls ensure traceability and arithmetic, not correct selection, masses or nutrient provenance. The output was designed after examining these same test data.','','| Model | Task | Condition | Valid / total | Energy MAE kcal | Carb MAE g | Protein MAE g | Fat MAE g |','|---|---|---|---:|---:|---:|---:|---:|'];paired=[];fail={}
for model in models:
 for task in targets:
  new=read(R/'predictions'/model/f'{task}__auditable_harness.jsonl');old=read(OLD/model/f'{task}__cot_rag.jsonl');n=20 if task=='image_nutrition' else 50
  assert len(new)==len(old)==n and len({x['example_id'] for x in new})==n and {x['example_id'] for x in old}=={x['example_id'] for x in new}
  fail[f'{model}::{task}']={}
  for r in new:
   if r['failure_reason']:fail[f'{model}::{task}'][r['failure_reason']]=fail[f'{model}::{task}'].get(r['failure_reason'],0)+1
  for label,rows in [('Original CoT + RAG',old),('Auditable harness',new)]:
   s=nutrition_summary(rows,targets[task]);m=s['metrics']; lines.append(f"| {model} | {task} | {label} | {s['n_valid']}/{n} | "+' | '.join(fmt(m[k]['mae']) for k in metrics)+' |')
  o={x['example_id']:x for x in old if has_valid_totals(x)};h={x['example_id']:x for x in new if has_valid_totals(x)};ids=sorted(set(o)&set(h))
  for metric in metrics:
   diffs=[];a=[];b=[]
   for ident in ids:
    target=targets[task][ident][metric];e0=abs(number(o[ident]['parsed']['totals'][metric])-target);e1=abs(number(h[ident]['parsed']['totals'][metric])-target);a.append(e0);b.append(e1);diffs.append(e1-e0)
   paired.append({'model':model,'task':task,'metric':metric,'n':len(ids),'original_mae':float(np.mean(a)) if a else None,'harness_mae':float(np.mean(b)) if b else None,'delta':float(np.mean(diffs)) if diffs else None,'interval':interval(diffs)})
lines+=['','## Paired comparison on mutually valid examples','','Delta = harness absolute error minus original CoT + RAG absolute error; negative favors harness. 10,000 paired bootstrap resamples. Post-hoc exploratory results and selective abstention limit interpretation.','','| Model | Task | Nutrient | n | Original MAE | Harness MAE | Delta | 95% CI |','|---|---|---|---:|---:|---:|---:|---:|']
for x in paired:
 ci=x['interval'];c=f'[{fmt(ci[0])}, {fmt(ci[1])}]' if ci else 'NA';lines.append(f"| {x['model']} | {x['task']} | {x['metric']} | {x['n']} | {fmt(x['original_mae'])} | {fmt(x['harness_mae'])} | {fmt(x['delta'])} | {c} |")
lines+=['','## Rejections by reason','','```json',json.dumps(fail,indent=2),'```','','Per-example selections and calculations remain local. User-facing weights are not independently verified by candidate membership; image labels are provided as an oracle input.']
(R/'paired_summary.json').write_text(json.dumps({'paired':paired,'failures':fail},indent=2)+'\n');(R/'REPORT.md').write_text('\n'.join(lines)+'\n');print('wrote report; verified four full groups')
