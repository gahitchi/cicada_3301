# T251 pre-registration (5 Oct 2026, 08:20 local)

Open item from T238: do the 13 red-drop-cap sections share one key, restarted at each drop cap with an arbitrary constant per
section? Unigram and letter-trigram depth attacks cannot decide this: with 13 sections the best fit on noise beats the true key
(checked: true heads score -3.10/rune under trigrams, a noise fit -2.97).

New instrument, from an LP2 feature we had not used for decryption: LP2 keeps its word separators, so every decrypt must be
English WORDS of the printed lengths. Word-level scoring (dictionary of the training books, trigram fallback; English -1.3 nats per
rune, random -6.3) makes the true key stand far above noise fits (plants: plaintext -340 to -420 over 13 heads vs noise optimum
about -1,050).

Test: first W = 24 runes of each section (words entirely inside the window are scored), shared K[0:24] + shift R per section,
annealed Gibbs (300 sweeps, 12 chains, beta 0.05 -> 2, then greedy). Signs vig and beau (beau = vig on -c).
Statistic: best total word score. Null N1: 100 flat random ciphertexts with LP2's exact head word spans (doublets avoided at the
LP2 rate). Bar: real above every N1 null (P < 0.01), Bonferroni 2 signs.
Power: 5 plants (held-out words, shared key + shift, skip rule) against 20 nulls N2 built the same way with a flat key.
Plants must beat the N2 maximum. Smoke (3 plants): -497, -763, -745 vs nulls -1,033 to -1,093.
Blind spot: redraws inside a head move the rest of that head off the key (expected 0.7 per 24 runes); the 5 picture changes not
on drop caps are not units here.
