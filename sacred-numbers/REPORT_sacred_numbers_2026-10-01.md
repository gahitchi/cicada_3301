# "The key isn't random; everything has a beginning and an end; sacred numbers rule it" (2026-10-01)

Thread "Sacred numbers key". Pre-registration: PREREG_T150-T151.md (T150, T151, Amendments 1-2, T152). Scripts: scripts/. Results: results/.

## 1. Reading the idea (interpretation, marked as such)
- *Beginning and end.* Alpha and Omega ("I am the beginning and the end", Rev 22:13); the ouroboros; the Tao "returning is the motion of the Tao";
  the Hermetic "as above, so below" (mirror). In LP itself: the AN END key is a number stream with a beginning (the first prime) and a printed end;
  3301 read backwards is 1033 (both prime, an emirp pair) and the p56/57 window turns one into the other. Read concretely, "beginning and end"
  suggests (a) a key that starts at a defined point and runs once to the end, (b) a key that reads the same from both ends (a mirror), or
  (c) a closed cycle (the circle).
- *Ruled by sacred numbers.* Primes and their totients (LP1 already uses them), 3301/1033, 29 (the rune count, itself prime), 13 and 17
  (cicada cycles), Fibonacci periods (8, 13 in the solved keys, R21).
- *Not random.* Our tests never said the key is random. They said it looks random to every statistic we have. A deterministic mathematical
  sequence can look exactly like that (the primes mod 29 do), so the user's claim is not contradicted by anything measured. What the
  measurements do say is which kinds of mathematical construction are possible.

## 2. What follows from what we already know (reasoning, no new run)
1. **Any visible regularity is ruled out.** T91 excludes every key whose structure a statistic can see: Fibonacci, square and triangular numbers
   mod 29 (all periodic mod 29), progressive keys, word keys, periodic keys up to 97. So if sacred numbers rule the key, they rule it through a
   sequence that looks random mod 29.
2. **The closed circle is ruled out.** Any recurrence whose state is one number below a sacred modulus m (3301, 1033, 1729, 666, 153, 841 = 29^2 ...)
   must repeat within m steps (second-order recurrences within ~6m). Periods up to 97 are excluded by T91 and the periodic lanes; periods from
   ~100 to ~6,500 by T111's drift-aware key-reuse test. So "beginning and end" cannot mean a small cycle that returns inside the book. The
   construction has to be an open sequence (primes, totients, digits, arithmetic functions) or a generator with a large state.
3. **This is exactly the LP1 pattern.** AN END's key was φ(p_n), an open sequence with a start, a skip rule (at F) and nothing else. The LP2
   fingerprint is the same shape: one open stream, plus a skip rule. What differs is the skip rule (repeat-avoidance with a 1-in-5 escape) and
   the stream, which is not φ(p_n) or ±p_n + a from any start we tried (T92, T112).

## 3. New tests (pre-registered, controls first)
### T150 Is the 1-in-5 escape a counting rule? No: every counting rule is excluded, the coin fits
If a sacred number decided which collisions escape (every 5th collision, prime-numbered collisions, a counter per page), the 86 surviving doublets
would be spaced far more regularly than chance. They are not. 20,000 simulations per rule (results/t150.json):
| Statistic | Real | Coin (q 0.19) | Every 5th collision | Prime-numbered collisions |
|---|---|---|---|---|
| Doublets | 86 | 87.4 (P 0.94) | 91.5 | 88.4 |
| Gap regularity (CV of gaps) | 0.94 | 0.98 (P 0.79) | 0.45 (P < 0.0001) | 0.73 (P 0.0004) |
| Share in first half | 0.47 | 0.50 (P 0.52) | 0.50 | 0.56 (P < 0.0001) |
| Page dispersion | 1.08 | 0.99 (P 0.59) | 0.32 (P < 0.0001) | 0.64 (P 0.0007) |
All 184 counting rules (n mod k = r for k 2-13, global or per page; n prime; n+1 prime; per page) are excluded; only the coin survives.
Doublet positions are not prime either (3-22 of 86 prime under four numbering conventions vs 12-21% expected).
Limit: an escape driven by a random-looking number sequence (for example "escape when the n-th digit of pi is 0 or 1") is a coin to every test
that does not know the key, so it stays possible, but it cannot be told apart from a coin without the key itself.

### T151 / T151c Does the key read the same from both ends?
Model: the key read from the end matches the key read from the start, k[j] + k[M-j] = a (sum form) or k[M-j] = k[j] + a (difference form),
followed through the skip-rule drift by an HMM over the pair sum i + i' (scripts/mr.c). 58 forms (2 x 29 values of a); statistic = best of the 58.
- **Whole book (T151):** real 2.586, best form sum a = 21. Against the first 200 random-key copies it was above all of them (P 0.005).
  The pre-registered confirmation (Amendment 5) required it to beat all 500 copies: **one of the 300 extra copies scored 2.78, so it does not stand.**
  Over all 500: P = 2/501 = 0.004. Corrected for the six primary statistics of T151-T153 (Bonferroni) P ~ 0.024. **Sub-threshold lead, not a finding.**
- Where it sits: a mirror centred near rune 3,162 (LP2 page 12, transcription page 27), pairs from about runes 1,865-3,041 against 3,283-4,457
  (LP2 pages 7-18), sum of the two key values = 21.
- Checks (results/t151/checks*.json): block-shuffled real ciphertext (blocks 256 and 1,024 runes) max 0.59 / 1.78, P 1/101 each; surrogates keeping
  each rune's line position (R29) max 0.48 and 0.15, so local quirks of the real text do not make it. Leave-one-chunk-out: randomising single
  150-rune chunks drops it to 0.07-1.0 for chunks 2,375-2,525 and 3,800-3,950 (mirror partners): it rests on a few stretches and a few nats in total.
  **The short-word key oracle disagrees:** on 1,831 oracle pairs along the track, the sum 21 ranks 28th of 29 (z -1.9, other centres z 0.07 +- 0.94).
- **Per page and per section (T151c):** null. Page P 0.024 (best sum a = 22), section P 0.19; controls detected 8/9 at the page and 2/3 at the section level.
- Power limits: a mirror confined to a single page or a single 1,500-rune stretch cannot be seen key-free (each page carries ~2.5 nats of signal).
- Decoding test (T147, directions/): the pairs do not decode (real z 0.7, controls z 110-120). Closed as chance.

### T152 Sacred arithmetic streams (maps of the primes, totient and divisor sums, running sums) under the exact skip rule
25 streams: m*p_n (m 2-14), p_n^e (e 3, 5, 9, 11, 13, 15), phi(n), sigma(n), running sums of p_n and of p_n - 1 (An End's key accumulated),
super-primes p_(p_n), p_n*p_(n+1); offsets 0-19,999, both directions, both signs, any shift, adv/adv2, 61 starts, rule-aware beam, IoC first stage.
Controls 4/4 (z 27-42). **Real best z 13.1 (p^3 at rune 729), below the null best 14.45 (one random ciphertext at a quarter of the starts). NULL.**

### T153 Cicada's own numbers as stride or modulus of the prime stream
Stride: k_t = p_(o + s*t) for s in {2, 3, 5, 7, 8, 11, 13, 17, 21, 29} (11 is Cicada's own step through the primes, R27); modulus: (p_n mod m) mod 29 for
m in {107, 167, 229, 503, 509, 563, 569, 729, 761, 1031, 1229, 1259, 1729, 2131, 2819, 2999}. Same search as T152. Controls 3/4 (stride 29 has ~75% power).
Real best z 13.9 (p mod 1031, rune 7,570). The quarter-start null reached 11.6, so by Amendment 4 a full null on all 61 starts was run: best 13.1.
The real candidate was then checked for language as registered: at every shift and sign its English unigram score is at most -0.50 (English >= 0.33;
random text with the best of 58 shifts ~ -0.54), and it reads as gibberish heavy in N (the beam picks repeated runes to raise IoC). The T152 null
reached 14.45 on a quarter of the starts, so 13.9 is inside the noise of a single null. **NULL.**

## 4. Cicada's numbers: what they could mean and what role they could play (interpretation marked)
| Number | Facts | Reading (interpretation) | Role in a key | Status |
|---|---|---|---|---|
| 3301 | 464th prime; 3301 mod 29 = 24 | The signature; "3" + "301"? Mostly a name | seed, offset, modulus, period | seed T120/T121; offset T92/T112 (<= 20,000); modulus T112; period T111. Closed |
| 1033 | 174th prime; 3301 reversed (emirp); twin of 1031 | The mirror of the name: beginning and end of the same number | same as 3301 | Closed (T112 modulus, T111 period) |
| 1729 | = 3301 written in octal; 7 x 13 x 19; Hardy-Ramanujan taxicab number | The name hidden in another base | period, modulus | period T111; modulus T153 |
| 29 | 10th prime; runes in the Gematria Primus | The alphabet itself; arithmetic is mod 29 | modulus (already), stride | stride 29 T153 |
| 761 | 135th prime; GP("Patience is a virtue") = GP("The Instar Emergence"); 2013 cookie name | Patience = emergence: a long wait (17-year cicada) | seed, modulus, period | seed T120; period T111; modulus T153 |
| 167 | 39th prime; 2013 cookie name; LP1 image 167.jpg | | seed, modulus | seed T120; modulus T153 |
| 107, 167, 229 | 28th, 39th, 50th primes, index step 11; sum 503 (R27) | Cicada stepping through the primes by 11 | **stride 11** | T153 |
| 509 x 503, 563 x 569 | consecutive primes (96th/97th, 103rd/104th) as image sizes | Pairs: two neighbours, a beginning and an end | modulus, seed | seed T120; modulus T153 |
| 1,595,277,641 = 1259 x 1031 x 1229 | Parable number; the GP sums of its three lines | 1229 = number of primes below 10,000 (fact; meaning unknown) | seed; moduli 1031, 1229, 1259 | seed T120; moduli T153 |
| 729 = 27^2 = 3^6 | segment sizes | the cube of 9, the square of 27 | period, modulus | period T111; modulus T153 |
| 2999, 2819, 2131 | 430th, 410th, 321st primes; GP sums of the 2016/2017 messages; 34, 54, 143 places below 3301 | the messages are signed by primes | offset (prime index), modulus | offset T92/T112; modulus T153 |
| 11 | 11 x 11 squares; the stride of R27 | | stride, period | period closed (<= 97); stride T153 |
| 13, 17 | cicada broods | the life cycle | period, stride | period closed; stride 13/17 T153 |
| 8, 13, 21 | DIVINITY and FIRFUMFERENFE periods, Atbash shift 3 (R21) | Fibonacci growth | period, stride | periods closed; stride 8/21 T153 |



## 5. Bottom line
- The user's view survives everything measured: a deterministic, mathematical key can look exactly as random as LP2's key does.
- What the data rule out about "sacred numbers": the key is not a small closed cycle (any modulus up to ~6,500), not a visible sequence (Fibonacci,
  squares, triangular, periodic), and the escape coin is not driven by counting (every 5th, prime-numbered collisions, per page).
- New lanes closed (all with controls): 184 counting rules for the escape (T150); per-page and per-section mirrored keys (T151c); 25 sacred arithmetic
  streams and maps of the primes under the exact skip rule (T152); Cicada's numbers as stride (incl. step 11) or modulus of the prime stream (T153).
  Cicada's numbers as seeds, offsets, periods and moduli 1033/3301 were already closed (table in section 4).
- One sub-threshold lead: a whole-book mirrored key with ends summing to 21, centred on LP2 page 12 (P 0.004 over 500 copies, ~0.02 after correction,
  failed the pre-registered 500-copy confirmation, short-word oracle disagrees). The direct pair-decoding test (T147, "Where to move next"
  thread, directions/) then found that the mirrored pairs do not decode (real z 0.7 vs controls z 110-120): **the mirror lead is closed as chance.**
- What remains consistent with the idea: an open mathematical stream through a map not yet modelled (e.g. a non-linear function of primes, digits of
  a constant under the exact skip rule), or a large-state generator. Each needs a specific candidate; blind enumeration of maps is not finite.
