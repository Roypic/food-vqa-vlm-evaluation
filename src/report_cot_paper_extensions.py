#!/usr/bin/env python3
"""Check new runs are complete and emit an aggregate-only comparison."""
import json
from pathlib import Path
R=Path('results/prompt_extension'); models=('qwen2_5_vl_7b','qwen3_vl_4b'); tasks=('image_open','image_closed','image_nutrition','text_nutrition')
for m in models:
 for method,ts in [('fewshot_cot',tasks),('multimodal_cot',tasks[:3])]:
  for task in ts:
   p=R/'predictions'/m/f'{task}__{method}.jsonl'; rows=[json.loads(s) for s in p.read_text().splitlines() if s.strip()]; n=50 if task=='text_nutrition' else 20
   assert len(rows)==n and len({r['request_id'] for r in rows})==n and all(r['task']==task and r['prompt_condition']==method and r['model_id']==m for r in rows),str(p)
metrics=json.loads((R/'scored/metrics.json').read_text())['groups']; paired=json.loads((R/'scored/paired_bootstrap.json').read_text())
lines=['# CoT literature-inspired prompting comparison','','Two frozen off-the-shelf Qwen VLMs, greedy decoding, 20 meal images and 50 text questions; no fine-tuning. This is an exploratory follow-up selected after inspecting test results. Zero-shot and least-to-most are inspired by Kojima and Zhou. Few-shot uses one synthetic, text-described worked example, including explicit reasoning; no evaluation examples or target values are used. For image tasks its demonstration is text-only, not an image demonstration. Multimodal CoT is a training-free two-call adaptation inspired by Zhang et al.: image plus task generate a rationale; the image, task and rationale are then used to produce the answer. It does not reproduce the original trained architecture. Multimodal CoT is not applicable to text-only questions. Structured CoT is the original task-specific prompting. The few-shot treatment also changes demonstration and output reasoning instruction; two-stage methods have twice the calls. Text few-shot numbers can anchor outputs. Original schema contains numeric examples, a documented confound. Compare coverage and paired valid-sample estimates; do not infer statistical significance from differences alone.','','References: [Kojima et al.](https://arxiv.org/abs/2205.11916); [Wei et al.](https://arxiv.org/abs/2201.11903); [Zhou et al.](https://arxiv.org/abs/2205.10625); [Zhang et al.](https://openreview.net/forum?id=y1pPWFVfvR).','','## Recognition','','| Model | Task | Condition | Valid / total | Micro recall | Precision | F1 | Exact set |','|---|---|---|---:|---:|---:|---:|---:|']
conds=('baseline','cot','zero_cot','fewshot_cot','least_to_most','multimodal_cot','cot_rag')
for m in models:
 for task in tasks[:2]:
  for c in conds:
   x=metrics.get(f'{m}::{task}::{c}')
   if not x:continue
   lines.append(f"| {m} | {task} | {c} | {x['n_valid']}/{x['n_expected']} | {100*x['item_accuracy_micro_recall']:.1f}% | {100*x['micro_precision']:.1f}% | {100*x['micro_f1']:.1f}% | {100*x['exact_meal_set_accuracy']:.1f}% |")
lines+=['','## Nutrition','','Energy MAE kcal; macronutrient MAE g. MAPE and confidence intervals are retained in scored/metrics.json locally. Image nutrition uses the supplied correct labels.','', '| Model | Task | Condition | Valid / total | Energy | Carbohydrate | Protein | Fat |','|---|---|---|---:|---:|---:|---:|---:|']
for m in models:
 for task in tasks[2:]:
  for c in conds:
   x=metrics.get(f'{m}::{task}::{c}')
   if not x:continue
   x=x.get('raw_primary',x); v=x['metrics']; a=[v[k]['mae'] for k in ('energy_kcal','carb_g','protein_g','fat_g')]
   lines.append(f"| {m} | {task} | {c} | {x['n_valid']}/{x['n_expected']} | "+' | '.join(f'{q:.1f}' if q is not None else 'NA' for q in a)+' |')
lines+=['','## Paired nutrition energy comparisons against baseline','','Delta is alternative minus baseline absolute error; negative favors alternative. 95% paired bootstrap interval on mutually valid examples.','', '| Model | Task | Condition | Paired n | Delta kcal | 95% CI |','|---|---|---|---:|---:|---:|']
for x in paired:
 if x['condition'] not in ('zero_cot','least_to_most','fewshot_cot','multimodal_cot') or x['metric']!='energy_kcal_absolute_error' or x['model'] not in models:continue
 lo,hi=x['delta_bootstrap_95']; d=x['delta_mean'];
 if d is not None:lines.append(f"| {x['model']} | {x['task']} | {x['condition']} | {x['n']} | {d:.1f} | [{lo:.1f}, {hi:.1f}] |")
(R/'cot_paper_comparison.md').write_text('\n'.join(lines)+'\n'); print('validated 14 new groups; wrote',R/'cot_paper_comparison.md')
