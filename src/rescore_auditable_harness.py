"""Post-hoc: rescore saved harness outputs, accepting a ```json fence and a bare list. All other checks unchanged (strict calculate()).
Usage: rescore_auditable_harness.py PROJECT_ROOT(private data) OUT_JSON"""
import sys,json,re,glob,collections,numpy as np,pandas as pd
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
R=sys.argv[1].rstrip('/')+'/'
from run_auditable_harness import calculate
req={}
for f in glob.glob(R+'results/main_assignment_vlm/requests/**/*.jsonl',recursive=True):
    for l in open(f):
        q=json.loads(l)
        if q.get('retrieval') and ':cot_rag:' in q['request_id']: req[(q['task'],str(q['example_id']))]=q['retrieval']
pe=pd.read_csv(R+'results/main_assignment_vlm/error_analysis/per_example.csv'); out=[]
for f in sorted(glob.glob(R+'results/trust_harness/predictions/**/*.jsonl',recursive=True)):
    m=f.split('/')[-2]; err=[];orig=[];base=[];con=[];reasons=collections.Counter();sv=[];n=0
    for l in open(f):
        r=json.loads(l);n+=1;g=req[(r['task'],str(r['example_id']))]
        t=re.sub(r'^```\w*\s*|\s*```$','',r['raw_response'].strip())
        try:
            o=json.loads(t); t=json.dumps({'items':o}) if isinstance(o,list) else t
        except Exception: pass
        p,reason,_=calculate(t,g)
        if p is None: reasons[reason]+=1; continue
        tot=p.get('totals',p); e=tot['energy_kcal']
        row=pe[(pe.model==m)&(pe.task==r['task'])&(pe.example.astype(str)==str(r['example_id']))]
        tg=row.energy_kcal_target.iloc[0]; a=abs(e-tg); err.append(a)
        ys=pe[(pe.model==m)&(pe.task==r['task'])&(pe.condition=='baseline')]; con.append((a,abs(tg-ys[ys.example.astype(str)!=str(r['example_id'])].energy_kcal_target.mean())))
        if r['parse_valid']: sv.append(a)
        c=row[(row.condition=='cot_rag')&(row.valid==True)]
        bl=row[(row.condition=='baseline')&(row.valid==True)]
        if len(bl): base.append((a,bl.energy_kcal_abs_error.iloc[0]))
        if len(c): orig.append((a,c.energy_kcal_abs_error.iloc[0]))
    B=np.array(base); bd=B[:,0]-B[:,1]; rg=np.random.default_rng(20261123); bb=bd[rg.integers(len(bd),size=(10000,len(bd)))].mean(1)
    K=np.array(con); kd=K[:,0]-K[:,1]; rk=np.random.default_rng(20261123); kb=kd[rk.integers(len(kd),size=(10000,len(kd)))].mean(1)
    d=np.array(orig); diff=d[:,0]-d[:,1]; rng=np.random.default_rng(20261123); b=diff[rng.integers(len(diff),size=(10000,len(diff)))].mean(1)
    out.append(dict(model=m,task=r['task'],total=n,strict_valid=len(sv),strict_mae=float(np.mean(sv)) if sv else None,lenient_valid=len(err),lenient_mae=float(np.mean(err)),median=float(np.median(err)),paired_n=len(d),cot_rag_mae=float(d[:,1].mean()),harness_mae=float(d[:,0].mean()),delta=float(diff.mean()),ci=np.quantile(b,[.025,.975]).tolist(),vs_baseline=dict(n=len(B),base_mae=float(B[:,1].mean()),harness_mae=float(B[:,0].mean()),delta=float(bd.mean()),ci=np.quantile(bb,[.025,.975]).tolist()),vs_constant=dict(n=len(K),const_mae=float(K[:,1].mean()),delta=float(kd.mean()),ci=np.quantile(kb,[.025,.975]).tolist()),rejected=dict(reasons)))
    print(json.dumps(out[-1]))
json.dump(out,open(sys.argv[2],'w'),indent=1)
