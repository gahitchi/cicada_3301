# T92 Prime and totient streams (alone and added to the solved word keys) under the exact collision rule (pre-registered 2026-09-30, before any run)

Thread "Which cipher fits the unsolved pages", follow-up to T91 (only a random-looking key + collision redraw survives; the book-derived members are
the prime / totient streams without the F rule and their sums with DIVINITY).

## What is already closed, and what is new
Closed before: primes and phi(p) as keys from index 0, 3 signs, continuous or restarting at each of the 55 page starts, skip-aware (T34b/J3), reversed (T66);
any map f(S(i+o)) with offsets <= 1000 but no drift (T11/B2); DIVINITY and all printed solved words as repeating keys (T60). All used a decoder that allows a key
skip at ANY rune with a penalty (vit.c), which is loose: noise paths can skip wherever it helps.
New here:
1. **Rule-aware decoding.** Under "advance the key when the output would repeat the previous rune", a skip at rune i with key index t is only possible when
   decrypt(c[i-1], k[t]) == decrypt(c[i], k[t+1]) (the rejected output equals the previous rune). That holds at ~1/29 of positions by chance, so decoding is
   almost deterministic: a small beam branches only at those points. Rule adv2 (skip two): decrypt(c[i-1], k[t]) == decrypt(c[i], k[t+2]).
   A deterministic always-advance rule cannot be the whole story: it leaves no doublets and the pages keep ~19% of expected doublets; the fitted rule (q ~0.8)
   is what the beam models (it may or may not take a skip at a branch point). Chained double collisions are ignored (rate ~0.1%).
2. **Any stream offset** (the stream can start at any prime index, not only at 2), in both directions, with a constant shift a (0-28), which covers
   primes vs phi(p) = p - 1, Atbash-then-stream (sign k - c) and Atbash+3.
3. **Sums with the solved word keys**: k_t = P[o + dir*t] + a + s*W[(t + phase) mod L], W = DIVINITY (8) or FIRFUMFERENFE (13), s = +-1, every phase.

## Search space
- Stream P = primes mod 29 (index 0 = 2). Offsets o: 0..19,999 for the plain stream, 0..999 for the word-key sums. Direction +1 / -1.
- Sign modes: p = c - k, p = c + k, p = k - c. Shift a: 0..28. Rules: adv, adv2.
- Starts: every LP2 page start (55), every segment start (9), every red-heading start in the unsolved pages, deduplicated.
  (A stream running continuously from an earlier start reaches every later start at some offset, so these starts also cover continuous streams.)

## Decoder and scoring
- Stage 1: beam decode (width 32, branch only at rule-consistent points) of the first 60 runes after the start, scored by a book-spelling trigram model
  (TH EO NG OE AE IA/IO EA one rune) trained on Pride and Prejudice + Moby Dick (GITenberg). Early abandon after 30 runes below -3.4 nats/trigram.
  Keep the top 2,000 candidates overall.
- Stage 2: re-decode the kept candidates over 300 runes; score with both detectors: the book-spelling model and a letter-level model (digraphs split),
  same training text. (The t37-t40 scripts depend on files outside the shared folder, so the two detectors are rebuilt here to the same definition.)
- Pass bar (fixed): stage-2 book-spelling score > -3.0 (English ~ -2.3, random ~ -3.9 over 300 runes), and above the best of the null run.
- Null: the whole pipeline run once on a synthetic ciphertext (i.i.d. key + collision redraw q 0.8 on held-out Sherlock Holmes plaintext, real word lengths).
- R8 check on anything that passes: key difference at the three R8 5-gram pairs (residue-retest report).

## Positive controls (must pass)
Six plants: 300 runes at a chosen start replaced by an encryption (collision rule, q 0.8) of Holmes or solved-LP plaintext under random variants
(offset, direction, sign, shift, rule; two with a DIVINITY or FIRFUMFERENFE sum). Search restricted to the plant's start but over every other parameter.
PASS if every planted key is the top stage-2 candidate with a score > -3.0.

## Amendment 1 (calibration, before controls or real run)
The rebuilt book-spelling model (add-0.1) gives held-out English -2.33 and random runes -5.42 per trigram (the older t24 model gave random ~ -4.0).
So the stage-1 abandon is moved to -4.0 (after 30 runes) and the stage-1 keep threshold to -3.6; the pass bar (-3.0 over 300 runes) is unchanged.
62 distinct starts (55 pages, segment starts, red-heading starts).
