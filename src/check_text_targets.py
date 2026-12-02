"""Check that each text-question energy target equals the top retrieved FDC record x stated grams.
Usage: check_text_targets.py DATA_ROOT (folder with Questions 50.xlsx and FDC_USDA_subset.csv; private)."""
import sys,re,json,pandas as pd,numpy as np
sys.dont_write_bytecode=True; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from build_assignment_manifest import split_question_segments,retrieve
D=sys.argv[1].rstrip('/')+'/'; f=pd.read_csv(D+'FDC_USDA_subset.csv'); q=pd.read_excel(D+'Questions 50.xlsx'); e=[];ex=0;n=0
for _,r in q.iterrows():
    s=str(r.Questions); seg=split_question_segments(s); g=[float(x) for x in re.findall(r'(\d+(?:\.\d+)?)\s*g\b',s)][:len(seg)]
    t=0
    for a,w in zip(seg,g):
        c=retrieve(a,f)[0]; n+=1; ex+=(c['food'].lower().strip()==a.lower().strip()); t+=c['nutrients_per_100g']['energy_kcal']*w/100
    e.append(abs(t-r['Energy (kcal)']))
e=np.array(e); print('top1 record x grams: MAE',e.mean().round(3),'median',np.median(e).round(3),'max',e.max().round(2),'within 1 kcal',(e<=1).sum(),'/50; exact-name top1',ex,'/',n, 'worst',np.argsort(-e)[:4]+1,np.sort(e)[-4:].round(1))
