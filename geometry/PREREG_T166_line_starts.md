# PREREG T166: what makes the first runes of a printed line different (R29) (2026-10-01 18:00 local, before any run)

A. Skip rule across line breaks. Doublet rate c_i = c_{i-1} for i = first rune of a line (pairs across a line break, split into same page /
   across a page), vs pairs inside words and pairs across word breaks inside lines. Line-by-line encipherment predicts ~1/29 (3.45%) at line
   breaks vs ~0.66% elsewhere. Test: binomial/Fisher vs the in-line across-word rate. Gate P < 0.01.
B. Is it layout? (i) On solved pages (LP1 + LP2 solved) compare first-two-place runes with the rest for ciphertext, plaintext and key
   (key_diff), with permutation nulls. (ii) On LP2, the right comparison set: line starts are always word starts, so compare col-0 runes with
   other word-initial runes (C > 0), and col-1 runes with other second-of-word runes. If line starts equal ordinary word starts, R29 is a
   word-start effect (and then itself needs explaining, since a random key hides word position).
C. What could col 0/1 be? For runes at col 0 (and col 1), decode under (a) a constant shift s (0-28), modes c-s, s-c; (b) key = f(line) for
   line in page, global line index, page number, page+line, mod 29, both modes; (c) key = previous line's last rune / first rune / last two
   runes (autokey across the break), both modes. Score: log-likelihood of the decoded runes under English word-initial frequencies (col 0)
   or second-letter frequencies (col 1) from the solved LP plaintext plus Pride and Prejudice (book spelling). Null: same max over all
   variants with col-0 runes replaced by random other word-initial ciphertext runes (1,000 draws). Gate P < 0.01 (family over variants).
   Controls: plant English with a constant shift at col 0 and random key elsewhere; plant key = line-in-page at col 0.
Run length: minutes.

## Amendment 1 (after A and B, before C)
B found that the atomic layout is greedy CHARACTER wrap (words break across lines in 420 of 594 lines), not the word wrap my earlier simulations
used. Added test B2 (t166_col0_truncation.py): expected first-rune distribution = book unigram truncated to glyphs that would not fit the gap
left by the previous line (pixel right limit 1799-1803, logistic softness 1.5 px). If col 0 matches this, R29's line-start part is layout, and
C (decoding col 0) is dropped. Also re-ran the pre-registered T162 family with the first and last rune of every line removed (t162_clean.py).
