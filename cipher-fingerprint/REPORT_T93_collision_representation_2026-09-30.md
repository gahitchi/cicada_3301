# T93 What did the doublet check compare? Rune identity; no letter-level representation fits (2026-09-30)

Pre-registration: PREREG_T93_collision_representation.md. Script: scripts/t93.py. Results: results/t93.json.

## Result
The check compared the runes themselves. Every Latin-letter or byte-level representation fails outright.
- **Two-letter runes are suppressed like all the others.** A last-letter/first-letter check would spare TH, EO, NG, OE, AE, IA and EA doublets
  (predicted O/E ~1). They sit at 0.22, the same as single-letter runes (TH 4 of 16.0 expected, EO 2/12.3, NG 2/15.9, OE 4/18.7, AE 7/15.3, IA 2/17.1, EA 3/16.3).
- **The extra pairs each representation predicts are not depleted.** Examples are NG->G, TH->H and E->EO. Their O/E is 0.92 to 1.13 across R2-R7,
  against ~0.2 if the check had used them.
- **The fit gets worse.** Every alternative has a worse likelihood than plain identity (gain -20 to -182 log units), and none beats the surrogates (P 0.27-0.85).
- **The surviving doublets are spread evenly over the 29 runes** (homogeneity chi-square 27.8 on 28 df). No rune escapes the check more than the others,
  so survival does not depend on which rune it is.
- **Negative control.** The solved sections used no skip rule. They show the same mild doublet deficit (about 0.6x, from plaintext and plain pages)
  under every representation, so nothing representation-specific shows up there either. Three representations sit at 0.57-0.59, just under the
  pre-written 0.6 line, because the deficit is general.

| Representation | Cells | Survival s | Spared doublets O/E | Suppressed other pairs O/E | P |
|---|---|---|---|---|---|
| Rune identity (index, value, name, code point) | 29 | 0.19 | - | - | - |
| Last letter -> first letter (3 spelling variants) | 43-46 | 0.65-0.68 | 0.22 | 1.12-1.13 | 0.80-0.85 |
| First letter equal | 45 | 0.48 | - | 0.98 | 0.27 |
| Last letter equal | 47 | 0.53 | - | 1.06 | 0.68 |
| Any shared letter | 73 | 0.70 | - | 1.02 | 0.44 |
| Old English rune-name initial | 61 | 0.64 | - | 1.03 | 0.49 |
| UTF-8 last byte (code point mod 64) | 31 | 0.24 | - | 0.92 | 0.31 |

## What it means
The program compared rune values, and each collision escaped the check at random about 19% of the time, whatever the rune.
So the ~19% of doublets that survive are not a spelling artifact. They are a coin, or depend on something invisible in the ciphertext, such as the key
value or a second check. The T92 decoder already models this exact rule (a skip allowed only where the rejected output equals the previous rune),
so T92's null stands unchanged and no rerun is needed.
