# T94 Does the one-in-five doublet escape depend on the key? No detectable dependence (2026-09-30)

Pre-registration: PREREG_T94_escape_vs_key.md (plus Amendment 1, fixing the H2 null before the full run). Script: scripts/t94.py.
Results: results/t94.json. Crib slots and word priors come from the "Key values from short words" thread (short-word-cribs/, read only).
Its KJV prior text was rebuilt from GITenberg #30, the original file being in another session's scratchpad.

## Counts and what they can detect
- 86 surviving doublets in total. 20 fall on crib runes, and 11 of those have both runes in the same short word.
- A single crib slot says nothing about the plaintext at that slot, because with an unknown key its "reading" is just the word prior.
  Key hypotheses can only be tested through how sharp the slot priors are.
- Power at the family bar (P < 0.001), from planted rules on the real escape slots:
  - key in a fixed 6-value set: **1%**, so this data cannot test it;
  - "an escape happens only where the plaintext also doubled" (the key did not change): **100%**.

## Results (5,000-draw shuffle null over crib positions; bar P < 0.001 per statistic, 10 statistics)
| Hypothesis | Vigenère P | Beaufort P | Note |
|---|---|---|---|
| H1 key value in a fixed 6-set | 0.91 | 1.00 | No power (1%) |
| H1 key value in a fixed 7-set | 0.90 | 1.00 | No power |
| H2 key unchanged at the escape (k[i] = k[i-1]) | 0.06 | 0.06 | Power 100%; the real value is far below every plant |
| H2 key change within +-2 | 0.048 | 0.045 | Not significant |
| H3 plaintext F at the escape | 0.84 (low side 0.16) | | |
| H3 plaintext vowel at the escape | 0.98 (low side 0.02) | | Slightly fewer vowel slots, not significant |

## What was learned
- **Escapes are not limited to places where the plaintext doubles.** 4 of the 11 in-word escapes sit where an English plaintext doublet is
  practically impossible:
  - both runes of a two-rune word (TH-TH);
  - the first two runes of a three-rune word (S-S-EA, E-E-W, W-W-P).

  So the rule "keep the doublet when the key value did not change" is out. That holds as long as these are English words; the planted-control
  power is 100%.
- **Nothing else is visible.** Neither the key value, the key difference nor the plaintext class at an escape stands out. The key-subset idea cannot be
  tested with 20 escapes on weak word priors, so it is untested, not excluded.
- **The coin-flip reading stands.** Each collision escaped about 19% of the time with no detectable link to the key or plaintext. The decoder stays
  as it is (a skip is allowed at every rule-consistent point, taken or not).
