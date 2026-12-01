# Free reasoning + structured decoding protocol (v2)

Written 2026-12-01, before any v2 generation. It follows reviewer feedback on the earlier runs, whose results on these 20 meals and 50 questions were already known. v2 is therefore a corrected rerun, not an independent confirmation.

## What changes from v1
- CoT reasoning is generated freely **before** the answer, in plain text, with no word limit (2,048-token cap; hitting the cap is recorded).
- The final JSON is produced by grammar-constrained decoding. The grammar never restricts the reasoning. It allows non-negative numbers (up to 5 integer digits, up to 2 decimals).
- No numerical example appears in any instruction, schema or demonstration. Gram amounts in questions and FDC values in retrieved records are task inputs and stay.
- The baseline answers directly under the same output contract.
- One generation per condition, greedy. All v2 conditions use one inference stack (vLLM + xgrammar), so v2 numbers are compared with v2 only.

## Conditions
Models: Qwen2.5-VL-7B-Instruct and Qwen3-VL-4B-Instruct, frozen.

- Recognition (open, closed): baseline, zero-shot CoT, structured CoT, one-shot CoT, multimodal CoT. Closed-set labels are requested by instruction; the grammar does not restrict them to the list.
- Nutrition, **totals** output (four totals only): baseline, zero-shot CoT, structured CoT, one-shot CoT, least-to-most, multimodal CoT (image only), RAG only, CoT + RAG.
- Nutrition, **items** output (per item: food, weight, FDC ID or null, values per 100 g, item nutrients; then totals): baseline, structured CoT, RAG only, CoT + RAG. One schema for all four. Generating item fields before totals is itself an intermediate computation, so the items baseline is not a no-intermediate-steps control.

One-shot CoT demonstrates the method in words and symbols without numbers; it is an adaptation. Multimodal CoT is a training-free two-call adaptation: free rationale, then direct answer given image and rationale. Least-to-most uses three turns: portions, item nutrients, totals. Image nutrition always receives the correct labels. Retrieval is the v1 deterministic lexical retrieval (up to 3 candidates per food); the RAG text is identical with and without CoT.

## Analysis fixed in advance
- Primary: energy MAE, totals output; paired change vs baseline, example bootstrap 95% CI (10,000 resamples, seed 20261201). Other nutrients and the items output are secondary.
- Retrieval x CoT 2x2 (baseline, structured CoT, RAG, CoT + RAG): effect of CoT without and with RAG, effect of RAG without and with CoT, and the interaction, paired.
- No correction for multiple comparisons; the number of comparisons is stated.
- Reference: leave-one-out mean of the targets (uses test targets; not a method).
- Diagnostics: cap hits, all-zero totals, share of the most frequent totals vector, invalid outputs. Invalid outputs reduce coverage and are never repaired.
- Items output, RAG conditions: classify separately (a) cited ID among the candidates, (b) stated per-100-g values equal the cited record, (c) item value = weight x stated per-100-g, (d) totals = sum of items. Tolerance: the larger of 2% and 2 kcal (1 g for macronutrients). Agreement is descriptive; a mismatch does not identify its cause.
- Code-computed totals (hybrid system) are a separate exploration and are not mixed into these tables.

## Addendum (2026-12-01, after the Qwen v2 results)
The same frozen requests were run on InternVL3.5-4B, Phi-4-multimodal and SmolVLM2-2.2B with their own chat templates and image preprocessing (Phi-4 uses its vision adapter for image tasks). Added post hoc: median absolute error and a count of answers with almost no reasoning.
