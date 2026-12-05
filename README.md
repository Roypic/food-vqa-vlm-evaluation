# Food VQA: zero-shot evaluation of small vision-language models for food recognition and nutrition estimation

Course project, *Data Driven Diabetes Management* (University of Bern, 2026).

We evaluate five off-the-shelf vision-language models (VLMs) below 70B parameters on four tasks: open-ended and closed-set food recognition from meal photographs, nutrient estimation from photographs with the correct food names supplied, and nutrient estimation from free-text meal descriptions. We test whether chain-of-thought prompting (CoT), retrieval of USDA FoodData Central (FDC) records (RAG), or both reduce the error compared with a direct answer.

**No model is trained or fine-tuned.** The study is a frozen-model evaluation, so the repository contains no training code. The data preparation step is the request builder (`src/build_v2_requests.py`), which also performs retrieval.

## Results at a glance (v2 protocol)

Energy mean absolute error (kcal), totals output, 50 text questions. The last two columns show the median error with CoT + RAG and the paired change of CoT + RAG against the baseline (bootstrap 95% CI). 5 models, 4,950 answers, all valid JSON.

| Text (50 questions) | Baseline | CoT | RAG only | CoT + RAG | Median, CoT + RAG | CoT + RAG vs baseline |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3-VL-4B | 125.3 | 111.5 | 182.1 | 3.9 | 0.3 | -121.3 [-153.5, -92.8] |
| Qwen2.5-VL-7B | 156.8 | 346.6 | 284.0 | 111.5 | 0.3 | -45.3 [-182.8, 192.1] |
| InternVL3.5-4B | 170.9 | 189.7 | 177.1 | 378.8 | 0.3 | +207.9 [-238.1, 996.7] |
| Phi-4-multimodal | 317.7 | 194.9 | 192.6 | 23.2 | 0.3 | -294.5 [-406.9, -191.0] |
| SmolVLM2-2.2B | 559.6 | 9,452 | 309.0 | 3,420 | 304.5 | +2,860.7 [108.7, 6,667.5] |

- **Text.** With CoT + RAG the median error is 0.3 kcal in four of five models. The text targets equal the top retrieved FDC record times the stated grams (within 0.5 kcal for all 50 questions, `src/check_text_targets.py`), so this measures lookup and arithmetic. The means of Qwen2.5 and InternVL3.5 are driven by one unit error each.
- **Images.** With the totals output, no prompt condition is significantly better than the baseline for any model. The portion weight is the main difficulty.
- **Recognition.** The label list (closed set) raises item recall strongly; none of 40 CoT comparisons improves recall significantly, and 8 are worse.

All tables: [`results/v2/RESULTS.md`](results/v2/RESULTS.md). Protocol: [`docs/free_reasoning_protocol.md`](docs/free_reasoning_protocol.md).

## Repository layout

| Path | Contents |
|---|---|
| `src/build_v2_requests.py` | Builds the 990 frozen v2 requests per model from the course data: tasks, prompt conditions, retrieval of FDC records (data preparation). |
| `src/run_v2_vllm.py` | Inference with vLLM: free reasoning, then grammar-constrained JSON answer (XGrammar). |
| `src/score_v2.py` | Scoring: recognition recall/precision, nutrient errors, paired bootstrap intervals, item-level checks. Writes `metrics.json` and `RESULTS.md`. |
| `src/check_text_targets.py` | Checks that the text targets equal the top FDC record times the stated grams. |
| `analysis/` | Report tables and figures (`report_tables.py`, `report_figures.py`), Meal13 sensitivity analysis, check of the numbers quoted in the report. |
| `slurm/run_v2.sbatch` | Slurm array job that runs all five models. |
| `results/v2/` | Aggregate results: `metrics.json`, `RESULTS.md`, `meal13_sensitivity.csv`. |
| `docs/` | Protocols of v2 and of the earlier experiments; `docs/v1_readme.md` is the archived README of the first protocol. |
| Other files in `src/`, `slurm/`, `results/` | First-protocol (v1) experiments and follow-up analyses, documented in `docs/v1_readme.md`. |

## Reproducing the results

### 1. Environment

Python 3.12, one GPU with 24 GB (we used one RTX 4090, bf16).

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-v2.txt          # inference: vLLM 0.12.0, XGrammar 0.1.27
pip install -r requirements-analysis.txt    # scoring, tables, figures
```

Models (Hugging Face): `Qwen/Qwen2.5-VL-7B-Instruct` (revision `cc594898`), `Qwen/Qwen3-VL-4B-Instruct` (`ebb281ec`), `OpenGVLab/InternVL3_5-4B` (`481f6e32`), `HuggingFaceTB/SmolVLM2-2.2B-Instruct` (`be92141c`), `microsoft/Phi-4-multimodal-instruct` (local copy downloaded on 4 November 2026).

### 2. Data

The course data are not redistributed. Place them under `data/raw/` as described in [`DATA.md`](DATA.md): `Images GT.xlsx`, `Questions 50.xlsx`, `FDC_USDA_subset.csv` and the folder `Meal Images/`.

### 3. Build the requests

```bash
python src/build_v2_requests.py --data-root data/raw --out results/requests/v2_requests.jsonl
```

This gives 990 requests per model: 100 open and 100 closed recognition, 240 image nutrition and 550 text nutrition requests. The requests contain absolute image paths, so the SHA-256 matches our frozen file only when the same data path is used. The content is otherwise identical.

### 4. Inference

One model at a time:

```bash
python src/run_v2_vllm.py --input results/requests/v2_requests.jsonl \
    --output results/predictions/v2/qwen3_vl_4b.jsonl \
    --model PATH/TO/Qwen3-VL-4B-Instruct --model-id qwen3_vl_4b          # add --family internvl|smolvlm|phi4 for the other families
```

Or all five models on a Slurm cluster:

```bash
sbatch --export=ALL,MODEL_DIR=/path/to/models slurm/run_v2.sbatch
```

Decoding is greedy, with up to 2,048 reasoning tokens before the constrained answer.

### 5. Scoring

```bash
python src/score_v2.py --data-root data/raw --predictions results/predictions/v2 \
    --requests results/requests/v2_requests.jsonl --out results/v2
```

With our predictions this reproduces `results/v2/metrics.json` and `results/v2/RESULTS.md` byte for byte.

### 6. Report tables and figures

```bash
python analysis/report_tables.py                     # -> outputs/report/tab/*.tex  (from results/v2/metrics.json)
python analysis/meal13_sensitivity.py                # -> results/v2/meal13_sensitivity.csv
python analysis/report_figures.py                    # -> outputs/report/fig/      (needs data/raw and the predictions)
python analysis/verify_report_claims.py              # prints the per-answer numbers quoted in the text
```

`FOODVQA_DATA` and `FOODVQA_PRED` override the default data and prediction folders.

| Report element | Produced by |
|---|---|
| Table 1 (recognition), Table 2 (energy MAE) | `analysis/report_tables.py` → `t1_recognition.tex`, `t2_energy.tex` |
| Figure 2a (paired change vs baseline) | `analysis/report_figures.py` → `forest_energy.pdf` |
| Figure 2b (portion-weight error) | `analysis/report_figures.py` → `weight_error.pdf` |
| Tables A1–A5 (full recognition, totals, items, item-level checks, factorial) | `analysis/report_tables.py` → `t3`–`t7` |
| Table A6 (Meal13 correction) | `analysis/meal13_sensitivity.py`, then `analysis/report_tables.py` → `t8_meal13.tex` |
| Figure 1 (study workflow) | Drawn in LaTeX as part of the report source |

## Data availability

The meal photographs, the workbook, the 50 questions, the FDC subset and the per-example model answers are course material and are not part of this repository. All aggregate results are in `results/`.

## Earlier experiments

The first protocol (v1) asked for JSON only, limited reasoning to 80 words and placed the reasoning after the totals, so the reasoning could not inform the prediction. It also contained numerical examples that the Qwen models copied. Its results and follow-up analyses are kept in [`docs/v1_readme.md`](docs/v1_readme.md) and should not be used to judge whether CoT helps. The v2 protocol was designed after the v1 results were known, on the same examples, so it is a corrected rerun rather than an independent confirmation.
