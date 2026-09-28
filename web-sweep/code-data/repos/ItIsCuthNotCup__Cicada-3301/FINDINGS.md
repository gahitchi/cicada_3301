# Liber Primus — independent cryptanalysis findings

Status: **the 56 unsolved pages (image pages 17–72) were not decrypted.** This document
records what was reproduced, what was measured, which cipher classes the measurements
rule out, and why a ciphertext-only decryption is not achievable with the public data.
Everything below is reproducible from this repo (`python3 lp/reproduce.py`,
`python3 lp/stats.py`, `python3 lp/search.py`).

## 1. What was reproduced (trust anchor)

All 19 published solved pages decrypt from the rune transcription with the known methods
(`lp/reproduce.py`, match ratio ≥ 0.99 on every page after normalising C/K, U/V, NG/ING):

| pages | method |
|---|---|
| 1 | Atbash (reversed Gematria) |
| 3–4 | Vigenère, key DIVINITY, key stream continues across the page break |
| 6–9 | shift 3 in reversed Gematria |
| 14–15 | Vigenère, key FIRFUMFERENFE, continues across the page break |
| 73 | shift by φ(pₙ) = pₙ−1 over consecutive primes |
| 0,2,5,10–13,16,74 | plain Gematria |

The ᚠ "interrupt" rule is positional, not global: only some ciphertext ᚠ are literal F that
skip a key element (page 3: rune ordinals 48, 74, 84, 132, 159, 160, 250; page 4: 170, 192,
214, 263; page 14: 49, 58; page 73: 56). `core.find_interrupts` recovers these by beam search.

## 2. Measurements on the unsolved corpus (12,956 runes)

| measure | observed | random (1/29) | English in Gematria |
|---|---|---|---|
| IoC | 0.034478 | 0.034483 ± 0.000018 | 0.0599 |
| unigram distribution (×29) | 0.89 – 1.10 | 1.00 | — |
| lag-1 doublet rate | **0.0067** | 0.0345 | 0.023 |
| lag-2…7 equality rate | 0.034–0.037 | 0.0345 | — |
| IoC of first differences C[i]−C[i−1] | 0.0353 | 0.0345 | 0.0386 |
| off-diagonal lag-1 bigram χ² | 817 (df 756) | — | — |

The doublet deficit is uniform across every boundary type (within word 0.0062, across word
0.0081, across line 0.0074) and across all pages; the 86 remaining doublets have no positional,
gap, or rune-value structure.

## 3. Cipher classes ruled out by these numbers

* **Any substitution / transposition / fractionation** — preserves or only partially flattens
  IoC; cannot reach exactly 1/29.
* **Periodic Vigenère (period ≤ 40)** — no periodic IoC signal.
* **Running key from English text** — additive combination of two Gematria-English
  distributions gives IoC ≈ 0.0361; observed value is ~90σ below that.
* **Ciphertext autokey, progressive/Gronsfeld shift** — first differences would carry
  plaintext structure (IoC ≥ 0.0386); they are flat.
* **Plaintext autokey (29 seeds × 4 variants)** — no output IoC above noise.
* **Deterministic number-theoretic key streams** — primes, pₙ−1, φ(n), prime offsets 0–100,
  n, n², triangular, Fibonacci, Lucas, digits of π/e/√2/φ at 200 offsets, solved-plaintext
  running keys, page-on-page keys, ciphertext-prime substitution; each with 4 operations
  (sub/add/±Atbash), per-page reset and continuous modes, with and without interrupt search
  (`lp/search.py`, 157,575 candidates). Positive control: page 73 is found (z = 13.3).
  Negative control: shuffled page max z = 4.2. **No unsolved-page candidate is a real hit** —
  the only rows above 6σ are artefacts (a page keyed with itself → all-F, and monoalphabetic
  hill-climb on the two 66/92-rune fragments, whose null was not hill-climbed).

## 4. Why the doublet deficit matters

For C = P + K with P English and K *any* key independent of P, the doublet rate of C is
Σ_d Pr[ΔP = d]·Pr[ΔK = −d] ≈ 1/29 regardless of whether K itself repeats. A 5× deficit
therefore cannot come from a key-stream property; it must be a constraint applied to the
**output** (reject/resample when C[i] = C[i−1]), or the runes are not an encryption of an
English plaintext at all. Combined with exact IoC flatness, the runes are a full-length,
structureless key stream — one-time-pad class. For any chosen plaintext a valid key exists,
so ciphertext-only analysis is information-theoretically underdetermined.

This matches the independent 2026 result of Dukotah/cicada3301 (SOLVERS-DOSSIER.md), which
reached the same numbers by a separate rig.

## 5. What could still produce a solve

1. The key itself. The only in-book pointer is page 73 ("a page that hashes to 36367763…"),
   never located; Tor v2 onions are dead since 2021.
2. A PGP-signed (key 7A35090F) release from Cicada.
3. A genuinely independent human re-transcription of the authentic 2400×3600 onion images
   (all machine transcriptions share one 2017 root — low prior, since the solved pages decrypt).

Anything claiming a ciphertext-only decryption of pages 17–72 should be treated as false
unless it comes with a key that also reproduces the doublet deficit.

## Layout

```
data/pages.json            75 pages, runes + solved plaintext/method
data/gematria.json         Gematria Primus (29 runes, primes 2..109)
data/known_solutions.md    published methods, sources
data/stats.json            per-page statistics
data/search_results.json   hypothesis search leaderboard + controls
lp/core.py                 primitives (render, vigenere, shift, totient shift, interrupts)
lp/score.py                quadgram + dictionary fitness
lp/reproduce.py            reproduces all solved pages
lp/stats.py                statistics
lp/search.py               systematic key-stream search with null controls
```
