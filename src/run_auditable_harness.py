#!/usr/bin/env python3
"""Single model call: auditable FDC selection and deterministic arithmetic."""
import argparse,hashlib,json,math
from pathlib import Path
from run_assignment_vlm import generate_one
from run_vlm_hf import load_qwen
KEYS=('energy_kcal','carb_g','protein_g','fat_g')

def finite(x,positive=False):
 return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x) and (x>0 if positive else x>=0)

def calculate(raw,groups):
 try: obj=json.loads(raw.strip())
 except (ValueError,TypeError):return None,'invalid_strict_json',None
 if not isinstance(obj,dict) or set(obj)!={'items'} or not isinstance(obj['items'],list):return None,'invalid_envelope',None
 items=obj['items']
 if len(items)!=len(groups) or not items:return None,'item_count_mismatch',None
 result=[];seen=set()
 for item in items:
  if not isinstance(item,dict) or set(item)!={'query_index','fdc_id','weight_g'}:return None,'invalid_item_schema',None
  index=item['query_index']; fid=item['fdc_id']; weight=item['weight_g']
  if isinstance(index,bool) or not isinstance(index,int) or index<0 or index>=len(groups) or index in seen:return None,'invalid_or_duplicate_query_index',None
  if isinstance(fid,bool) or not isinstance(fid,int):return None,'invalid_fdc_id',None
  if not finite(weight,True):return None,'invalid_mass',None
  matches=[c for c in groups[index]['candidates'] if c['fdc_id']==fid]
  if len(matches)!=1:return None,'fdc_id_outside_query_candidates',None
  c=matches[0]; densities=c.get('nutrients_per_100g',{})
  if not all(finite(densities.get(k)) for k in KEYS):return None,'invalid_fdc_nutrients',None
  amounts={k:float(densities[k])*float(weight)/100 for k in KEYS}
  if not all(finite(amounts[k]) for k in KEYS):return None,'nonfinite_calculation',None
  seen.add(index);result.append({'query_index':index,'query':groups[index]['query'],'fdc_id':fid,'food':c['food'],'weight_g':weight,'per_100g':densities,'amounts':amounts})
 totals={k:sum(i['amounts'][k] for i in result) for k in KEYS}
 if not all(finite(totals[k]) for k in KEYS):return None,'invalid_total',None
 return {'portion_estimates':[{'food':i['query'],'weight_g':i['weight_g']} for i in result],'fdc_ids_used':[i['fdc_id'] for i in result],'totals':totals},None,result

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--model',required=True);p.add_argument('--model-id',required=True);a=p.parse_args()
 data=a.input.read_bytes(); rows=[json.loads(x) for x in data.splitlines() if x.strip()];digest=hashlib.sha256(data).hexdigest()
 if not rows or a.output.exists():raise ValueError('empty input or output exists')
 torch,model,processor=load_qwen(a.model,max_pixels=1280*28*28);a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('x') as f:
  for row in rows:
   intro=row['prompt'].split('\nReturn one JSON object only',1)[0];groups=row['retrieval']
   choices=[{'query_index':i,'food_query':g['query'],'candidates':[{'fdc_id':c['fdc_id'],'description':c['food']} for c in g['candidates']]} for i,g in enumerate(groups)]
   prompt=intro+'\nChoose exactly one listed FDC candidate per food query, and estimate or read its mass in grams. For stated text quantities use those quantities; for image labels estimate the portion from the image. Return only one JSON object with an items array. Each item must have exactly the fields query_index (integer), fdc_id (integer from that query candidates), and weight_g (positive numeric grams). Include each query_index exactly once. Do not calculate nutrient totals. Do not add prose or Markdown.\nCandidate list:\n'+json.dumps(choices,ensure_ascii=False)
   raw=generate_one(torch,model,processor,{**row,'prompt':prompt},1024);parsed,reason,details=calculate(raw,groups)
   result={'request_id':row['request_id'].replace(':cot_rag:',':auditable_harness:'),'task':row['task'],'prompt_condition':'auditable_harness','example_id':row['example_id'],'model_id':a.model_id,'checkpoint':a.model,'request_manifest_sha256':digest,'raw_response':raw,'parsed':parsed,'parse_valid':parsed is not None,'failure_reason':reason,'calculation':details}
   f.write(json.dumps(result,ensure_ascii=False)+'\n');f.flush();print(result['request_id'],reason or 'accepted',flush=True)
if __name__=='__main__':main()
