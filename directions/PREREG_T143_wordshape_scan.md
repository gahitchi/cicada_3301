# PREREG T143: known plaintext by word shape against the user's source texts (2026-10-01, written before any upload arrived)

Thread "Where to move next", direction A (chosen by the user on the decision card). Script: `scripts/t143_wordshape_scan.py`.

## Question

Does any passage of the uploaded texts (Liber AL, The Book of Lies, The Kybalion, Corpus Hermeticum with the Emerald Tablet, Gospel of Thomas,
Principia Discordia, or anything else the user adds) have the same run of word lengths as the unsolved pages? Word lengths pass through the whole
LP2 cipher unchanged, including in-word anagram or letter substitution of the plaintext, so a match gives the plaintext of that passage and exact key
values (input for T142).

## Method

- LP2: 2,896 word lengths in reading order (fplib WORD). Source: letters only, apostrophes dropped (LP2 contractions carry no rune for the
  apostrophe), digits dropped. Two spellings: letter by letter (T110's finding) and book spelling (digraph runes).
- Statistics over every alignment: longest exact run of equal lengths, and best 20-word window (matches out of 20); LP2 forward and reversed.
- Quote-anchored: each of the 7 quoted passages (atomic/derived/quotes.json; 4, 5, 2, 14, 13, 34, 14 words) against every source position.

## Nulls and gates (fixed now)

- Whole stream: 200 nulls per source and spelling, half with LP2's word order shuffled against the real source, half with matched-size chunks of
  unrelated English (Holmes, Moby-Dick, Pride and Prejudice). P = (1 + #null >= observed) / 201.
- Quote-anchored: 100 matched-size unrelated-English chunks per source and spelling.
- **Candidate:** P < 0.005 on the run or window statistic (observed above every null), or a quote-anchored P < 0.01 on a quote of 13+ words.
  Family: up to 6 texts x 2 spellings x 2 orientations; with 200 nulls the per-test floor is P 0.005, so a candidate must also exceed every null
  by a margin and is then checked by reading the passage against the page.
- **Confirmed:** the candidate passage, as plaintext, is read and found to fit the page context (word breaks, clause marks, neighbouring quotes);
  then its key values go to T142.

## Calibration (run before uploads; results/t143_calibration.json)

- Null longest run: max 11 / 13 / 12 words for 8k / 30k / 100k-word texts (p99 10 / 11 / 12). Best 20-word window: max 15-16 of 20.
- Planted passages in a copy of LP2: 16, 20 and 34 words found at the exact position with runs 16, 20, 34 (above every null); a 12-word plant is found
  (run 13) but does not stand out from the null. **Power: passages of about 16+ words, or the 34-word quote; the 13-14-word quotes are borderline.**

## Observation logged before the scan (post hoc, not a test)

Two of the five quoted passages with 5+ words open with the same five word lengths: page 55 (14 words: 5,7,2,3,4,6,...) and page 68 (14 words:
5,7,2,3,4,10,...). For random openings the chance is about 0.0005-0.0007 (5 quotes, 10 pairs; per-pair 4.5e-5 empirical on LP2's own lengths).
Found by looking, so it cannot pass a gate; it suggests a repeated formula opening two speeches. Any phrase of lengths 5,7,2,3,4 the user finds
convincing gives ~21 crib runes in each quote for T142.

## Results (2026-10-01, run exactly as pre-registered; results/t143_scan_batch{1,2,3}_*.json)

| Source (directions/sources/) | Words | Longest run fwd/rev (null max) | Best 20-word window fwd/rev (null max) | Smallest P |
|---|---|---|---|---|
| Gospel of Thomas, Lambdin (user upload) | 5,225 | letter 8/9 (12), book 8/10 (11) | 13/14 (15), 15/14 (16) | 0.065 |
| Principia Discordia (Loompanics) | 20,081 | letter 10/9 (11), book 9/9 (11) | 14/13 (16), 13/15 (16) | 0.095 |
| Liber AL vel Legis (all 220 verses) | 6,003 | letter 8/8 (11), book 8/10 (11) | 13/13 (15), 14/15 (15) | 0.035 |
| Emerald Tablet, Newton + 12th-c. Latin | 469 | letter 8/7 (10), book 7/7 (10) | 11/12 (14), 12/13 (14) | 0.244 |
| extra: Blake, Marriage of Heaven and Hell | 4,608 | letter 7/8 (11), book 8/8 (11) | 13/14 (15), 13/12 (15) | 0.189 |
| extra: Mabinogion (Guest) | 107,933 | letter 11/9 (13), book 11/10 (13) | 14/15 (16), 14/15 (16) | 0.184 |
| extra: Emerson, Essays | 92,362 | letter 10/11 (12), book 9/11 (13) | 15/14 (16), 14/15 (17) | 0.060 |
| The Kybalion (PG 14209, user upload 09:22) | 34,302 | letter 9/8 (11), book 9/11 (11) | 14/15 (15), 13/14 (15) | 0.010 |
| Corpus Hermeticum, Mead (user's computer, lengths only) | 51,522 | letter 11/9 (12), book 10/9 (12) | 14/14 (16), 15/15 (16) | 0.0099 (quote) |
| The Book of Lies, Celephais ed. with commentary (user's computer, lengths only) | 24,848 | letter 9/8 (11), book 8/9 (12) | 14/13 (15), 14/13 (15) | 0.248 |

Quote-anchored (7 quotes per source and spelling): smallest P 0.04 (page-55 quote vs the Emerald Tablet, book spelling, 9 of 14,
null max 9); the 34-word quote never beats its null (best 17/34). 64 whole-stream and 64 quote-anchored tests, smallest P 0.010 / 0.04,
as expected by chance. The 0.010 is the Kybalion in book spelling with LP2 read backwards: an 11-word run equal to the null maximum (not above
it), LP2 words 1630 down to 1620 against "THE ALL In THE ALL indeed do we live and move"; reversed word order is not a plaintext reading, logged only. **NULL: no candidate.** No passage of these texts is the plaintext of any 16+-word stretch of LP2, in either
spelling or direction, including with in-word anagram or letter substitution.

### Corpus Hermeticum and Book of Lies (2026-10-01 10:00)

Read on the user's computer (Remote Control): pdftotext, page-number lines and lines repeated 5+ times dropped, then the same normalisation and
book-spelling count as here (book count verified identical to fplib on the Kybalion, 0 differences). Only the two length strings came across, in
checksummed parts (all sha256 matched); scanned with `scanlens`. Whole stream: null for both.

**One quote-anchored candidate, rejected on reading.** Hermeticum, letter spelling, page-55 quote: 11 of 14 lengths at word 2279, above all 100
nulls (null max 10), P = 1/101 = 0.0099, which meets the pre-registered quote gate. The passage is "hymns intent on Him with ardent love. And ere
they give up the body" (CH, Mead, words 2279-2292): it starts mid-sentence, crosses a sentence break, and differs at 3 of 14 words (intent 6 vs 7,
up 2 vs 4, the 3 vs 5). A real borrowed passage passes word lengths through exactly, so this is not the plaintext. With 80 quote-anchored tests
across 10 texts at a floor of 1/101, about 0.8 such hits are expected by chance. Book spelling gives only 10/14 there.

**Overall T143 (10 texts: 80 whole-stream + 80 long-quote tests): NULL.**
