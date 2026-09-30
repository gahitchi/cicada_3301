# Key values read from short words: T100-T103 (2026-09-30, thread "Key values from short words")
Pre-registration: PREREG_T100-T103.md (two amendments were written before any run: a drift band for T103, and max-z scoring within each family). Scripts: scripts/. Results: results/.

## Verdict: all four families are NULL. The planted-key controls were detected in every family.

| Family | What it asks | Real max z | P (family) | Control |
|---|---|---|---|---|
| T100 | Is the key skewed toward some values at crib runes? (EM, Vig/Beaufort, ± F-skip) | 0.28 vs random ciphertext; 0.00 vs shuffles | 0.67 / 0.53 (1,000 each) | 12-value key: z 189 vs random ciphertext |
| T101 | Local key relations: k_next = a·k+b, a·c+b, a·p+b, and any f(k), f(c), f(p) | 2.15 (Beaufort, plaintext autokey affine) | 0.23 (1,000) | k = c_prev+7: z 98 |
| T102 | Key = a·(column / line / rune index) + b, with b global or per page | 2.04 (Vigenère, line, global b) | 0.36 (1,000) | k = 5·col + b_page: z 342 |
| T103 | k = a·s[n]+b for primes, prime-of-prime, prime cumsum, n², T_n, n; restarts book/segment/paragraph/page; DP following redraw drift | 1.99 (Vigenère, primes per segment, a=5, b=10) | 0.80 (100) | φ(p_n)=p_n−1 per segment with 81% redraw: z 1,830 |

Both the random-ciphertext null and the word-shuffle null were run for T100. The shuffle null cannot detect key skew, because permuting ciphertext words preserves a skewed ciphertext marginal (control z 0.0), so the random-ciphertext null is the test that counts there. Affine maps a·s+b cover the totient stream (a=1, b=−1 on primes) and the sign of Beaufort; variant Beaufort mirrors Vigenère and gives identical statistics.

No hypothesis passed, so there was no key to decrypt with, and the English detectors and the R8 5-gram check were not needed.

## What is new
- Crib coverage went from 87 runes (A/I words plus contractions, T32/J1) to 3,139 runes: 83 one-rune, 448 two-rune and 720 three-rune words, each with a weighted candidate list. The list mixes solved-LP words with KJV Old Testament words in letter and digraph spellings, top 80 per length.
- The first crib test that follows redraw drift with its own dynamic programme and fits an affine map of the sequence (T103). J1/J3/J4 used the sequence or its negative only.
- The first crib-based plaintext-autokey and any-f local relation tests (T101). T27/D-04 covered ciphertext self-keying without cribs.
- A reusable partial key stream: results/key_posterior_{vig,beau}.csv give, for every crib rune, the top three key values with their probabilities and the most likely word reading. Each rune narrows its key to about 3.3-3.5 bits out of 4.86. That is only ~1.4 bits per rune, so these readings are an oracle for scoring a candidate key, not a key by themselves.

## Limits
- Plaintext priors come from a small solved sample plus the KJV. If LP2's short words differ a lot (for example if it is not English), crib power drops. The controls use New Testament text, so they share the KJV style.
- T103 assumes the key index advances about 2.8 per 100 runes (the band is ±3σ plus 5). A redraw rule that skips plaintext or inserts nulls, instead of redrawing the key, is not modelled. See the cipher-fingerprint thread.
- T101-T103 assume that every rune uses one key position (no F-skip); F-skip was applied in T100 only.
- In-word lag-5 (open lead): short words are at most 3 runes long, so they cannot contain a lag-5 pair. T41 already showed that the excess is spread over positions, and nothing here changes that.
