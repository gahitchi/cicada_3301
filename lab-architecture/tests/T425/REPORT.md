# T425: does a drifting redraw rule explain the long stretches without doublets? (30 Dec 2026)
Prereg: prereg.md (before the run). Script t425.py (4 min 46 s), output T425_output.txt. Post-hoc: fair.py, T425_posthoc_output.txt. Family 15 drift settings + flat; 20,000 fake books each, 86 doublets in LP2's 12,955 slots. Only doublet positions are simulated (the escape is blind to words, T356-T357).

## LP2
Neighbouring-gap correlation +0.380 (img 17-44 +0.518, 45 doublets; img 45-72 +0.236, 41 doublets). Doublets per section 4, 6, 9, 10, 11, 13, 12, 18, 3 (G 5.70): even, as T232/T412 found.

## Results
| Redraw rule | Gap order as strong as LP2 | Section rates as even as LP2 | Both | of |
|---|---|---|---|---|
| flat | 14 | 5,974 | 1 | 20,000 |
| mild drift (s 0.5, 5 memory lengths) | 34 to 470 | 836 to 2,658 | 0 to 2 | 20,000 each |
| medium (s 1.0) | 324 to 3,281 | 49 to 385 | 0 | 20,000 each |
| strong (s 1.5) | 861 to 5,146 | 6 to 48 | 0 | 20,000 each |

- Whole pattern of the 86 positions: no drift setting describes LP2 better than a flat rule (best ratio 0.91, below 1; 141 of 500 flat books score as high). Books really made with drift were recognised in 465-500 of 500 (medium, strong) but only 116-250 of 500 (mild).
- By the frozen rule: drift NOT SUPPORTED. Ruled out for medium and strong drift; mild drift UNDERPOWERED, but it does not produce the pattern together with the even rates either.

## Without the 5 stretches (400, 712, 537, 553, 390; img 21-35)
- +0.227 is left on 77 pairs (img 17-44 +0.237, img 45-72 +0.236). Fake books losing their own 5 top contributors by the same rule: median -0.117, 23 of 20,000 as high (post-hoc fair version; frozen version 31).
- If instead each book loses its 5 longest stretches: LP2 +0.098 left, 3,362 of 20,000 as high: ordinary.
- So whether anything is left depends on how the stretches are chosen. The first way starts from a book already picked for a high value, so its 23 is not fresh evidence.

## Inference
- A drift strong enough to line up long stretches makes the sections uneven, and LP2's sections are even. The two observations contradict a drift; T232 and T412 stand.
- Nothing in the machine changes: the redraw stays a steady coin.
- The gap order itself stays unexplained: 14 of 20,000 flat books match it, but others picked it after looking at many doublet counts (we alone tried 195 conditions in T357), and without the longest stretches it is ordinary. Status: weak hint, no mechanism. Not worth more runs unless a new, independent prediction appears.
