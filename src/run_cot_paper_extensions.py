#!/usr/bin/env python3
"""Few-shot CoT and two-stage multimodal rationale prompting on frozen requests."""
import argparse, json
from pathlib import Path
from run_assignment_vlm import generate_one
from run_vlm_hf import extract_json_object, load_qwen

DEMOS = {
 'image_open': 'Illustrative worked example (text description, not a test image): A plate contains a pear and a boiled egg. Reasoning: identify each distinct visible food; do not infer unseen ingredients. Answer: pear; boiled egg.',
 'image_closed': 'Illustrative worked example (text description, not a test image): The visible plate has a pear and a boiled egg; candidates are pear, egg, bread. Reasoning: pear and egg are visible; bread is not. Answer: pear; egg.',
 'image_nutrition': 'Illustrative worked example (text description, not a test image): A supplied label is cooked rice and a hypothetical visible portion is 150 g. Assume 130 kcal, 28 g carbohydrate, 3 g protein and 0.3 g fat per 100 g. Reasoning: multiply each density by 150/100; totals are 195 kcal, 42 g carbohydrate, 4.5 g protein and 0.45 g fat. The density and portion are illustrative, not facts about the test meal.',
 'text_nutrition': 'Illustrative worked example: A hypothetical 150 g cooked rice portion has 130 kcal, 28 g carbohydrate, 3 g protein and 0.3 g fat per 100 g. Reasoning: multiply each density by 150/100. Answer: 195 kcal, 42 g carbohydrate, 4.5 g protein and 0.45 g fat. These densities are given only for this example.'}

def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',type=Path,required=True); p.add_argument('--output',type=Path,required=True); p.add_argument('--model',required=True); p.add_argument('--model-id',required=True); p.add_argument('--method',choices=['fewshot_cot','multimodal_cot'],required=True); a=p.parse_args()
 rows=[json.loads(s) for s in a.input.read_text().splitlines() if s.strip()]
 if not rows or a.output.exists(): raise ValueError('empty input or output exists')
 torch,model,processor=load_qwen(a.model,max_pixels=1280*28*28)
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('x') as out:
  for row in rows:
   task=row['task']; stage1=None
   if a.method=='fewshot_cot':
    prompt=DEMOS[task]+'\n\nNow solve the following distinct task. The example is not the answer to this task.\n'+row['prompt']+'\nThink step by step and put a brief reasoning summary in reasoning_summary.'
    prompt=prompt.replace('Set reasoning_summary to null and answer directly.', 'Provide a brief reasoning summary.').replace("Answer directly from the model's existing knowledge. Set reasoning_summary to null and fdc_ids_used to [].", 'Use existing knowledge; set fdc_ids_used to []. Provide a brief reasoning summary.')
   else:
    if not row.get('image'): raise ValueError('multimodal condition requires an image')
    intro=row['prompt'].split('\nReturn one JSON object only',1)[0]
    stage1=generate_one(torch,model,processor,{**row,'prompt':intro+'\nDescribe the visual evidence and give a concise step-by-step rationale for solving the task. Distinguish visible evidence from uncertain assumptions. Do not provide a final JSON answer.'},512)
    prompt=row['prompt']+'\n\nA preliminary visual rationale follows; it may contain mistakes. Re-examine the image and task, then provide the requested final JSON.\n'+stage1
   raw=generate_one(torch,model,processor,{**row,'prompt':prompt},1024); parsed=extract_json_object(raw)
   result={'request_id':row['request_id'].replace(':baseline:',f':{a.method}:'),'task':task,'prompt_condition':a.method,'example_id':row['example_id'],'model_id':a.model_id,'checkpoint':a.model,'stage1_raw':stage1,'parsed':parsed,'parse_valid':parsed is not None,'raw_response':raw}
   out.write(json.dumps(result,ensure_ascii=False)+'\n'); out.flush(); print(result['request_id'], 'valid_json',parsed is not None,flush=True)
if __name__=='__main__': main()
