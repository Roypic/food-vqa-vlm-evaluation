# Literature-inspired CoT extension

Exploratory follow-up to the original off-the-shelf VLM evaluation, after the dataset and previous results were inspected. No fine-tuning, no use of evaluation targets as demonstrations, and no RAG in the new conditions. Frozen Qwen2.5-VL-7B and Qwen3-VL-4B checkpoints, native preprocessing, greedy decoding, and the original tasks and data splits are retained.

- Generic zero-shot CoT: existing experiment inspired by Kojima et al. (2022).
- Structured CoT: existing task-specific prompt directing intermediate food, portion and nutrition reasoning.
- Least-to-most: existing two-call nutrition adaptation inspired by Zhou et al. (2022); it is not a full reproduction.
- Few-shot CoT: one synthetic worked demonstration, with explicit rationale and answer, adapted from Wei et al. (2022). Image tasks use a text description in the demonstration, not a demonstration image. The fixed illustrative numeric example may anchor outputs, and comparisons vary both the example and instruction. This one-shot condition is exploratory and is not a strict reproduction of the original experiments.
- Multimodal CoT: a training-free two-call adaptation inspired by Zhang et al. (2024): image and task to visual rationale, then image, task and rationale to final answer. Stage-one output is retained unfiltered, including failures. It is not the trained architecture in the original paper. It applies only to image tasks, not text-only questions.

New conditions use the original numeric output schema; a prior schema-sensitivity audit shows serious output anchoring. Report valid output rates, raw-format concerns, paired comparisons on common valid inputs and bootstrap intervals; do not infer isolated causal effects or statistical significance from unpaired MAE. All 20 images and 50 questions are used where applicable. Results are exploratory; no independent held-out replication is implied. Raw meal images, evaluation data and per-example results stay local.

References: https://arxiv.org/abs/2205.11916 ; https://arxiv.org/abs/2201.11903 ; https://arxiv.org/abs/2205.10625 ; https://openreview.net/forum?id=y1pPWFVfvR .
