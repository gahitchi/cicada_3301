# How was LP2 produced? Pipeline traces, T170-T172 (2026-10-01, 18:15-19:50 local)

Thread "Structure of LP2 and how it was encoded". Pre-registration: PREREG_T170-T171.md (T172 and two amendments added before the LP2 runs
they govern; one loader bug, see Amendment 2). Scripts in scripts/, outputs in results/.

## 1. The production pipeline, stage by stage, and what each stage leaves behind

| Stage | What we know | Trace in the ciphertext | Status |
|---|---|---|---|
| 1 Compose English text | English (T110 word lengths), quotes, contractions, numbered list, red headings | Only the layout channel survives a uniform key: word lengths, clause marks, ticks, headings | **New (T170): the word order is not English** |
| 2 Prepare the plaintext | Letter by letter (C8: TH is not one rune; no LP1 literal-F rule, J19) | None under a uniform key | Settled earlier |
| 3 Reorder? | Not considered before | Word-length sequence would lose English order | **T170 says yes, or the breaks are decoys** |
| 4 Encrypt | Uniform additive key mod 29; output checked against the previous printed rune across word, clause and line breaks; ~80% discard | Doublet deficit; in-word algebra for per-word keys | T171: no per-word algebraic key |
| 5 Typeset | Greedy character wrap, separators kept (T166) | Line-start glyph bias | Explained earlier |

Order matters for stage 3: the repeat check sees printed neighbours across word breaks (0.23x) and clause marks (1 vs 7.2 expected). A reordering
done after encryption would put unrelated words side by side and restore 1/29 doublets there. So any reordering happened **before** encryption,
on the plaintext.

## 2. T170: the word lengths do not follow English word order

Statistic: a trigram model of letter-level word lengths (plus clause boundaries) trained on 10 English texts; LP2's real sequence vs 1,000 shuffles
of the words inside each clause (N, naturalness) and vs its own reversal (D, direction).

| Sequence | Words | zN | zD | P_N |
|---|---|---|---|---|
| English chunks, forward (46 chunks, 10 texts, held-out model) | ~2,900 | 10 to 20 | 6 to 17 | floor in 46/46 |
| English chunks, reversed | ~2,900 | -5.7 to +1.4 | -6 to -18 | (P_rev floor 46/46) |
| LP1 solved text, letter-level | 714 | 5.9 | 5.2 | 0.001 |
| LP1 ciphertext words as printed (GP spelling, same loader as LP2) | 694 | 4.4 | 3.4 | 0.003 |
| **LP2 unsolved** | **2,896** | **-0.8** | **-0.6** | **0.80** (P_fwd 0.73, P_rev 0.27) |

Outcome **O4 (no word order)**, with calibrated power 1.00. Checks against artefacts:
- Model-free: mutual information of consecutive word lengths. English z 9.4 to 12.3, LP1 z 3.9, **LP2 z -0.9** (P 0.83).
- Readable features (English z in brackets): first word of a clause shorter (-3 to -7), last word longer (+6 to +9), word after a one-letter
  word longer (+4 to +6, "A" + noun). LP2: +0.1, -0.9, +0.1. Two one-letter words side by side: English 0, LP2 0 (null 1.7, no power).
- Every section (8 segments, zN -2.5 to +1.6) and every page (53 pages: mean z -0.09, sd 1.1; English 53-word pages average +2.3).
- A first run split words at line ends (the ~420 words that wrap mid-word became two); that run is kept as t170_real_BUGGY_linebreaks.json.
  It gave the same answer (zN 0.7), but only the corrected run counts.

What still says the words are real English words: their length distribution (T110), the double-tick quote marks (all 15 sit exactly on word
boundaries), and the 3 apostrophes, which fall where English contractions put them (4-rune word split 2+2, 3-rune 2+1, 4-rune 3+1).

**Reading (inference, not proven):** the plaintext words went into the cipher in a non-English order. Two production models fit:
- (a) the English words were reordered before encryption (a word-level transposition layer, invisible to every rune-level test);
- (b) the word breaks were laid down independently of the text (decoy breaks drawn from an English length distribution), with quotes placed on them.
Lengths alone cannot separate (a) from (b); a plaintext can. The shared opening of the p55/p68 quotes (5,7,2,3,4, P ~6e-4, post hoc) sits
awkwardly with a random shuffle and fits better with a deterministic reordering of repeated material, so it stays a lead worth keeping.

Interpretation (marked as such): the 2016 message "its words are the map, their meaning is the road, and their numbers are the direction" reads
naturally as an instruction to rearrange words. That is a reading, not evidence.

## 3. T172: no regular word transposition

If neighbours in the plaintext sit at a fixed printed distance (columnar or rail transposition, block reversal), English length pairs reappear at
that lag. Scan: lags 1-1,450 over the whole sequence and 1-40 inside pages, both directions, vs 2,000 / 1,000 shuffles.
- Controls: English under a width-7 columnar transposition: z 13.1 at lag 415 (P 0.003); per-page columnar with 6-10 rows: P 0.007; shuffled English: P 0.43.
- LP2: global max z 3.34 (lag 925), **family P 0.65**; within pages max z 3.08 (lag 17 forward), **family P 0.07**. NULL.
- Closed: any fixed-lag reordering (columnar read in column order, any width up to half the text; per-page columnar with a fixed row count up to 40).
  Open: keyed column orders, permutations driven by a number sequence, per-clause permutations, and decoy breaks.
- Logged (sub-threshold): lag 17 forward is the top lag in the page scan and third in the global scan (z 3.1 / 3.3).

## 4. T171: no per-word algebraic key

Exact in-word traces, each against 3,000 skip-rule null streams; controls (Moby Dick words cut to LP2's lengths) each fired their own statistic at P 0.001 and the i.i.d. control passed all four.

| Statistic (family it would expose) | Control | LP2 P |
|---|---|---|
| S1 second differences (per-word progressive key a + b*j; T91's marginal survivor) | P 0.001 | 0.19 |
| S2 ratio of consecutive differences (per-word affine m*p + a) | P 0.001 | 0.58 |
| S3 third differences (per-word quadratic key) | P 0.001 | 0.14 |
| S4 in-word equal pairs, lags 2-12 except 5 (per-word substitution / isomorphs) | P 0.001 | 0.30 |

NULL. Closes the per-word progressive key T91 left marginal, plus per-word affine, quadratic and substitution keys. In-word equality by lag,
for the record: lag 4 131 vs 111.5 expected, lag 5 104 vs 72.3 (the known residue), lag 6 32 vs 44.5.

## 5. What this changes

- **Key sweeps are not invalidated.** A correct key on word-shuffled English still reads as English letter by letter: natural English scores -2.14 nats/letter
  under a letter-trigram model, word-shuffled English -2.22, random -4.15. So the reordering does not explain why the sweeps failed.
- **Crib methods that assumed word order lose their footing:** the T143 word-shape scan of 10 source texts (a borrowed passage with its words
  reordered would be missed), the T144 phrase cribs for the shared quote opening, and any multi-word crib. Single-word cribs (A/I, contractions)
  survive under model (a) and fail under (b).
- When a candidate decrypt appears, expect English words in scrambled order, and do not reject it for lacking syntax.

## 6. Next cheap steps (not run)
1. Order-free word-shape scan: redo T143 with bags of lengths per window (multiset match) against the same 10 texts plus LP1. Minutes.
2. Per-clause permutation check: if each clause is a shuffled English sentence, the clause's bag of lengths should look like an English sentence's
   (for example, how many 1-3-letter words per clause, against clause length). The first dispersion check here had no power (English z ~0), so this needs a sharper statistic.
3. Keyed reorderings: rank tests for permutations driven by primes, totients or the word's own GP sum (sort words by key, read back), scored by T170's N.

## 7. Follow-ups run 20:35-21:00 local (T173, T174; pre-registered in PREREG_T170-T171.md)
- Transcription check (coordinator's point 2): LP1 read through the same words.csv path (wrapped words whole, real clause marks) gives zN 4.4; the LP2 run uses the identical path.
- **T173 simple reorderings, NULL.** 12 within-clause reorderings (reversal, interleave/de-interleave, middle-out and inverse, rotations +-1/2/3 and half) and 3 cross-unit ones (clause order reversed per page and in the whole text, page words reversed), each scored by T170's zN under a forward model and a model trained on reversed English. Controls: English scrambled by each inverse is restored to z 20.7. LP2: best z 0.6 (rot+1, backward model), all others -1.3 to 0.4; identity under the backward model 0.2, so reading backwards does not restore order either.
- **T174 order-free source rescan, NULL.** For each of LP2's 113 clauses of 8+ words: does any same-size window of a source text share all but at most one word length (as a bag, ignoring order)? Counts vs 100 draws of shuffled held-out English (Sherlock, Pride) clauses of the same sizes. Controls: 3 shuffled passages (14, 18, 25 words) planted, all found with full overlap. LP2 vs Thomas, Discordia, Liber AL, Emerald Tablet, Blake, Mabinogion, Emerson, Kybalion, Corpus Hermeticum, Book of Lies: z -2.2 to +1.5, smallest P 0.08 (Emerson), gate 0.001. No source passage with its words shuffled inside a clause.
- Limit: T174 assumes a borrowed passage keeps its words inside one clause; a reordering across clauses would escape it.

## 8. T175 number-driven reorderings, incl. Cicada's numbers (21:10-21:20 local), NULL
9,090 candidates, each also inverted, on the whole text, every page and every clause: modular decimation by every step (whole text 2-2895, pages
2-60, clauses 2-40), columnar routes with every column count in the same ranges, prime-positions-first and Fibonacci-positions-first, and sorting
words by their cipher-side numbers (GP prime sum, rune-value sum, both mod 29, first rune) within pages and clauses. The steps include every number
in the T153 Cicada set that fits the unit (2 ... 29, 107, 153, 167, 229, 503, 509, 563, 569, 666, 729, 761, 841, 1031, 1033, 1229, 1259, 1729,
2131, 2819, 2999; 3301 enters as 3301 mod n). Score: English adjacent-pair PMI of word lengths, forward and backward, as z.
- Controls: page decimation 7, whole-text decimation 1033, page columnar 5, prime-positions-first: each recovered as the family's top candidate (z 15.5).
- LP2: best z 3.23 (whole-text decimation 1477 = inverse of 749), family **P 0.73** (shuffled-copy maxima 3.42 +- 0.30). NULL.
- Logged: 17 shows up again (columnar 17 z 3.01, decimation 17 z 2.81), the same thing as T172's lag-17 lead. Sub-threshold.

**Real words or decoy breaks?** The evidence leans to real words, but is not decisive. All 15 quote marks sit on word breaks, which a designer
laying decoy breaks would have had to arrange on purpose. The 3 in-word apostrophes fall at contraction positions (2+2, 2+1, 3+1), but three
cases are too few to weigh. The clean separator is a decrypt: real words give A/I in one-rune words and contraction endings at apostrophes, decoys do not.

Still open after T173-T175: a reordering by a key we have not listed (a keyword-driven column order, a PRNG shuffle), a free reordering across
clauses, and decoy breaks. None of them can be tested from word lengths alone.

## 9. T176 clause composition: real shuffled words vs decoy breaks (19:50-20:05 local), WITHOUT POWER
Idea: if English words were shuffled inside each clause, each clause keeps an English sentence's mix of short (1-3), mid and long (7+) words; decoy
breaks or a cross-clause reshuffle give multinomial mixes. Statistics: standardised variance of short and long counts per clause, their covariance,
and clauses with no short word, vs 2,000 permutations of words across clauses (clause sizes kept).
- Calibration (46 English 2,896-word chunks, 10 texts): power 0.13 (6/46 at P < 0.01), far below the registered 0.8. English leans one way on
  average (short-word variance z -1.53 +- 1.18: English clauses carry short words more evenly than random; long-word variance z +1.52 +- 1.93),
  but chunk to chunk it is inconsistent. LP1 (61 clauses): P 0.34.
- LP2 (136 clauses of 5+ words): z = +1.34 (short), +0.18 (long), -1.03 (covariance), -1.06 (no-short clauses); combined P 0.37.
- Verdict per the pre-registration: no power, so no decision. Descriptive only: LP2's short-word z sits about 2.4 English sd from the English mean,
  on the i.i.d. side, a weak lean toward decoys or a cross-clause reshuffle. Not evidence.

## 10. T177 do the word lengths carry a message? (20:25-21:05 local)
Research map check: the length skeleton had been compared with texts (B13, T143, T174) but never read as numbers or symbols.
- **Part 1, distribution.** LP2 lengths sit close to English running text (G 71 vs Pride and Prejudice) and nowhere near a uniform digit coding
  (G 3,170 for digit+1, 5,049 for +2, 20,891 for +3). A message written as one digit per word would not look like this, so any channel would
  have to be a sparse one riding on English-shaped lengths.
- **Part 2, sequences** (raw, L-1, L mod 10; forward and reversed; pi, e, phi, sqrt2, digit strings of primes/Fibonacci/totients/3301n/1033n,
  1/29, 1/1033, 1/3301, prime gaps, primes/Fibonacci/totients mod 10; longest shared run). Control: 40 planted pi digits found (run 16, P 0.005).
  LP2: longest run **13** (lengths-1 at words 1143-1155, page 35, = digits "2222611522271" of the concatenated multiples 1033 x 2154..2156).
  Family-wise P 0.002 (1,000 shuffled copies; 4 reached 12-13). **Formally passes the gate, but fails the post-hoc continuation check:** a real coding would keep
  matching past the run, but the next 40 words match 11/40 (5.9 expected) and the previous 40 match 4/40. The run is mostly 3-letter words (digit 2)
  meeting the "222" stretch of multiples near 2,225,000, and the multiplier 2154 means nothing. Reading: chance, not a channel. Logged as a lead, nothing more.
- **Part 3, symbols** (parity bits to bytes, 2 bit orders x 8 phases; pairs as base-14 bytes and runes; 5x5 Polybius pairs; lengths as rune indexes;
  file magic). Two amendments before LP2 was read (whole-text averages diluted the plants; then a 16-byte printable window saturated by chance);
  final controls: ASCII plant found (23-letter run, P 0.005), Polybius English plant found (P 0.005). LP2: longest letter run 7 (P 0.58),
  best 40-symbol trigram window P 0.53, one 2-byte gzip header near the end (P 0.10, chance). NULL.
Verdict: no message in the word lengths under these codings. The word-order finding is not explained by a length channel of these kinds.
