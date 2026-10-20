# Math in nature and Cicada: report (13 Oct 2026, 17:20 local)

Thread "Math in nature and Cicada". Pre-registration: [PREREG_NM1-NM3.md](PREREG_NM1-NM3.md) (incl. amendment 2, NM4). Scripts in scripts/, raw results in results/ (summary.json).

## Headline (structure)

**No structure found.** LP2's book-wide word shuffle is not a "nature" ordering. None of these fits better than chance:
the golden angle or any other frac(i·α) order (2.5 million orders, which include every stride, every totient stride and every columnar-by-stride order);
prime-base radical inverses; 13×17 cycle interleaving; powers of a primitive root mod any prime 2897-3400 (incl. 3301); RSA-style x^e mod p; or sorting by φ(n) and related functions.
Every planted control was recovered (30/30), so the search would have seen such a shuffle.

**One structural point:** these orderings also do not produce LP2's "too even" word-length mix (NM1). The evenness stays an open residue that neither a random shuffle nor a nature ordering explains.

## The links (checked, then interpretation)

Checked facts:
- Periodical cicadas emerge every 13 or 17 years. Both are primes, so the broods rarely meet predator cycles or each other (they coincide only every 221 years).
- Cicada 3301: 3301 and 1033 are prime. LP1, checked against our solved transcription (decryption-schema/results/sections.json): "SOME WISDOM. THE PRIMES ARE SACRED. THE TOTIENT FUNCTIAN IS SACRED. ALL THNGS SHOULD BE ENCRYPTED."
  The Parable page: "LICE THE INSTAR TUNNELNG TO THE SURFACE. WE MUST SHED OUR OWN CIRCUMFERENCES. FIND THE DIUINITY WITHIN AND EMERGE." An earlier page: "LICE THE INSTAR IT IS ONLY THROUGH GONG WITHIN THAT WE MAY EMERGE."
- Every Gematria Primus rune has a prime value. LP1's aphorism clauses have prime GP sums far above chance (T50a: 37 of 55 against 8.1 expected). The 2012-2017 puzzles used prime image sizes and prime sums (e.g. 761, and the Parable number 1259 × 1031 × 1229).

Interpretation (not testable as stated): the instar is the cicada nymph, buried for a prime number of years, then climbing out and shedding its shell. That matches LP2 read as a journey through death and rebirth, and "shed our own circumferences" reads as shedding the self. A prime cycle is a survival rule found in nature. It fits the idea that LP is built on nature's constant laws, with numbers used as structure and checksum.

## What was tested today

The concrete prediction: if nature's math built LP2, the word shuffle (the one free structural choice we know of) could be a low-discrepancy or prime-cycle ordering. That would make it undoable from one or two numbers.

| Test | Family (orders searched) | LP2 best | Null median / 99th pct (200 shuffled English texts) | P | Controls |
|---|---|---|---|---|---|
| NM2 | frac(i·α): golden angle, every α, every stride a·i mod 2896 (2,548,188 × 2 directions) | -10.9 | -8.3 / +7.9 | 0.66 | 15/15 |
| NM3 | van der Corput, prime bases 2-29 | -49.8 | -41.5 / -24.2 | 0.80 | 3/3 |
| NM3 | 13×17 cycle interleave, blocks of 221 | -37.2 | -38.0 / -16.1 | 0.47 | 2/2 |
| NM4 | powers of primitive roots mod primes 2897-3400 (69,962) | -15.4 | -13.3 / -2.8 | 0.64 | 4/4 |
| NM4 | x^e mod p, e 3-199 | -24.5 | -20.3 / -3.4 | 0.65 | 4/4 |
| NM4 | sort by φ(n), -φ(n), smallest prime factor, Ω, n/φ(n), primes first | -49.1 | -47.2 / -24.3 | 0.55 | 2/2 |

Score: English word-length bigram log-likelihood ratio of the undone sequence (rune-count lengths, trained on 16 prose books; nulls drawn from 15 other books).
Ordered English scores +25 to +135 on a 2,896-word text. LP1's own solved text scores +7.2 on 739 words, about +28 when scaled to LP2's length, which would still clear every gate.
The English nulls are conservative here: LP2's own shuffles score higher than English shuffles (LP2's length mix differs), so LP2 is, if anything, more ordinary than these P values show.

Named members, scored singly against 20,000 shuffles of LP2 itself:
- golden 1/φ: z -1.05.
- strides 13, 17, 405 (3301 mod 2896), Fibonacci strides: z from -1.0 to +1.4.
- 3301 primitive-root order: z +0.9. x^17 mod 3301: z -0.4. x^1033 mod 3301: z +0.9.
- **Stride 1033 (a Cicada number): z +2.7, raw P 0.006, P 0.10 after the 16 named members.** That is chance. Plain adjacent-length MI on that undo is z -0.7, so there's no English order there. It's logged as a sub-threshold curiosity.

NM1 (does the assumption predict the evenness?): T272's block statistic for 60 English texts per family. Medians: random +0.17, golden -0.04, any α -0.10, any stride -0.08, base-2 radical inverse +0.10, 13×17 +1.04. LP2: -2.10.
**0 of 60 reached LP2's value in any family**, so the prediction failed before the search ran.

The coordinator's follow-on (continue a passing ordering as the key stream) was skipped because nothing passed.

## Where primes and totients have been tested on LP2, and where they could still enter

Already tested, all null:
- T150: collision/escape rules n mod k and prime n.
- T152: 25 prime and totient streams as keys (m·p, p^e, φ(n), σ(n), prime sums, p_(p_n), ...).
- T153: prime strides 2-29, and p mod m for 16 Cicada numbers.
- T211: 18 math streams at any term and any rune offset.
- Periodic keys: no cycle up to ~6,500. This also covers a Lehmer-style key g^k mod p for any prime p up to ~6,500, including g^k mod 3301 (period 3300).
- Today: every prime and totient based word ordering above. Sorting words by gematria prime value was T263.

Where they could still enter:
1. **The key generator.** A multiplicative (Lehmer) generator x -> g·x mod p is literally "powers of a primitive root". With p above ~6,500 its period escapes the periodic test, and it hasn't been searched as a key. This is the cleanest prime/totient-shaped place left. A test would take hours to days depending on how large p is allowed, so I'd scope it before running.
2. **A plaintext-side checksum.** LP1 shows primes in plaintext GP sums (T50a), and the user sees nature's numbers as LP's checksum. In LP2 any such sum is behind the key: cipher-side counts and sums show none (T40-T42, T275).
   There is also a tension. The word shuffle runs book-wide, so it breaks clause-level sums. A checksum that survives would have to sit at whole-book or section level (sums over the whole bag of words, which a shuffle keeps), or have been set after the shuffle. This becomes testable the moment any key candidate decrypts a stretch.
