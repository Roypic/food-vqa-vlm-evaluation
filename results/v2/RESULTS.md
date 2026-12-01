# v2 results (free reasoning, structured decoding)

Aggregates only. Protocol: `docs/free_reasoning_protocol.md`. Energy in kcal. Delta = condition minus reference absolute energy error; negative is better; paired bootstrap 95% CI, uncorrected.

## Recognition

| Model | Task | Condition | Recall | Precision | F1 | Exact | Recall change vs baseline |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_closed | baseline | 81.8% | 76.6% | 79.1% | 50% |  |
| qwen2_5_vl_7b | image_closed | zero_cot | 77.3% | 81.0% | 79.1% | 60% | -4.5 pts [-15.6, 4.9] |
| qwen2_5_vl_7b | image_closed | cot | 75.0% | 73.3% | 74.2% | 45% | -6.8 pts [-15.9, 2.4] |
| qwen2_5_vl_7b | image_closed | oneshot_cot | 65.9% | 72.5% | 69.0% | 50% | -15.9 pts [-29.5, -2.4] |
| qwen2_5_vl_7b | image_closed | mm_cot | 70.5% | 72.1% | 71.3% | 45% | -11.4 pts [-22.4, -2.2] |
| qwen2_5_vl_7b | image_open | baseline | 36.4% | 35.6% | 36.0% | 15% |  |
| qwen2_5_vl_7b | image_open | zero_cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-9.5, 8.9] |
| qwen2_5_vl_7b | image_open | cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-9.5, 8.9] |
| qwen2_5_vl_7b | image_open | oneshot_cot | 40.9% | 40.9% | 40.9% | 25% | +4.5 pts [-4.4, 13.3] |
| qwen2_5_vl_7b | image_open | mm_cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-13.6, 11.6] |
| qwen3_vl_4b | image_closed | baseline | 84.1% | 86.0% | 85.1% | 70% |  |
| qwen3_vl_4b | image_closed | zero_cot | 84.1% | 88.1% | 86.0% | 65% | +0.0 pts [-6.4, 6.8] |
| qwen3_vl_4b | image_closed | cot | 81.8% | 83.7% | 82.8% | 60% | -2.3 pts [-9.6, 5.0] |
| qwen3_vl_4b | image_closed | oneshot_cot | 84.1% | 86.0% | 85.1% | 70% | +0.0 pts [-6.5, 6.8] |
| qwen3_vl_4b | image_closed | mm_cot | 84.1% | 84.1% | 84.1% | 70% | +0.0 pts [-6.5, 6.8] |
| qwen3_vl_4b | image_open | baseline | 40.9% | 36.7% | 38.7% | 20% |  |
| qwen3_vl_4b | image_open | zero_cot | 40.9% | 38.3% | 39.6% | 15% | +0.0 pts [-12.2, 9.3] |
| qwen3_vl_4b | image_open | cot | 40.9% | 40.9% | 40.9% | 10% | +0.0 pts [-14.3, 13.6] |
| qwen3_vl_4b | image_open | oneshot_cot | 45.5% | 45.5% | 45.5% | 25% | +4.5 pts [0.0, 10.9] |
| qwen3_vl_4b | image_open | mm_cot | 34.1% | 33.3% | 33.7% | 15% | -6.8 pts [-22.7, 9.1] |

## Nutrition, totals output

| Model | Task | Condition | Valid | Energy | Energy median / max AE (post hoc) | Carb | Protein | Fat | vs baseline | vs mean guess | Cap hits | All zero |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | baseline | 20/20 | 177.7 | 130.2 / 625 | 40.9 | 6.5 | 10.4 |  | -20.4 [-66.5, 28.0] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | zero_cot | 20/20 | 223.3 | 171.0 / 764 | 49.9 | 10.0 | 12.4 | +45.6 [0.1, 90.1] | +25.2 [-27.8, 78.5] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot | 20/20 | 468.9 | 143.5 / 5502 | 42.3 | 8.0 | 13.1 | +291.2 [-21.0, 864.1] | +270.8 [-59.3, 861.5] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | oneshot_cot | 20/20 | 250.4 | 201.5 / 907 | 53.9 | 9.8 | 15.4 | +72.7 [7.2, 138.7] | +52.3 [-26.7, 129.5] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | least_to_most | 20/20 | 189.0 | 131.2 / 704 | 40.3 | 7.5 | 10.2 | +11.3 [-89.5, 117.1] | -9.1 [-110.0, 93.0] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | mm_cot | 20/20 | 158.9 | 96.2 / 689 | 42.4 | 9.2 | 9.2 | -18.8 [-62.6, 27.0] | -39.2 [-86.3, 7.8] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | rag | 20/20 | 202.5 | 134.6 / 597 | 49.3 | 10.6 | 10.6 | +24.8 [-28.6, 80.4] | +4.4 [-66.8, 76.5] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 20/20 | 240.0 | 145.3 / 940 | 49.6 | 9.9 | 13.8 | +62.3 [-15.5, 166.5] | +41.9 [-48.7, 151.1] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | baseline | 50/50 | 156.8 | 107.0 / 684 | 21.1 | 8.1 | 8.7 |  | -20.3 [-75.4, 39.3] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | zero_cot | 50/50 | 353.4 | 148.9 / 3457 | 34.6 | 11.6 | 16.7 | +196.6 [36.9, 395.5] | +176.2 [22.8, 370.0] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot | 50/50 | 346.6 | 159.5 / 6436 | 27.2 | 12.7 | 12.2 | +189.8 [10.4, 481.3] | +169.5 [-11.1, 461.6] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | oneshot_cot | 50/50 | 288.1 | 198.0 / 1923 | 32.1 | 16.9 | 15.4 | +131.3 [30.9, 249.8] | +111.0 [8.1, 228.2] | 0 | 2 |
| qwen2_5_vl_7b | text_nutrition | least_to_most | 50/50 | 323.7 | 156.0 / 1395 | 36.2 | 9.9 | 12.4 | +166.9 [67.9, 280.6] | +146.6 [38.9, 262.6] | 0 | 4 |
| qwen2_5_vl_7b | text_nutrition | rag | 50/50 | 284.0 | 138.0 / 1855 | 29.9 | 11.7 | 16.4 | +127.2 [11.1, 261.9] | +106.9 [9.1, 225.2] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 50/50 | 111.5 | 0.3 / 5549 | 123.2 | 67.5 | 52.8 | -45.3 [-182.8, 192.1] | -65.7 [-204.8, 180.1] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | baseline | 20/20 | 171.1 | 125.6 / 625 | 39.3 | 8.3 | 12.6 |  | -27.0 [-57.2, 3.9] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | zero_cot | 20/20 | 198.8 | 136.0 / 536 | 53.6 | 13.5 | 20.2 | +27.7 [-26.0, 85.3] | +0.7 [-57.2, 59.1] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot | 20/20 | 170.8 | 87.3 / 837 | 39.9 | 7.4 | 12.7 | -0.3 [-56.2, 61.6] | -27.3 [-88.9, 37.5] | 1 | 0 |
| qwen3_vl_4b | image_nutrition | oneshot_cot | 20/20 | 167.9 | 106.0 / 817 | 40.3 | 7.0 | 10.5 | -3.2 [-48.9, 47.8] | -30.2 [-87.4, 29.1] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | least_to_most | 20/20 | 217.6 | 123.7 / 652 | 37.6 | 9.5 | 14.8 | +46.5 [-27.7, 132.6] | +19.5 [-63.3, 117.4] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | mm_cot | 20/20 | 248.6 | 175.1 / 1035 | 52.6 | 14.0 | 13.7 | +77.5 [-3.1, 197.7] | +50.5 [-37.0, 176.1] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | rag | 20/20 | 218.3 | 118.7 / 775 | 54.7 | 8.9 | 12.9 | +47.2 [-30.8, 145.3] | +20.2 [-63.7, 122.4] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot_rag | 20/20 | 220.3 | 167.1 / 572 | 48.4 | 10.0 | 10.8 | +49.2 [-18.5, 122.1] | +22.2 [-49.6, 100.4] | 1 | 1 |
| qwen3_vl_4b | text_nutrition | baseline | 50/50 | 125.3 | 103.0 / 534 | 22.7 | 7.5 | 10.2 |  | -51.9 [-94.6, -8.1] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | zero_cot | 50/50 | 119.6 | 93.0 / 336 | 39.0 | 21.4 | 9.2 | -5.6 [-48.7, 35.1] | -57.5 [-99.2, -16.0] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot | 50/50 | 111.5 | 65.2 / 708 | 19.5 | 12.0 | 11.8 | -13.7 [-63.6, 36.2] | -65.6 [-116.2, -11.9] | 2 | 0 |
| qwen3_vl_4b | text_nutrition | oneshot_cot | 50/50 | 142.9 | 110.1 / 553 | 27.6 | 8.0 | 10.3 | +17.6 [-30.0, 66.9] | -34.2 [-84.5, 20.0] | 1 | 0 |
| qwen3_vl_4b | text_nutrition | least_to_most | 50/50 | 202.5 | 108.0 / 1053 | 17.9 | 7.4 | 9.3 | +77.3 [17.6, 145.1] | +25.4 [-46.0, 108.3] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | rag | 50/50 | 182.1 | 140.0 / 485 | 22.1 | 9.4 | 12.6 | +56.8 [6.0, 106.3] | +5.0 [-37.6, 47.5] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot_rag | 50/50 | 3.9 | 0.3 / 183 | 0.0 | 0.0 | 0.0 | -121.3 [-153.5, -92.8] | -173.2 [-209.4, -138.9] | 0 | 0 |

## Nutrition, items output

| Model | Task | Condition | Valid | Energy | Energy median / max AE (post hoc) | Carb | Protein | Fat | vs baseline | vs mean guess | Cap hits | All zero |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | baseline | 20/20 | 320.1 | 253.7 / 1002 | 57.9 | 13.1 | 13.3 |  | +122.0 [40.5, 203.5] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot | 20/20 | 243.1 | 123.2 / 1976 | 48.4 | 10.6 | 10.9 | -77.1 [-239.8, 160.9] | +45.0 [-82.9, 238.8] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | rag | 20/20 | 171.7 | 94.3 / 698 | 45.2 | 5.8 | 7.8 | -148.4 [-220.6, -75.0] | -26.4 [-89.0, 36.2] | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 20/20 | 187.4 | 100.2 / 597 | 45.7 | 8.3 | 9.3 | -132.7 [-222.2, -40.6] | -10.7 [-85.8, 65.9] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | baseline | 50/50 | 214.6 | 196.0 / 730 | 28.3 | 12.7 | 14.0 |  | +37.5 [-24.9, 102.4] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot | 50/50 | 177.3 | 114.0 / 1030 | 25.9 | 10.1 | 11.2 | -37.2 [-87.7, 12.3] | +0.2 [-59.8, 62.9] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | rag | 50/50 | 117.0 | 0.4 / 2201 | 13.7 | 1.8 | 3.0 | -97.6 [-198.0, 32.4] | -60.2 [-144.7, 52.1] | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 50/50 | 0.6 | 0.3 / 10 | 0.1 | 0.0 | 0.1 | -214.0 [-267.6, -164.1] | -176.5 [-212.6, -141.8] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | baseline | 20/20 | 152.8 | 96.9 / 722 | 40.7 | 7.1 | 11.7 |  | -45.3 [-102.7, 15.0] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot | 20/20 | 179.2 | 117.9 / 701 | 45.1 | 11.2 | 13.2 | +26.5 [-23.3, 78.2] | -18.9 [-72.4, 38.4] | 10 | 0 |
| qwen3_vl_4b | image_nutrition | rag | 20/20 | 163.4 | 115.8 / 597 | 43.0 | 5.4 | 8.9 | +10.7 [-46.5, 71.7] | -34.7 [-94.2, 21.8] | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot_rag | 20/20 | 137.0 | 89.1 / 513 | 39.2 | 6.5 | 7.6 | -15.8 [-87.5, 51.0] | -61.1 [-117.1, -8.0] | 2 | 0 |
| qwen3_vl_4b | text_nutrition | baseline | 50/50 | 176.2 | 130.7 / 2401 | 29.8 | 12.7 | 10.7 |  | -0.9 [-85.9, 119.5] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot | 50/50 | 156.3 | 132.2 / 560 | 25.9 | 8.7 | 10.2 | -19.8 [-137.7, 58.4] | -20.8 [-61.4, 19.6] | 33 | 0 |
| qwen3_vl_4b | text_nutrition | rag | 50/50 | 7.2 | 0.3 / 100 | 1.6 | 0.5 | 0.5 | -169.0 [-278.7, -99.6] | -170.0 [-206.9, -134.4] | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot_rag | 50/50 | 1.2 | 0.3 / 43 | 0.1 | 0.3 | 2.2 | -175.0 [-285.3, -106.4] | -176.0 [-212.4, -141.0] | 0 | 0 |

## Retrieval x CoT (energy)

| Model | Task | Output | n | CoT without RAG | CoT with RAG | RAG without CoT | RAG with CoT | Interaction |
|---|---|---|---:|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | totals | 20 | +291.2 [-21.0, 864.1] | +37.4 [-27.7, 126.7] | +24.8 [-28.6, 80.4] | -228.9 [-821.7, 114.9] | -253.8 [-844.1, 84.3] |
| qwen2_5_vl_7b | image_nutrition | items | 20 | -77.1 [-239.8, 160.9] | +15.7 [-48.0, 87.1] | -148.4 [-220.6, -75.0] | -55.6 [-286.3, 100.5] | +92.8 [-157.4, 269.4] |
| qwen2_5_vl_7b | text_nutrition | totals | 50 | +189.8 [10.4, 481.3] | -172.5 [-380.3, 114.3] | +127.2 [11.1, 261.9] | -235.2 [-579.7, 96.8] | -362.4 [-732.2, 8.5] |
| qwen2_5_vl_7b | text_nutrition | items | 50 | -37.2 [-87.7, 12.3] | -116.4 [-238.2, -29.0] | -97.6 [-198.0, 32.4] | -176.8 [-236.8, -126.0] | -79.1 [-215.9, 31.9] |
| qwen3_vl_4b | image_nutrition | totals | 20 | -0.3 [-56.2, 61.6] | +2.0 [-59.5, 59.0] | +47.2 [-30.8, 145.3] | +49.5 [-29.9, 134.9] | +2.3 [-97.6, 86.8] |
| qwen3_vl_4b | image_nutrition | items | 20 | +26.5 [-23.3, 78.2] | -26.5 [-59.7, 5.2] | +10.7 [-46.5, 71.7] | -42.3 [-108.4, 19.3] | -52.9 [-105.3, -7.0] |
| qwen3_vl_4b | text_nutrition | totals | 50 | -13.7 [-63.6, 36.2] | -178.2 [-219.4, -138.7] | +56.8 [6.0, 106.3] | -107.6 [-144.8, -74.1] | -164.4 [-229.0, -98.7] |
| qwen3_vl_4b | text_nutrition | items | 50 | -19.8 [-137.7, 58.4] | -6.0 [-13.4, 0.0] | -169.0 [-278.7, -99.6] | -155.2 [-193.7, -120.0] | +13.8 [-64.2, 132.8] |

## Item-level consistency (descriptive; a mismatch does not identify its cause)

| Model | Task | Condition | Cited ID in candidates | Values equal cited record | Item = weight x stated per 100 g | Totals = sum of items | Fully consistent answers |
|---|---|---|---:|---:|---:|---:|---:|
| qwen2_5_vl_7b | image_nutrition | baseline | n/a | n/a | 6/43 | 16/20 | 4/20 |
| qwen2_5_vl_7b | image_nutrition | cot | n/a | n/a | 42/44 | 20/20 | 19/20 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 44/44 | 44/44 | 41/44 | 18/20 | 16/20 |
| qwen2_5_vl_7b | image_nutrition | rag | 45/45 | 45/45 | 43/45 | 16/20 | 15/20 |
| qwen2_5_vl_7b | text_nutrition | baseline | n/a | n/a | 128/131 | 33/50 | 31/50 |
| qwen2_5_vl_7b | text_nutrition | cot | n/a | n/a | 125/128 | 49/50 | 48/50 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 123/123 | 123/123 | 121/123 | 49/50 | 47/50 |
| qwen2_5_vl_7b | text_nutrition | rag | 139/139 | 139/139 | 128/139 | 29/50 | 24/50 |
| qwen3_vl_4b | image_nutrition | baseline | n/a | n/a | 44/44 | 19/20 | 19/20 |
| qwen3_vl_4b | image_nutrition | cot | n/a | n/a | 32/32 | 19/20 | 19/20 |
| qwen3_vl_4b | image_nutrition | cot_rag | 46/46 | 46/46 | 46/46 | 19/20 | 19/20 |
| qwen3_vl_4b | image_nutrition | rag | 44/44 | 44/44 | 44/44 | 19/20 | 19/20 |
| qwen3_vl_4b | text_nutrition | baseline | n/a | n/a | 113/115 | 47/50 | 45/50 |
| qwen3_vl_4b | text_nutrition | cot | n/a | n/a | 83/85 | 50/50 | 48/50 |
| qwen3_vl_4b | text_nutrition | cot_rag | 139/139 | 139/139 | 138/139 | 41/50 | 40/50 |
| qwen3_vl_4b | text_nutrition | rag | 119/119 | 119/119 | 116/119 | 45/50 | 42/50 |
