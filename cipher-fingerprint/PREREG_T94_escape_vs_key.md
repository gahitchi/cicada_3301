# T94 Does the one-in-five doublet escape depend on the key? (pre-registered 2026-09-30, before any statistic on escapes)

Data: 86 surviving doublets (c[i] == c[i-1]) in the unsolved stream; escape position = i. Crib slots and plaintext priors from the
"Key values from short words" thread (short-word-cribs/scripts/swlib.py real_dataset/priors; read only). Counted before this file:
**20 escapes fall on crib runes, 12 have both i-1 and i on cribs, 11 of those inside one word.**

Important limit, stated up front: with a uniform unknown key, the ciphertext says nothing about the plaintext at a single slot, so a crib's
plaintext "posterior" is just its prior for that word length and position. Information about the key at an escape only exists through a key
HYPOTHESIS: the likelihood of the ciphertext under "k in K" depends on how sharp the slot's prior is (A/I one-rune words are sharp; THE-like words fairly sharp).
So plaintext-class hypotheses (F, vowel) can only be tested as slot enrichment, which is weak.

## Hypotheses (cipher models Vigenere k = c - p and Beaufort k = c + p; each statistic is a log-likelihood ratio vs uniform, summed over escapes)
- H1 key subset: the escape happens when k[i] is in a fixed set K, |K| = 6 or 7 (6/29 = 21%, 7/29 = 24%, near the observed 19% survival).
  Per escape L = sum_p prior(p) * 1[k(c_i, p_i) in K] * 29/|K|. Statistic = max over K (greedy build + swap search) of sum log L. 20 escapes.
- H2 key difference: k[i] - k[i-1] in D, D = {0} or {0, +-1, +-2}. At a doublet this equals -(p[i] - p[i-1]) (Vigenere) or p[i] - p[i-1] + 2c... computed exactly
  via swlib.implied_key on joint word readings. 11 same-word escapes.
- H3 plaintext at the escape: p[i] = F; p[i] a vowel (A E I O U Y EO OE AE IA EA). Statistic: mean prior probability at the escape slots.
Family: 2 models x (2 H1 + 2 H2) + 2 H3 = 10 statistics; bar P < 0.001 each (0.01/10).

## Null
Shuffle over positions: 5,000 draws of the same number of random crib positions (H1, H3) or same-word crib pairs (H2) from the real stream,
with their real ciphertext values, statistic recomputed identically (including the max over K).

## Power (reported before the real result)
Simulated planted rule: for the 20 real escape slots, draw plaintext from the slot prior, key from a random fixed 6-set, c = p + k, and compute the H1
statistic; power = share of 500 plants reaching the family bar against the null. Same for H2 with D = {0}.
If a hypothesis passes: tighten the decoder with it and say what it implies about the key generator. If none: log it; the coin-flip reading stands, with the power figure.

## Amendment 1 (after a 200-null trial run of the code, before the full run)
H2 must be evaluated as a doublet at every slot (c[i-1] == c[i]), for escapes and null pairs alike; the trial used the null pairs' own
(non-doublet) ciphertext, which is the wrong comparison. At a doublet the statistic depends only on the slot's plaintext prior, so H2 is a
slot-enrichment test. The H2 power plant draws escape slots in proportion to each slot's prior chance of a plaintext doublet.
