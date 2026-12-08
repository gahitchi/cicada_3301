# Were our five held key searches already done publicly? (4 Dec 2026)
Research only, no search run. Read: our notes (research-map, web-sweep, book-seeded-prng, rethink-2026-10-03, cipher-design) and the
public repos Dukotah/cicada3301, pnotisdev/cicada3301 (last push 24 Oct), RiskAverseTech/cicada-ioc, FlareZ123/liber-primus,
Wulfic, anon5376 (shallow clones 4 Dec), plus GitHub code search. NOT reached this run: hn.algolia, Bluesky, cicadasolvers WP,
reddit archive APIs (shell requests returned non-JSON; not retried within the 30-min cap). Our 2 Dec sweep of those showed nothing on these items.
"Checked" = read in the source file. "Inference" = my judgment. Their results are their numbers, not re-run by us.

## 1. T193 shuffle-then-encrypt (one seeded generator shuffles the words, key continues on the same stream)
- Checked: nobody has run it. Closest public items:
  - pnotisdev registry rows prng-bg / open-bg-sections list "a pad that starts after an unknown discard" as a GAP (docs/registry.toml).
  - Dukotah R48 M1 (round48/M1-INDEPENDENT-PASS.md) lists library wrappers incl. `shuffle` and offsets as NOT covered.
  - Dukotah R32-B2 and PAPER.md: key offset 0 only.
  - FlareZ123 issue #3606 (local word reorder, closed 29 Nov): outcome still unread by us.
- Status: OPEN publicly. Ours alone (prereg rethink-2026-10-03/PREREG_T193).

## 2. PHP mt_rand/rand and glibc rand() at page 0, all 2^32 seeds, coin-aware with redraw
- Checked: DONE by pnotisdev (16-21 Oct 2026). https://github.com/pnotisdev/cicada3301 (docs/registry.toml rows prng-bg, prng-dict,
  open-prng-step; work/log/phase6_prng.md, phase9_boundaries.md, phase9_gens.md).
  - Generators: PHP <7.1 legacy mt_rand, PHP >=7.1 mt_rand (as `mt32`/`mt31`), glibc random() (= rand(), = PHP 5 rand() on Linux),
    plus .NET, py3, Java, MSVC, drand48, Ruby. Each with two key maps (native range call and %29), sign +/-, Atbash on/off.
  - Doublet rule: two anti-repeat models: "next value drawn on collision" and "one value drawn as a coin from the same stream, then keep or redraw".
  - Range: all 2^32 seeds (.NET 2^31), pad starting at the first unsolved rune (their section 0.7 = our page 0), 120-rune window,
    boundary-free bigram score (also a dictionary score and an IoC step-domain version). Gate checks: planted seeds at rank 1 for every generator.
  - Result: 0 candidates in every sweep.
- Checked: Dukotah R32-B2 (PHP mt_rand, both twists, both reductions, keyskip1/2): prior list + 0.97 of every 100 seeds only; 0 hits.
  RiskAverseTech field survey (28 Oct) says pnotisdev covers PHP and glibc "all 2^32 seeds, every section, skip-aware".
- Our own: T24b did PHP/glibc full 2^32 at page 0 with an independent coin; T121 coin-aware below 2^24 + clock seeds 2012-2016.
- Inference: the held T122 remainder is already covered for these generators by pnotisdev, under their two coin models and an English
  bigram oracle. Not covered there: plaintext under a letter substitution, our exact coin variants (coin per loop test etc.), soft 0.81 redraw rate as a separate parameter.

## 3. MSVC rand() seeded at the red headings
- Checked: DONE by pnotisdev. Row open-bg-sections (run 19 Oct): MSVC `srand(n); rand()` over all 2^32 seeds, a fresh seed at each of
  sections 0.8-0.15, plus 0.7 in prng-bg (= our 9 red openings s1-s9), both maps (%29 and *29/32768), both coin models: 0 candidates.
  Same row covers glibc at every section start. Gap they state: GPU faults not audited (one engine timeout logged).
- Also checked: Dukotah R48 arm B: MSVC among 8 generators, all 2^32 seeds, but under the "no plaintext, pure generator" model (different question). 0 hits.
- Our own: T21 MSVC seeds to 2^20 at every page/section start.

## 4. T131 layered keyword x the full 25,778-key list
- Checked: nobody has run this. It is crossed with OUR own 25,778-key list, so no outside run can be the same.
- Closest: pnotisdev row layer2 ("keyword Vigenere inside a number stream", partial): only slice A1 done (20 streams x solved keys,
  1.16e9 decodes, 0 of 15 hits); keyword x stream slices listed as open. RiskAverseTech §54 ran pnotisdev's 1,439 streams under 3 decoders
  (single layer, null).
- Status: OPEN.

## 5. Primitive-root key streams g^i mod p for primes above 6,500
- Checked: not done above 6,500 by anyone found.
  - pnotisdev row sacred2: g^n, discrete log, inverses mod p for p = 59, 233, 349, 523, 929 only (smallest primitive root), every offset, 8 sections: null.
  - anon5376 EXP-LP-LCG-MOD29-001: every LCG mod 29 (incl. primitive roots mod 29): null.
  - Dukotah R19-G4: primitive roots only as Lehmer multipliers mod 2^31-1 (a generator test, not this stream).
  - FlareZ123 agent27: one hypothesis, 2 as primitive root mod 3299 as an index schedule; single-case, below 6,500.
- Status: OPEN for p > 6,500.

## Bottom line
Done elsewhere: 2 and 3 (pnotisdev, all 2^32 seeds, coin-aware, 0 hits). Open everywhere: 1 (T193), 4 (T131 x 25,778), 5 (primitive roots > 6,500).
