# Pre-registration T33–T36 (community-retry thread, written 2026-09-28 before any run)

Corpus: the 12,956 unsolved LP2 runes in atomic order (`atomic/runes.csv`, identical to `cribs/cribs_lp2.json` stream).
Doctrine: positive control for every negative, null streams from the machine sampler (uniform runes with the same soft anti-repeat filter, p_keep = 0.18), P < 0.01 family-wise. Anything below the bar but with uncorrected p < 0.001 is logged as a LEAD, never a finding.

Why these four: the community survey (Dukotah LEDGER.json, 162 lanes; Leo-Y-Zhang LiberPrimusAnalysis; this project's T1–T32) shows every *additive-key* family already tested with plain periodicity (a = 1), fixed integer sequences under rigid alignment, digraphs only through doublet parity, and binary LFSRs only with specific seeds. Four gaps remain that are cheap, key-free and math-shaped:

## T33 Twisted periodicity: k[i+T] = a·k[i] + b, and the mirrored form k[S−i] = a·k[i] + b
- Covers: every linear-feedback keystream over GF(29) of order ≤ 3 with any taps and any seed (for an irreducible cubic, x^T lies in GF(29) for T | 871; reducible cubics give T ≤ 870), part of order 4 (T | 25,260 with T ≤ 6000), a key reused later multiplied by a constant, a Beaufort-flipped reuse (a = 28), and a key reused in mirror order (the E4 mirror axes).
- Statistic: for each lag T = 1…6000 and a = 1…28, d = c[i+T] − a·c[i] mod 29; χ² of d against uniform (28 df). Mirror: for each S = 200…25,700 (step 1) and a, d = c[S−i] − a·c[i] over the overlap (≥ 200 pairs).
- Chain form (Leo-Y-Zhang's chain model c[i] = c[i−1] + s[i]): the same scan on u = (Δc − 1) mod 28 with a = 1…27 (forward only).
- Bar: Bonferroni over all cells, p_cell < 0.01 / N_cells. Calibration: the same scan on 3 null streams must not cross the bar.
- Positive controls: English (War and Peace, spelled letter by letter) encrypted with (1) an order-3 GF(29) LFSR with random taps, (2) a key reused at T = 1000 times a = 7, both under the anti-repeat filter (a) with a non-drifting redraw (b) with key-skip drift. Record the z of the true cell in each case.

## T34 Drift-proof sequence keys: k = f(S(j) mod m), any f
- Generalises T11 and Leo-Y-Zhang's 46 sequences, which assumed the key index equals the rune index. Under the anti-repeat filter the key index drifts by about 3 per 100 runes (Dukotah R18-L2-B-DRIFT; research map G3).
- Statistic: pairs (i, i+L), L = 2…32, whose residues S(i+o) mod m are equal share a key (if no redraw fell between them), so their ciphertext coincidence rate rises from about 1/29 to the plaintext rate. z = (hits − expected) / √expected, with the expected count from each lag's own coincidence rate over all pairs.
- Scan: ~40 sequences (primes, φ(n), prime gaps, squares, triangular, cubes, Fibonacci, Lucas, 2^n, 3^n, σ(n), d(n), μ(n), Ω(n), ω(n), π(n), rad(n), Collatz steps, digit sums of n and of primes, n·p_n, p_n², p_n+1, twin primes, emirps, Mersenne-related, Catalan, partitions, Pell, tribonacci, Padovan, happy numbers, sum of primes, p_n mod digits of π, Thue–Morse, Stern, Recamán, Golomb, Ulam, lucky numbers, 3301·n, gematria prime values of the rune index) × m = 2…60, 87, 153, 3301 × offsets 0…1000; index continuous over the book and per page.
- Bar: real family max must exceed the maximum family max of 5 null streams AND the top cell must replicate (z ≥ 3) in each half of the book separately.
- Positive control: English + key f(p_j mod 29) (random f) with key-skip drift; English + f(φ(j) mod 29) with drift.

## T35 Block ciphers (Hill n×n over Z29, or any fixed map on n-rune blocks, ECB)
- Statistic: number of repeated aligned n-blocks (Σ C(count,2)) for n = 2…6, every phase, stream-aligned and word-aligned (blocks restart at each word). z against 20 null streams.
- Bar: Bonferroni over cells, P < 0.01 / N_cells (normal approximation checked against null spread).
- Positive control: English under a random invertible 2×2 and 3×3 Hill cipher.

## T36 Word-level deterministic ciphers (any cipher where equal plaintext words give equal ciphertext words)
- One-rune words: the 83 one-rune cipher words are A or I in plaintext (cribs_lp2.json). A deterministic word cipher (any key tied to the word, its length or its letters, not its position) gives at most 2 distinct values (or 2 per length class). Bar: ≤ 4 distinct values.
- Repeated words: count of repeated cipher words of length 2–4 against a null in which runes are shuffled within each word-length class. English would give hundreds of repeats (THE, AND, OF…).

## Amendments (written before running the amended tests)
- T34 as first written (key-free local pairs) has no power: its positive controls failed (true z ≈ 0 under key-skip drift) because redraw drift moves the absolute key index, so equal-residue pairs are counted at the wrong offset. A drift-following path version was also tried; its noise maximum (z ≈ 17.6) equals the true-path signal (z ≈ 16.9), so no key-free test can follow drift here. Replaced by **T34b**: each sequence as k = S(j+o) mod 29 (and its negative), decoded with the skip-aware Viterbi (`vit.c` padscan, 56-rune windows at all 55 LP2 page starts, index continuous or restarting per page). Bar: best score > −3.0 AND above the maximum of 3 null streams scanned the same way.
- T33 chain form: u = (Δc − 1) mod 28 is not uniform (Δc = 0 and 28 both map to 27), so a = 14 fires on null streams too. Re-run against the independence expectation (convolution of the two marginals), lag 1 excluded (`t33chain.py`).
- **T37 (new)**: all 340,691 OEIS sequences reduced mod 29 (localavaster/cadrypt, `external/community/cadrypt/mod29_oeis_sequences.txt`) as keys, same skip-aware decoder, windows at the LP2 start and at every page start, every offset the sequence length allows, 3 decode modes. Bar: best > −3.0 and above the same scan on a null stream.
- **Claim check (2retooz 27×27, pages 0–2)**: count how many (cipher triple, key triple) straight-line pairs in the real grid produce each 3-rune word. If a typical word is produced thousands of times, the method cannot distinguish a real plaintext from chance.
