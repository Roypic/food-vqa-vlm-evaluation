"""Paired bootstrap 95% CI (alt - baseline abs energy error) for main CoT / CoT+RAG conditions.
Usage: paired_ci_main.py PER_EXAMPLE_CSV(private) OUT_JSON. 10,000 resamples, seed 20261123."""
import pandas as pd, numpy as np, json, sys
P=sys.argv[1]
d=pd.read_csv(P); d=d[d.valid==True]
out=[]
for (m,t),g in d.groupby(['model','task']):
    if 'nutrition' not in t: continue
    b=g[g.condition=='baseline'].set_index('example').energy_kcal_abs_error
    for c in ['cot','cot_rag']:
        a=g[g.condition==c].set_index('example').energy_kcal_abs_error
        ix=b.index.intersection(a.index); diff=(a[ix]-b[ix]).to_numpy()
        rng=np.random.default_rng(20261123); bs=diff[rng.integers(len(diff),size=(10000,len(diff)))].mean(1)
        lo,hi=np.quantile(bs,[.025,.975])
        out.append(dict(model=m,task=t,cond=c,n=len(diff),delta=round(diff.mean(),1),lo=round(lo,1),hi=round(hi,1)))
for o in out: print(o)
json.dump(out,open(sys.argv[2],'w'),indent=1)
