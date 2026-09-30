# Assumption ledger: what every LP2 test so far expected a solution to look like (2026-09-30)

Thread "Questioning expected test results". Question from the user: our tests looked for *reasonable* answers; Cicada may not have been reasonable.
This ledger lists every assumption built into the tests (research map v2 + T91-T94 + T100-T103), where it is used, what the data already say about it,
and what a failure of it would hide. Section 3 picks the ones whose failure would hide a real solution from **every** test so far.

Status words: **SUPPORTED** (data point to it, key-free), **UNTESTED** (built in, never checked), **BLIND** (a failure would pass silently through all instruments),
**EXCLUDED** (the alternative is ruled out key-free).

## 1. What a correct decryption was assumed to look like

| # | Assumption | Where it is built in | What the data say | Status |
|---|---|---|---|---|
| P1 | Plaintext is English | Every key-search adjudicator (T17-T37, T54-T63, T92: letter or book-spelling trigram models); crib priors (A/I words, KJV + LP short words in T100-T103) | Word lengths fit letter-level English (C8, T12), but other languages were only checked on length for Latin/OE (T40). Not checked against German, French, Welsh, Icelandic, etc. | UNTESTED beyond Latin/OE; tested in T110 |
| P2 | Spelling is letter-level or book-spelling (TH, EA... as one rune) | Two trigram models; T40: book-spelling recall ~85% under old stage 1 | Word lengths favour letter-level (C8) | SUPPORTED (both modelled) |
| P3 | Plaintext is in natural reading order: no transposition, anagram or reversal **before** encryption | Every n-gram adjudicator (a transposed English text scores like random on trigrams) | H2 only shows no transposition **after** the doublet filter (vertical neighbours 1.01x). Nothing tests a layer before it | **BLIND**; tested in T112 |
| P4 | No substitution layer on the plaintext (beyond Atbash/shift, which T92 covers through sign and shift) | Same adjudicators | Nothing tests it | **BLIND**; tested in T112 |
| P5 | Plaintext is text, not numbers (digits written in runes, gematria values, coordinates) | Same adjudicators | LP1 wrote numbers in clear digits; LP2 has 5 base-60/hex data blocks in clear (R16) | **BLIND**; tested in T112 (a 10-symbol plaintext has IoC ~2.9) |
| P6 | Shown word breaks are the plaintext word breaks | Crib tests (T32, J1, T100-T103), skeleton scans, T36/T37 | Word-length distribution fits English letter-level (C8); 83 one-rune words | SUPPORTED for English only; T110 checks which languages the breaks fit |
| P7 | A correct key gives a clear win: > -3.0 nats/trigram over 300 runes, **after surviving a stage-1 cut at 30 runes (-4.0, T92) or 26 runes (-3.45, T24-era)** | All sweeps | T40: stage 1 dropped 15% of book-spelled English, 5-21% of Latin, 23-89% of Old English | **BLIND for P3-P5**: non-English decodes are discarded at stage 1, so stored top lists cannot contain them. Re-scoring stored tops is therefore weak; T112 re-runs a sweep with a new stage 1 |
| P8 | Planted controls: English or solved-LP text, in order, encrypted once | All controls since T17 | None of them tests P1, P3-P5 | **BLIND**: controls could not have caught the failure of these assumptions |
| P9 | The plaintext is the final message, not itself enciphered (LP1 had outer and inner layers only by key, not by nested ciphers) | Everything | A random-looking inner layer is undetectable without its key | Irreducible; out of scope |

## 2. What the cipher mechanism and parameter ranges were assumed to be

| # | Assumption | Range tested | Cicada-significant values inside? | Status |
|---|---|---|---|---|
| M1 | Addition mod 29 in Gematria Primus order (c = p +- k or k - c) | All decoders | - | Multiplicative c = p*k **EXCLUDED** key-free: F (0) would stay F, giving ~2.1% F (about 271 of 12,956) vs 458 observed, 447 uniform (z about -9). Keyed output alphabet (Quagmire II/III) is **untested** and can't be tested key-free |
| M2 | One key value per rune; discard on collision with previous output (q about 0.8) | T91-T94 | - | SUPPORTED (fingerprint) |
| M2b | What the collision does: every decoder assumes the **key** is redrawn (the key slips against the text). Two other rules give the same ciphertext statistics (T38-T40 note): **skip the plaintext rune** (it is lost) or **insert a null rune**. If the key index advances exactly once per printed rune (skip-plaintext that reuses the key value, or a null that consumes the key position), key and ciphertext stay locked (no drift); if not, they drift as under redraw. Either way printed word lengths differ from the plaintext's (shorter or longer) | Never modelled in a decoder (flagged by the thread "Key values from short words") | - | **UNTESTED**. Consequences: (1) exact-lag tests would then be the right tool for key reuse, and they only ran to lag 400 (2,000 column IoC); T111 part b scans every lag. (2) Word lengths would carry a 2.8% insertion or deletion rate; T110 fits both variants |
| M3 | Periodic key | T91 simulated with redraw: periods <= 97. Column IoC 1-2,000 (Dukotah) and autocorrelation 1-400 **assume no drift** | 761, 1,021, 1,033, 1,729, 3,301 are all **outside** the drift-aware range | **BLIND for periods about 100-6,500**: redraw shifts the key about 2.8 positions per 100 runes, so a long period never lines up at a fixed lag. Tested in T111 |
| M4 | Key segments are not reused anywhere (page restarts with one seed, a pad used twice, a key repeated at an unknown lag) | C4 "no page-on-page reuse" and T39 red-heading restarts: exact alignment only; T39 underpowered | - | **BLIND under drift**; tested in T111 (the same drift-aware self-alignment covers any reuse lag) |
| M5 | Prime / totient streams: offsets 0-19,999, both directions, 29 shifts, 3 signs, at 62 structural starts (T92) | Prime index offsets up to 20,000 | 3301 is prime #463, 1033 is prime #174: inside | SUPPORTED range; but only **mod 29 directly**. (p mod 3301) mod 29 or (p mod 1033) mod 29 never tried; added to T112 |
| M6 | Number-sequence maps f(S(i+o) mod m) | m 2-60, 87, 153, offsets <= 1000, **no drift** (T11); OEIS sequences as themselves under drift (J3, J4) | m = 1033, 3301 outside | PARTIAL (G8) |
| M7 | PRNG seeds | 0-2^20 at 59 starts; 2^32 at page 0 only; Unix timestamps 2013-01 to 2014-06 | 3301, 1033, 1729 as seeds: inside | PARTIAL (G4) |
| M8 | Solved word keys (DIVINITY, FIRFUMFERENFE), all printed words as repeating keys | All phases; periods = word length | - | SUPPORTED range |
| M9 | Digits of constants | Every offset, base 29, pairs, fwd/rev | - | SUPPORTED range |
| M10 | Reading order: page order, forward | H1: book reversed, pages reversed, boustrophedon, words reversed, for some generators only | - | PARTIAL. Doublet suppression is in reading order (H2), so the **ciphertext** was produced in reading order; a reversed or permuted **plaintext** is P3 |

## 3. The assumptions whose failure would hide a real solution from every test run so far

1. **P3 + P4 + P5 + P7 + P8 together**: every key sweep judged decodes by English n-grams, cut them at 26-30 runes, and was calibrated only with English in natural order.
   A plaintext that was transposed, anagrammed, reversed, substituted, written as numbers or in another language would have been discarded at stage 1 by every sweep,
   and no control would have noticed. Unigram and index-of-coincidence statistics survive every one of these layers, so a detector built on them can see through them.
   Tests: **T112** (new detectors, irrational controls, rerun of the T92 space with them as stage 1, plus p mod 3301 / 1033 streams).
2. **M3 + M4 (drift)**: periodic keys with long periods and any reuse of key segments were only ever tested at exact lags. The redraw rule makes the key slip about once every 36 runes,
   so exact-lag tests lose a reused key after a few dozen runes. This covers exactly the Cicada numbers (1,033, 3,301, 1,729) as periods, and "one seed restarted on every page".
   The test for it is key-free and language-free: under reuse, two stretches of ciphertext align with occasional one-rune gaps, and matched pairs agree at the plaintext's
   coincidence rate (1.76/29 for book-spelled English, higher for anything else). Test: **T111** (drift-aware self-alignment of the whole ciphertext).
3. **P1 + P6**: English is assumed everywhere, but the only key-free evidence (word lengths) was never compared with most candidate languages. Test: **T110**.

Also relevant: the short-word crib posteriors (short-word-cribs/results/key_posterior_vig.csv, 3,139 crib runes) score any candidate key without n-grams, but their priors are English and LP short words, so they share assumption P1 and weaken under P3 (in-word anagram).

Not chosen (and why): M1 keyed alphabets (no key-free handle; a candidate key would be needed), P9 (irreducible), M6/M7 range extensions (brute force, which the user
does not want as the main path, and which do not change what a solution looks like).
