# The smartest community attempts on LP2, ranked, and what re-running them found (2026-09-28)

Thread: "Community methods: survey and retry". Scripts in `scripts/`, raw outputs in `results/`, test plan in `PREREG_T33-T36.md` (written before each run, amendments marked).

**Bottom line.** No unsolved page is decrypted. The community has already covered almost every additive-key family, and this project's T1–T32 cover most of the rest. I found six gaps and ran all of them. They are T33–T37 plus a check of the one new claimed decryption. Each came back null with working positive controls, and the claim is an overfit.

---

## 1. Sources surveyed

| Source | Scale | Where |
|---|---|---|
| Dukotah/cicada3301 | 162 ledger entries, about 27 rounds, about 10¹⁰ decodes, skip-aware beam decoder, plant-and-recover gates | `external/research-repos/dukotah/`, LEDGER.json |
| Leo-Y-Zhang/LiberPrimusAnalysis (Sept 2026) | fingerprint of every standard cipher family on known plaintext, 46 integer sequences in raw and chain form, OutGuess over 75 images with 96 keys, 697k candidates for the page-56 hash | `external/research-repos/leo-y-zhang/` |
| jens-wedin/liber-primus | 52-section report and a HistoCrypt cryptodiagnosis paper | `external/research-repos/jens-wedin/` |
| mariostabile1 | full 2³² sweeps: Perl, POSIX lrand48, xorshift32 (null) | `external/research-repos/mariostabile1/` |
| TheronEagle, Pitchfork-and-Torch, wazar, yo-yo-yo-jbo, r4nd0m, aegis-hms | transposition routes, Playfair/two-square/four-square, magic-square traversals, "numbers are the direction" readings, digraph hypotheses | `external/research-repos/` |
| localavaster/cadrypt | 340,691 OEIS sequences reduced mod 29 | `external/community/cadrypt/` |
| 2retooz 27×27 claim | claimed plaintext for LP2 pages 0–2 | `external/community/claims/` |
| This project | T1–T32, research map | `research-map/`, checkpoint v9, memory |

## 2. The strongest ideas, ranked

The ranking is by how much each idea narrowed the problem, with the best first. "Status" is after this thread's work.

| # | Idea (who) | Why it is smart | Status |
|---|---|---|---|
| 1 | **Anti-repeat filter identified**: the only structure in 12,956 runes is a lag-1 doublet deficit (0.66% vs 3.45%). A machine applies it softly (about 83%) to the ciphertext, and redraws consume key (Dukotah R17/R18; Leo; this project) | It is the one real fingerprint. It says the key is output-aware and that decoders must follow key-index drift | Established fact |
| 2 | **Skip-aware beam decoder, validated by plant-and-recover** (Dukotah) | Showed that rigid decoders score the true key as noise. That invalidated many older "ruled out" claims | Adopted here (`vit.c`) |
| 3 | **OTP-class verdict**: a true pad and a short-seed derived stream can't be told apart (Dukotah R12 D3) | Turns "unsolvable" into a finite search over derived-key families | Standing |
| 4 | **Full 2³² seed sweeps** of common PRNGs (Dukotah partial; mariostabile1 Perl/lrand48/xorshift; this project T24/T24b/T31: py3, MT, Ruby, Perl, MSVC, PHP, glibc, .NET, bash, ANSI, Delphi, pgf, MINSTD) | The only tractable route to a derived key | Null for every generator swept, at page 0 |
| 5 | **Public-pad sweeps**: Bitcoin blocks, NIST beacon, RANDOM.ORG archives, RAND digits, every published Cicada byte (Dukotah R17, 14.5×10⁹ offsets; this project T18v) | Covers "seedless but published" pads | Null. The Marsaglia CD-ROM is still unswept and its host is blocked here |
| 6 | **Chain-cipher model** c[i] = c[i−1] + s[i] (Leo) | The only textbook family that reproduces the doublet rate without an explicit filter | Its sequence and autokey keys were tested rigidly (Leo). Linear recurrences in chain form are now covered by T33 (null) |
| 7 | **Integer-sequence keys** (T11 here; Leo's 46; community totient and prime streams) | AN END used φ(p). A sequence key is the most "Cicada" idea | The earlier tests were rigid, and drift defeats them. **T34b re-ran 42 sequences with a drift-following decoder, and T37 ran every OEIS sequence long enough to fill the decoder's 64-rune window. Both null** |
| 8 | **Crib oracle**: one-rune words are A or I, plus contractions (this project; the per-page test is in Mathematical analysis) | A language-free check of any key | Used as an oracle. The drift-following per-page version is in the Mathematical analysis thread |
| 9 | **Prime clause sums** in the solved aphoristic text (this project, E1) | The only proven authored numeric habit | Proven on solved text. Serves as a second oracle |
| 10 | Running keys from about 200 texts, word-length skeletons over 8.2M words (Dukotah, this project) | Book codes were Cicada's 2013 method | Closed key-free: an English running key would give an IoC of 1.05 against the observed 1.000 |
| 11 | OutGuess passphrase sweeps (this project: 920 phrases; Leo: 96) | LP1 carried OutGuess payloads | Closed (the LP2 header is a white-margin artifact) |
| 12 | Hash-derived streams from published strings (Dukotah B-04/R16, this project T22/T28) | "All things should be encrypted" | Null for about 1.3M keys |
| 13 | Hand ciphers (Chaocipher, Solitaire, rotors), homophonic, Playfair-type (this project, Pitchfork, yo-yo-yo-jbo) | Historical-cipher angle | Closed by the doublet fingerprint. Block ciphers are now closed directly by T35 |
| 14 | Numerology on page counts, sums and PDD153 (community, this project) | "Their numbers are the direction" | At chance against page-order shuffles |
| 15 | Hill-climbed per-page keys (Wulfic p18/p19) and route-in-grid readings (2retooz) | Produce readable fragments | **Overfits**: readable only inside the fitted span (see §4) |

## 3. The retries run in this thread

Every test had a positive control. It was run on the real stream and on streams from the machine sampler (uniform runes with the same soft filter) under the same scan.

| Test | Hypothesis family | Why it was open | Control | Real | Null streams | Verdict |
|---|---|---|---|---|---|---|
| **T33 forward** | k[i+T] = a·k[i] + b for T ≤ 6000, a = 1…28. Covers every GF(29) linear-feedback keystream of order ≤ 3 (any taps, any seed; T divides 871), part of order 4, and any key reused multiplied or Beaufort-flipped | Periodicity tests only checked a = 1. Binary LFSRs were tested only with specific seeds | irreducible order-3 LFSR: p = 4×10⁻⁴⁵ at T = 871; key reused ×7 at T = 1000: p = 10⁻⁵⁴ | min p 4.9×10⁻⁶ (bar 6×10⁻⁸) | 2.3×10⁻⁵, 4.0×10⁻⁶, 1.3×10⁻⁵ | **Null** |
| **T33 mirror** | k[S−i] = a·k[i] + b, a key reused in mirror order (the E4 mirror axes) | Mirrored reuse was never tested (T23 mirrored reading orders only) | as above | 3.0×10⁻⁷ (bar 1.4×10⁻⁸) | 7.8×10⁻⁷, 6.0×10⁻⁷, 1.8×10⁻⁶ | **Null** |
| **T33 chain** | the same, on Leo's chain increments (Δc − 1) mod 28 | new | same construction | 3.6×10⁻⁶ (bar 6×10⁻⁸) | 8.7×10⁻⁷, 2.2×10⁻⁶ | **Null** |
| **T34b** | k = S(j+o) mod 29 for 42 sequences (primes, φ, σ, d, μ, Ω, ω, rad, π(n), gaps, Collatz, Catalan, partitions, Fibonacci, Lucas, Pell, tribonacci, Padovan, 2ⁿ, 3ⁿ, Thue–Morse, Stern, Recamán, Golomb, lucky, happy numbers, 3301n and others). Index continuous or restarting per page, 3 sign modes, 56-rune windows at all 55 page starts, **skip-aware** | T11 and Leo's tests assumed no drift; drift from redraws breaks them | planted prime−1, φ, Fibonacci and Collatz keys with drift: recovered at −2.1 to −2.4 at the exact offset, including mid-text windows | best −3.249 (bar −3.0) | −3.229, −3.253, −3.263 | **Null** |
| **T35** | any fixed n-rune block cipher in ECB mode (Hill n×n, Playfair-type, any lookup), n = 2…6, stream- and word-aligned | digraphic ciphers had only been checked through doublet parity | Hill 2×2 z = 726, Hill 3×3 z = 598 | max \|z\| 1.65 over 40 cells | — | **Null** |
| **T36** | any word-level deterministic cipher (equal plaintext words give equal cipher words) | never tested directly | English plaintext has 31,757 repeated short-word pairs | the 83 one-rune words (A or I in plaintext) take **28 different values**; repeated short words 123 vs 129 ± 12 in the shuffle null | — | **Excluded** |
| **T37** | every OEIS sequence mod 29 with at least 64 terms (77,087 of cadrypt's 340,691), as keys from the LP2 start and every page start, skip-aware | the largest math-sequence family available | same decoder and controls as T34b | planted-key controls as T34b | best −3.180 | −3.115 | **Null** |

**Limits.**
- T33 has **no power** once the key index drifts. Its drift controls were not recovered. It covers the case where the redraw does not consume the linear stream, for example a separate RNG or a +1 bump.
- T34b and T37 follow drift. They only test sequences that act as the key directly or negated, not an arbitrary map f of each term.
- A key-free, drift-following test for an arbitrary f was tried and cannot work at this signal level. Its noise maximum (z ≈ 17.6) equals the signal on the true path (z ≈ 16.9). This is recorded in the pre-registration amendments.

## 4. The claimed decryption of pages 0–2 ("AS I GO, THE WEATHER TURNS COLD…")

- The method picks straight three-rune lines ("mirrors") in the 27×27 grid of pages 0–2 as ciphertext, and other lines as key. It then derives the next move from rules that the author adds as the text grows.
- In the real grid there are 17,328 straight triples (8 directions, steps 1–4).
- Any given three-rune word is produced by about **12,000** (cipher, key) pairs, for example SEE ≈ 11,860 and THE ≈ 13,061. **Every one of the 24,389 possible three-rune outputs is reachable.**
- The gematria "fingerprint" (233 is the 51st prime, 233 → φ(233) = 232, the Fibonacci chain) was found after the fact. The earlier PDD153 test showed the same kind of search lands on "meaningful" numbers at the chance rate.
- The claim decrypts about 21 of the 729 runes and says nothing about the rest, so the crib oracle has nothing to check.
- **Verdict: an overfit, not a decryption** (`scripts/claim_2retooz_null.py`).

## 5. T37 result

- 77,087 OEIS sequences (the ones in cadrypt's 340,691 with at least 64 terms), 55 page-start windows, every offset the sequence allows, 3 decode modes: 4.24 million best-per-window scores.
- **Real best −3.180** (A089610 at page 23), then −3.188 and −3.201. **Same scan on a null stream: best −3.115.** Bar −3.0.
- **Verdict: null.** The real book scores no better than random runes under the same filter. No OEIS sequence of this length, used directly or negated as a key from any page start, decodes LP2.
- Limit: 263,604 sequences have fewer than 64 terms in cadrypt's file, so they could not fill the decoder window and were not tested.
