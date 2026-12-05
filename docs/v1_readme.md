# First protocol (v1) and follow-up analyses: archived README

This is the README of the first protocol (v1) as of 4 December 2026, kept for reference. The v1 chain-of-thought results should not be used to judge whether CoT helps (see the v2 section below and the main [README](../README.md)). Relative links in this file point to the repository root.

This repository evaluates off-the-shelf vision-language models below 70B on food recognition and nutrition estimation, without fine-tuning. It implements the assignment's primary experiment: two comparable VLMs, open-ended and closed-set image recognition, image nutrition estimation with correct food labels, free-text nutrition questions, and baseline/CoT/CoT + RAG prompting.

## v2: free reasoning and structured decoding (December 2026)

The v1 CoT prompts asked for JSON only, limited reasoning to 80 words, and placed `reasoning_summary` after the totals, so in the prescribed order the reasoning could not inform the prediction. v1 also contained numerical examples. v1 results below are kept as reported, but they **should not be used to judge whether CoT helps**. v2 lets the model reason freely first, constrains only the final JSON, removes numerical examples, and adds RAG-only. Protocol: [`docs/free_reasoning_protocol.md`](free_reasoning_protocol.md); all tables: [`results/v2/RESULTS.md`](../results/v2/RESULTS.md).

Energy MAE (kcal), totals output, with the median absolute error of CoT + RAG and its paired change vs baseline (bootstrap 95% CI). Five models, 4,950 answers, all valid JSON.

| Text (50 questions) | Baseline | CoT | RAG only | CoT + RAG | Median, CoT + RAG | CoT + RAG vs baseline |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-4B | 125.3 | 111.5 | 182.1 | 3.9 | 0.3 | -121.3 [-153.5, -92.8] |
| Qwen2.5-VL-7B | 156.8 | 346.6 | 284.0 | 111.5 | 0.3 | -45.3 [-182.8, 192.1] |
| InternVL3.5-4B | 170.9 | 189.7 | 177.1 | 378.8 | 0.3 | +207.9 [-238.1, 996.7] |
| Phi-4-multimodal | 317.7 | 194.9 | 192.6 | 23.2 | 0.3 | -294.5 [-406.9, -191.0] |
| SmolVLM2-2.2B | 559.6 | 9,452 | 309.0 | 3,420 | 304.5 | +2,860.7 [108.7, 6,667.5] |

- Text: with CoT + RAG the median error is 0.3 kcal for four of five models. The means of Qwen2.5 and InternVL3.5 are driven by one unit error each. The questions state grams, and the energy targets equal the top retrieved FDC record times the stated grams (within 0.5 kcal for all 50 questions, checked), so this is lookup and arithmetic rather than nutrition estimation in general. Medians were added after seeing the results.
- Images: with the totals output, no condition is significantly better than the baseline for any model.
- Of 65 comparisons with the baseline (totals output), 7 are significantly better and 18 worse (uncorrected).
- Recognition: none of 40 CoT comparisons significantly improves item recall; 8 are worse.
- Very large answers were inspected: they are unit errors by the models (for example, not dividing by 100) and the final JSON usually repeats the number in the reasoning. The grammar allows five integer digits, which shortens some six-digit SmolVLM2 answers.
- Phi-4 gives almost no reasoning on images with structured CoT and CoT + RAG (see the "No reasoning" column), so those cells do not test CoT.
- The item-level baselines of Qwen3 CoT (loops while inventing FDC IDs; 33 of 50 text and 10 of 20 image answers reach the cap), Phi-4 and InternVL3.5 (large unit errors) should not be interpreted.
- v2 uses a different inference stack and was designed after the v1 results were known, so it is a corrected rerun, not an independent confirmation. Phi-4, InternVL3.5 and SmolVLM2 were added after the Qwen v2 results, with the same requests.

```bash
python src/build_v2_requests.py --data-root data/raw --out REQUESTS.jsonl
python src/run_v2_vllm.py --input REQUESTS.jsonl --output PREDICTIONS/MODEL_ID.jsonl --model MODEL --model-id MODEL_ID   # vLLM 0.12
python src/score_v2.py --data-root data/raw --predictions PREDICTIONS --requests REQUESTS.jsonl --out results/v2
```

The v1 RAG arithmetic audit identifies inconsistencies between reported totals and cited records, not their causes (internal knowledge, a different record, rounding or arithmetic). The code-computed totals in `results/trust_harness/` are a hybrid system and a separate exploration.

## Current status

| Work package | Status | Evidence |
|---|---|---|
| Dataset audit and frozen protocol | Complete | 20 meal images, 44 food instances, 35 labels, 50 text questions |
| Qwen2.5-VL-7B evaluation | Complete | 290 generations across 10 task/prompt groups |
| Qwen3-VL-4B evaluation | Complete | 290 generations across 10 task/prompt groups |
| Primary scoring | Complete | 580 generations, 20 groups, paired valid-example checks |
| Phi-4-multimodal-5.6B extension | Complete | 290 additional generations across 10 groups; scored 10 November 2026 |
| Error analysis | Complete first pass | paired comparisons, portions, citation and arithmetic audits; [aggregate results](../results/error_analysis/) |
| Prompting extension | Complete | generic zero-shot CoT, least-to-most, numeric-example, neutral-schema and no-example controls. See the [protocol](prompt_extension_protocol.md) |
| Additional visual models | Complete | SmolVLM2 and InternVL3.5, 390 requests each. [Five-model comparison](../results/visual_models/comparison_summary.md), [SmolVLM2](../results/visual_models/smolvlm2_results.md), [InternVL](../results/visual_models/internvl35_results.md), [protocol](visual_model_extension.md) |
| Transferable volume/portion pipeline | Additional investigation | public-data training and held-out project-data testing remain separate from the required baseline |

Last updated: **23 November 2026**.

## Experiment design

| Input/task | Baseline | CoT | CoT + RAG |
|---|:---:|:---:|:---:|
| Open-ended image recognition | ✓ | ✓ | — |
| Closed-set image recognition | ✓ | ✓ | — |
| Image nutrition, correct food label supplied | ✓ | ✓ | ✓ |
| Free-text nutrition questions | ✓ | ✓ | ✓ |

RAG retrieves candidate per-100-g records from the supplied USDA FoodData Central subset. For image nutrition, the food identity is provided and the model must infer portion mass from the image. This separation tests whether retrieval helps nutrient grounding after recognition is controlled.

The primary models are `Qwen/Qwen2.5-VL-7B-Instruct` and `Qwen/Qwen3-VL-4B-Instruct`. The additional model-family comparison uses `microsoft/Phi-4-multimodal-instruct` at frozen revision `93f923e1a7727d1c4f446756212d9d3e8fcc5d81`.

## Main results

### Food recognition

Item accuracy is micro item recall. Exact-set accuracy requires the complete meal label set with no extra foods.

| Task | Prompt | Qwen2.5-VL-7B item / exact | Qwen3-VL-4B item / exact |
|---|---|---:|---:|
| Open-ended | Baseline | 31.8% / 10.0% | 38.6% / 15.0% |
| Open-ended | CoT | 34.1% / 10.0% | 43.2% / 20.0% |
| Closed-set | Baseline | 72.7% / 45.0% | **86.4% / 70.0%** |
| Closed-set | CoT | 77.3% / 60.0% | **86.4% / 70.0%** |

The category list produced the largest recognition gain. Qwen3 was stronger in all four recognition comparisons.

### Image nutrition with correct food labels

Each nutrient cell is `MAE / MAPE`; coverage is the share of responses with four valid numeric totals.

| Model | Prompt | Coverage | Energy (kcal) | Carb (g) | Protein (g) | Fat (g) |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-VL-7B | Baseline | 100% | 170.9 / 35.3% | 44.9 / 36.0% | **6.0 / 44.9%** | 11.6 / 102.5% |
| Qwen2.5-VL-7B | CoT | 100% | 163.8 / 31.3% | 42.5 / 34.4% | 6.3 / 50.2% | 11.7 / 86.9% |
| Qwen2.5-VL-7B | CoT + RAG | 100% | 171.3 / 37.0% | 49.0 / 67.6% | 8.6 / 54.4% | 11.7 / 128.2% |
| Qwen3-VL-4B | Baseline | 100% | **152.4 / 33.2%** | **41.0 / 38.5%** | 6.3 / 48.8% | 11.6 / 98.1% |
| Qwen3-VL-4B | CoT | 100% | 172.6 / 38.7% | 41.7 / 42.2% | 6.2 / 52.5% | **11.2 / 109.9%** |
| Qwen3-VL-4B | CoT + RAG | 95% | 233.6 / 51.4% | 49.7 / 54.4% | 7.8 / 44.2% | 11.7 / 88.7% |

RAG did not improve image nutrition. Portion mass errors are large, but these data do not separate them from other error sources.

### Free-text nutrition questions

| Model | Prompt | Coverage | Energy (kcal) | Carb (g) | Protein (g) | Fat (g) |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-VL-7B | Baseline | 100% | 213.8 / 41.1% | 28.0 / 46.5% | 8.6 / 64.8% | 10.1 / 95.9% |
| Qwen2.5-VL-7B | CoT | 98% | 175.9 / 39.1% | 24.0 / 40.0% | 9.1 / 77.1% | 9.2 / 97.4% |
| Qwen2.5-VL-7B | CoT + RAG | 98% | 214.3 / 43.3% | 23.0 / 39.9% | 12.2 / 57.8% | 9.0 / 74.3% |
| Qwen3-VL-4B | Baseline | 100% | 172.8 / 34.8% | 21.5 / 38.0% | 7.8 / 69.9% | 9.9 / 95.8% |
| Qwen3-VL-4B | CoT | 100% | 153.2 / 31.0% | 16.9 / 29.8% | **6.9 / 57.3%** | 8.7 / 49.9% |
| Qwen3-VL-4B | CoT + RAG | 98% | **134.9 / 26.5%** | **14.0 / 24.1%** | 7.3 / 32.8% | **6.7 / 59.8%** |

Qwen3 had lower average energy, carbohydrate and fat error with CoT + RAG than with its original baseline. These averages require caution: the baseline is highly sensitive to the numeric examples in the JSON schema, as the following post-hoc diagnostic shows.

### Critical output-schema diagnostic

The direct-answer text baseline includes example nutrient totals `(100, 10, 10, 5)` in the JSON schema. Changing only those four examples to `(321, 32, 21, 13)` led **both Qwen models to return exactly the new four values for all 50/50 questions**. This was verified against the raw responses, not just parsed output. Under the original examples, the corresponding exact-match counts were 11/50 and 12/50. In a separate prose-only schema, Qwen3 returned all four totals as zero on 50/50 direct-baseline questions, and Qwen2.5 on 37/50; these degenerate outputs still satisfy the original numeric-validity rule. These findings show sensitivity to the tested schemas; they do not establish intent or generalize to every format. Differences versus a degenerate baseline cannot be treated as clean evidence of reasoning or retrieval gains.

The completed prompt and schema-sensitivity results are in [the paired comparison](../results/prompt_extension/paired_summary.md). In the post-hoc neutral-schema control, Qwen3's text energy MAE was 158.3 kcal for baseline, 136.7 for CoT, and 113.2 for CoT + RAG, all at 100% coverage. The paired CoT + RAG difference from baseline was −45.1 kcal, with a paired bootstrap interval of [−81.3, −9.7] kcal. Qwen2.5 returned no valid nutrition totals in either neutral-schema baseline or CoT, preventing paired comparison. In the prose-only contract, the direct baselines often output zeros; their much larger error makes the RAG comparison particularly vulnerable to baseline degeneration. These results are exploratory and CoT + RAG changes both prompting and retrieval; they do not isolate the retrieval effect.

Three of 580 responses violated the numeric JSON contract. They remain invalid and reduce coverage; no result was manually repaired. See [`results/metrics.json`](../results/metrics.json) for bootstrap intervals and paired comparisons. Per-example predictions remain in the private project workspace because they contain derived labels and targets from the supplied dataset.

### Phi-4 extension

Phi-4 completed the same 290-request matrix without fine-tuning. Its closed-set baseline item accuracy was **56.8%**, with **35.0%** exact meal-set accuracy. Baseline image nutrition energy MAE was **223.7 kcal** (100% coverage); baseline text energy MAE was **193.3 kcal** (100% coverage). Its text CoT + RAG energy MAE was **238.6 kcal** (98% coverage). The CoT text condition had 90% coverage, and the open-ended CoT recognition condition had 85% valid output coverage. These coverage differences matter when comparing results. The complete extension table is in [`results/phi4_results_summary.md`](../results/phi4_results_summary.md).

The combined results contain **870 generations in 30 groups**. The primary two-model tables above are unchanged; combined paired-model comparisons in `metrics.json` include Phi-4.

## Reproduce the experiment

Use Python 3.10+ and install the lightweight data/scoring dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Install GPU dependencies only on the inference machine:

```bash
pip install -r requirements-gpu.txt
```

Phi-4 requires an independent environment with its official older
Transformers/PEFT combination:

```bash
pip install -r requirements-phi4.txt
```

Place the supplied files under `data/raw/` as described in [`DATA.md`](../DATA.md), then freeze the 290-request matrix:

```bash
python src/build_assignment_manifest.py \
  --data-root data/raw \
  --out-dir results/requests
```

Run one Qwen task/prompt group:

```bash
python src/run_assignment_vlm.py \
  --model Qwen/Qwen3-VL-4B-Instruct \
  --model-id qwen3_vl_4b \
  --input results/requests/image_closed__baseline.jsonl \
  --output results/predictions/qwen3_vl_4b/image_closed__baseline.jsonl
```

Score every model directory under `results/predictions/`:

```bash
python src/evaluate_assignment_vlm.py \
  --data-root data/raw \
  --predictions results/predictions \
  --out-dir results/scored
```

Slurm templates are in [`slurm/`](slurm/). Set the paths and cluster resource directives for your environment before submission.

## Repository layout

```text
.
├── DATA.md                         # expected private dataset layout
├── docs/assignment_aligned_protocol.md # frozen tasks, prompts, and metrics
├── results/                        # curated aggregate and per-example results
├── slurm/                          # configurable cluster templates
└── src/
    ├── build_assignment_manifest.py
    ├── run_assignment_vlm.py
    ├── run_assignment_phi4.py
    ├── evaluate_assignment_vlm.py
    └── summarize_phi4_extension.py
```

## Follow-up analyses (November 2026)

- v1 CoT variants, code in `src/run_cot_paper_extensions.py` (zero-shot, one-shot, least-to-most, multimodal adaptation): [`results/prompt_extension/cot_paper_comparison.md`](../results/prompt_extension/cot_paper_comparison.md).
- Auditable harness (the model selects FDC records and grams; code computes totals): strict report in [`REPORT.md`](../results/trust_harness/REPORT.md), post-hoc rescoring in [`RESCORED.md`](../results/trust_harness/RESCORED.md).
- Mean/median reference and paired intervals for CoT and CoT + RAG: [`results/references/`](../results/references/). The direct baselines of the Qwen and Phi-4 models are not significantly better than a leave-one-out mean guess; Qwen3 text CoT + RAG is (-44.6 kcal, 95% CI [-82.1, -6.2]).

These scripts read private per-example files and cannot run from this repository alone:

```bash
python src/constant_reference.py PER_EXAMPLE_CSV OUT_JSON
python src/paired_ci_main.py PER_EXAMPLE_CSV OUT_JSON
python src/rescore_auditable_harness.py PROJECT_ROOT OUT_JSON
python src/check_text_targets.py DATA_ROOT   # text targets = top retrieved FDC record x grams
```

## Data and scope

The supplied archive is an evaluation set and is not redistributed here. Raw images, workbooks, the FDC subset, model weights, caches, raw generations, cluster logs, and the generated slide deck are excluded. The slide deck embeds supplied meal images, so it remains a local project artifact pending confirmation of redistribution rights.

The volume/portion work is an additional study: learn transferable geometry or portion cues from public datasets, then test once on the held-out project dataset. It complements the zero-shot VLM experiment and does not replace it.

No code license has been assigned yet.

