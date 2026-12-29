# T418 prereg: key-free checks of web claims (29 Dec 2026, written before touching LP2)
Data: atomic/runes.csv, LP2 unsolved stream (12,956 runes, 2,896 words). Halves = img 17-44 / 45-72. No key search.
Family: 9 checks, 13 gated statistics in all (listed). A check "holds" only if it beats its null (top 1 in 100) AND points the same way in both halves.
| id | source claim | measure | null | draws |
|---|---|---|---|---|
| A | FlareZ123 #3616, aadct #79: lag-5 echoes come in 2-rune blocks | in-word P(w[i+1]==w[i+6] given w[i]==w[i+5]) | base in-word lag-5 rate; within-word rune shuffle | 2000 |
| B | FlareZ123 #3616: first rune = last rune rare in words >= 9 runes; fan wiki "words that begin and end with same rune" | first==last count per length class (2-4, 5-8, >=9) | same-span windows of the stream not aligned to words | exact |
| C | aadct #79, Wrinck: word sum mod 4 splits the even class | in-word lag-5 rate for sum%4 = 0 vs 2 (and 1 vs 3) | label shuffle among same-length words of the class | 2000 |
| D | mortlach 2016 chained exponentiation c[i] = m^e + c[i-1]: a doublet happens iff plaintext rune is F | doublet share at word starts; doublets by (word length, position) vs LP1-plaintext F map vs uniform-coin map | log-likelihood of both maps | exact |
| E | fan wiki "count spaces as runes" | cross-word equality at spaced distance 2-8 (separator = 1 position) | 1/29 and same-rune-distance rates | exact |
| F | fan wiki: page overlay, 30 regular / 28 irregular line spacing pages | per-page sd of line gaps, their two groups compared | label shuffle of the 58 pages | 5000 |
| G | fan wiki: base-60 block (256 bytes) as 16x16 greyscale image | horizontal + vertical neighbour correlation | byte shuffles | 5000 |
| H | pastebin AI log: excess of prime GP-sum clauses in LP2 | prime clause sums; any clause = 1033 or 3301 | runes shuffled over the stream, clause lengths kept | 2000 |
| I | fan wiki: 89 repeated pairs, GP sum 4337 | doublet count and GP sum on our transcription | none (numerology, raw only) | - |
Power: A, C, E controls by planting (A: copy 2-rune blocks at the T416 burst rate; C: plant a 0-vs-2 split of the size claimed, 47/564 vs 26/518). Others are raw counts or exact.
