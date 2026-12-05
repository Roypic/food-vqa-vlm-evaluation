"""LaTeX tables of the report, generated from results/v2/metrics.json and results/v2/meal13_sensitivity.csv."""
import json, csv
from pathlib import Path
R = Path(__file__).resolve().parents[1]; O = R / 'outputs/report/tab'; O.mkdir(parents=True, exist_ok=True)
m = json.load(open(R / 'results/v2/metrics.json'))
M = [('qwen3_vl_4b', 'Qwen3-VL-4B'), ('qwen2_5_vl_7b', 'Qwen2.5-VL-7B'), ('internvl35_4b', 'InternVL3.5-4B'), ('phi4_multimodal_5_6b', 'Phi-4-multimodal'), ('smolvlm2_2_2b', 'SmolVLM2-2.2B')]
RC = [('baseline', 'Baseline'), ('zero_cot', 'Zero-shot CoT'), ('cot', 'Structured CoT'), ('oneshot_cot', 'One-shot CoT'), ('mm_cot', 'Multimodal CoT')]
TC = [('baseline', 'Baseline'), ('zero_cot', 'Zero-shot CoT'), ('cot', 'Structured CoT'), ('oneshot_cot', 'One-shot CoT'), ('least_to_most', 'Least-to-most'), ('mm_cot', 'Multimodal CoT'), ('rag', 'RAG only'), ('cot_rag', 'CoT + RAG')]
IC = [('baseline', 'Baseline'), ('cot', 'Structured CoT'), ('rag', 'RAG only'), ('cot_rag', 'CoT + RAG')]
MI = '\\textminus{}'
def n(x, d=1):
    s = f'{x:,.0f}' if abs(x) >= 999.95 else f'{x:.{d}f}'
    return s.replace('-', MI)
def sgn(x, d=1):
    s = (f'{x:+,.0f}' if abs(x) >= 999.95 else f'{x:+.{d}f}'); return s.replace('-', MI)
def ci(p, d=1, sign=True):
    lo, hi = p['ci']; t = f"{sgn(p['delta'], d) if sign else n(p['delta'], d)} [{n(lo, d)}, {n(hi, d)}]"
    return f'\\textbf{{{t}}}' if lo > 0 or hi < 0 else t
REC = {(r['model'], r['task'], r['cond']): r for r in m['recognition']}
NUT = {(r['model'], r['task'], r['level'], r['cond']): r for r in m['nutrition']}
PAIR = {(p['model'], p['task'], p['level'], p['cond'], p['nutrient'], p['ref']): p for p in m['paired']}
def w(name, s): (O / name).write_text(s)
# Table 1: baseline recognition + CoT better/worse
L = []
for mk, mn in M:
    o = REC[(mk, 'image_open', 'baseline')]; c = REC[(mk, 'image_closed', 'baseline')]
    bw = [PAIR[(mk, t, 'labels', cc, 'item_recall', 'baseline')] for t in ('image_open', 'image_closed') for cc, _ in RC[1:]]
    b = sum(p['ci'][0] > 0 for p in bw); ww = sum(p['ci'][1] < 0 for p in bw)
    f = lambda r: f"{100*r['item_accuracy_micro_recall']:.1f} & {100*r['micro_precision']:.1f} & {100*r['exact_meal_set_accuracy']:.0f}"
    L.append(f'{mn} & {f(o)} & {f(c)} & {b}/{ww} \\\\')
w('t1_recognition.tex', '\n'.join(L))
# Table 2: totals energy MAE (median) + delta CoT+RAG
L = []
for t, tn in (('image_nutrition', 'Image'), ('text_nutrition', 'Text')):
    for i, (mk, mn) in enumerate(M):
        g = lambda c: NUT[(mk, t, 'totals', c)]
        e = lambda c: g(c)['metrics']['energy_kcal']['mae']
        first = f'\\multirow{{5}}{{*}}{{{tn}}}' if i == 0 else ''
        L.append(f"{first} & {mn} & {n(e('baseline'))} ({n(g('baseline')['energy_median_ae'])}) & {n(e('cot'))} & {n(e('rag'))} & {n(e('cot_rag'))} ({n(g('cot_rag')['energy_median_ae'])}) & {ci(PAIR[(mk, t, 'totals', 'cot_rag', 'energy_kcal', 'baseline')])} \\\\")
    L.append('\\midrule' if t == 'image_nutrition' else '')
w('t2_energy.tex', '\n'.join(L))
# Table 3: full recognition
L = []
for mk, mn in M:
    for t, tn in (('image_open', 'Open'), ('image_closed', 'Closed')):
        for cc, cn in RC:
            r = REC[(mk, t, cc)]; d = '' if cc == 'baseline' else ci(PAIR[(mk, t, 'labels', cc, 'item_recall', 'baseline')]) .replace('[', '[').replace(']', ']')
            if cc != 'baseline':
                p = PAIR[(mk, t, 'labels', cc, 'item_recall', 'baseline')]; q = dict(p, delta=100*p['delta'], ci=[100*x for x in p['ci']]); d = ci(q)
            L.append(f"{mn} & {tn} & {cn} & {100*r['item_accuracy_micro_recall']:.1f} & {100*r['micro_precision']:.1f} & {100*r['micro_f1']:.1f} & {100*r['exact_meal_set_accuracy']:.0f} & {d} & {r['no_reasoning']} \\\\")
        L.append('\\addlinespace')
w('t3_recognition_full.tex', '\n'.join(L))
# Tables 4/5: nutrition
def nut(level, conds):
    L = []
    for mk, mn in M:
        for t, tn in (('image_nutrition', 'Image'), ('text_nutrition', 'Text')):
            for cc, cn in conds:
                r = NUT.get((mk, t, level, cc))
                if r is None: continue
                mm = r['metrics']; cells = ' & '.join(f"{n(mm[k]['mae'])} & {n(mm[k]['mape_percent'])}" for k in ('energy_kcal', 'carb_g', 'protein_g', 'fat_g'))
                L.append(f"{mn} & {tn} & {cn} & {100*r['coverage']:.0f} & {cells} & {r['cap_hits']} & {r['no_reasoning']} \\\\")
            L.append('\\addlinespace')
    return '\n'.join(L)
w('t4_totals.tex', nut('totals', TC)); w('t5_items.tex', nut('items', IC))
# Table 6: audit
A = {(a['model'], a['task'], a['cond']): a for a in m['items_audit']}; L = []
for mk, mn in M:
    for t, tn in (('image_nutrition', 'Image'), ('text_nutrition', 'Text')):
        for cc, cn in IC:
            a = A[(mk, t, cc)]; it, rs = a['items'], a['responses']; rag = cc in ('rag', 'cot_rag')
            idr = f"{it.get('id_in_candidates',0)}/{it['items']}" if rag else 'n/a'; val = f"{it.get('values_match_cited',0)}/{it.get('id_in_candidates',0)}" if rag else 'n/a'
            L.append(f"{mn} & {tn} & {cn} & {idr} & {val} & {it.get('multiplication_ok',0)}/{it['items']} & {rs.get('sum_ok',0)}/{rs['responses']} & {rs.get('fully_consistent',0)}/{rs['responses']} \\\\")
        L.append('\\addlinespace')
w('t6_audit.tex', '\n'.join(L))
# Table 7: factorial
F = {(f['model'], f['task'], f['level']): f for f in m['factorial']}; L = []
for mk, mn in M:
    for t, tn in (('image_nutrition', 'Image'), ('text_nutrition', 'Text')):
        e = F[(mk, t, 'totals')]['effects']
        cell = lambda d: (lambda t: '\\begin{tabular}[t]{@{}c@{}}' + t.replace(' [', ' \\\\ [', 1) + '\\end{tabular}')(ci(d).replace('\\textbf{', '').rstrip('}') if (d['ci'][0] > 0 or d['ci'][1] < 0) else ci(d))
        cellb = lambda d: cell(d).replace('{@{}c@{}}', '{@{}c@{}}\\bfseries ', 1).replace(' \\\\ [', ' \\\\ \\bfseries [', 1) if (d['ci'][0] > 0 or d['ci'][1] < 0) else cell(d)
        L.append(f"{mn} & {tn} & " + ' & '.join(cellb(e[k]) for k in ('cot_without_rag', 'cot_with_rag', 'rag_without_cot', 'rag_with_cot', 'interaction')) + ' \\\\[2pt]')
w('t7_factorial.tex', '\n'.join(L).replace(' \\\\ [', ' \\\\ {}[').replace(' \\\\ \\bfseries [', ' \\\\ {}\\bfseries ['))
# Table 8: Meal13 sensitivity (totals output)
S = {}
for r in csv.DictReader(open(R / 'results/v2/meal13_sensitivity.csv')): S[(r['model'], r['level'], r['cond'])] = (float(r['carbMAE_workbook']), float(r['carbMAE_corrected']))
L = []
for mk, mn in M:
    L.append(mn + ' & ' + ' & '.join(f"{n(S[(mk, 'totals', cc)][1])} ({n(S[(mk, 'totals', cc)][0])})" for cc, _ in TC) + ' \\\\')
w('t8_meal13.tex', '\n'.join(L))
print('ok', sorted(p.name for p in O.iterdir()))
