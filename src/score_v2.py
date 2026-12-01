#!/usr/bin/env python3
"""Score v2 predictions as fixed in docs/free_reasoning_protocol.md. Writes aggregates only."""
import argparse, collections, json
from pathlib import Path
import numpy as np, pandas as pd
from evaluate_assignment_vlm import METRICS, aggregate_image_targets, text_targets, nutrition_summary, recognition_summary, canonical, has_valid_totals
SEED = 20261201
REC = ['baseline', 'zero_cot', 'cot', 'oneshot_cot', 'mm_cot']
TOT = ['baseline', 'zero_cot', 'cot', 'oneshot_cot', 'least_to_most', 'mm_cot', 'rag', 'cot_rag']

def ci(x):
    x = np.asarray(x, float); rng = np.random.default_rng(SEED)
    return [float(v) for v in np.quantile(x[rng.integers(len(x), size=(10000, len(x)))].mean(1), [.025, .975])]
def paired(a, b):   # series of abs errors; a minus b
    ix = a.index.intersection(b.index); d = (a[ix] - b[ix]).to_numpy()
    return dict(n=len(d), a_mae=float(a[ix].mean()), b_mae=float(b[ix].mean()), delta=float(d.mean()), ci=ci(d), better=int((d < 0).sum()), worse=int((d > 0).sum()))
def close(x, y, k): return abs(x - y) <= max(0.02 * abs(y), 2.0 if k == 'energy_kcal' else 1.0)

def main():
    p = argparse.ArgumentParser(); p.add_argument('--data-root', type=Path, required=True); p.add_argument('--predictions', type=Path, required=True); p.add_argument('--requests', type=Path, required=True); p.add_argument('--out', type=Path, required=True); a = p.parse_args()
    it, labels = aggregate_image_targets(a.data_root, False); tgt = {'image_nutrition': it, 'text_nutrition': text_targets(a.data_root)}; vocab = {canonical(l) for v in labels.values() for l in v}
    req = {}
    for l in a.requests.open(): r = json.loads(l); req[r['request_id']] = r
    rows = [json.loads(l) for f in sorted(a.predictions.glob('*.jsonl')) for l in f.open()]
    g = collections.defaultdict(list)
    for r in rows: g[(r['model_id'], r['task'], r['level'], r['prompt_condition'])].append(r)
    models = sorted({k[0] for k in g}); out = dict(recognition=[], nutrition=[], paired=[], factorial=[], items_audit=[]); err = {}; det = {}
    for (m, t, lv, c), rr in sorted(g.items()):
        diag = dict(n=len(rr), cap_hits=sum(r['reasoning_finish'] == 'length' for r in rr), no_final_marker=sum(r['mode'] == 'cot' and r['reasoning_finish'] != 'final_marker' for r in rr), no_reasoning=sum(r['mode'] != 'direct' and len((r['reasoning'] or '').split()) < 5 for r in rr), median_reasoning_words=float(np.median([len((r['reasoning'] or '').split()) for r in rr])))
        if lv == 'labels':
            s = recognition_summary(rr, labels, vocab); d = s.pop('details'); det[(m, t, c)] = pd.DataFrame(d).set_index('example_id'); out['recognition'].append(dict(model=m, task=t, cond=c, **s, **diag)); continue
        s = nutrition_summary(rr, tgt[t]); s.pop('details'); vec = [tuple(r['parsed']['totals'][k] for k in METRICS) for r in rr if has_valid_totals(r)]
        diag.update(all_zero=sum(v == (0, 0, 0, 0) for v in vec), top_vector_share=(collections.Counter(vec).most_common(1)[0][1] / len(vec)) if vec else None)
        for k in METRICS: err[(m, t, lv, c, k)] = pd.Series({r['example_id']: abs(float(r['parsed']['totals'][k]) - tgt[t][r['example_id']][k]) for r in rr if has_valid_totals(r)})
        ee = err[(m, t, lv, c, 'energy_kcal')]; diag.update(energy_median_ae=float(ee.median()), energy_max_ae=float(ee.max()))
        out['nutrition'].append(dict(model=m, task=t, level=lv, cond=c, **s, **diag))
    for (m, t, lv, c, k), e in err.items():
        if c != 'baseline' and (m, t, lv, 'baseline', k) in err: out['paired'].append(dict(model=m, task=t, level=lv, cond=c, nutrient=k, ref='baseline', **paired(e, err[(m, t, lv, 'baseline', k)])))
        if k == 'energy_kcal':
            y = pd.Series({x: tgt[t][x][k] for x in tgt[t]}); loo = (y - (y.sum() - y) / (len(y) - 1)).abs(); out['paired'].append(dict(model=m, task=t, level=lv, cond=c, nutrient=k, ref='mean_guess', **paired(e, loo)))
    for m in models:
        for t in tgt:
            for lv in ('totals', 'items'):
                E = {c: err.get((m, t, lv, c, 'energy_kcal')) for c in ('baseline', 'cot', 'rag', 'cot_rag')}
                if any(v is None for v in E.values()): continue
                ix = set.intersection(*[set(v.index) for v in E.values()]); ix = sorted(ix); E = {c: v[ix].to_numpy() for c, v in E.items()}
                eff = {'cot_without_rag': E['cot'] - E['baseline'], 'cot_with_rag': E['cot_rag'] - E['rag'], 'rag_without_cot': E['rag'] - E['baseline'], 'rag_with_cot': E['cot_rag'] - E['cot']}; eff['interaction'] = eff['cot_with_rag'] - eff['cot_without_rag']
                out['factorial'].append(dict(model=m, task=t, level=lv, n=len(ix), mae={c: float(v.mean()) for c, v in E.items()}, effects={k: dict(delta=float(v.mean()), ci=ci(v)) for k, v in eff.items()}))
        for t in ('image_open', 'image_closed'):
            for c in REC[1:]:
                b, x = det[(m, t, 'baseline')], det[(m, t, c)].loc[det[(m, t, 'baseline')].index]; n = (b.tp + b.fn).to_numpy(); d = (x.tp - b.tp).to_numpy(); rng = np.random.default_rng(SEED); i = rng.integers(len(d), size=(10000, len(d)))
                out['paired'].append(dict(model=m, task=t, level='labels', cond=c, nutrient='item_recall', ref='baseline', n=len(d), delta=float(d.sum() / n.sum()), ci=[float(v) for v in np.quantile(d[i].sum(1) / n[i].sum(1), [.025, .975])], better=int((d > 0).sum()), worse=int((d < 0).sum())))
    for (m, t, lv, c), rr in sorted(g.items()):
        if lv != 'items': continue
        C = collections.Counter(); R = collections.Counter()
        for r in rr:
            o = r['parsed']
            if not o: continue
            R['responses'] += 1; items = o['items']; cand = {x['fdc_id']: x['nutrients_per_100g'] for q in req[r['request_id']]['retrieval'] for x in q['candidates']}
            ok_id = ok_val = ok_mul = True
            for x in items:
                C['items'] += 1; inn = x['fdc_id'] in cand; C['id_in_candidates'] += inn; ok_id &= inn; C['id_null'] += x['fdc_id'] is None
                if inn:
                    v = all(close(x['per_100g'][k], cand[x['fdc_id']][k], k) for k in METRICS); C['values_match_cited'] += v; ok_val &= v
                mu = all(close(x['item'][k], x['weight_g'] * x['per_100g'][k] / 100, k) for k in METRICS); C['multiplication_ok'] += mu; ok_mul &= mu
            su = all(close(o['totals'][k], sum(x['item'][k] for x in items), k) for k in METRICS); R['sum_ok'] += su; R['all_id_ok'] += ok_id; R['all_mult_ok'] += ok_mul; R['item_count_ok'] += len(items) == (len(labels[r['example_id']]) if t == 'image_nutrition' else len(req[f"text_nutrition:items:rag:{r['example_id']}"]['retrieval']))
            R['fully_consistent'] += su and ok_mul and (c not in ('rag', 'cot_rag') or (ok_id and ok_val))
        out['items_audit'].append(dict(model=m, task=t, cond=c, items=dict(C), responses=dict(R)))
    out['n_predictions'] = len(rows); a.out.mkdir(parents=True, exist_ok=True); (a.out / 'metrics.json').write_text(json.dumps(out, indent=1))
    L = ['# v2 results (free reasoning, structured decoding)\n', 'Aggregates only. Protocol: `docs/free_reasoning_protocol.md`. Energy in kcal. Delta = condition minus reference absolute energy error; negative is better; paired bootstrap 95% CI, uncorrected.\n']
    f = lambda d: f"{d['delta']:+.1f} [{d['ci'][0]:.1f}, {d['ci'][1]:.1f}]"; P = {(x['model'], x['task'], x['level'], x['cond'], x['ref']): x for x in out['paired'] if x['nutrient'] == 'energy_kcal'}
    L += ['## Recognition\n', '| Model | Task | Condition | Recall | Precision | F1 | Exact | Recall change vs baseline | No reasoning (post hoc) |', '|---|---|---|---:|---:|---:|---:|---:|---:|']; PR = {(x['model'], x['task'], x['cond']): x for x in out['paired'] if x['nutrient'] == 'item_recall'}
    for x in sorted(out['recognition'], key=lambda x: (x['model'], x['task'], REC.index(x['cond']))):
        q = PR.get((x['model'], x['task'], x['cond'])); L.append(f"| {x['model']} | {x['task']} | {x['cond']} | {100*x['item_accuracy_micro_recall']:.1f}% | {100*x['micro_precision']:.1f}% | {100*x['micro_f1']:.1f}% | {100*x['exact_meal_set_accuracy']:.0f}% | {'' if not q else '%+.1f pts [%.1f, %.1f]' % (100*q['delta'], 100*q['ci'][0], 100*q['ci'][1])} | {x['no_reasoning']} |")
    for lv in ('totals', 'items'):
        L += [f'\n## Nutrition, {lv} output\n', '| Model | Task | Condition | Valid | Energy | Energy median / max AE (post hoc) | Carb | Protein | Fat | vs baseline | vs mean guess | Cap hits | No reasoning (post hoc) | All zero |', '|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
        for x in sorted([x for x in out['nutrition'] if x['level'] == lv], key=lambda x: (x['model'], x['task'], TOT.index(x['cond']))):
            k = (x['model'], x['task'], lv, x['cond']); mm = x['metrics']; L.append(f"| {x['model']} | {x['task']} | {x['cond']} | {x['n_valid']}/{x['n']} | " + f"{mm['energy_kcal']['mae']:.1f} | {x['energy_median_ae']:.1f} / {x['energy_max_ae']:.0f} | " + ' | '.join(f"{mm[z]['mae']:.1f}" for z in METRICS[1:]) + f" | {f(P[k+('baseline',)]) if k+('baseline',) in P else ''} | {f(P[k+('mean_guess',)])} | {x['cap_hits']} | {x['no_reasoning']} | {x['all_zero']} |")
    L += ['\n## Retrieval x CoT (energy)\n', '| Model | Task | Output | n | CoT without RAG | CoT with RAG | RAG without CoT | RAG with CoT | Interaction |', '|---|---|---|---:|---:|---:|---:|---:|---:|']
    for x in out['factorial']: L.append(f"| {x['model']} | {x['task']} | {x['level']} | {x['n']} | " + ' | '.join(f(x['effects'][k]) for k in ('cot_without_rag', 'cot_with_rag', 'rag_without_cot', 'rag_with_cot', 'interaction')) + ' |')
    L += ['\n## Item-level consistency (descriptive; a mismatch does not identify its cause)\n', '| Model | Task | Condition | Cited ID in candidates | Values equal cited record | Item = weight x stated per 100 g | Totals = sum of items | Fully consistent answers |', '|---|---|---|---:|---:|---:|---:|---:|']
    for x in out['items_audit']:
        c, q = x['items'], x['responses']; rag = x['cond'] in ('rag', 'cot_rag'); L.append(f"| {x['model']} | {x['task']} | {x['cond']} | {str(c['id_in_candidates'])+'/'+str(c['items']) if rag else 'n/a'} | {str(c.get('values_match_cited',0))+'/'+str(c['id_in_candidates']) if rag else 'n/a'} | {c['multiplication_ok']}/{c['items']} | {q['sum_ok']}/{q['responses']} | {q['fully_consistent']}/{q['responses']} |")
    (a.out / 'RESULTS.md').write_text('\n'.join(L) + '\n'); print((a.out / 'RESULTS.md').read_text())
if __name__ == '__main__': main()
