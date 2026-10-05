# Own-assumption block 4, 5 Oct 2026 (07:05-12:45 local)

Lab thread "Architecting the research lab". Every test has a registry record, a research-map line and tests/T25x/.

| Test | Assumption (own) | Result |
|---|---|---|
| T250 | Shared key per page (T238) but the plaintext alphabet or language is unknown (letter law learned) | No power: with a free letter law, noise fits beat the true key on the page heads |
| T251 | The 13 red-drop-cap sections share one key, restarted at each drop cap, with any constant per section (last night's open item) | NULL: vig P 0.36, beau P 0.69 against 100 nulls; planted keys found 4/5, about 300 nats clear of the nulls |
| T252 | A short pad reused in a cycle (last night's other open item), retried with word scoring | Still no power: the heads of each pass start mid-word and drift, so noise fits match the true key |
| T253 | Section 1 is a 27x27 square: grid key plus plaintext written in another order (columns, boustrophedon, reversed) | NULL for 27x27 (P 0.77/0.30; plants 3/3). 9x81 and 81x9 too weak; one 81x9 reading at P 0.02 uncorrected is gibberish |
| T254 | The key restarts at each of the 13 picture-run starts (pictures mark LP1's cipher changes), any constant per run | NULL: vig P 0.66, beau P 0.46; planted keys found 4/5 |

## New instrument: whole-word scoring
LP2 keeps its word separators, so a right decrypt must be English words of the printed lengths. Scoring whole words
(tests/T251/wordscore.py) separates English from noise by about 5 nats per rune, against about 1.3 for letter trigrams.
That turns 13-unit questions that letter models could not decide (noise fits beat the truth) into clear ones.
It does not help where units start mid-word or drift inside the scored window (cyclic pads).

## Still open
- Cyclic pads with periods above 97 (needs a crib or a full-pass alignment method).
- Plaintext alphabet secret or non-English with a shared key (needs word-level constraints in an unknown language).
