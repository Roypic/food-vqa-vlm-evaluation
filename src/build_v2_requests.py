#!/usr/bin/env python3
"""Build v2 requests (free reasoning, no numerical examples). See docs/free_reasoning_protocol.md."""
import argparse, hashlib, json, re
from pathlib import Path
import pandas as pd
from build_assignment_manifest import retrieve, split_question_segments

REC_FORMAT = 'The final answer is a JSON object with one key, food_labels, holding a list of food names.'
TOT_FORMAT = ('The final answer is a JSON object with the keys energy_kcal, carb_g, protein_g and fat_g: the estimated totals '
              'for everything eaten, as non-negative numbers.')
ITEM_FORMAT = ('The final answer is a JSON object with two keys. "items" is a list with one entry per food: food (name), weight_g, '
               'fdc_id (the USDA FDC record used, or null if no record is used), per_100g (energy_kcal, carb_g, protein_g, fat_g per 100 g) '
               'and item (the same four values for the stated weight). "totals" holds the same four values summed over the items. '
               'All values are non-negative numbers.')
DIRECT = ' Answer directly with the final answer only, without any explanation.'
END = ' Write the reasoning in plain text. When you have finished, write "Final answer:" and then give the final answer.'
ZERO = " Let's think step by step before giving the final answer." + END
STRUCT_REC = ' Before giving the final answer, reason step by step: locate each separate portion, use its appearance and context to name it, then check for omissions.' + END
STRUCT_NUT = (' Before giving the final answer, reason step by step: read or estimate the weight of each food, state its nutrition per 100 g, '
              'scale it to the weight, and sum over the foods.' + END)
STRUCT_RAG = (' Before giving the final answer, reason step by step: choose the best matching record for each food, read or estimate its weight, '
              'scale the per-100-g values to the weight, and sum over the foods.' + END)
DEMO_REC = ('Worked example (text description of a different image). A plate holds two separate portions. Reasoning: the first portion is a '
            'whole green-yellow fruit with a narrow neck, so it is a pear; the second is an oval white item cut open with a yellow centre, so it '
            'is a boiled egg; nothing else is visible. Final answer: pear and boiled egg.\n\nNow solve this different task.\n')
DEMO_NUT = ('Worked example (a different meal, written with symbols). The meal is cooked rice. Reasoning: its weight is w grams; per 100 g it has '
            'E kcal, C g carbohydrate, P g protein and F g fat; each value is multiplied by w divided by one hundred; with one food, these are '
            'the totals. Final answer: E, C, P and F, each multiplied by w and divided by one hundred.\n\nNow solve this different task with actual numbers.\n')
RATIONALE = ' Describe the visual evidence and give a step-by-step rationale for solving the task. Do not give the final answer yet.'


def rag_text(queries, fdc):
    out, lines = [], ['Retrieved USDA FoodData Central records (values per 100 g):']
    for q in queries:
        c = retrieve(q, fdc); out.append({'query': q, 'candidates': c}); lines.append('Food: ' + q)
        for r in c:
            n = r['nutrients_per_100g']
            lines.append(f"- FDC {r['fdc_id']}: {r['food']}; energy {n['energy_kcal']:.4g} kcal; carbohydrate {n['carb_g']:.4g} g; protein {n['protein_g']:.4g} g; fat {n['fat_g']:.4g} g")
    return '\n'.join(lines) + '\nUse the record that best matches each food and its preparation.', out


def rows_for(task, ex, image, intro, rag, retrieval, levels):
    rec = task in ('image_open', 'image_closed')
    for level in levels:
        fmt = REC_FORMAT if rec else (TOT_FORMAT if level == 'totals' else ITEM_FORMAT)
        base = intro + '\n' + fmt
        struct, demo = (STRUCT_REC, DEMO_REC) if rec else (STRUCT_NUT, DEMO_NUT)
        conds = {'baseline': ('direct', [base + DIRECT]), 'cot': ('cot', [base + struct])}
        if level != 'items':
            conds['zero_cot'] = ('cot', [base + ZERO]); conds['oneshot_cot'] = ('cot', [demo + base + ZERO])
            if image: conds['mm_cot'] = ('mm', [intro + RATIONALE, base + '\n\nA preliminary rationale follows; it may contain mistakes. Re-examine the image and the task.\n{STAGE1}\n\n' + DIRECT.strip()])
            if not rec:
                conds['least_to_most'] = ('ltm', [intro + '\nFirst, list each food and its weight in grams, reading stated weights or estimating them from the image. Do not estimate nutrients yet. Answer in plain text.',
                    'Next, for each food and weight, give energy, carbohydrate, protein and fat for that weight. Answer in plain text.',
                    'Finally, combine these results to answer the task. ' + fmt + DIRECT])
        if not rec:
            conds['rag'] = ('direct', [intro + '\n' + rag + '\n' + fmt + DIRECT])
            conds['cot_rag'] = ('cot', [intro + '\n' + rag + '\n' + fmt + STRUCT_RAG])
        for c, (mode, prompts) in conds.items():
            yield {'request_id': f'{task}:{level}:{c}:{ex}', 'task': task, 'level': level, 'prompt_condition': c, 'mode': mode, 'example_id': ex,
                   'image': image, 'prompts': prompts, 'retrieval': retrieval if c in ('rag', 'cot_rag') else []}


def main():
    p = argparse.ArgumentParser(); p.add_argument('--data-root', type=Path, default=Path('data/raw')); p.add_argument('--out', type=Path, required=True); a = p.parse_args()
    gt = pd.read_excel(a.data_root / 'Images GT.xlsx', sheet_name='Ground truths'); q = pd.read_excel(a.data_root / 'Questions 50.xlsx'); fdc = pd.read_csv(a.data_root / 'FDC_USDA_subset.csv')
    vocab = sorted(gt['Food'].dropna().astype(str).str.strip().unique()); rows = []
    rec = 'Identify every distinct food visible in the meal image. Do not estimate calories or nutrients. Do not include utensils, plates, or the reference card.'
    for im in sorted((a.data_root / 'Meal Images').iterdir()):
        if im.suffix.lower() not in {'.jpg', '.jpeg', '.png'}: continue
        k = int(re.search(r'MEAL(\d+)', im.stem, re.I).group(1)); ex = f'Meal{k:02d}'; img = str(im.resolve())
        labels = gt.loc[gt['Meal_ID'].eq(ex), 'Food'].dropna().astype(str).str.strip().tolist()
        rows += rows_for('image_open', ex, img, rec + ' Use concise food names you infer from the image.', None, [], ['labels'])
        rows += rows_for('image_closed', ex, img, rec + ' Use only labels from this list and copy their spelling exactly:\n- ' + '\n- '.join(vocab), None, [], ['labels'])
        t, r = rag_text(labels, fdc)
        rows += rows_for('image_nutrition', ex, img, 'Estimate energy and macronutrients for the meal in the image. Use exactly these food labels, which are correct: ' + '; '.join(labels) + '. Estimate the portion weights from the image.', t, r, ['totals', 'items'])
    for i, s in enumerate(q['Questions'].astype(str)):
        t, r = rag_text(split_question_segments(s), fdc)
        rows += rows_for('text_nutrition', f'Q{i+1:02d}', None, 'Estimate the total energy and macronutrients for this description: ' + s, t, r, ['totals', 'items'])
    ids = [r['request_id'] for r in rows]; assert len(ids) == len(set(ids))
    a.out.parent.mkdir(parents=True, exist_ok=True); data = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows); a.out.write_text(data)
    print(len(rows), hashlib.sha256(data.encode()).hexdigest()); print(pd.DataFrame(rows).groupby(['task', 'level', 'prompt_condition']).size().to_string())
if __name__ == '__main__': main()
