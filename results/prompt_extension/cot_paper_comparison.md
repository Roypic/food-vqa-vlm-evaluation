# CoT literature-inspired prompting comparison

Two frozen off-the-shelf Qwen VLMs, greedy decoding, 20 meal images and 50 text questions; no fine-tuning. This is an exploratory follow-up selected after inspecting test results. Zero-shot and least-to-most are inspired by Kojima and Zhou. Few-shot uses one synthetic, text-described worked example, including explicit reasoning; no evaluation examples or target values are used. For image tasks its demonstration is text-only, not an image demonstration. Multimodal CoT is a training-free two-call adaptation inspired by Zhang et al.: image plus task generate a rationale; the image, task and rationale are then used to produce the answer. It does not reproduce the original trained architecture. Multimodal CoT is not applicable to text-only questions. Structured CoT is the original task-specific prompting. The few-shot treatment also changes demonstration and output reasoning instruction; two-stage methods have twice the calls. Text few-shot numbers can anchor outputs. Original schema contains numeric examples, a documented confound. Compare coverage and paired valid-sample estimates; do not infer statistical significance from differences alone.

References: [Kojima et al.](https://arxiv.org/abs/2205.11916); [Wei et al.](https://arxiv.org/abs/2201.11903); [Zhou et al.](https://arxiv.org/abs/2205.10625); [Zhang et al.](https://openreview.net/forum?id=y1pPWFVfvR).

## Recognition

| Model | Task | Condition | Valid / total | Micro recall | Precision | F1 | Exact set |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_open | baseline | 20/20 | 31.8% | 30.4% | 31.1% | 10.0% |
| qwen2_5_vl_7b | image_open | cot | 20/20 | 34.1% | 34.1% | 34.1% | 10.0% |
| qwen2_5_vl_7b | image_open | zero_cot | 20/20 | 36.4% | 36.4% | 36.4% | 10.0% |
| qwen2_5_vl_7b | image_open | fewshot_cot | 20/20 | 36.4% | 36.4% | 36.4% | 15.0% |
| qwen2_5_vl_7b | image_open | multimodal_cot | 20/20 | 31.8% | 31.8% | 31.8% | 10.0% |
| qwen2_5_vl_7b | image_closed | baseline | 20/20 | 72.7% | 71.1% | 71.9% | 45.0% |
| qwen2_5_vl_7b | image_closed | cot | 20/20 | 77.3% | 77.3% | 77.3% | 60.0% |
| qwen2_5_vl_7b | image_closed | zero_cot | 20/20 | 77.3% | 75.6% | 76.4% | 55.0% |
| qwen2_5_vl_7b | image_closed | fewshot_cot | 20/20 | 79.5% | 77.8% | 78.7% | 60.0% |
| qwen2_5_vl_7b | image_closed | multimodal_cot | 20/20 | 72.7% | 74.4% | 73.6% | 50.0% |
| qwen3_vl_4b | image_open | baseline | 20/20 | 38.6% | 37.8% | 38.2% | 15.0% |
| qwen3_vl_4b | image_open | cot | 20/20 | 43.2% | 43.2% | 43.2% | 20.0% |
| qwen3_vl_4b | image_open | zero_cot | 20/20 | 43.2% | 43.2% | 43.2% | 20.0% |
| qwen3_vl_4b | image_open | fewshot_cot | 20/20 | 45.5% | 44.4% | 44.9% | 25.0% |
| qwen3_vl_4b | image_open | multimodal_cot | 20/20 | 38.6% | 38.6% | 38.6% | 15.0% |
| qwen3_vl_4b | image_closed | baseline | 20/20 | 86.4% | 90.5% | 88.4% | 70.0% |
| qwen3_vl_4b | image_closed | cot | 20/20 | 86.4% | 88.4% | 87.4% | 70.0% |
| qwen3_vl_4b | image_closed | zero_cot | 20/20 | 86.4% | 88.4% | 87.4% | 70.0% |
| qwen3_vl_4b | image_closed | fewshot_cot | 20/20 | 84.1% | 84.1% | 84.1% | 65.0% |
| qwen3_vl_4b | image_closed | multimodal_cot | 20/20 | 84.1% | 86.0% | 85.1% | 70.0% |

## Nutrition

Energy MAE kcal; macronutrient MAE g. MAPE and confidence intervals are retained in scored/metrics.json locally. Image nutrition uses the supplied correct labels.

| Model | Task | Condition | Valid / total | Energy | Carbohydrate | Protein | Fat |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | baseline | 20/20 | 170.9 | 44.9 | 6.0 | 11.6 |
| qwen2_5_vl_7b | image_nutrition | cot | 20/20 | 163.8 | 42.5 | 6.3 | 11.7 |
| qwen2_5_vl_7b | image_nutrition | zero_cot | 20/20 | 161.6 | 44.6 | 6.5 | 11.7 |
| qwen2_5_vl_7b | image_nutrition | fewshot_cot | 20/20 | 202.6 | 45.9 | 8.8 | 14.3 |
| qwen2_5_vl_7b | image_nutrition | least_to_most | 20/20 | 157.3 | 42.9 | 8.0 | 11.0 |
| qwen2_5_vl_7b | image_nutrition | multimodal_cot | 20/20 | 236.7 | 49.4 | 8.3 | 13.2 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 20/20 | 171.3 | 49.0 | 8.6 | 11.7 |
| qwen2_5_vl_7b | text_nutrition | baseline | 50/50 | 213.8 | 28.0 | 8.6 | 10.1 |
| qwen2_5_vl_7b | text_nutrition | cot | 49/50 | 175.9 | 24.0 | 9.1 | 9.2 |
| qwen2_5_vl_7b | text_nutrition | zero_cot | 50/50 | 190.5 | 25.7 | 8.4 | 9.3 |
| qwen2_5_vl_7b | text_nutrition | fewshot_cot | 50/50 | 293.7 | 38.9 | 12.5 | 12.2 |
| qwen2_5_vl_7b | text_nutrition | least_to_most | 49/50 | 236.0 | 27.5 | 8.8 | 10.8 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 49/50 | 214.3 | 23.0 | 12.2 | 9.0 |
| qwen3_vl_4b | image_nutrition | baseline | 20/20 | 152.4 | 41.0 | 6.3 | 11.6 |
| qwen3_vl_4b | image_nutrition | cot | 20/20 | 172.6 | 41.7 | 6.2 | 11.2 |
| qwen3_vl_4b | image_nutrition | zero_cot | 20/20 | 159.5 | 40.3 | 5.6 | 11.5 |
| qwen3_vl_4b | image_nutrition | fewshot_cot | 20/20 | 181.3 | 40.6 | 6.9 | 12.2 |
| qwen3_vl_4b | image_nutrition | least_to_most | 20/20 | 169.8 | 39.3 | 7.3 | 11.9 |
| qwen3_vl_4b | image_nutrition | multimodal_cot | 20/20 | 203.5 | 38.9 | 10.3 | 12.1 |
| qwen3_vl_4b | image_nutrition | cot_rag | 19/20 | 233.6 | 49.7 | 7.8 | 11.7 |
| qwen3_vl_4b | text_nutrition | baseline | 50/50 | 172.8 | 21.5 | 7.8 | 9.9 |
| qwen3_vl_4b | text_nutrition | cot | 50/50 | 153.2 | 16.9 | 6.9 | 8.7 |
| qwen3_vl_4b | text_nutrition | zero_cot | 50/50 | 153.6 | 19.0 | 7.2 | 8.6 |
| qwen3_vl_4b | text_nutrition | fewshot_cot | 50/50 | 322.8 | 35.0 | 11.6 | 13.1 |
| qwen3_vl_4b | text_nutrition | least_to_most | 50/50 | 145.6 | 18.5 | 6.7 | 8.5 |
| qwen3_vl_4b | text_nutrition | cot_rag | 49/50 | 134.9 | 14.0 | 7.3 | 6.7 |

## Paired nutrition energy comparisons against baseline

Delta is alternative minus baseline absolute error; negative favors alternative. 95% paired bootstrap interval on mutually valid examples.

| Model | Task | Condition | Paired n | Delta kcal | 95% CI |
|---|---|---|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | zero_cot | 20 | -9.3 | [-48.6, 20.0] |
| qwen2_5_vl_7b | image_nutrition | least_to_most | 20 | -13.6 | [-61.7, 30.5] |
| qwen2_5_vl_7b | image_nutrition | fewshot_cot | 20 | 31.7 | [6.6, 58.0] |
| qwen2_5_vl_7b | image_nutrition | multimodal_cot | 20 | 65.8 | [1.4, 144.0] |
| qwen2_5_vl_7b | text_nutrition | zero_cot | 50 | -23.3 | [-56.4, 4.5] |
| qwen2_5_vl_7b | text_nutrition | least_to_most | 49 | 20.6 | [-17.8, 62.0] |
| qwen2_5_vl_7b | text_nutrition | fewshot_cot | 50 | 79.9 | [4.7, 154.3] |
| qwen3_vl_4b | image_nutrition | zero_cot | 20 | 7.1 | [-9.0, 20.5] |
| qwen3_vl_4b | image_nutrition | least_to_most | 20 | 17.4 | [-19.0, 51.1] |
| qwen3_vl_4b | image_nutrition | fewshot_cot | 20 | 28.9 | [-4.5, 70.6] |
| qwen3_vl_4b | image_nutrition | multimodal_cot | 20 | 51.0 | [13.8, 92.7] |
| qwen3_vl_4b | text_nutrition | zero_cot | 50 | -19.2 | [-43.4, 3.6] |
| qwen3_vl_4b | text_nutrition | least_to_most | 50 | -27.2 | [-61.2, 5.4] |
| qwen3_vl_4b | text_nutrition | fewshot_cot | 50 | 150.0 | [102.1, 201.3] |
