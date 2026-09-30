# PREREG T100-T103: key values read from short words (thread "Key values from short words", 2026-09-30)
Written before any test statistic was computed on the real data.

## What is new
Earlier crib work (T32 B11/B12/C12, T33 J1) used only the 83 one-rune words (A/I) and 4 contraction runes.
Here the 448 two-rune and 720 three-rune unsolved words are added (1,251 short words, ~3,300 crib runes),
each with a weighted list of candidate plaintexts. Tests T101 (local key relations) and T102 are drift-free
by construction; T103 follows redraw drift with a DP, which T32 could not.

## Data
- Ciphertext: atomic/runes.csv, kind=rune, solved=False (12,956 runes, = cribs_lp2.json stream), words by word_gid.
- Candidate plaintexts for 1/2/3-rune words (rune values): mixture 0.5 x solved LP words of that rune length (atomic/words.csv,
  solved=True; 27/178/176 tokens) + 0.25 x KJV words spelled with digraph runes (TH EO NG OE AE IA EA) + 0.25 x KJV letter by letter,
  truncated to the top 80 candidates per length and renormalised. KJV = public Gutenberg text via GitHub (Gutenberg itself is blocked).
- Cipher models: Vigenere k=c-p, Beaufort k=c+p, variant Beaufort k=p-c (mod 29). Variant F-skip: a plaintext F must appear as literal
  F in the ciphertext and consumes no key (J19 says LP2 shows no F excess, so this is a secondary variant only).

## Word likelihood under a key hypothesis
LR_w = sum_p prior(p) * prod_r 1[k_hyp(r) == k(c_r,p_r)] * 29^L ; word score = log((1-rho)*LR_w + rho), rho=0.5 (outlier-robust).
Hypothesis score = sum of word scores, maximised over the hypothesis family's free parameters.

## Tests (each family: statistic = max over all its variants; P = rank among nulls; bar P < 0.01)
- T100 key-value marginal: EM estimate of a 29-value key distribution from all crib runes, LRT vs uniform; per cipher model; max over models.
- T101 local key relations between adjacent crib runes (same short word, or adjacent short words with no rune between):
  (a) k_next = a*k + b, (b) k_next = a*c + b (ciphertext autokey), (c) k_next = a*p + b (plaintext autokey), a,b in 0..28;
  plus any-f versions via EM of the 29x29 conditional table (LRT vs independence) for c, p and k. Max over forms and models.
- T102 position laws: k = a*x + b with x = column in line, line in page, rune index in page (b global, and b free per page).
- T103 number streams under redraw drift: k = a*s[n] + b (a 1..28, b 0..28), n = i - start + D, D non-decreasing
  (step between consecutive crib words <= ceil(0.1*gap)+1), DP maximises over D path.
  Amendment before any run (compute): D is confined to the redraw band around the expected drift 0.028*o
  (81% suppression x 1/29): |D - 0.028 o| <= 3*sqrt(0.028 o) + 5, D >= 0. T103 nulls: 100 (bar = rank 0 of 100, P 0.0099).
  s in {primes p_n, p_(p_n), cumulative prime sum, n^2, triangular T_n, n}. Restart variants: book-continuous, per segment,
  per paragraph, per page (start = first rune of the unit, n from 0). Models Vigenere and Beaufort (variant = Vigenere with -a,-b).
  a covers totients: phi(p_n) = p_n - 1 is a=1,b=-1 on primes.

Amendment before any run: within each family every variant is z-scored against its own null ensemble;
the family statistic is the max z, and the same max-z is computed for every null run (P = share of nulls >= real).
F-skip variant is applied in T100 only (T101-T103 assume a key position for every rune).

## Nulls
- Word-shuffle null: ciphertext of each short word replaced by the ciphertext of a random other unsolved word of the same length
  (keeps real ciphertext statistics incl. doublet suppression, destroys any key/position link). T100-T102: 1000 nulls; T103: 100.
- T100 also against uniform random ciphertext (random key) 1000x.

## Positive controls (must be detected at P < 0.01 or the family is reported as underpowered)
Synthetic LP2-like text: KJV words in digraph spelling (a held-out region not used for priors: priors use KJV books 1-39, the control
uses the New Testament), same total length, encrypted with Vigenere + 81% doublet redraw (key advances), then the same pipeline.
- T100: key drawn from 12 of the 29 values. T101: k_i = c_(i-1) + 7. T102: k = 5*col + b_page. T103: phi(p_n)=p_n-1 restarted per segment.

## Decision
A family at P < 0.01 is a lead: the best hypothesis then decrypts its full span, scored with both English detectors
(letter-level and book-spelling KJV trigram, pclib.score_multi), and is checked against the R8 5-gram pairs. Otherwise NULL.
Outputs: results/*.json, results/key_posterior_*.csv (posterior over key values at every crib rune, per model).
