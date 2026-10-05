# Warmer or colder: graded meters for LP2 (T240-T246, 4 Oct 2026, 16:30-17:25 local)

Thread "Warmer or colder signal". Ask (gahitchi): stop trying to decrypt, understand how LP2 is built, and find a way to tell whether a
signal is getting warmer or colder. Reading taken: build measurements that give a graded score, rising as a guess about how LP2 was made
or where its key comes from gets closer to the truth, instead of another pass/fail decryption. Scripts in scripts/, outputs in results/.
Test ids T240-T249 claimed in lab-architecture/registry/ID_BLOCKS.md (used: T240 key class, T241 fraction-right calibration,
T242 per-page key class, T243 near-miss demo, T244 drift-tolerant meter, T245 plaintext-closeness meter (word and sentence lengths), T246 shuffled-passage scan).

## 1. Why every test so far could only open or close a door

LP2's key behaves like flat random numbers. Under a flat key the ciphertext carries no trace of the plaintext, so a guess is scored only
on the runes it gets right. "Nearly right" therefore has to mean "right on part of the text". A guess that is near in the space we search
(seed 3302 instead of 3301, a similar phrase hashed, the next book on the shelf) is right on no runes at all and scores exactly like noise
(results/w1_nearmiss.json: seed off by one f 0.005, random 0.001). That is a property of generators and hashes, not of our tests: there is
no slope to climb in seed or hash space, for anyone.

A slope does exist wherever a guess can be partly right. Two kinds of question have one:
- **Key guesses that are right on some of the runes** (right key with the wrong skip handling, right key on one page, right key under a
  partly wrong alphabet order, right text in a different edition). Meter W1 below.
- **Questions about the construction** that leave a shape in what we can see without the key: the kind of source the key values come
  from (W2) and the kind of text behind the word breaks (W3).

## 2. W1: fraction-right meter (scripts/w1_meter.py)

A two-state model reads any candidate decrypt and estimates the share of runes where the key is right (f), the longest right stretch and
a likelihood score (LLR, nats; a random guess gives about -105 to -120). `meter_key(c, k)` takes a raw key stream and follows the drift
the skip rule causes, so it needs no coin model at all. `crib_hits(d)` scores the 83 one-rune words (A/I) and 4 contraction endings,
which survives a word shuffle.

Calibration on planted LP2-sized ciphers (results/w1_calib.log, 6 per cell):

| Share of runes right | f read (stretches) | LLR (stretches) | LLR (scattered runes) | Whole-stream average score |
|---|---|---|---|---|
| 0 | 0.003 | -120 +- 2 | -1400 +- 37 | -4.82 |
| 1% | 0.021 | +106 | -1378 | -4.77 |
| 5% | 0.057 | +593 | -1292 | -4.69 |
| 20% | 0.209 | +2,567 | -804 | -4.32 |
| 50% | 0.507 | +6,726 | +1,447 | -3.54 |
| 100% | 1.000 | +13,861 | +11,012 | -2.29 |

- Right stretches are seen from 1% of the text (about one 130-rune stretch); scattered right runes from about 5%.
- A whole-stream average only moves visibly once most of the stream is right. A key right on one full page (240 runes) reads LLR +146 and a
  238-rune stretch on the meter, and -4.77 vs -4.83 on a whole-stream average (results/w1_nearmiss.json).

What is navigable (results/w1_nearmiss.json, w1_drift.json):

| Near miss | Meter reading | Slope? |
|---|---|---|
| Right key, skip rule ignored, 1:1 decrypt | f 0.009 | no, until read with meter_key |
| Same, read with `meter_key` (no coin model) | f 1.000, discard count recovered exactly (387/387) | yes |
| Right key for the first 60% only | f 0.61, stretch 7,780 | yes |
| Right key, alphabet order 10 / 20 / 26 of 29 letters right | f 0.02 (LLR -64 vs -127) / 0.73 / 0.95 | yes, hill-climbable |
| Right key on one page only | LLR +146, stretch 238 | yes |
| Right generator, seed off by one | f 0.02, LLR -105 (= random) | none |
| Right floats, different float-to-rune map | f 0.009 | none |

## 3. W2: key-class meter (scripts/w2_keyclass.py, results/w2_keyclass.json, w2_pages.json)

Key values from a narrow source (letters, digits, dice) are not flat, and the ciphertext then has a shape: the plaintext distribution
convolved with the key's, plus the skip rule. Simulated per class (letter-spelled English, skip rule q 0.807, 3 signs) and scored
against a flat key; calibrated with 40 LP2-sized samples under a flat key and under the class.

| Key value source | LP2 LLR | If flat key | If this class were true | Reading |
|---|---|---|---|---|
| Decimal digit 0-9 | -387 | -442 +- 31 | +354 | cold, excluded |
| Hex digit 0-15 | -102 | -134 +- 15 | +108 | cold, excluded |
| Letter index A-Z | -17 | -31 +- 7 | +26 | cold, excluded |
| Upper / lower-case ASCII codes mod 29 | -27 / -27 | -28 / -26 | +25 / +27 | cold, excluded |
| GP prime of a rune mod 29 | -80 | -92 +- 13 | +84 | cold, excluded |
| Two dice (36) / 52-card deck mod 29 | -15 / -3 | -23 / -9 | +21 / +8 | cold / weakly cold |
| English text as running key; its ASCII bytes; its GP primes | -269; -212; -449 | -285; -210; -454 | +302; +208; +466 | cold, excluded |
| Bytes mod 29, printable ASCII mod 29, base64 mod 29, 2-3 digit numbers mod 29 | within noise | | within noise | no power: indistinguishable from flat |

- Per page (55) and per section (9): no page or section carries one of the excluded key kinds (best z 2.9, family P 0.90; sections best
  z 3.05, family P 0.19).
- Reading: the key values are as flat as we can measure. They come from wide numbers reduced mod 29 or from proper uniform draws (a
  computer generator, random bytes, a pad), not from anything a person writes or rolls in small symbols. This confirms the lab's picture;
  it does not narrow it further. Sub-threshold: LP2 sits about 1-2 sd toward the skewed classes on several correlated rows; not a lead.

## 4. W3: plaintext-closeness meter (scripts/w3_lengths.py, w3b.py, results/w3_panel.json)

T170 and T192 showed LP2's words carry no word order, so the only trace of the hidden text is its mix of word lengths. W3 scores LP2's
2,896 word lengths against 60 texts. P = share of the text's own 2,896-word chunks that are at least as far from the rest of that text
(big texts), or a two-sample permutation P (small texts). Calibration: among 7 large texts, a 2,896-word chunk is matched to its own
text 215 times out of 262.

| Warm (LP2 looks like a sample of it) | G | P | Cold | G | P |
|---|---|---|---|---|---|
| Moby-Dick (Melville) | 30.6 | 0.70 | Cicada's own LP1 prose | 29.3 | 0.004 |
| Leaves of Grass (Whitman) | 36.7 | 0.54 | Cicada's signed messages 2012-2017 | 174.5 | <0.001 |
| Emerson, Essays | 47.1 | 0.44 | Liber AL, Gospel of Thomas, Kybalion | 164-197 | <0.001 |
| The Scarlet Letter (Hawthorne) | 32.7 | 0.39 | Corpus Hermeticum, Book of Lies | 86-123 | <0.001 |
| Ulysses, Call of Cthulhu, Phaedo, Zarathustra | 35-80 | 0.29-0.83 | Tao Teh King, Upanishads, Blake's poems, Paradise Lost | 83-294 | <0.001 |

- Letter-by-letter spelling fits far better than rune spelling with TH, NG, EA as one rune (Moby-Dick G 30.6 vs 154.2), as found before (C8).
- LP2 has few one- and two-letter words (2.9% and 15.5%) and many long ones (mean 4.47 letters): long-word literary prose, not first-person
  or scriptural style. Cicada's own published writing is shorter-worded and is cold.
- Reading (inference, marked as such): either the hidden text is borrowed long-word 19th-century literary English, not Cicada's own
  voice, or the word breaks were laid down from a general English length table rather than from a text. Every occult or scriptural
  source tested so far was already a poor candidate on this measure.
- Limit: a word-length mix is a coarse fingerprint. Many texts share it, so W3 can make a source colder with confidence but can only make
  it "consistent", never confirmed.

### 4b. Sentence lengths agree (scripts/w3_sentences.py, results/w3_sentences.json)

LP2's 168 clause marks survive any reordering inside a clause, so words per sentence is a second order-free trace. LP2: median 13 words,
24% of clauses 5 words or fewer, 16% 30 or more. Same chunk-percentile P as above (chunks of 168 sentences):
- Warm: Emerson P 0.97, Zarathustra 0.70, Moby-Dick 0.50-0.63, Heart of Darkness 0.55, Phaedo 0.44, Scarlet Letter 0.37.
- Cold: Liber AL, Kybalion, Paradise Lost, Swedenborg's Heaven and Hell, Tao Teh King, The Prince, Walden (all P 0.000), KJV 0.023.
- Emerson and Moby-Dick are warm on both traces. With only 168 sentences this trace is coarse.

### 4c. T246: is LP2 a shuffled passage of one of these texts? (scripts/w3_bagscan.py, results/w3_bagscan.json)

A passage whose words were shuffled keeps its exact bag of word lengths, so the source window would match at distance ~0 (positive
control: duplicate copies of the same book in the panel find each other at 0). Scan of every window of every one of the 60 texts, for the
whole of LP2 and for each section, against 30 passages from texts outside the panel. **NULL.** Whole LP2: best window distance 92 (Moby-Dick)
vs 56-138 for passages from texts outside the panel (P 0.23). Sections 7-15: best 10-30, all at outside-text level (P 0.03-0.77 over 8
sections; no section near 0). No text in the panel is LP2's source with its words shuffled, as a whole or section by section. Closes the
whole-text-shuffle reading for these 60 texts (and complements T174, which checked clause-sized windows of 10 of them).

## 5. What this says about the lab's "key-free inference exhausted"

For the key itself: agreed, and now explained. Without partial rightness there is no slope, and the key is flat. For the construction,
W3 gave a new graded reading (what kind of text, and that Cicada's own writing is cold), and W1 widens what each future key test can see.

## 6. Proposals (not run)
1. Bench (for the lab thread): every key test reports W1's f, longest stretch and LLR, not only pass/fail. `meter_key` needs no coin
   model, so re-reading the pad and hash-of-X runners' streams through it covers the escape mechanisms T207 left undecided (filler rune,
   letter swap, shuffled deck) at no extra search cost. Drop-in: scripts/w1_meter.py.
2. Any text the user names can be placed on the W3 scale in seconds (`python3 w3b.py` after dropping a .txt in corpora_extra/).
3. Secret alphabet order is the one construction question with a real slope (W1 alphabet rows), but only once a key is right.

## 7. Second block (4 Oct 17:45-20:15 local): T247 and T248

### T247: LP2 vs every Project Gutenberg book as a shuffled passage, NULL (scripts/t247_library_scan.py, results/t247_*)
Library: the GITenberg mirror on GitHub (repo list from gitenberg-dev/gitberg; Gutenberg itself is blocked here). 72,553 repos: 57,747
English texts scanned, 14,618 non-English or too short, 189 missing. For each book, every window of exactly LP2's word count (and of each
section's) was compared by bag of word lengths, under two tokenizations (hyphenated compounds split, and kept whole; a first run with split
only was discarded after a control showed an exact Moby-Dick passage then scored 34-72 instead of 0).
- Whole LP2 (2,896 words): best 34 (The Duke's Prize), then 36, 38, 38: a smooth tail, no outlier. 1st percentile 82, median 234.
  A true source with the same tokenization scores 0. **No Gutenberg book holds LP2 as one shuffled passage** within a distance of ~30.
- Sections: windows of 158-735 words reach 2-12 by chance in a library this size (best per section sits on a smooth tail), so the
  section scan has no power except roughly for section 15 (best 12 vs next 14, 16). Not a lead.
- Limit: a source that Cicada edited heavily (changed words, numbers written out differently) or that is not on Gutenberg is not covered.

### T248: LP2's sentences are twice as long as Cicada's own (scripts/w4_clause_spacing.py, results/w4_clause_spacing.json)
- Words per clause mark: LP1 median 6 (mean 8.0, none of 30+ words, n 87); LP2's solved pages 71-72 median 6 (n 7); unsolved LP2 median
  13 (mean 17.2, 16% of 30+ words, n 168). Mann-Whitney P 2e-7, KS P 3e-6. Same book, same marks, a different writer's rhythm or a
  different job for the marks.
- Are LP2's marks dropped at random? Undecided. Their spread (CV 0.95) matches random gaps (median 0.96, P 0.57) and also sits inside
  English chunks (median 0.78, P 0.22; Moby-Dick 0.93). Too few 1-2 word clauses for random gaps (7.1% vs 11.3%, P 0.03) and slightly
  few 40+ (P 0.06), so they lean real but cannot be called.

### What the second block adds
- The hidden text, if real, is not Cicada's own voice on two independent traces (word lengths P 0.004, sentence lengths P 2e-7) and
  is not any Gutenberg book shuffled whole. It reads like long-sentenced, long-worded literary or essay prose.
- That leaves three ways LP2's text was made: borrowed prose from outside Gutenberg (or edited), prose written for LP2 in a different
  style, or word and clause breaks laid down independently of any text (decoy layout). The meters cannot separate these; a decrypt can.
