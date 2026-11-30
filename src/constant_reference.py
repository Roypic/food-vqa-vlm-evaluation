"""Post-hoc reference: predict the mean (or median) target of the OTHER examples (leave-one-out); paired vs each model/condition. 10,000 resamples, seed 20261123.
Uses test targets: a reference, not a method.
Usage: constant_reference.py PER_EXAMPLE_CSV(private) OUT_JSON"""
import pandas as pd,numpy as np,json,sys
d=pd.read_csv(sys.argv[1]); out=[]
for t in ['image_nutrition','text_nutrition']:
    b=d[(d.task==t)&(d.condition=='baseline')&(d.model=='qwen3_vl_4b')]; y=b.energy_kcal_target.to_numpy(); n=len(y)
    for name,f in [('mean',np.mean),('median',np.median)]:
        ex=pd.Series([abs(y[i]-f(np.delete(y,i))) for i in range(n)],index=b.example.values)
        for (m,c),g in d[(d.task==t)&(d.valid==True)].groupby(['model','condition']):
            q=g.set_index('example').energy_kcal_abs_error; ix=q.index.intersection(ex.index); df=(q[ix]-ex[ix]).to_numpy()
            rng=np.random.default_rng(20261123); ci=np.quantile(df[rng.integers(len(df),size=(10000,len(df)))].mean(1),[.025,.975])
            out.append(dict(task=t,ref=name,ref_mae_all=float(ex.mean()),model=m,cond=c,n=len(df),mae=float(q[ix].mean()),ref_mae=float(ex[ix].mean()),delta=float(df.mean()),lo=float(ci[0]),hi=float(ci[1])))
json.dump(out,open(sys.argv[2],'w'),indent=1)
for o in out: print(o['task'][:5],o['ref'],o['model'],o['cond'],o['n'],*[round(o[k],1) for k in ['mae','ref_mae','delta','lo','hi']],'SIG' if o['lo']*o['hi']>0 else '')
