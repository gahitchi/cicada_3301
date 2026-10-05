# Structure block 5: how LP2's visible layer was put together (5 Oct 2026, 13:00-17:05 local)

Frame from the user (13:00): structure first, decryption after. Every result below is about how LP2 was built, with its null.
Tests T255-T264, records in `registry/records/`, code and results in `tests/<ID>/`.

## The structure in one paragraph

LP2 is built from **real English words** (real word breaks, real apostrophe endings) set inside a **real punctuation frame**
(sentence marks and quotation marks placed like ordinary English prose), but the **order of the words has been destroyed**
everywhere in the book, by something that behaves like a random permutation, not a sort or a transposition. The cipher
layer on top is **one homogeneous system**: its statistics do not change at any page, including the 9 red-opening pages
where the solved half changes cipher.

## Findings

| ID | Question | Result | Numbers |
|---|---|---|---|
| T255 | Which construction of the word layer fits: ordered prose, words shuffled in sentences, in blocks, globally, or random marks? | **Ordered prose rejected; shuffled forms fit** | Ordered: Mahalanobis² 19.1 on 7 df, P 0.008 (pre-registered exclusion bar 0.001 not reached). Shuffled in sentence: P 0.61. Adjacent length MI z -3.1; sentence-final words not long (-0.24 vs English +1.13 and LP1 +1.70). Same in LP1 rune spelling (P 0.012). |
| T256 | Are the sentence and quote marks real punctuation or decoration? | **Real** | 8 of 14 double quotes sit beside a sentence mark vs 0.81 by chance (P 3e-7), in English patterns (. " and " .). Sentence ends fall on full line ends as in LP1 (15 vs 6.3; LP1 14 vs 4.5): same typesetting habit. |
| T257 | Does any part of LP2 still read as ordered prose? | **No** | All 8 sections from page 18 on lean shuffled; total log-likelihood ratio -15.3. Only pages 15-17 lean ordered, not significantly (158 words). |
| T258 | Are the word breaks real or decoys laid over the stream? | **Real** | All 4 apostrophes sit exactly one rune before a word end, as in 's / 't / 'd. Decoy breaks would give that 28% of the time each: P 0.006, likelihood ratio ~98 for real words. |
| T259 | Were the words reordered by a whole-book columnar transposition (2-60 columns)? | Not found | LP2 P 0.48; weak power (planted transpositions flagged 7/12). |
| T263 | Were the words sorted inside sentences (alphabetical, gematria, letter value, last letter)? | **No** | Every sort leaves length correlations (MI 0.053-0.29); LP2 has 0.0204, exactly the random-shuffle level (0.022 ± 0.003). |
| T264 | Does any local order survive (repeated phrases)? | **No** | Repeated length 4- to 8-grams at shuffle level (5-grams 261 vs 292). The two quotes that open with the same lengths (p55, p68) are one of LP2's ~260 chance 5-gram repeats. |
| T265 | Shuffled inside each sentence, or across the book? | Leans across the book, weakly | Short/long/mid word counts per sentence are spread exactly as a book-wide shuffle gives (1.02/0.97/0.99 vs 1.00/0.98/1.01), not as real sentences (0.83/1.20/1.12); about 7:1, not decisive. |
| T262 | Red-opening rule (side lane, verified here) | **Holds on the solved half** | Rechecked from atomic data: runs start exactly on pages with red ink on line 0 (17/17; red runes 5-16 vs 0). LP2's 9 such pages: master 15, 18, 23, 30, 38, 42, 48, 55, 69. |
| T261 | Does the cipher change at those 9 pages? | **No visible change** | Doublet (skip-rule escape) rate per run 0.005-0.011, more uniform than random page cuts (P 0.88); rune frequencies P 0.54; adjacent differences P 0.13. |
| T260 | Is one key restarted at the 9 red-opening pages (any shift per run)? | **No** | Word-scored depth attack, 36 runes per run: vig P 0.04 (below the 0.01 bar, under the independent-key bar, decodes to gibberish), beau P 0.59; controls 4/5. With run 8 split at page 68: P 0.54 / 0.32, controls 5/5, so the 0.04 was chance. |

## What this means for decryption

- Word order is gone, so any attack or source search that uses phrases or n-grams across words is mis-specified. The
  order-free whole-word scorer (T251) is the right instrument; earlier phrase-crib lanes are weaker than they looked.
- The decoy-break branch of the old fork (T170/T192) is now disfavoured (T258); "no plaintext at all" is disfavoured
  by the real punctuation frame (T256). Remaining reading: real words, reordered before encryption.
- Whole-LP2 shuffled-passage scans (warmth thread T247, Gutenberg; quote-scan ELTeC) already cover a source that is one
  contiguous passage. A sentence-by-sentence bag-of-lengths scan would cover a collage of sentences; it has not been run.
- A red-opening page could still start a fresh random key of the same kind; that is invisible key-free (T261) and is
  how the solved half mostly works (a new key per run).

## Numbers that look "sacred" (descriptive only)

The 9 runs are 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008 and 308 runes. 729 = 3^6 and 1729 is the Hardy-Ramanujan
number; 1021 and 1433 are primes. With nine numbers in this range, a few "notable" ones are expected by chance; no test
was made (numerology lane closed).

## Open

- Shuffled within sentences vs across the book: leans book-wide (T265, ~7:1), not decided.
- Whether the shuffle is keyed (a permutation that the key or a hint would undo) cannot be seen key-free.
- 7-word length repeats 12 vs 6.3 (P 0.066), scattered; logged, not a lead.
