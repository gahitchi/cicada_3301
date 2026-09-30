# T91 Which cipher constructions reproduce the unsolved LP2 fingerprint (pre-registered 2026-09-30, before any construction was run)

Thread "Which cipher fits the unsolved pages". Only the real fingerprint (results/real_fingerprint.json) was computed before this file.

## Data
- Real: the 12,956 unsolved LP2 runes (atomic/runes.csv, part LP2, solved False, rune_gid order), words as printed (a word split over a line is one word),
  with the real word, line, clause, page and segment boundaries. Every synthetic stream uses exactly these boundaries and word lengths.
- Plaintext pools, book spelling (TH EO NG OE AE IA/IO EA one rune; K,Q->C, V->U, Z->S), words taken in corpus order per rune length from random starts:
  `lp` = solved Liber Primus plaintext words (decryption-schema/results/sections.json), lengths with <12 examples topped up from Pride and Prejudice;
  `pp` = Pride and Prejudice (GITenberg 1342). Controls use `holmes` (Sherlock Holmes, GITenberg 1661), running keys use `moby` (Moby Dick, GITenberg 2701).
- Encryption convention c = p + k mod 29 (the solved Vigenère sections). Beaufort/minus variants are statistically equivalent here and not run separately.

## Fingerprint features (scripts/fplib.py `features`, fixed now)
ioc, uni_chi2, F_frac; in-word and cross-word lag-k equality ratio x29 for k = 1..12 (in1/x1 are the doublet rates); lag5_contrast (in5 minus mean of in2,3,4,6,7,8);
dchi1..6 (flatness of c[i+k]-c[i], zero bin excluded); d1_pm1 (differences of +-1, detector for "output+1" collision rules); first_chi2, last_chi2 (first/last rune of words of length >=2);
pos_chi2 (positions 0-5 in word); oneword_max (largest same-value count among the 83 one-rune words); period_max_ioc (max mean column IoC, periods 2-40);
rep4, rep5, rep6 (repeated n-gram pairs), rep5_samesplit (repeated 5-gram pairs with the same word split); iso10 (pairs of 10-windows with >=2 internal repeats sharing a repeat pattern).
rep5_pairs is a denominator and is not scored. That is 44 scored features.

## Doublet (collision) rules
On c[i] == c[i-1] the rule fires with probability q; when it fires it repeats until c[i] != c[i-1]. q is fitted per construction and plaintext pool (bisection, 8 steps x 2 copies)
so the overall lag-1 equality ratio matches the real one; if even q = 1 cannot reach it, q = 1 and the doublet features decide.
- `adv`: draw the next key element (key stream advances; the web sweep's reading of the data)
- `adv2`: skip two key elements; `fresh`: replace the key by a fresh random value; `plus1`: add 1 to the output; `prevkey`: reuse the previous key value (+1 if that also collides).
Keyless constructions (plain, Atbash, shift) have no rule.

## Constructions (each run on pools `lp` and `pp`, 100 copies each unless noted)
A. Solved keyless: A1 plaintext; A2 Atbash (28-p); A3 Atbash+3.
B. Word-key Vigenère (solved method and relatives): B1 DIVINITY continuous with literal-F skip; B2 FIRFUMFERENFE with F skip; B3 random periodic key, period 5, 8, 13, 21, 34, 55, 97 (no F skip);
   B4 DIVINITY restarting each word / clause / line / page / segment; B5 DIVINITY without F skip.
C. Number streams: C1 totient of primes phi(p_j) mod 29 continuous with F skip (An End); C2 same without F skip; C3 totient restarting each word / clause / line / page / segment;
   C4 primes, Fibonacci, squares, triangular numbers mod 29 continuous from index 0; C5 progressive k = a*t + b (a random 1..28) continuous;
   C6 interrupted progressive k = a*j + b_w per word (a fixed, b_w random per word); C7 per-word step k = a_w*j + b_w (a_w, b_w random per word).
D. Autokeys: D1 plaintext autokey k_i = p_{i-L}, L = 1..12; D2 ciphertext autokey k_i = c_{i-L}, L = 1..12;
   D3 in-word plaintext autokey (k_i = p_{i-L} when the word position >= L, else random), L = 1..12; D4 in-word ciphertext autokey, same, L = 1..12.
E. Running keys: E1 English running key (Moby Dick, book spelling); E2 solved LP plaintext as running key (the concatenated `lp` pool words in order).
F. Random / generator keys: F1 i.i.d. key with each collision rule adv, adv2, fresh, plus1, prevkey (the old null is F1-adv);
   F2 key reuse: one random key restarting at each page / line / word (depth);
   F3 in-word partial lag-5 key repeats: k_i = k_{i-5} with probability r when word position >= 5, else random, r = 0.3, 0.6, 0.9;
   F4 global partial lag-5 key repeats (no word tie), r = 0.3, 0.6; F5 per-word period-5 key (T37 family); F6 position-locked key K[j] + o_w (T41 A family); F7 constant key per word.
G. Two-layer compositions of solved methods: G1 totient stream + DIVINITY (sum key); G2 plaintext autokey lag 5 then DIVINITY; G3 DIVINITY then ciphertext autokey lag 1;
   G4 Atbash then totient; G5 DIVINITY then totient restarting per word.
Collision rule: `adv` for every keyed construction; additionally adv2/fresh/prevkey for B1, C2 and F1 (and plus1 for F1). Autokeys use `fresh`.

## Match criteria (fixed now)
For each construction x pool: z_f = (real - mean)/sd over the copies for each of the 44 features (sd floor 1e-9), and whether the real value lies outside the copies' range.
- EXCLUDED if some feature has |z| >= 4.0 (Bonferroni 0.01/44 two-sided is z 3.9) AND the real value is outside the range of all copies.
- MARGINAL if not excluded and max |z| >= 3.0. SURVIVES otherwise.
- A construction "produces the in-word-only lag-5 excess" if its mean in5 >= 1.25, its mean x5 <= 1.10, and the real in5 lies inside its 1st-99th percentile.
A construction family is reported excluded only if it is excluded under both pools.

## Positive controls (must pass before reading the matrix)
Pseudo-real streams with `holmes` plaintext: B3 period 21, C2 totient, D1 plaintext autokey L=3, F3 r=0.6 (each with its fitted q from pool `pp`).
Each is scored against every construction on pool `pp`. PASS if each control is not EXCLUDED by its own construction, and the B3, C2 and D1 controls are EXCLUDED by F1-adv.
The F3 control must be flagged as producing the lag-5 excess by F3 r=0.6 and by nothing outside family F3/F4/G2... (reported, not gated).

## Decrypts
This lane produces no decrypt candidates by design. If one arises it is scored with both English detectors (t37-t40 letter model and book-spelling model).

## Addendum A (2026-09-30, written after reading the T91 matrix, before any of the following was computed on the real stream)
Observed: the pre-registered matrix excludes F1 i.i.d. only through rep5_samesplit (the R8 residue, whose count includes DJU-BEI's two overlapping
5-grams, so it is not an independent feature), and through in5 (the lag-5 residue) for some number streams. Two follow-ups, labelled post hoc:
1. Sensitivity S1: re-judge every construction with rep5, rep5_samesplit and rep6 set aside (R8 is judged separately in residue-retest).
   Reported next to, never instead of, the registered verdicts.
2. T91b in-word difference profile. New features indchi_k, k = 2..7: chi-square flatness of (c[i+k] - c[i]) mod 29 over in-word pairs, zero bin
   excluded; and in5_d0share = share of the lag-5 in-word excess that sits in the zero bin. Rationale: a key that repeats at lag 5 inside words
   (F3, F5) makes those differences follow the plaintext difference distribution, which is not flat off zero; an effect that is pure equality is not
   produced by any key-repeat. Same criterion (|z| >= 4 and outside the copies' range). F3 r = 0.3, 0.6, F5 and F1 are re-run with these features
   (100 copies, both pools). Control: F3 r = 0.6 pseudo-real (holmes) must not be excluded by F3 r = 0.6; its indchi5 z vs F1 is reported (power).
