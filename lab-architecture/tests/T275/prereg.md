# Block 7 pre-registration (12 Oct 2026, 20:10 local), written BEFORE any word count per red-opening run was computed
Structure first. Runs = the 9 red-opening runs (T262): master pages 15, 18, 23, 30, 38, 42, 48, 55, 69 to the end.

## T275 Were the runs cut to designed sizes?
Designed set D (fixed now): perfect squares, perfect cubes, powers of 2, powers of 3, multiples of 29, multiples of 100,
and the Cicada numbers 1033 and 3301. Statistic: how many of the 9 runs' WORD counts fall in D (rune counts are already
published, 5 Oct, so they are reported but not tested). Null: 20,000 random 9-way partitions of LP2 at page starts
(first run starts at page 15, 8 random inner page starts), same count. Decision P < 0.01.

## T276 Does every red-opening page start a new sentence?
Statistic: of the 8 inner red-opening pages, how many have the previous page ending on a sentence mark (the last word of
the previous page is sentence-final). Null: the share of all other LP2 page ends that fall on a sentence mark (binomial),
and random 8-page sets. Decision P < 0.01.

## T277 Did the shuffle leave some slots in place (anchors)?
(a) Sentence-first slot: likelihood of LP2's 168 sentence-first word lengths under the English sentence-initial length
profile vs under LP2's own overall length distribution (log-likelihood ratio). Calibration: English chunks shuffled
book-wide (B) vs shuffled except the first word of each sentence kept (anchored). Synthetic LP2 null: LP2's lengths shuffled
book-wide under its own frame. (b) Words inside quote spans (7 spans, 86 words): ordered-English adjacent word-length model
(bigram LLR vs independent) summed over adjacent pairs inside spans; null: LP2 book-wide shuffles under the same frame;
calibration on English with quote spans kept in order. Decision P < 0.01 each.
(T255 already covers the sentence-final slot.)

## T278 Were the sentences reordered too? (replaces the doubled-rune item: T204 A1 and T207 B4 already show escapes are
not tied to word breaks or line ends)
In real prose consecutive sentence sizes are correlated (long sentences cluster; paragraphs). If LP2's frame is a real
text's frame in its own order, consecutive sentence sizes keep that correlation; if sentences were shuffled too, it is gone.
Statistic: Spearman correlation of consecutive sentence sizes (words), lag 1, and the mean over lags 1-3. Reference: 2,896-word
English chunks (same corpora as T255), ordered vs sentence-shuffled. Null for LP2: 20,000 random orders of its own sizes.
Decision: LP2 vs its own permutation null, P < 0.01 for "order kept"; report where LP2 sits between English ordered and
sentence-shuffled.

Disclosure (added at once, before running): T271 (today 12:30) printed the run word counts as a by-product
(158, 255, 383, 437, 224, 326, 378, 669, 66, with words assigned to the page they start on). They were not examined for
designed numbers then; the list D above was fixed without looking at them again. Treat T275 as semi-blind.
