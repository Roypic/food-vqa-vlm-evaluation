# Auditable harness: post-hoc rescoring

`REPORT.md` uses the strict parser. Its 122 rejections were wrapper mismatches: a JSON code fence around a list (Qwen2.5, 70) or a bare list (Qwen3, 52). `src/rescore_auditable_harness.py` accepts both and keeps every other check. The eight answers still rejected cite a record outside the retrieved candidates.

Energy MAE in kcal; deltas are paired on mutually valid answers (harness minus reference), bootstrap 95% CI, 10,000 resamples. "Mean guess" is the mean target of the other examples (leave-one-out); it uses test targets and is a reference, not a method.

| Model, task | Strict valid | Rescored valid | MAE | vs baseline | vs CoT + RAG | vs mean guess |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5, image | 0/20 | 19/20 | 138.9 | -38.5 [-99.0, 13.0] | -34.5 [-76.5, 4.7] | -67.7 [-127.6, -10.4] |
| Qwen3, image | 2/20 | 19/20 | 143.8 | -11.5 [-55.7, 28.2] | -87.7 [-144.6, -34.2] | -62.9 [-112.8, -14.2] |
| Qwen2.5, text | 0/50 | 47/50 | 0.3 | -213.4 [-264.3, -167.5] | -219.8 [-299.2, -154.8] | -184.7 [-222.4, -149.2] |
| Qwen3, text | 16/50 | 47/50 | 0.3 | -176.6 [-221.0, -136.4] | -134.0 [-163.0, -105.8] | -184.7 [-222.4, -149.2] |

The text questions state grams and FDC-style names, and near-exact agreement suggests the targets use the same FDC values. The text result shows lookup and arithmetic, not nutrition estimation. Images: no significant gain over the baseline is shown. The parsing rule was chosen after seeing the outputs; confirm on new samples.
