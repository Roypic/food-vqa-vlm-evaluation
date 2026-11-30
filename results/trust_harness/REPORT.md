# Auditable FDC harness: exploratory comparison

Original CoT + RAG vs auditable single-call record/mass selection and deterministic arithmetic. Both use the same retrieved candidates; prompts and schemas differ. All four nutrient totals must pass numeric checks. Harness rejects invalid responses or non-candidate record IDs and does not fill missing items. These controls ensure traceability and arithmetic, not correct selection, masses or nutrient provenance. The output was designed after examining these same test data.

| Model | Task | Condition | Valid / total | Energy MAE kcal | Carb MAE g | Protein MAE g | Fat MAE g |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | Original CoT + RAG | 20/20 | 171.3 | 49.0 | 8.6 | 11.7 |
| qwen2_5_vl_7b | image_nutrition | Auditable harness | 0/20 | NA | NA | NA | NA |
| qwen2_5_vl_7b | text_nutrition | Original CoT + RAG | 49/50 | 214.3 | 23.0 | 12.2 | 9.0 |
| qwen2_5_vl_7b | text_nutrition | Auditable harness | 0/50 | NA | NA | NA | NA |
| qwen3_vl_4b | image_nutrition | Original CoT + RAG | 19/20 | 233.6 | 49.7 | 7.8 | 11.7 |
| qwen3_vl_4b | image_nutrition | Auditable harness | 2/20 | 136.7 | 10.9 | 6.5 | 10.8 |
| qwen3_vl_4b | text_nutrition | Original CoT + RAG | 49/50 | 134.9 | 14.0 | 7.3 | 6.7 |
| qwen3_vl_4b | text_nutrition | Auditable harness | 16/50 | 0.2 | 0.0 | 0.0 | 0.0 |

## Paired comparison on mutually valid examples

Delta = harness absolute error minus original CoT + RAG absolute error; negative favors harness. 10,000 paired bootstrap resamples. Post-hoc exploratory results and selective abstention limit interpretation.

| Model | Task | Nutrient | n | Original MAE | Harness MAE | Delta | 95% CI |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | energy_kcal | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | image_nutrition | carb_g | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | image_nutrition | protein_g | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | image_nutrition | fat_g | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | text_nutrition | energy_kcal | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | text_nutrition | carb_g | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | text_nutrition | protein_g | 0 | NA | NA | NA | NA |
| qwen2_5_vl_7b | text_nutrition | fat_g | 0 | NA | NA | NA | NA |
| qwen3_vl_4b | image_nutrition | energy_kcal | 2 | 294.7 | 136.7 | -157.9 | [-222.0, -93.9] |
| qwen3_vl_4b | image_nutrition | carb_g | 2 | 26.6 | 10.9 | -15.6 | [-29.0, -2.3] |
| qwen3_vl_4b | image_nutrition | protein_g | 2 | 0.7 | 6.5 | 5.8 | [5.5, 6.1] |
| qwen3_vl_4b | image_nutrition | fat_g | 2 | 16.6 | 10.8 | -5.8 | [-9.2, -2.4] |
| qwen3_vl_4b | text_nutrition | energy_kcal | 16 | 148.9 | 0.2 | -148.7 | [-197.4, -103.9] |
| qwen3_vl_4b | text_nutrition | carb_g | 16 | 15.6 | 0.0 | -15.5 | [-22.3, -9.3] |
| qwen3_vl_4b | text_nutrition | protein_g | 16 | 10.7 | 0.0 | -10.6 | [-16.1, -5.8] |
| qwen3_vl_4b | text_nutrition | fat_g | 16 | 6.1 | 0.0 | -6.0 | [-9.6, -3.3] |

## Rejections by reason

```json
{
  "qwen2_5_vl_7b::image_nutrition": {
    "invalid_strict_json": 20
  },
  "qwen2_5_vl_7b::text_nutrition": {
    "invalid_strict_json": 50
  },
  "qwen3_vl_4b::image_nutrition": {
    "invalid_envelope": 18
  },
  "qwen3_vl_4b::text_nutrition": {
    "invalid_envelope": 34
  }
}
```

Per-example selections and calculations remain local. User-facing weights are not independently verified by candidate membership; image labels are provided as an oracle input.
