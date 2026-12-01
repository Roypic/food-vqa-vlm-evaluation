#!/usr/bin/env python3
"""Free reasoning followed by grammar-constrained final answer (vLLM + xgrammar, greedy)."""
import argparse, json
from pathlib import Path
STOP = 'Final answer:'
NUM = 'num ::= ("0" | [1-9] [0-9]{0,4}) ("." [0-9] [0-9]?)?\n'
STR = 'str ::= "\\"" [^"\\\\\\n\\r\\t]{1,80} "\\""\n'
FOUR = '"{\\"energy_kcal\\": " num ", \\"carb_g\\": " num ", \\"protein_g\\": " num ", \\"fat_g\\": " num "}"'
G = {
 'labels': 'root ::= "{\\"food_labels\\": [" (str (", " str){0,11})? "]}"\n' + STR,
 'totals': 'root ::= ' + FOUR + '\n' + NUM,
 'items': 'root ::= "{\\"items\\": [" item (", " item){0,9} "], \\"totals\\": " four "}"\nitem ::= "{\\"food\\": " str ", \\"weight_g\\": " num ", \\"fdc_id\\": " fid ", \\"per_100g\\": " four ", \\"item\\": " four "}"\nfid ::= "null" | [1-9] [0-9]{2,7}\nfour ::= ' + FOUR + '\n' + NUM + STR,
}

def main():
    p = argparse.ArgumentParser(); p.add_argument('--input', type=Path, required=True); p.add_argument('--output', type=Path, required=True); p.add_argument('--model', required=True); p.add_argument('--model-id', required=True)
    p.add_argument('--limit-examples', type=int); p.add_argument('--max-reasoning', type=int, default=2048); p.add_argument('--gpu-mem', type=float, default=0.88); p.add_argument('--family', choices=['qwen', 'internvl', 'smolvlm', 'phi4'], default='qwen'); a = p.parse_args()
    from PIL import Image
    from transformers import AutoProcessor, AutoTokenizer
    from vllm import LLM, SamplingParams
    from vllm.sampling_params import StructuredOutputsParams
    rows = [json.loads(l) for l in a.input.read_text().splitlines() if l.strip()]
    if a.limit_examples: 
        keep = {f'Meal{i:02d}' for i in range(a.limit_examples)} | {f'Q{i+1:02d}' for i in range(a.limit_examples)}; rows = [r for r in rows if r['example_id'] in keep]
    if not rows or a.output.exists(): raise ValueError('empty input or output exists')
    a.output.parent.mkdir(parents=True, exist_ok=True)
    qwen = a.family == 'qwen'; extra = {}
    proc = AutoProcessor.from_pretrained(a.model) if a.family in ('qwen', 'smolvlm') else AutoTokenizer.from_pretrained(a.model, trust_remote_code=True)
    if qwen: extra['mm_processor_kwargs'] = {'min_pixels': 256*28*28, 'max_pixels': 1280*28*28}
    if a.family == 'phi4': extra.update(enable_lora=True, max_lora_rank=320)
    if not qwen: extra['trust_remote_code'] = True
    llm = LLM(model=a.model, max_model_len=8192 if a.family == 'smolvlm' else 12288, gpu_memory_utilization=a.gpu_mem, limit_mm_per_prompt={'image': 1, **({'video': 0} if qwen else {})}, seed=0, max_num_seqs=32 if a.family != 'phi4' else 8, enforce_eager=True, **extra)
    lora = None
    if a.family == 'phi4':
        from vllm.lora.request import LoRARequest
        lora = LoRARequest('vision', 1, str(Path(a.model) / 'vision-lora'))
    cache = {}
    def img(x):
        if x not in cache: cache[x] = Image.open(x).convert('RGB')
        return cache[x]
    def render(r, turns):   # turns: alternating user/assistant texts
        if a.family in ('internvl', 'phi4'):
            tag = '<image>\n' if a.family == 'internvl' else '<|image_1|>'
            return proc.apply_chat_template([{'role': 'user' if i % 2 == 0 else 'assistant', 'content': (tag if r['image'] and i == 0 else '') + t} for i, t in enumerate(turns)], tokenize=False, add_generation_prompt=True)
        msgs = []
        for i, t in enumerate(turns):
            if i % 2 == 0: msgs.append({'role': 'user', 'content': ([{'type': 'image'}] if r['image'] and i == 0 else []) + [{'type': 'text', 'text': t}]})
            else: msgs.append({'role': 'assistant', 'content': [{'type': 'text', 'text': t}]})
        return proc.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    def gen(items, sp):
        out = llm.generate([{'prompt': t, **({'multi_modal_data': {'image': img(r['image'])}} if r['image'] else {})} for r, t in items], sp, **({'lora_request': [lora if r['image'] else None for r, _ in items]} if lora else {}))
        return [(o.outputs[0].text, 'final_marker' if o.outputs[0].stop_reason == STOP else o.outputs[0].finish_reason) for o in out]
    free = SamplingParams(temperature=0, max_tokens=a.max_reasoning, stop=[STOP])
    plain = SamplingParams(temperature=0, max_tokens=a.max_reasoning)
    S = {r['request_id']: {'reasoning': None, 'finish': None, 'stages': []} for r in rows}; final = {}
    for r in rows:
        if r['mode'] == 'direct': final[r['request_id']] = render(r, r['prompts'])
    cot = [r for r in rows if r['mode'] == 'cot']; ps = [render(r, r['prompts']) for r in cot]
    for r, pr, (t, f) in zip(cot, ps, gen(list(zip(cot, ps)), free)):
        S[r['request_id']].update(reasoning=t, finish=f); final[r['request_id']] = pr + t.rstrip() + '\n\n' + STOP + '\n'
    mm = [r for r in rows if r['mode'] == 'mm']
    if mm:
        for r, (t, f) in zip(mm, gen([(r, render(r, r['prompts'][:1])) for r in mm], plain)):
            S[r['request_id']].update(reasoning=t, finish=f); final[r['request_id']] = render(r, [r['prompts'][1].replace('{STAGE1}', t)])
    ltm = [r for r in rows if r['mode'] == 'ltm']
    if ltm:
        turns = {r['request_id']: [r['prompts'][0]] for r in ltm}
        for k in (1, 2):
            for r, (t, f) in zip(ltm, gen([(r, render(r, turns[r['request_id']])) for r in ltm], plain)):
                s = S[r['request_id']]; s['stages'].append(t); s['reasoning'] = '\n---\n'.join(s['stages']); s['finish'] = 'length' if 'length' in (f, s['finish']) else f
                turns[r['request_id']] += [t, r['prompts'][k]]
        for r in ltm: final[r['request_id']] = render(r, turns[r['request_id']])
    ans = {}
    for level, g in G.items():
        sub = [r for r in rows if r['level'] == level]
        if not sub: continue
        sp = SamplingParams(temperature=0, max_tokens={'labels': 400, 'totals': 120, 'items': 2048}[level], structured_outputs=StructuredOutputsParams(grammar=g))
        for r, x in zip(sub, gen([(r, final[r['request_id']]) for r in sub], sp)): ans[r['request_id']] = x
    with a.output.open('x') as h:
        for r in rows:
            t, f = ans[r['request_id']]; s = S[r['request_id']]
            try: o = json.loads(t)
            except ValueError: o = None
            parsed = o if o is None or r['level'] != 'totals' else {'totals': o}
            h.write(json.dumps({**{k: r[k] for k in ('request_id', 'task', 'level', 'prompt_condition', 'mode', 'example_id')}, 'model_id': a.model_id, 'reasoning': s['reasoning'], 'reasoning_finish': s['finish'], 'raw_final': t, 'final_finish': f, 'parsed': parsed, 'parse_valid': parsed is not None}, ensure_ascii=False) + '\n')
    print('done', len(rows), 'valid', sum(json.loads(l)['parse_valid'] for l in a.output.open()))
if __name__ == '__main__': main()
