# v2 results (free reasoning, structured decoding)

Aggregates only. Protocol: `docs/free_reasoning_protocol.md`. Energy in kcal. Delta = condition minus reference absolute energy error; negative is better; paired bootstrap 95% CI, uncorrected.

## Recognition

| Model | Task | Condition | Recall | Precision | F1 | Exact | Recall change vs baseline | No reasoning (post hoc) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| internvl35_4b | image_closed | baseline | 72.7% | 80.0% | 76.2% | 55% |  | 0 |
| internvl35_4b | image_closed | zero_cot | 68.2% | 68.2% | 68.2% | 50% | -4.5 pts [-13.0, 4.3] | 0 |
| internvl35_4b | image_closed | cot | 68.2% | 69.8% | 69.0% | 50% | -4.5 pts [-13.3, 4.2] | 0 |
| internvl35_4b | image_closed | oneshot_cot | 70.5% | 70.5% | 70.5% | 55% | -2.3 pts [-14.3, 9.3] | 0 |
| internvl35_4b | image_closed | mm_cot | 72.7% | 74.4% | 73.6% | 55% | +0.0 pts [-8.9, 8.9] | 0 |
| internvl35_4b | image_open | baseline | 29.5% | 26.5% | 28.0% | 10% |  | 0 |
| internvl35_4b | image_open | zero_cot | 22.7% | 22.2% | 22.5% | 10% | -6.8 pts [-17.5, 2.3] | 0 |
| internvl35_4b | image_open | cot | 25.0% | 24.4% | 24.7% | 10% | -4.5 pts [-16.3, 6.2] | 0 |
| internvl35_4b | image_open | oneshot_cot | 22.7% | 22.2% | 22.5% | 15% | -6.8 pts [-20.0, 4.2] | 0 |
| internvl35_4b | image_open | mm_cot | 29.5% | 27.1% | 28.3% | 15% | +0.0 pts [-11.6, 10.6] | 0 |
| phi4_multimodal_5_6b | image_closed | baseline | 65.9% | 52.7% | 58.6% | 30% |  | 0 |
| phi4_multimodal_5_6b | image_closed | zero_cot | 50.0% | 62.9% | 55.7% | 20% | -15.9 pts [-31.1, -2.1] | 0 |
| phi4_multimodal_5_6b | image_closed | cot | 70.5% | 46.3% | 55.9% | 30% | +4.5 pts [0.0, 11.4] | 20 |
| phi4_multimodal_5_6b | image_closed | oneshot_cot | 43.2% | 25.3% | 31.9% | 15% | -22.7 pts [-40.9, -6.5] | 11 |
| phi4_multimodal_5_6b | image_closed | mm_cot | 63.6% | 65.1% | 64.4% | 45% | -2.3 pts [-14.0, 9.3] | 0 |
| phi4_multimodal_5_6b | image_open | baseline | 38.6% | 26.6% | 31.5% | 15% |  | 0 |
| phi4_multimodal_5_6b | image_open | zero_cot | 34.1% | 28.8% | 31.2% | 20% | -4.5 pts [-17.5, 7.5] | 0 |
| phi4_multimodal_5_6b | image_open | cot | 38.6% | 26.6% | 31.5% | 15% | +0.0 pts [-6.4, 7.0] | 20 |
| phi4_multimodal_5_6b | image_open | oneshot_cot | 20.5% | 11.0% | 14.3% | 0% | -18.2 pts [-30.0, -7.5] | 20 |
| phi4_multimodal_5_6b | image_open | mm_cot | 31.8% | 27.5% | 29.5% | 15% | -6.8 pts [-18.6, 4.5] | 0 |
| qwen2_5_vl_7b | image_closed | baseline | 81.8% | 76.6% | 79.1% | 50% |  | 0 |
| qwen2_5_vl_7b | image_closed | zero_cot | 77.3% | 81.0% | 79.1% | 60% | -4.5 pts [-15.6, 4.9] | 0 |
| qwen2_5_vl_7b | image_closed | cot | 75.0% | 73.3% | 74.2% | 45% | -6.8 pts [-15.9, 2.4] | 0 |
| qwen2_5_vl_7b | image_closed | oneshot_cot | 65.9% | 72.5% | 69.0% | 50% | -15.9 pts [-29.5, -2.4] | 0 |
| qwen2_5_vl_7b | image_closed | mm_cot | 70.5% | 72.1% | 71.3% | 45% | -11.4 pts [-22.4, -2.2] | 0 |
| qwen2_5_vl_7b | image_open | baseline | 36.4% | 35.6% | 36.0% | 15% |  | 0 |
| qwen2_5_vl_7b | image_open | zero_cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-9.5, 8.9] | 0 |
| qwen2_5_vl_7b | image_open | cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-9.5, 8.9] | 0 |
| qwen2_5_vl_7b | image_open | oneshot_cot | 40.9% | 40.9% | 40.9% | 25% | +4.5 pts [-4.4, 13.3] | 0 |
| qwen2_5_vl_7b | image_open | mm_cot | 36.4% | 36.4% | 36.4% | 15% | +0.0 pts [-13.6, 11.6] | 0 |
| qwen3_vl_4b | image_closed | baseline | 84.1% | 86.0% | 85.1% | 70% |  | 0 |
| qwen3_vl_4b | image_closed | zero_cot | 84.1% | 88.1% | 86.0% | 65% | +0.0 pts [-6.4, 6.8] | 0 |
| qwen3_vl_4b | image_closed | cot | 81.8% | 83.7% | 82.8% | 60% | -2.3 pts [-9.6, 5.0] | 0 |
| qwen3_vl_4b | image_closed | oneshot_cot | 84.1% | 86.0% | 85.1% | 70% | +0.0 pts [-6.5, 6.8] | 0 |
| qwen3_vl_4b | image_closed | mm_cot | 84.1% | 84.1% | 84.1% | 70% | +0.0 pts [-6.5, 6.8] | 0 |
| qwen3_vl_4b | image_open | baseline | 40.9% | 36.7% | 38.7% | 20% |  | 0 |
| qwen3_vl_4b | image_open | zero_cot | 40.9% | 38.3% | 39.6% | 15% | +0.0 pts [-12.2, 9.3] | 0 |
| qwen3_vl_4b | image_open | cot | 40.9% | 40.9% | 40.9% | 10% | +0.0 pts [-14.3, 13.6] | 0 |
| qwen3_vl_4b | image_open | oneshot_cot | 45.5% | 45.5% | 45.5% | 25% | +4.5 pts [0.0, 10.9] | 0 |
| qwen3_vl_4b | image_open | mm_cot | 34.1% | 33.3% | 33.7% | 15% | -6.8 pts [-22.7, 9.1] | 0 |
| smolvlm2_2_2b | image_closed | baseline | 38.6% | 7.1% | 12.0% | 0% |  | 0 |
| smolvlm2_2_2b | image_closed | zero_cot | 34.1% | 6.9% | 11.5% | 0% | -4.5 pts [-11.4, 0.0] | 0 |
| smolvlm2_2_2b | image_closed | cot | 25.0% | 4.8% | 8.1% | 0% | -13.6 pts [-26.7, -2.2] | 0 |
| smolvlm2_2_2b | image_closed | oneshot_cot | 34.1% | 6.6% | 11.0% | 0% | -4.5 pts [-11.6, 0.0] | 0 |
| smolvlm2_2_2b | image_closed | mm_cot | 47.7% | 22.6% | 30.7% | 10% | +9.1 pts [-4.3, 24.4] | 0 |
| smolvlm2_2_2b | image_open | baseline | 34.1% | 20.3% | 25.4% | 10% |  | 0 |
| smolvlm2_2_2b | image_open | zero_cot | 31.8% | 25.9% | 28.6% | 10% | -2.3 pts [-14.3, 9.3] | 1 |
| smolvlm2_2_2b | image_open | cot | 2.3% | 2.4% | 2.3% | 0% | -31.8 pts [-47.5, -17.8] | 2 |
| smolvlm2_2_2b | image_open | oneshot_cot | 9.1% | 12.1% | 10.4% | 0% | -25.0 pts [-37.8, -13.3] | 8 |
| smolvlm2_2_2b | image_open | mm_cot | 40.9% | 36.7% | 38.7% | 15% | +6.8 pts [-9.5, 21.3] | 2 |

## Nutrition, totals output

| Model | Task | Condition | Valid | Energy | Energy median / max AE (post hoc) | Carb | Protein | Fat | vs baseline | vs mean guess | Cap hits | No reasoning (post hoc) | All zero |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| internvl35_4b | image_nutrition | baseline | 20/20 | 193.0 | 107.1 / 764 | 45.6 | 8.1 | 11.7 |  | -5.0 [-65.0, 59.8] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | zero_cot | 20/20 | 266.3 | 232.3 / 1135 | 43.5 | 9.1 | 12.4 | +73.3 [-20.9, 184.7] | +68.2 [-23.5, 200.6] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | cot | 20/20 | 234.9 | 109.9 / 2003 | 45.0 | 9.3 | 11.0 | +41.8 [-98.0, 214.3] | +36.8 [-110.9, 218.3] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | oneshot_cot | 20/20 | 189.4 | 130.3 / 624 | 49.6 | 12.0 | 10.3 | -3.7 [-71.4, 56.4] | -8.7 [-81.8, 66.8] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | least_to_most | 20/20 | 229.3 | 127.4 / 963 | 43.1 | 7.6 | 8.9 | +36.2 [-17.5, 91.3] | +31.2 [-37.0, 99.8] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | mm_cot | 20/20 | 305.2 | 173.5 / 1179 | 52.5 | 21.2 | 15.0 | +112.2 [-32.0, 272.8] | +107.1 [-48.7, 280.3] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | rag | 20/20 | 190.8 | 122.4 / 597 | 46.4 | 7.8 | 9.6 | -2.3 [-50.8, 46.6] | -7.3 [-66.7, 55.1] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | cot_rag | 20/20 | 199.7 | 128.0 / 832 | 43.4 | 8.9 | 10.1 | +6.7 [-48.0, 58.7] | +1.6 [-73.8, 76.0] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | baseline | 50/50 | 170.9 | 101.5 / 2260 | 27.4 | 7.9 | 10.2 |  | -6.2 [-77.5, 96.2] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | zero_cot | 50/50 | 190.1 | 165.5 / 1214 | 17.5 | 8.4 | 11.9 | +19.2 [-90.7, 105.4] | +13.0 [-49.4, 88.0] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | cot | 50/50 | 189.7 | 109.0 / 967 | 28.3 | 10.8 | 8.5 | +18.7 [-101.2, 120.5] | +12.5 [-62.7, 96.4] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | oneshot_cot | 50/50 | 145.8 | 102.3 / 1819 | 31.1 | 7.6 | 11.0 | -25.1 [-146.6, 86.8] | -31.4 [-101.4, 63.9] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | least_to_most | 50/50 | 179.2 | 89.0 / 1252 | 14.9 | 6.9 | 8.1 | +8.3 [-112.8, 112.1] | +2.1 [-77.9, 96.6] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | rag | 50/50 | 177.1 | 128.5 / 930 | 24.5 | 9.9 | 11.8 | +6.2 [-94.4, 84.7] | +0.0 [-46.8, 49.7] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | cot_rag | 50/50 | 378.8 | 0.3 / 18835 | 10.1 | 5.3 | 9.0 | +207.9 [-238.1, 996.7] | +201.7 [-197.7, 963.6] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | baseline | 20/20 | 190.6 | 160.5 / 764 | 42.2 | 7.2 | 11.7 |  | -7.5 [-65.9, 51.1] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | zero_cot | 20/20 | 256.3 | 244.1 / 719 | 42.9 | 10.6 | 13.8 | +65.7 [-3.5, 135.7] | +58.2 [-2.7, 122.8] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | cot | 20/20 | 199.0 | 175.7 / 774 | 42.3 | 6.4 | 11.8 | +8.4 [-26.7, 38.4] | +0.9 [-52.9, 55.5] | 0 | 19 | 0 |
| phi4_multimodal_5_6b | image_nutrition | oneshot_cot | 20/20 | 1913.4 | 170.1 / 33803 | 297.4 | 85.2 | 93.7 | +1722.8 [-6.0, 5129.0] | +1715.3 [-18.3, 5123.9] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | least_to_most | 20/20 | 220.6 | 198.8 / 719 | 52.1 | 12.3 | 14.0 | +30.0 [-41.0, 108.5] | +22.5 [-51.9, 107.4] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | mm_cot | 20/20 | 216.7 | 156.3 / 719 | 60.4 | 14.3 | 14.3 | +26.2 [-23.8, 76.3] | +18.6 [-30.6, 67.9] | 1 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | rag | 20/20 | 305.2 | 219.2 / 749 | 51.2 | 8.3 | 12.8 | +114.6 [-8.3, 250.2] | +107.1 [-2.8, 226.3] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | cot_rag | 20/20 | 262.5 | 154.9 / 683 | 56.0 | 9.4 | 15.3 | +71.9 [-49.1, 201.3] | +64.4 [-57.7, 184.1] | 0 | 18 | 0 |
| phi4_multimodal_5_6b | text_nutrition | baseline | 50/50 | 317.7 | 137.0 / 1568 | 21.4 | 7.1 | 9.9 |  | +140.6 [47.9, 240.5] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | zero_cot | 50/50 | 158.5 | 99.5 / 840 | 21.5 | 10.2 | 10.9 | -159.2 [-267.3, -63.5] | -18.7 [-78.5, 47.7] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | cot | 50/50 | 194.9 | 121.0 / 654 | 32.6 | 11.2 | 9.8 | -122.8 [-227.1, -29.2] | +17.8 [-42.2, 81.6] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | oneshot_cot | 50/50 | 203.8 | 137.8 / 953 | 27.1 | 12.8 | 10.7 | -113.9 [-212.6, -24.7] | +26.7 [-34.5, 95.0] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | least_to_most | 50/50 | 351.7 | 163.0 / 1288 | 20.6 | 15.9 | 11.8 | +34.0 [-61.9, 129.8] | +174.5 [72.4, 285.0] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | rag | 50/50 | 192.6 | 129.4 / 772 | 25.3 | 10.0 | 11.6 | -125.1 [-241.5, -16.6] | +15.4 [-38.8, 73.6] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | cot_rag | 50/50 | 23.2 | 0.3 / 571 | 0.8 | 0.6 | 4.8 | -294.5 [-406.9, -191.0] | -153.9 [-196.0, -110.4] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | baseline | 20/20 | 177.7 | 130.2 / 625 | 40.9 | 6.5 | 10.4 |  | -20.4 [-66.5, 28.0] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | zero_cot | 20/20 | 223.3 | 171.0 / 764 | 49.9 | 10.0 | 12.4 | +45.6 [0.1, 90.1] | +25.2 [-27.8, 78.5] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot | 20/20 | 468.9 | 143.5 / 5502 | 42.3 | 8.0 | 13.1 | +291.2 [-21.0, 864.1] | +270.8 [-59.3, 861.5] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | oneshot_cot | 20/20 | 250.4 | 201.5 / 907 | 53.9 | 9.8 | 15.4 | +72.7 [7.2, 138.7] | +52.3 [-26.7, 129.5] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | least_to_most | 20/20 | 189.0 | 131.2 / 704 | 40.3 | 7.5 | 10.2 | +11.3 [-89.5, 117.1] | -9.1 [-110.0, 93.0] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | mm_cot | 20/20 | 158.9 | 96.2 / 689 | 42.4 | 9.2 | 9.2 | -18.8 [-62.6, 27.0] | -39.2 [-86.3, 7.8] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | rag | 20/20 | 202.5 | 134.6 / 597 | 49.3 | 10.6 | 10.6 | +24.8 [-28.6, 80.4] | +4.4 [-66.8, 76.5] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 20/20 | 240.0 | 145.3 / 940 | 49.6 | 9.9 | 13.8 | +62.3 [-15.5, 166.5] | +41.9 [-48.7, 151.1] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | baseline | 50/50 | 156.8 | 107.0 / 684 | 21.1 | 8.1 | 8.7 |  | -20.3 [-75.4, 39.3] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | zero_cot | 50/50 | 353.4 | 148.9 / 3457 | 34.6 | 11.6 | 16.7 | +196.6 [36.9, 395.5] | +176.2 [22.8, 370.0] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot | 50/50 | 346.6 | 159.5 / 6436 | 27.2 | 12.7 | 12.2 | +189.8 [10.4, 481.3] | +169.5 [-11.1, 461.6] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | oneshot_cot | 50/50 | 288.1 | 198.0 / 1923 | 32.1 | 16.9 | 15.4 | +131.3 [30.9, 249.8] | +111.0 [8.1, 228.2] | 0 | 0 | 2 |
| qwen2_5_vl_7b | text_nutrition | least_to_most | 50/50 | 323.7 | 156.0 / 1395 | 36.2 | 9.9 | 12.4 | +166.9 [67.9, 280.6] | +146.6 [38.9, 262.6] | 0 | 0 | 4 |
| qwen2_5_vl_7b | text_nutrition | rag | 50/50 | 284.0 | 138.0 / 1855 | 29.9 | 11.7 | 16.4 | +127.2 [11.1, 261.9] | +106.9 [9.1, 225.2] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 50/50 | 111.5 | 0.3 / 5549 | 123.2 | 67.5 | 52.8 | -45.3 [-182.8, 192.1] | -65.7 [-204.8, 180.1] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | baseline | 20/20 | 171.1 | 125.6 / 625 | 39.3 | 8.3 | 12.6 |  | -27.0 [-57.2, 3.9] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | zero_cot | 20/20 | 198.8 | 136.0 / 536 | 53.6 | 13.5 | 20.2 | +27.7 [-26.0, 85.3] | +0.7 [-57.2, 59.1] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot | 20/20 | 170.8 | 87.3 / 837 | 39.9 | 7.4 | 12.7 | -0.3 [-56.2, 61.6] | -27.3 [-88.9, 37.5] | 1 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | oneshot_cot | 20/20 | 167.9 | 106.0 / 817 | 40.3 | 7.0 | 10.5 | -3.2 [-48.9, 47.8] | -30.2 [-87.4, 29.1] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | least_to_most | 20/20 | 217.6 | 123.7 / 652 | 37.6 | 9.5 | 14.8 | +46.5 [-27.7, 132.6] | +19.5 [-63.3, 117.4] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | mm_cot | 20/20 | 248.6 | 175.1 / 1035 | 52.6 | 14.0 | 13.7 | +77.5 [-3.1, 197.7] | +50.5 [-37.0, 176.1] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | rag | 20/20 | 218.3 | 118.7 / 775 | 54.7 | 8.9 | 12.9 | +47.2 [-30.8, 145.3] | +20.2 [-63.7, 122.4] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot_rag | 20/20 | 220.3 | 167.1 / 572 | 48.4 | 10.0 | 10.8 | +49.2 [-18.5, 122.1] | +22.2 [-49.6, 100.4] | 1 | 0 | 1 |
| qwen3_vl_4b | text_nutrition | baseline | 50/50 | 125.3 | 103.0 / 534 | 22.7 | 7.5 | 10.2 |  | -51.9 [-94.6, -8.1] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | zero_cot | 50/50 | 119.6 | 93.0 / 336 | 39.0 | 21.4 | 9.2 | -5.6 [-48.7, 35.1] | -57.5 [-99.2, -16.0] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot | 50/50 | 111.5 | 65.2 / 708 | 19.5 | 12.0 | 11.8 | -13.7 [-63.6, 36.2] | -65.6 [-116.2, -11.9] | 2 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | oneshot_cot | 50/50 | 142.9 | 110.1 / 553 | 27.6 | 8.0 | 10.3 | +17.6 [-30.0, 66.9] | -34.2 [-84.5, 20.0] | 1 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | least_to_most | 50/50 | 202.5 | 108.0 / 1053 | 17.9 | 7.4 | 9.3 | +77.3 [17.6, 145.1] | +25.4 [-46.0, 108.3] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | rag | 50/50 | 182.1 | 140.0 / 485 | 22.1 | 9.4 | 12.6 | +56.8 [6.0, 106.3] | +5.0 [-37.6, 47.5] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot_rag | 50/50 | 3.9 | 0.3 / 183 | 0.0 | 0.0 | 0.0 | -121.3 [-153.5, -92.8] | -173.2 [-209.4, -138.9] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | baseline | 20/20 | 213.3 | 128.7 / 884 | 47.5 | 8.1 | 15.0 |  | +15.2 [-52.2, 86.2] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | zero_cot | 20/20 | 764.7 | 584.3 / 4149 | 88.7 | 36.9 | 46.5 | +551.4 [190.8, 1035.0] | +566.6 [223.2, 1031.7] | 12 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | cot | 20/20 | 427.9 | 360.7 / 1558 | 72.6 | 44.1 | 79.2 | +214.6 [41.6, 408.5] | +229.8 [58.1, 412.0] | 14 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | oneshot_cot | 20/20 | 900.1 | 370.0 / 9899 | 87.8 | 44.7 | 48.3 | +686.9 [92.5, 1715.4] | +702.1 [132.5, 1695.7] | 8 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | least_to_most | 20/20 | 3600.1 | 505.0 / 29717 | 107.5 | 26.0 | 18.0 | +3386.8 [767.2, 7080.1] | +3402.0 [777.4, 7098.2] | 4 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | mm_cot | 20/20 | 234.1 | 142.0 / 884 | 53.4 | 16.1 | 21.0 | +20.8 [-51.7, 104.8] | +36.0 [-44.4, 122.2] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | rag | 20/20 | 227.4 | 152.1 / 653 | 50.0 | 8.8 | 9.6 | +14.1 [-58.1, 85.8] | +29.4 [-37.5, 93.4] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | cot_rag | 20/20 | 247.9 | 164.2 / 964 | 50.2 | 11.8 | 13.6 | +34.6 [-54.8, 122.0] | +49.8 [-28.2, 129.3] | 4 | 2 | 0 |
| smolvlm2_2_2b | text_nutrition | baseline | 50/50 | 559.6 | 312.0 / 3531 | 62.2 | 14.2 | 28.6 |  | +382.5 [185.4, 626.0] | 0 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | zero_cot | 50/50 | 4914.6 | 416.0 / 80551 | 1493.7 | 1283.0 | 1845.0 | +4355.0 [1497.7, 8371.9] | +4737.5 [1821.5, 8882.5] | 0 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | cot | 50/50 | 9452.3 | 449.9 / 71340 | 944.1 | 240.4 | 207.2 | +8892.7 [4239.1, 14409.2] | +9275.1 [4602.7, 14822.7] | 12 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | oneshot_cot | 50/50 | 10898.2 | 1473.5 / 59484 | 4034.8 | 1474.9 | 1922.6 | +10338.6 [6150.7, 15059.8] | +10721.1 [6468.8, 15499.1] | 2 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | least_to_most | 50/50 | 7969.3 | 873.5 / 80370 | 1248.5 | 227.1 | 213.7 | +7409.7 [3162.0, 12855.2] | +7792.2 [3522.5, 13230.8] | 2 | 0 | 3 |
| smolvlm2_2_2b | text_nutrition | rag | 50/50 | 309.0 | 317.8 / 631 | 39.9 | 14.4 | 13.4 | -250.6 [-476.5, -69.6] | +131.9 [85.0, 179.4] | 0 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | cot_rag | 50/50 | 3420.3 | 304.5 / 65201 | 370.5 | 325.6 | 206.3 | +2860.7 [108.7, 6667.5] | +3243.2 [423.9, 7128.3] | 7 | 0 | 0 |

## Nutrition, items output

| Model | Task | Condition | Valid | Energy | Energy median / max AE (post hoc) | Carb | Protein | Fat | vs baseline | vs mean guess | Cap hits | No reasoning (post hoc) | All zero |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| internvl35_4b | image_nutrition | baseline | 20/20 | 856.0 | 328.8 / 3682 | 120.7 | 51.5 | 35.3 |  | +657.9 [197.6, 1199.8] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | cot | 20/20 | 185.7 | 105.6 / 897 | 42.6 | 9.2 | 12.3 | -670.2 [-1211.2, -210.4] | -12.4 [-78.0, 56.1] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | rag | 20/20 | 699.5 | 242.3 / 7020 | 115.5 | 50.8 | 25.9 | -156.5 [-904.3, 743.0] | +501.4 [36.3, 1275.2] | 0 | 0 | 0 |
| internvl35_4b | image_nutrition | cot_rag | 20/20 | 243.0 | 194.0 / 871 | 47.8 | 10.9 | 12.7 | -612.9 [-1155.2, -145.2] | +45.0 [-17.9, 104.5] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | baseline | 50/50 | 1370.9 | 162.6 / 56490 | 149.2 | 53.2 | 59.6 |  | +1193.8 [-11.1, 3510.6] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | cot | 50/50 | 127.4 | 89.2 / 388 | 15.2 | 9.6 | 8.3 | -1243.5 [-3567.9, -32.8] | -49.7 [-93.8, -3.9] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | rag | 50/50 | 151.5 | 0.3 / 3552 | 23.3 | 8.4 | 5.7 | -1219.4 [-3563.8, 21.1] | -25.6 [-167.2, 172.3] | 0 | 0 | 0 |
| internvl35_4b | text_nutrition | cot_rag | 50/50 | 2.1 | 0.3 / 50 | 0.1 | 0.3 | 0.2 | -1368.8 [-3687.6, -164.6] | -175.0 [-211.5, -139.7] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | baseline | 20/20 | 222.2 | 179.1 / 943 | 47.7 | 12.0 | 11.5 |  | +24.1 [-44.7, 96.4] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | cot | 20/20 | 198.1 | 147.6 / 779 | 46.3 | 10.8 | 11.8 | -24.1 [-121.3, 45.9] | +0.0 [-86.1, 88.9] | 0 | 20 | 0 |
| phi4_multimodal_5_6b | image_nutrition | rag | 20/20 | 231.2 | 153.3 / 597 | 53.1 | 9.3 | 10.1 | +9.0 [-57.3, 80.9] | +33.1 [-45.9, 114.3] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | image_nutrition | cot_rag | 20/20 | 226.9 | 153.3 / 597 | 52.6 | 8.9 | 10.4 | +4.7 [-60.1, 74.7] | +28.8 [-48.2, 106.7] | 0 | 20 | 0 |
| phi4_multimodal_5_6b | text_nutrition | baseline | 50/50 | 14690.4 | 440.8 / 99059 | 1592.4 | 1210.9 | 558.9 |  | +14513.3 [8507.4, 21363.5] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | cot | 50/50 | 197.9 | 116.5 / 1650 | 27.7 | 14.4 | 10.1 | -14492.6 [-21348.6, -8476.5] | +20.7 [-47.9, 104.1] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | rag | 50/50 | 12001.0 | 10.5 / 73334 | 845.9 | 519.2 | 278.7 | -2689.5 [-10891.1, 5880.9] | +11823.8 [6053.2, 18284.4] | 0 | 0 | 0 |
| phi4_multimodal_5_6b | text_nutrition | cot_rag | 50/50 | 30.4 | 0.4 / 972 | 11.6 | 2.4 | 3.8 | -14660.1 [-21510.5, -8668.2] | -146.8 [-196.9, -85.9] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | baseline | 20/20 | 320.1 | 253.7 / 1002 | 57.9 | 13.1 | 13.3 |  | +122.0 [40.5, 203.5] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot | 20/20 | 243.1 | 123.2 / 1976 | 48.4 | 10.6 | 10.9 | -77.1 [-239.8, 160.9] | +45.0 [-82.9, 238.8] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | rag | 20/20 | 171.7 | 94.3 / 698 | 45.2 | 5.8 | 7.8 | -148.4 [-220.6, -75.0] | -26.4 [-89.0, 36.2] | 0 | 0 | 0 |
| qwen2_5_vl_7b | image_nutrition | cot_rag | 20/20 | 187.4 | 100.2 / 597 | 45.7 | 8.3 | 9.3 | -132.7 [-222.2, -40.6] | -10.7 [-85.8, 65.9] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | baseline | 50/50 | 214.6 | 196.0 / 730 | 28.3 | 12.7 | 14.0 |  | +37.5 [-24.9, 102.4] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot | 50/50 | 177.3 | 114.0 / 1030 | 25.9 | 10.1 | 11.2 | -37.2 [-87.7, 12.3] | +0.2 [-59.8, 62.9] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | rag | 50/50 | 117.0 | 0.4 / 2201 | 13.7 | 1.8 | 3.0 | -97.6 [-198.0, 32.4] | -60.2 [-144.7, 52.1] | 0 | 0 | 0 |
| qwen2_5_vl_7b | text_nutrition | cot_rag | 50/50 | 0.6 | 0.3 / 10 | 0.1 | 0.0 | 0.1 | -214.0 [-267.6, -164.1] | -176.5 [-212.6, -141.8] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | baseline | 20/20 | 152.8 | 96.9 / 722 | 40.7 | 7.1 | 11.7 |  | -45.3 [-102.7, 15.0] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot | 20/20 | 179.2 | 117.9 / 701 | 45.1 | 11.2 | 13.2 | +26.5 [-23.3, 78.2] | -18.9 [-72.4, 38.4] | 10 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | rag | 20/20 | 163.4 | 115.8 / 597 | 43.0 | 5.4 | 8.9 | +10.7 [-46.5, 71.7] | -34.7 [-94.2, 21.8] | 0 | 0 | 0 |
| qwen3_vl_4b | image_nutrition | cot_rag | 20/20 | 137.0 | 89.1 / 513 | 39.2 | 6.5 | 7.6 | -15.8 [-87.5, 51.0] | -61.1 [-117.1, -8.0] | 2 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | baseline | 50/50 | 176.2 | 130.7 / 2401 | 29.8 | 12.7 | 10.7 |  | -0.9 [-85.9, 119.5] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot | 50/50 | 156.3 | 132.2 / 560 | 25.9 | 8.7 | 10.2 | -19.8 [-137.7, 58.4] | -20.8 [-61.4, 19.6] | 33 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | rag | 50/50 | 7.2 | 0.3 / 100 | 1.6 | 0.5 | 0.5 | -169.0 [-278.7, -99.6] | -170.0 [-206.9, -134.4] | 0 | 0 | 0 |
| qwen3_vl_4b | text_nutrition | cot_rag | 50/50 | 1.2 | 0.3 / 43 | 0.1 | 0.3 | 2.2 | -175.0 [-285.3, -106.4] | -176.0 [-212.4, -141.0] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | baseline | 20/20 | 253.0 | 183.3 / 915 | 59.9 | 13.4 | 13.7 |  | +55.0 [-30.7, 144.5] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | cot | 20/20 | 584.7 | 343.3 / 3649 | 119.6 | 50.2 | 67.0 | +331.7 [44.5, 738.8] | +386.6 [87.1, 799.1] | 13 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | rag | 20/20 | 278.3 | 204.1 / 964 | 58.1 | 11.9 | 12.6 | +25.2 [-57.3, 114.5] | +80.2 [9.4, 147.5] | 0 | 0 | 0 |
| smolvlm2_2_2b | image_nutrition | cot_rag | 20/20 | 268.4 | 198.0 / 964 | 57.7 | 13.9 | 14.9 | +15.3 [-66.2, 97.2] | +70.3 [-12.3, 156.0] | 1 | 8 | 0 |
| smolvlm2_2_2b | text_nutrition | baseline | 50/50 | 327.5 | 322.0 / 878 | 53.5 | 14.5 | 13.2 |  | +150.4 [84.6, 216.1] | 0 | 0 | 1 |
| smolvlm2_2_2b | text_nutrition | cot | 50/50 | 8742.7 | 445.9 / 69777 | 4091.7 | 2685.1 | 2678.7 | +8415.1 [4668.1, 12721.3] | +8565.5 [4805.7, 12892.9] | 10 | 0 | 1 |
| smolvlm2_2_2b | text_nutrition | rag | 50/50 | 318.7 | 277.0 / 1032 | 35.6 | 13.3 | 12.9 | -8.9 [-82.1, 68.9] | +141.6 [72.8, 210.4] | 0 | 0 | 0 |
| smolvlm2_2_2b | text_nutrition | cot_rag | 50/50 | 1402.1 | 332.0 / 26673 | 581.5 | 562.7 | 566.5 | +1074.6 [-16.3, 2662.5] | +1225.0 [132.6, 2818.8] | 20 | 0 | 0 |

## Retrieval x CoT (energy)

| Model | Task | Output | n | CoT without RAG | CoT with RAG | RAG without CoT | RAG with CoT | Interaction |
|---|---|---|---:|---:|---:|---:|---:|---:|
| internvl35_4b | image_nutrition | totals | 20 | +41.8 [-98.0, 214.3] | +9.0 [-41.1, 60.2] | -2.3 [-50.8, 46.6] | -35.2 [-192.9, 88.3] | -32.9 [-182.5, 96.3] |
| internvl35_4b | image_nutrition | items | 20 | -670.2 [-1211.2, -210.4] | -456.4 [-1232.5, 9.4] | -156.5 [-904.3, 743.0] | +57.3 [14.2, 109.5] | +213.8 [-681.0, 959.1] |
| internvl35_4b | text_nutrition | totals | 50 | +18.7 [-101.2, 120.5] | +201.7 [-205.7, 965.3] | +6.2 [-94.4, 84.7] | +189.2 [-238.5, 972.8] | +182.9 [-271.2, 983.3] |
| internvl35_4b | text_nutrition | items | 50 | -1243.5 [-3567.9, -32.8] | -149.4 [-346.8, -9.8] | -1219.4 [-3563.8, 21.1] | -125.3 [-156.2, -96.2] | +1094.1 [-145.1, 3443.7] |
| phi4_multimodal_5_6b | image_nutrition | totals | 20 | +8.4 [-26.7, 38.4] | -42.7 [-133.1, 29.4] | +114.6 [-8.3, 250.2] | +63.5 [-53.6, 189.4] | -51.2 [-147.8, 28.3] |
| phi4_multimodal_5_6b | image_nutrition | items | 20 | -24.1 [-121.3, 45.9] | -4.3 [-15.1, 1.9] | +9.0 [-57.3, 80.9] | +28.8 [-49.8, 107.7] | +19.8 [-48.7, 116.1] |
| phi4_multimodal_5_6b | text_nutrition | totals | 50 | -122.8 [-227.1, -29.2] | -169.4 [-224.7, -115.6] | -125.1 [-241.5, -16.6] | -171.7 [-233.2, -110.8] | -46.6 [-153.4, 66.2] |
| phi4_multimodal_5_6b | text_nutrition | items | 50 | -14492.6 [-21348.6, -8476.5] | -11970.6 [-18426.1, -6192.9] | -2689.5 [-10891.1, 5880.9] | -167.5 [-258.1, -85.5] | +2522.0 [-6034.5, 10756.3] |
| qwen2_5_vl_7b | image_nutrition | totals | 20 | +291.2 [-21.0, 864.1] | +37.4 [-27.7, 126.7] | +24.8 [-28.6, 80.4] | -228.9 [-821.7, 114.9] | -253.8 [-844.1, 84.3] |
| qwen2_5_vl_7b | image_nutrition | items | 20 | -77.1 [-239.8, 160.9] | +15.7 [-48.0, 87.1] | -148.4 [-220.6, -75.0] | -55.6 [-286.3, 100.5] | +92.8 [-157.4, 269.4] |
| qwen2_5_vl_7b | text_nutrition | totals | 50 | +189.8 [10.4, 481.3] | -172.5 [-380.3, 114.3] | +127.2 [11.1, 261.9] | -235.2 [-579.7, 96.8] | -362.4 [-732.2, 8.5] |
| qwen2_5_vl_7b | text_nutrition | items | 50 | -37.2 [-87.7, 12.3] | -116.4 [-238.2, -29.0] | -97.6 [-198.0, 32.4] | -176.8 [-236.8, -126.0] | -79.1 [-215.9, 31.9] |
| qwen3_vl_4b | image_nutrition | totals | 20 | -0.3 [-56.2, 61.6] | +2.0 [-59.5, 59.0] | +47.2 [-30.8, 145.3] | +49.5 [-29.9, 134.9] | +2.3 [-97.6, 86.8] |
| qwen3_vl_4b | image_nutrition | items | 20 | +26.5 [-23.3, 78.2] | -26.5 [-59.7, 5.2] | +10.7 [-46.5, 71.7] | -42.3 [-108.4, 19.3] | -52.9 [-105.3, -7.0] |
| qwen3_vl_4b | text_nutrition | totals | 50 | -13.7 [-63.6, 36.2] | -178.2 [-219.4, -138.7] | +56.8 [6.0, 106.3] | -107.6 [-144.8, -74.1] | -164.4 [-229.0, -98.7] |
| qwen3_vl_4b | text_nutrition | items | 50 | -19.8 [-137.7, 58.4] | -6.0 [-13.4, 0.0] | -169.0 [-278.7, -99.6] | -155.2 [-193.7, -120.0] | +13.8 [-64.2, 132.8] |
| smolvlm2_2_2b | image_nutrition | totals | 20 | +214.6 [41.6, 408.5] | +20.4 [-31.9, 84.5] | +14.1 [-58.1, 85.8] | -180.0 [-379.8, 10.4] | -194.2 [-401.2, 6.7] |
| smolvlm2_2_2b | image_nutrition | items | 20 | +331.7 [44.5, 738.8] | -9.9 [-60.9, 41.4] | +25.2 [-57.3, 114.5] | -316.3 [-708.7, -26.1] | -341.5 [-726.8, -55.8] |
| smolvlm2_2_2b | text_nutrition | totals | 50 | +8892.7 [4239.1, 14409.2] | +3111.3 [299.6, 6996.8] | -250.6 [-476.5, -69.6] | -6032.0 [-12504.1, 256.2] | -5781.4 [-12289.7, 511.0] |
| smolvlm2_2_2b | text_nutrition | items | 50 | +8415.1 [4668.1, 12721.3] | +1083.4 [-12.3, 2674.3] | -8.9 [-82.1, 68.9] | -7340.5 [-11706.7, -3384.9] | -7331.7 [-11701.6, -3379.3] |

## Item-level consistency (descriptive; a mismatch does not identify its cause)

| Model | Task | Condition | Cited ID in candidates | Values equal cited record | Item = weight x stated per 100 g | Totals = sum of items | Fully consistent answers |
|---|---|---|---:|---:|---:|---:|---:|
| internvl35_4b | image_nutrition | baseline | n/a | n/a | 18/45 | 19/20 | 7/20 |
| internvl35_4b | image_nutrition | cot | n/a | n/a | 46/46 | 20/20 | 20/20 |
| internvl35_4b | image_nutrition | cot_rag | 38/42 | 38/38 | 41/42 | 18/20 | 15/20 |
| internvl35_4b | image_nutrition | rag | 44/44 | 44/44 | 22/44 | 13/20 | 11/20 |
| internvl35_4b | text_nutrition | baseline | n/a | n/a | 105/123 | 47/50 | 34/50 |
| internvl35_4b | text_nutrition | cot | n/a | n/a | 126/126 | 50/50 | 50/50 |
| internvl35_4b | text_nutrition | cot_rag | 123/123 | 123/123 | 123/123 | 50/50 | 50/50 |
| internvl35_4b | text_nutrition | rag | 123/123 | 123/123 | 111/123 | 43/50 | 37/50 |
| phi4_multimodal_5_6b | image_nutrition | baseline | n/a | n/a | 41/44 | 13/20 | 12/20 |
| phi4_multimodal_5_6b | image_nutrition | cot | n/a | n/a | 40/44 | 16/20 | 14/20 |
| phi4_multimodal_5_6b | image_nutrition | cot_rag | 45/45 | 43/45 | 44/45 | 16/20 | 14/20 |
| phi4_multimodal_5_6b | image_nutrition | rag | 39/44 | 39/39 | 44/44 | 17/20 | 15/20 |
| phi4_multimodal_5_6b | text_nutrition | baseline | n/a | n/a | 69/131 | 31/50 | 19/50 |
| phi4_multimodal_5_6b | text_nutrition | cot | n/a | n/a | 121/127 | 49/50 | 44/50 |
| phi4_multimodal_5_6b | text_nutrition | cot_rag | 121/122 | 118/121 | 116/122 | 49/50 | 41/50 |
| phi4_multimodal_5_6b | text_nutrition | rag | 71/122 | 64/71 | 78/122 | 25/50 | 5/50 |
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
| smolvlm2_2_2b | image_nutrition | baseline | n/a | n/a | 15/20 | 20/20 | 15/20 |
| smolvlm2_2_2b | image_nutrition | cot | n/a | n/a | 23/28 | 13/20 | 11/20 |
| smolvlm2_2_2b | image_nutrition | cot_rag | 41/44 | 37/41 | 14/44 | 6/20 | 6/20 |
| smolvlm2_2_2b | image_nutrition | rag | 19/20 | 18/19 | 7/20 | 17/20 | 7/20 |
| smolvlm2_2_2b | text_nutrition | baseline | n/a | n/a | 1/50 | 45/50 | 1/50 |
| smolvlm2_2_2b | text_nutrition | cot | n/a | n/a | 9/94 | 15/50 | 1/50 |
| smolvlm2_2_2b | text_nutrition | cot_rag | 118/138 | 94/118 | 22/138 | 19/50 | 0/50 |
| smolvlm2_2_2b | text_nutrition | rag | 18/91 | 14/18 | 12/91 | 35/50 | 0/50 |
