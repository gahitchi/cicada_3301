# Nature math and Cicada: pre-registration NM1-NM3 (13 Oct 2026, ~15:45 local)

Thread "Math in nature and Cicada". Test ids NM1-NM3 are local to this folder (the lab thread owns the T-number registry; it can register these later).
Written before any LP2 score is computed.

## Assumption

Nature spreads things evenly with low-discrepancy rules: leaves and seeds by the golden angle (phyllotaxis, frac(i·φ)),
and the 13/17-year periodical cicadas by two coprime prime cycles. Cicada 3301 named itself after that insect and calls
the primes sacred (LP1: "THE PRIMES ARE SACRED. THE TOTIENT FUNCTIAN IS SACRED.", checked in decryption-schema/results/sections.json).
LP2's words were reordered book-wide by a random-like permutation before encryption (T255, T277), and the word-length mix
is slightly too even across the book (T272, z -2.05; but 13% of plain random shuffles also reach z <= -1.44).

**Assumption:** the book-wide word permutation is a low-discrepancy "nature" ordering, not a random one:
plaintext word i is placed by sorting frac(i·α) (golden angle and every other α), or by a prime-base radical inverse,
or by interleaving two prime cycles 13 and 17. Such an ordering is fully determined by one or two numbers, so it can be undone.

## Data and score (fixed now)

- LP2: the 2,896 unsolved words (atomic/words.csv, page >= 15, solved False, by word_gid), length = rune count, capped at 12.
- Score of a word-length sequence: English word-length bigram log-likelihood ratio, sum over adjacent pairs of
  log P(l[k+1] | l[k]) / P(l[k+1]), on rune-count lengths (English words converted to rune counts by merging TH, EO, NG, OE, AE, IA, IO, EA, greedy left to right), add-0.5 smoothing.
  Trained on a fixed TRAIN half of the prose texts (warmth-signal/corpora_extra + T255's TEXTS, poetry/scripture/plays/Cicada questions excluded, alternate texts by sorted name).
- Synthetic LP2s: 2,896-word chunks from random sentence starts in the TEST half of the texts, words uniformly shuffled.
  (Word lengths are untouched by the key and skip rule, since LP2 keeps word breaks, so no cipher simulation is needed.)

## Permutation families (both directions: cipher[r] = plain[σ(r)] and plain[r] = cipher[σ(r)])

- **NM2-A, the frac(iα) family:** σ = order of frac(i·α), i = 0..2895. Every distinct permutation, one α per Farey interval of order 2895
  (about 2.55 million α). Contains the golden angle (α = 1/φ), every modular stride i -> a·i mod 2896 (Fibonacci strides, 13, 17, 1033, 3301 mod 2896 = 405)
  and every columnar transposition read in stride order.
- **NM3-B, radical-inverse orders:** sort by the base-b van der Corput radical inverse of (i + o), b in the primes 2..29, o in {0, 1}.
- **NM3-C, 13x17 cycles:** within consecutive blocks of 221 words (block start offset 0..220), position (i mod 13)·17 + (i mod 17) and (i mod 17)·13 + (i mod 13).

Score of a family on a text = maximum score over all its members and both directions.

## Tests and decisions

- **NM1 (does the assumption predict the evenness?):** T272's block statistic (chi of 7 length classes over 100-word blocks, z against 150 shuffles)
  for 60 English chunks under: random shuffle, golden α, random NM2 member, random stride, radical inverse base 2, 13x17.
  Predictive if a family's median z <= -1.5 (LP2: -2.05). Descriptive only; it decides nothing about LP2.
- **NM2 (main, decides):** LP2's NM2-A maximum against the maxima of 200 synthetic LP2s run through the same full search.
  Structure found if P < 0.01 (LP2 above >= 198 of 200) AND the best permutation's undone sequence passes 3 of 4 secondary checks
  (T255 statistics on the undone sequence, each above the 95th percentile of shuffled chunks: MI lag 1, MI lag 2, block drift s3;
  plus a score > 0 under a bigram model trained on LP1's solved words only).
  Pre-named single members (no look-elsewhere): α = 1/φ, 1/φ², √2-1, and strides 13, 17, 405 (3301), 1033, and Fibonacci strides coprime to 2896:
  each scored against the null distribution of single-random-permutation scores; reported with per-member z, Bonferroni over the named list.
- **NM3:** NM3-B and NM3-C maxima against the same 200 synthetic LP2s run through those families. P < 0.01 = structure found.
- **Controls (must pass before LP2 is read):** 20 TEST chunks permuted by a planted member (5 golden α, 10 random NM2 members, 3 radical-inverse, 2 13x17):
  the planted chunk must clear the null 99th percentile and the top member must be the planted one or undo it equally well (score within 1%).
  Power reported as the share that clear. Plus a negative control: 20 uniformly shuffled chunks must clear at about the 1% rate.
- Anything chosen after seeing LP2 is marked post hoc.

## Cost and odds (stated up front)

C kernel, ~30 µs per member: one NM2 search ~1.5 min per core; 200 nulls + 40 controls on 4 cores ~1.5 h. NM1, NM3 minutes.
Odds, my prior: low (~3%). T255 showed only that order is random-like; a golden-angle shuffle is a natural choice for a puzzle maker who names itself after
a prime-cycle insect, but most hand-built reorders already tested (columnar, strides 2-60) failed, and the stride subfamily here is a superset of those.

## Amendments (before any LP2 family score)
1. (15:55 local) 'mobydick2' dropped from the TEST pool: it is the same book as 'melville-moby_dick' in TRAIN. Smoke test: kernel 2,548,188 α per search, 80 s per core;
   ordered English chunk +45.1, its shuffle -99.9, family max on that shuffle -20.0; a golden-α plant is recovered exactly (α 0.61804, score 46.1). LP2 as-is: -72.8 (not a family score).
2. (16:10 local) **NM4 added** after the user's message on primes and totients (LP2's NM2 result was already known: best -10.9, which says nothing about these families).
   Families (scripts/nm4.py): PR = powers of every primitive root mod every prime 2897-3400 incl. 3301 (69,962 orders); PW = power map x^e mod p, e coprime to p-1, 3-199;
   AR = sort by φ(n), -φ(n), smallest prime factor, number of prime factors, n/φ(n), primes first. Same score, same 200 null texts (same seeds), 10 planted controls
   (4 PR, 4 PW, 2 AR). Decision P < 0.01 per family. Named, no look-elsewhere: 3301 smallest primitive root, x^17 and x^1033 mod 3301.
   Already covered: modular strides a·i mod 2896 (the units of Z_2896, i.e. the φ(2896) = 1440 totient strides) are inside NM2; sort by gematria value is T263.
   Note: the timing run fed reversed LP2 through the families (best PR -19.4); treated as seen.
