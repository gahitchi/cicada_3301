# T436-T437: the CicadaSolvers "reused key from the red heading" claims (30 Dec 2026)

Source: the user's summary of bb's forum post "LP2 Reverse-Engineering" (7 Dec) and the AI-channel reproductions (Waykian, rafazaba, Mark). The post itself sits on Discord, which this project cannot reach, so the claim was rebuilt from the summary (prereg.md). Their pages 15-22, 33-39, 54-55 are our `pg` column, i.e. img 17-24, 35-41, 56-57.

## T436 Key copy or mirror counted from a red-heading end: NULL
If a key stretch is copied, the rune differences across the two stretches equal plaintext differences, which are not flat. Score: one window starting at each of the 13 red-heading ends (64 to 2,048 runes), set against every other window as a copy or a mirror, in two forms: our model (rune index differences) and bb's model (first differences c[i]-c[i-1], compared through prime values). Best score over the whole family per anchor. Plaintext profile = LP1 letter frequencies (assumption). Partners closer than the window length are excluded, so the lag-5 echo and the near-even equality (both within 6 runes) cannot make a hit.

| | count |
|---|---|
| Heading ends tested | 13 (half A 8, half B 5) |
| Best heading end (img 50, second heading) | z 5.18; machine books reach it at that spot 15 of 200, LP2 starts 59 of 992 do as well |
| Best heading end anywhere vs whole-book best in machine books | machine books reach LP2's best 123 of 200; rune shuffles 125 of 200 |
| Heading ends in LP2's top 99 of 992 starts | half A 0 of 8, half B 1 of 5 |
| Heading ends that beat 190 of 200 machine books | 0 of 13 |
| Claimed zones: img 17, 20, 20, 23 / 56, 57 | ranks 235, 898, 396, 191 / 836, 433 of 992: ordinary |

Planted controls (key copied after a heading, found = beats 190 of 200 machine books at that spot): 500 runes 6/10 (our form) and 10/10 (bb's form); 1,000 runes 10/10 and 10/10; 2,000 runes 10/10 and 10/10.

Reading: a copied or mirrored key stretch of 1,000+ runes after any red heading would have shown; none does, and heading ends are no better than any other place in the book. The claimed zones span 2 to 8 pages (about 500-2,000 runes), inside what the test sees. What it cannot see: copies under 500 runes, and copies whose alignment slips (key skipped at redraws), which T210 already found untestable without the key. Their "English-like letter frequencies" in the zones are what any max-over-partners search finds: machine books with no copy at all reach the same scores.

## T437 PDD153 on rune differences (the suggested fair test): NULL
The PDD153 operator (key PDTH, word reversed, key minus cipher) run on the first differences of the 153-word PDD body instead of the runes, all 24,389 three-rune keys as the control (as in T71). Dictionary hits of 3+ runes: index form PDTH 1 word, 21,423 keys do as well (mean 2.1, best 9); prime form PDTH 3 words, 6,720 keys do as well (mean 1.8, best 8). Check: on the plain runes PDTH still gives its 4 words, as in T71.

## Other claims, from existing results (no new run)
- Cipher model "previous rune + prime value + key": with a random key this is the same as a random additive key (it differences the same stream); autokeys were closed in T91. Not a new model to test.
- Doublets 86 vs about 446: same as our count (86 vs 447).
- "Spaces added after encryption, words not real": against it stand T258 (all 4 apostrophes sit one rune before a word end, at contraction places) and T256 (quotes sit at clause marks), plus the word-length fit to English letter spelling. The summary gives no evidence for bb's side that beats these.
- "Red headings start the key counters": not supported by T436; the red-opening rule (solved pages change cipher only on red-first-line pages) remains our own grounds for that.
- "No message at all" (bb, 30-55%): T422 shows the fingerprints are the same with random plaintext, so the fingerprints cannot decide it either way.
- "A collection of loose ends" (page 49-51 table errors): not reachable here (Discord); not checked.

Scripts: t436.py (85 s on 4 cores), ../T437/t437.py (10 s). Results: result.json in each folder.
