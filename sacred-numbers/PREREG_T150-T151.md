# T150-T151 Sacred-number key: deterministic escape coin and mirrored key (pre-registered 2026-10-01, before any real-data run)

Thread "Sacred numbers key" (user: "the key isn't random ... everything has beginning and end ... ruled by sacred numbers").
Data: the 12,956-rune unsolved LP2 stream (cipher-fingerprint/scripts/fplib.py REAL, continuous, page ids from PAGE).

## T150 Is the 1-in-5 doublet escape a deterministic number rule rather than a coin?
Known (T91-T95): ~80% of collisions (output = previous rune) are redrawn, ~19% survive; survival does not depend on rune, key, plaintext class,
or position residue mod 2-12. Not yet tested: rules driven by the COUNT of collisions (skipped collisions are invisible, so T95's position
grids cannot see them).
Hypotheses (escape decision for the n-th collision, n from 1):
- C_k: escape iff n = r (mod k), k = 2..13, r = 0..k-1 (counter over the whole stream). C_k/page: same with n restarting on each page.
- PRIME: escape iff n is prime (density of primes <= ~450 is ~19%, matching the observed rate). PRIME/page: n restarting on each page.
- PRIME+1: escape iff n+1 is prime (counter from 0).
- POSPRIME: escape iff the rune index of the second rune of the collision is prime (0- and 1-based, global and per page): checked directly on the 86 doublets.
- COIN (reference): escape with probability q, q fitted (0.19).
Simulation: under an i.i.d. key the printed rune is uniform and independent of the past whatever the plaintext, so a collision occurs with
probability 1/29 at every position and redraws are fresh uniform values. 20,000 simulated streams per hypothesis (same length and page lengths).
Statistics on surviving doublets (positions i with c_i = c_{i-1}): S1 count; S2 coefficient of variation of the gaps between consecutive doublets;
S3 fraction of doublets in the first half of the stream; S4 variance/mean of per-page doublet counts (page dispersion).
Decision: a hypothesis is EXCLUDED if any of S1-S4 falls outside its central 99.5% simulated range (two-sided, Bonferroni over 4 -> 0.0025 each
side ~ family 0.01). A hypothesis SURVIVES otherwise; a surviving deterministic rule that the coin also fits is reported as "not distinguishable".
Power: for each rule, the fraction of its own simulations that the COIN's 99.5% ranges would reject (reported).
POSPRIME: share of doublet positions that are prime vs the share of primes among all positions (binomial P); a pure rule predicts 100%.

## T151 Mirrored key ("beginning and end"): does the key read backwards from the end repeat the key read forwards?
Model: key index j(i) drifts with the redraws. Mirror: k[j] = k[M - j] + a (difference form, a = 0 a palindrome) or k[M - j] = a - k[j] (sum form),
over the whole stream or over any stretch (several local centres allowed). Then pairs (i, i') with i + i' ~ const (drifting by slips) satisfy
c_i - c_i' = p_i - p_i' + a (difference) or c_i + c_i' = p_i + p_i' + a (sum).
Detector: drift-aware HMM over the pair sum s = i + i' (scripts/mr.c), the anti-diagonal twin of T111's kr.c with the same parameters
(eps1 0.028, eps2 0.01, delta 1e-3, rho 1e-3, minimum separation i' - i >= 20). Emission = English book-spelling difference (or sum)
distribution shifted by a (P&P + Moby-Dick frequencies, as T111). One log LR per (form, a): 58 values; statistic = max over the 58.
Null: 200 ciphertexts from an i.i.d. key with the collision redraw (q 0.8) on held-out Holmes plaintext (T111's null generator).
PASS: real statistic above every null and P = (1 + #null >= real)/201 < 0.01.
Controls (3 replicates each, must exceed the null max): whole-stream palindromic key a = 0; difference form a = 7; sum form a = 11;
per-page palindromic keys (each page's key reads the same backwards); one mirrored stretch of 1,500 runes (key segment reused reversed later).
If PASS: locate the centre from the ON occupancy and read p_i - p_i' along it.

## Not re-run (closed, with reason)
Finite-state "sacred modulus" keys (any recurrence mod 3301, 1033, 1729, 153, 666, 841 ...) are periodic with period <= modulus (Pisano-type
second-order <= 6m); periods <= 97 are closed by the periodic lanes and ~100-6,500 by T111's drift-aware reuse. Prime/totient streams and
their maps (T11, T92, T112), constants' digits (T25), OEIS (T33), page numerology (T40-T42), reversed sequences (T66) stay closed.

## Amendment 1 (2026-10-01 ~12:50, after T150 real run and T151 controls, before any T151 real run)
- T150: the first build's PRIME(n+1) duplicated PRIME (coding slip); fixed to "escape iff n+1 is prime, n from 1" and all 185 rules re-simulated (20,000 each).
- T151 controls: the whole-stream HMM detects a whole-stream mirrored key (log LR 2.7-5.8) but not per-page palindromes (0.4-0.8) or one mirrored
  1,500-rune stretch (0.4-0.8): each new mirror centre costs ln(rho/NS) ~ -17 nats. The whole-stream test runs as registered.
- T151b (added): mirror within each unit. For every page (and, as a second statistic, every segment), the same HMM on that unit's runes alone
  (Dmin 2, rho 0.05, delta 1e-3, eps as before), summed over units; statistic = max over the 58 (form, a) of the summed log LR (a shared by all units).
  Null: 500 i.i.d.-key streams (as T151). Controls (3 each): per-page palindromic keys; per-segment palindromic keys; per-page sum form a = 11.
  PASS: either unit statistic above all nulls and P < 0.005.

## Amendment 2 (2026-10-01 ~13:05, after T151b controls failed, before any T151b real run)
T151b as written has no power (controls 0.0-1.3; even a drift-free page palindrome scores -0.14): each page carries only ~117 pairs x 0.0215 nats
(KL of the English difference table) ~ 2.5 nats, less than the ~9-nat cost of finding an unknown centre. Replaced by T151c, which uses what the
hypothesis itself says, that the key restarts at the unit start and ends at the unit end, so the centre is known up to the drift:
per unit of n runes, HMM over pair sums S in [n-1-12, n-1+12], starting ON uniformly in that window, OFF entered with delta 1e-3 and never left,
eps as before, Dmin 2 (scripts/mr.c mlr2). Statistic per unit type (page, segment) = max over the 58 (form, a) of the summed log LR.
Same null (500), controls (page palin, segment palin, page sum a11, 3 each) plus a drift-free (q = 0) page palindrome as a sanity check.
PASS: as T151b. T151b's code stays in t151.py for the record; it is not run on real data.

# T152 Sacred arithmetic streams and maps of the primes under the exact skip rule (pre-registered 2026-10-01 ~13:30, before any run)
Gap: T92/T112 decoded only primes (and p mod 1033/3301) with a shift and sign, rule-aware. Maps of the primes other than +-p + a, and other
number-theoretic streams, were tried only without drift (T11, any f) or as the bare sequence (J3/T34b). Under the skip rule a no-drift decode
stays aligned only ~36 runes, so those lanes do not close them.
Streams S (index n from 1; key k_t = f(S[o + dir*t]) + a mod 29):
- m*p_n for m = 2..14 (m and 29-m are the same up to sign; m = 1 is T112);
- p_n^e for e in {3, 5, 9, 11, 13, 15} (bijective power maps mod 29; e and its inverse mod 28 give different streams, so all six run);
- phi(n), sigma(n) (all integers); running sums sum_{k<=n} p_k and sum_{k<=n} (p_k - 1) (An End's key, accumulated);
- super-primes p_{p_n}; p_n * p_{n+1}.
Search: T112's language-free rule-aware beam (scripts/sgab.c = gab.c with the scan reduced to a = 0 and modes c-k / c+k, because the IoC path score
and the skip test are invariant to the shift a and to negation), offsets 0-19,999, both directions, adv and adv2, the 61 T112 starts with a full
150-rune window. Stage 1 IoC over 150 runes, abandon at 75 below 1.10; keep the top 2,000; stage 2 decode 300 runes, IoC z (Amendment 4 of T112).
Null: the same search on one i.i.d.-key ciphertext (Holmes, q 0.8) at every 4th start (as T112). Controls: 4 plants (m*p m=7, p^5, sum p, phi(n))
of 300 runes of English / anagrammed English / substituted English / Latin at random starts, offsets, directions, signs, shifts and rules; each must
be the top IoC candidate (up to a and sign) with z >= 12.
PASS: real IoC z >= 12 and above the null best. A pass is then checked for English with every shift a (uni, trigram) and on the R8 pairs.

# T153 Cicada's own numbers as stride and modulus of the prime stream (pre-registered 2026-10-01 ~13:40, before any run)
Prompted by the user's follow-up ("take the numbers that are sacred to cicada"). Roles already closed for these numbers: seed (all are in the
T120 seed list; T121 covers every seed < 2^24 coin-aware), start offset into prime/totient streams (T92/T112 offsets <= 20,000), key period
(T111 closes ~100-6,500; <= 97 closed), text start (a key starting at any rune is reached from the next structural start at some offset <= 20,000).
Untested roles:
(a) STRIDE. Cicada itself stepped through the primes by a fixed index step: LP1 images 107, 167, 229 are the 28th, 39th, 50th primes (step 11, R27).
    Key k_t = p_{o + dir*s*t} + a, s in {2, 3, 5, 7, 8, 11, 13, 17, 21, 29}, o 0-19,999, both directions (covers p - 1 = phi(p) by the shift a).
(b) MODULUS. k_t = (p_{o + dir*t} mod m) mod 29 + a for m in {107, 167, 229, 503, 509, 563, 569, 729, 761, 1031, 1229, 1259, 1729, 2131, 2819, 2999}
    (T112 did 1033 and 3301).
Search, detector, null, PASS bar: as T152 (sgab.c with a stride parameter). Controls: stride 11 English, stride 29 anagram, mod 761 substitution,
mod 1729 Latin, each top candidate with z >= 12.

## Amendment 3 (T153, after its controls, before any real run)
Controls 3/4: stride 11 (z 34), mod 761 (z 28), mod 1729 (z 47) recovered exactly; the stride-29 anagram plant was not (true key decodes to z 6.1;
the beam loses the path). Power re-measured with the true key on 6 plants each: stride 29 English 5/6 and anagram 4/6 reach z >= 12;
strides 2 and 11 6/6 and 6/6. Stride 29 is therefore reported with ~75% power; the other streams as registered.

## Amendment 4 (T152/T153, after the T152 null, before any real run)
The T152 null (every 4th start, 16 starts) reached IoC z 14.45 (stream p_n*p_n+1), above the fixed z 12 bar, and the real search covers 4x more
starts. Rule: a real best below the null best is NULL. A real best above it triggers a full null on all 61 starts (same streams), and PASS then
needs the real best above that full null's best.

## Amendment 5 (2026-10-01 ~14:00 UTC, after the T151 real run)
T151 real: 2.586 (form sum, a = 21) vs 200 nulls max 2.098, P = 1/201 (the floor), PASS as registered. Because P sits at the floor, it is re-checked
before anything is claimed: 300 further nulls (seeds 20,000+, same generator), total 500; the result stands only if the real value is above all 500.
Also reported (descriptive): where the ON mass sits (pair sum ~6,318-6,333, i.e. a mirror centred near rune 3,162, track i ~1,865-3,041).

## Amendment 6 (2026-10-01 ~15:50 UTC, checks prompted by R29, run before the 500-null result was read)
R29 (line-position rune bias, geometry thread): T151 s21 re-scored on 100 surrogates that permute runes within each line among the same
line parity (keeps R29 and line locality): max 0.48, P 1/101. Masking O and I (randomised) gives 1.01 mean; masking 12 other rune pairs the same way
gives -0.48..1.81 (mean 0.6), so O/I are not special; the score is fragile to any ~7% noise (a few nats in total).
Amendment 6b (R29 relocated to the first two runes of each line): masking those 1,188 runes gives 0.34 mean vs 0.60 for masking the same number of
random other runes (both fragile, no special role); surrogates permuting line-head runes among line heads and the rest among the rest: max 0.15 (50), P 1/51.
