"""Image carbohydrate MAE with the Meal13 chicken-curry entry corrected (654.0 -> 6.54 g per 100 g, FDC 2706437).
Usage: python analysis/meal13_sensitivity.py  -> results/v2/meal13_sensitivity.csv (predictions unchanged)."""
import csv, json, os, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'src'))
DATA = Path(os.environ.get('FOODVQA_DATA', ROOT / 'data/raw'))                      # supplied course data (not in the repository)
PRED = Path(os.environ.get('FOODVQA_PRED', ROOT / 'results/predictions/v2'))        # raw v2 answers written by src/run_v2_vllm.py
from evaluate_assignment_vlm import has_valid_totals
D = DATA
gt = pd.read_excel(D / 'Images GT.xlsx', sheet_name='Ground truths')
wb = gt.groupby('Meal_ID')['Carbohydrates (g)'].sum().to_dict(); cor = dict(wb)
row = gt[(gt.Meal_ID == 'Meal13') & gt.Food.str.strip().str.lower().eq('chicken curry')].iloc[0]
cor['Meal13'] = wb['Meal13'] - row['Carbohydrates (g)'] + row['Weight (g)'] * 6.54 / 100
out = []
for f in sorted(PRED.glob('*.jsonl')):
    rows = [json.loads(l) for l in f.open()]
    for lv in ('totals', 'items'):
        for c in sorted({r['prompt_condition'] for r in rows if r['task'] == 'image_nutrition' and r['level'] == lv}):
            rr = [r for r in rows if r['task'] == 'image_nutrition' and r['level'] == lv and r['prompt_condition'] == c and has_valid_totals(r)]
            e = lambda t: sum(abs(float(r['parsed']['totals']['carb_g']) - t[r['example_id']]) for r in rr) / len(rr)
            out.append(dict(model=f.stem, level=lv, cond=c, carbMAE_workbook=round(e(wb), 1), carbMAE_corrected=round(e(cor), 1)))
print(f"Meal13 carbohydrate: workbook {wb['Meal13']:.1f} g -> corrected {cor['Meal13']:.1f} g")
w = csv.DictWriter(open(sys.argv[1] if len(sys.argv) > 1 else ROOT / 'results/v2/meal13_sensitivity.csv', 'w', newline=''), fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
