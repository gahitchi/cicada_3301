# PREREG T170-T171: traces of the LP2 production pipeline (2026-10-01, written 18:40 local / 16:40 UTC, before any LP2 statistic below was computed)

Thread "Structure of LP2 and how it was encoded". Files under /mnt/project-files/lp2-structure/.

## Why these two
Under the T91 picture (uniform additive key + 80% doublet skip), the only plaintext information that survives into the ciphertext is the
layout channel (word lengths, clause marks, apostrophes, quotes, headings). Two stages of the pipeline have never been measured:

1. **Word order of the plaintext.** T110/C8 only tested the *distribution* of word lengths. Nobody has asked whether the *sequence* of word
   lengths runs like English forwards, like English backwards, or carries no order at all (words reordered inside clauses, or word breaks not
   genuine). LP1 shows Cicada uses reversal (Atbash, AN END stream read backwards), so the direction of the plaintext is a fair question.
2. **Per-word non-additive keys.** T91 left "per-word progressive key with random start and step" marginal (not excluded) and never modelled a
   per-word affine map c = m_w*p + a_w (m_w in 1..28). B9/T26 only tested one *shift* per word (first differences). Both leave exact, key-free
   traces inside words: second differences (progressive), ratios of consecutive differences (affine), third differences (quadratic).

## T170: word-length sequence (key-free)
- Data: LP2 unsolved words (atomic/words.csv, page_start >= 15, solved False; 2,896 words), in reading order; a clause mark (`.`) is a
  boundary token B. Segment, paragraph and page ends are not boundaries unless a clause mark is there. Tokens: lengths 1..12, 13+ pooled; B.
- English model: letter-level word lengths (apostrophes deleted inside words, digits/numbers dropped; boundaries at . ! ?) from 10 texts
  (Sherlock Holmes, Moby Dick, Pride and Prejudice, Emerson Essays, Mabinogion, Kybalion, Principia Discordia, Blake MHH, Gospel of Thomas,
  Liber AL). Trigram over tokens with fixed interpolation 0.6/0.3/0.1 (trigram/bigram/unigram), add-0.5 at each level.
- Statistics (per token, natural log):
  - **N (naturalness)** = LL(seq) - mean LL(within-clause shuffles). P_N = share of 1,000 within-clause shuffles with LL >= real.
  - **D (direction)** = LL(seq) - LL(reverse(seq)). P_fwd = share of shuffles with D >= real; P_rev = share with D <= real.
- Calibration before reading LP2 (leave-one-text-out: model trained on the other 9 texts): 2,896-word chunks of each held-out text, forward
  and reversed. Power = share of chunks with P < 0.01. LP1 solved text (respelled letter-level, 739 words) is a second sanity control.
- Decision (gate P < 0.01, two statistics so Bonferroni 0.005 each):
  - O1 forward natural English order: P_N < 0.005 and P_fwd < 0.005.
  - O2 reversed order: P_N < 0.005 and P_rev < 0.005. (This would be new: every key sweep assumed forward plaintext order except T145.)
  - O3 natural but direction not resolved: P_N < 0.005 only.
  - O4 no word order: P_N >= 0.005 with calibrated power >= 0.9. Would mean words were reordered within clauses or word breaks are not genuine.
- Interpretation is only claimed for the outcome reached; with power < 0.9 a non-significant result is "no power", not O4.

## T171: per-word algebraic keys (key-free)
- Data: LP2 unsolved runes (cribs/ stream order = atomic order pages 15-70), grouped into words.
- Statistics, each a chi-square of an observed histogram against the expected histogram from 2,000 null streams: i.i.d. uniform key + skip
  rule q = 0.81, applied on the continuous stream to letter-level English plaintext cut to the real LP2 word lengths:
  - S1 second differences e = c_j - 2c_{j-1} + c_{j-2} (mod 29), words >= 3 runes (per-word progressive key a_w + b_w*j).
  - S2 ratios r = d_j / d_{j-1} (mod 29, d = in-word first difference, both nonzero), words >= 3 (per-word affine m_w*p + a_w).
  - S3 third differences, words >= 4 (per-word quadratic key).
  - S4 in-word equal pairs at lags 2-12 excluding lag 5 (per-word substitution / isomorph keys); lag 5 reported separately, not gated.
- P for each = share of 1,000 further null streams with chi-square (S4: count) >= real. Gate: P < 0.0025 each (0.01 / 4).
- Positive controls (must fire at P < 0.0025 before LP2 is read): letter-level English with (a) per-word progressive key -> S1, (b) per-word
  affine key -> S2, (c) per-word quadratic key -> S3, (d) per-word random substitution -> S4; all with the skip rule. False-positive check:
  i.i.d. key + skip on English must pass all four (P > 0.0025).
- Decision: any S below gate = that per-word family is alive (would be a first non-random structure in the key); all null closes per-word
  progressive (T91's marginal survivor), per-word affine, quadratic and substitution keys.

## Amendment rule
Changes after this file is written get an "Amendment" line with the time and are reported as such.

## Amendment 1 (18:58 local, after calibration, before LP2 was scored)
Calibration (results/t170_calib.json, 46 English chunks of 2,896 words from 10 texts, leave-one-text-out): forward chunks give P_N and P_fwd at
the floor in 46/46 (zN 10-20, zD 6-17); reversed chunks give P_rev at the floor in 46/46 but P_N is NOT significant (zN -5.7 to +1.4), because
English read backwards is not "natural" under a forward model. LP1 solved text (714 words): forward zN 5.9, zD 5.2; reversed zD -5.1.
So the O2 rule is corrected to: **O2 reversed = P_rev < 0.005** (whatever P_N). O4 (no order) = P_N, P_fwd and P_rev all >= 0.005. Power 1.00.

## Amendment 2 (19:03 local): loader bug fixed
The first LP2 run (results/t170_real_BUGGY_linebreaks.json) split words at every line end, so the ~420 words wrapped mid-word across lines
became two words each (3,316 "words" instead of 2,896) and the sequence was corrupted. LP2 is now read from atomic/words.csv (whole words,
boundary where clause_gid changes). The statistic, model, null and decision rules are unchanged. Both runs are reported.

## T172 (added 19:20 local, before running): where did the words go? Lag scan for a word transposition
T170 came out O4 (no English word order; see REPORT). If the plaintext words were moved by a regular transposition (columnar, rail, block
reversal), English neighbours sit at a fixed printed distance L. Statistic: S_f(L) = mean over printed word pairs (i, i+L) of the English
adjacent-pair PMI of their lengths (first word then second, PMI from all 10 corpus texts, within-sentence pairs); S_b(L) the same with the pair
read backwards. Global sequence (2,896 words, clause marks ignored), L = 1..400; and within-page pairs only, L = 1..40.
Null: 2,000 global word shuffles (within-page shuffles for the page version); z per lag; family P = share of shuffles whose max z over all lags
and both directions is >= the real max. Gate P < 0.01. Controls: an English chunk under (a) columnar transposition width 7 (global), (b) a
per-page columnar transposition with 6-10 rows, must fire; the same chunk shuffled must not.
Amendment T172-1 (19:27 local, after controls, before LP2): the global control (width 7 -> 414 rows) puts the English neighbours at lag 414,
outside the registered 1..400 window, so it could not fire (P 0.44). Global window widened to L = 1..1450 (half the sequence); controls rerun.

## T173 (added 20:40 local, before running): which simple reordering restores English order?
Candidates (each applied to LP2's printed order to propose a plaintext order; each also as its inverse): within every clause: reversal; odd/even
interleave and de-interleave; middle-outwards and its inverse; rotations by +-1, +-2, +-3 and half the clause. Across units: clause order reversed
inside each page; words reversed inside each page; clause order reversed in the whole text. Score: zN of T170 (vs 1,000 within-clause shuffles)
under the forward English model AND under a model trained on reversed English; best of the two per candidate. Gate: z >= 3.5 (about P 0.0002,
Bonferroni for ~40 scores). Controls: an English 2,896-word chunk scrambled by each candidate's inverse must be restored (z >= 5) by that candidate.

## T174 (added 20:40 local): order-free source-text rescan
For each LP2 clause of 8+ words, the best bag-of-lengths overlap (sum of min counts, letter-level lengths) with any same-size window of each of
the 10 T143 texts (Corpus Hermeticum and Book of Lies as length strings). Statistic per text: number of LP2 clauses whose best window shares all
but at most one length (overlap >= n-1). Null: the same count for clauses of held-out English (Sherlock Holmes, Pride and Prejudice), resampled to
LP2's clause sizes, 200 draws. Gate P < 0.01/10 per text. Control: 3 source passages (14, 18, 25 words) planted into LP2 with words shuffled must be found.
Amendment T174-1 (20:55 local, before running): 100 null draws (not 200) to keep the run short; P empirical (floor 0.0099) plus z.

## T175 (added 21:10 local, before running): number-driven word reorderings, incl. Cicada's numbers
Candidates, each in both directions (the map and its inverse), applied to LP2 printed order, unit = whole text / each page / each clause:
- modular decimation: position i <-> (s*i) mod n, every s coprime to n (whole text: s = 2..2895; pages: s = 2..60; clauses: s = 2..40);
- columnar route with s columns (read by columns), s as above, for every n (covers non-coprime steps);
- position classes first: prime positions then the rest; Fibonacci positions then the rest (1-based);
- sort words by a cipher-side number: GP prime sum, rune-value sum, either mod 29, first rune value; ascending/descending; within page and clause.
This covers the T153 Cicada set (2, 3, 5, 7, 8, 11, 13, 17, 21, 29, 107, 153, 167, 229, 503, 509, 563, 569, 666, 729, 761, 841, 1031, 1033,
1229, 1259, 1729, 2131, 2819, 2999) as steps wherever they fit the unit (3301 > 2896 is used as 3301 mod n).
Score: mean English adjacent-pair PMI of lengths (T172), forward and backward; z vs 1,000 shuffles of the same unit structure.
Gate: family-wise. The whole family is run on 200 copies of LP2 shuffled within pages; P = share of copies whose max z >= the real max; P < 0.01.
Controls: English chunk (LP2 page sizes) permuted by (a) page decimation s = 7, (b) whole-text decimation s = 1033, (c) page columnar s = 5,
(d) prime-positions-first per page: each must be the real family max and P < 0.01.

## T176 (added 19:50 local, 2026-10-01, before running): clause composition, real shuffled words vs decoy breaks
If LP2 is real English with words shuffled inside clauses, each clause keeps an English sentence's mix of word lengths. If the breaks are decoys
(or words were reshuffled across clauses), clause contents are draws from the pooled length distribution. Statistics on clauses of 5+ words,
classes short 1-3, mid 4-6, long 7+ (letter-level):
- V_s, V_l: mean of (k - n*p)^2 / (n*p*(1-p)) over clauses for short and long counts (p = pooled share); C_sl: mean standardised product of the
  short and long deviations; Z0: number of clauses with no short word.
Null: words permuted across clauses (clause sizes kept), 2,000 draws; z per statistic; combined score = sum of squared z over the 4.
Calibration first (before LP2 is read): English 2,896-word chunks (10 texts, up to 6 each) and LP1 (letter-level). Power = share of English
chunks with combined P < 0.01. Decision: only if power >= 0.8 does the LP2 result count: LP2 combined P < 0.01 in the English direction =
"English-composed clauses" (favours real words shuffled within clauses); LP2 P >= 0.1 = "i.i.d. clauses" (favours decoys or cross-clause
reshuffle). Power < 0.8: test reported as without power.

## T177 (added 20:25 local, 2026-10-01, before running): do the word lengths carry a message?
Research map check: earlier work compared the length skeleton with texts (B13, T143, T174) but never read it as numbers or symbols. Untested.
1) Distribution: LP2 lengths vs pooled English letter-level tokens, vs uniform digit codings (d+1, d+2, d+3 for d in 0-9). (T110 already ranks languages.)
2) Sequences: LP2 lengths transformed (raw, L-1, L mod 10) vs pi, e, phi, sqrt2 (20,000 digits each), digit strings of primes, Fibonacci, totients
   phi(1..), 3301*n, 1033*n, decimals of 1/29, 1/1033, 1/3301; prime gaps (raw, as values); values mod 10 of primes, Fibonacci, totients.
   Unit: whole text and each of the 8 segments, forward and reversed. Statistic: longest exact run shared at any offset pair.
3) Symbols: parity bits -> bytes (MSB/LSB first, 8 phases) scored by printable-ASCII share and file magic (PK, %PDF, GIF8, \x89PNG, \xff\xd8, BZh,
   \x1f\x8b, -----BEGIN); L mod 29 and L-1 as rune indexes, consecutive pairs (a mod 5, b mod 5) as a 5x5 Polybius square (A-Z without J), pairs
   as base-14 numbers mod 29 -> runes; English letter-trigram score of each output. Order-free scores (IoC) are invariant under shuffling, so only
   order-dependent scores can pass.
Null: 200 copies of LP2 shuffled within segments run through the whole family; gate: real family max (per part) above the copies at P < 0.01.
Controls: in an LP2-shaped synthetic sequence, (a) 40 pi digits as lengths d+1 (0 -> 10) at a random offset must be part 2's top; (b) "LIBER PRIMUS IS THE WAY"
in length parity bits must be part 3's ASCII top; (c) an English sentence through the Polybius pairing must be part 3's trigram top.
Amendment T177-1 (20:50 local): part 3 controls failed (ASCII and Polybius plants not found) because the registered scores averaged over the whole
text and diluted a 23-byte / 50-letter plant. Part 3 rescored as sliding-window maxima (ASCII: printable share over any 16 consecutive bytes;
trigram: mean over any 40 consecutive symbols), same family, same null, controls rerun before LP2. Part 2 is unchanged; its control passed.
Post-hoc check added for the part-2 hit (not registered, so reported as such): a real encoding should keep matching beyond the run.
Amendment T177-2 (20:58 local): the 16-byte printable window saturates at 1.0 by chance (ASCII control P 0.45, no power). ASCII score replaced by the longest run of bytes in [A-Za-z space , .]; controls rerun before reading LP2's part 3.
