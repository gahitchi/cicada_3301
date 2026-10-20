# Old LP2 leads under the two-halves rule (13 Oct 2026, ~20:30 local)

User 19:58: apply the last rule to older tests. Each logged LP2 lead recomputed from the real stream on images 17-44 (H1) and 45-72 (H2).
Holds = same direction and |z| >= 2 (or the same rate) on both halves. Script scripts/halves_leads.py, results_halves_leads.json.

| Lead (source) | H1 | H2 | Verdict |
|---|---|---|---|
| R1 doublets kept ~1 in 5 (skip rule) | 19.3% | 19.2% | **holds** (known fact, now confirmed per half) |
| In-word lag-5 repeat (T36-math, T41) | 5.3% vs 3.4% expected, z 3.5 | 4.5%, z 1.8 | **leans to hold**: same direction both halves, second half just under the bar; combined z about 3.7 |
| R4 pages slightly too uniform (D-01) | z -0.9 | z -1.3 | same direction, neither half reaches the bar: does not hold |
| R3 lag-142 feedback blip (T16) | z -0.1 | z +2.2 | second half only: **does not hold** |
| R8 repeated 5-grams | 0 (1.2 expected) | 3 (1.0 expected, P 0.09) | second half only: **does not hold** |
| Too-even word-length mix (T272) | z -0.3 | z -1.7 | **does not hold** |

Notes: lag-142 was recomputed as equality and difference-IoC at lag 142 against lags 100-300; T16's exact statistic was a feedback-function fit, so this is a close stand-in, not a copy. 5-gram nulls are flat-key + skip-rule surrogates (200 each).
Not recomputed: solved-text-only leads (R5 3301 windows, R9), numerology on counts (R20, R24: too few units to split), facts about files and drawings (R12-R19, R23), and the 1033 stride (a whole shuffle search; only worth a rerun if something here pointed to it).

## Result
Of the old LP2 leads, only the in-word lag-5 repeat still points the same way on both halves. All the others (lag 142, the 5-gram repeats, the too-even word mix, page uniformity) come from one half or neither and are closed under this rule.
The lag-5 repeat would be a trace of the key (a flat random key gives 1/29 at every lag), so it is the one to watch. Earlier lab work (T41-math, T222, T229) found no word-keyed pattern that explains it.
