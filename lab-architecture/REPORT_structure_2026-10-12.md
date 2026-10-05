# Structure block 6 and the Gutenberg search (12 Oct 2026, 12:22-15:10 local)

Follows REPORT_structure_2026-10-05_afternoon.md (LP2 = real English words in a real punctuation frame, word order destroyed,
one homogeneous cipher). Records in `registry/records/`, code in `tests/<ID>/`.

## Is LP2's text a Gutenberg book?

| ID | Question | Result |
|---|---|---|
| T266 | Is each LP2 sentence a shuffled sentence of some Gutenberg book (same bag of word lengths)? | **No.** 91 sentences of 12+ words against 56,992 English books: no sentence beats all 20 shuffled-LP2 decoys; overall P 0.19. Planted shuffled sentences from three books all found at distance 0. Many LP2 sentences have an exact match somewhere, but decoys have as many. |
| T270 | Does LP2's pattern of sentence sizes (words per sentence) occur in any Gutenberg book? This works even if words were shuffled across the whole book. | **No.** LP2's best run is 6 sentences in a row; shuffled orderings of LP2's own sizes reach 6-8. A planted 168-sentence stretch of Moby-Dick came back whole. |

With T247 (warmth thread: whole LP2 as one shuffled passage) and the quote scans, LP2's text is not a Gutenberg book in any of
these three forms. What remains: a source outside Gutenberg (blocked libraries), a text Cicada wrote, or a respelled one.

## Structure, block 6

| ID | Question | Result |
|---|---|---|
| T271 | Were words shuffled only inside each of the 9 red-opening runs? | **No: the shuffle is book-wide.** The runs have the same word-length mix (z -1.55); real English passages differ (0 of 200 English samples that uniform). |
| T272 | Is LP2's slightly too-even word mix the mark of a columnar or every-n-th-word reorder? | **No.** Those reorders give z about 0 like a random shuffle; LP2 is -2.05. Logged as a small residue (P roughly 0.03-0.1). |
| T273 | Were the red headings left out of the shuffle? | Too few to tell (10 of 16 start with a short word, P 0.10). |
| T274 | Are line-end word splits at syllables (typesetter saw the plaintext)? | **No.** Splits fall anywhere, in both halves alike: same typesetting. |

## The two-key-values-per-skip rule (T267, from the 12 Oct world check)

- Our one-key decoder recovered 18-73% of planted text under Dukotah's skip_by_two loop; a T200-style gate passed 3% of plants.
- The bench now has that loop (coin `pair`, 99.6-100% recovery) and W1 has an optional two-step jump. W1 without it already flags such plants fully, so every key test since 4 Oct covered it.
- Narrowed (independent coin, exact decoders): the older pad, math-stream and generator sweeps listed in registry T267. Not narrowed: programs whose coin is the next draw of the same generator (a discard then burns two draws anyway).
- LP2 alone cannot tell the two loops apart (random key). Not a structure result.
