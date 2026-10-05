# Operations catalogue (2026-10-15)
Every operation the book visibly performs on its own material, from measured results (T52, T91, T255, T290-T316, T302-T311).
Sections: s1 17-19 P, s2 20-24 M, s3 25-31 M, s4 32-39 M, s5 40-43 P, s6 44-49 P, s7 50-56 M, s8 57-70 M, s9 71-72 P, s10 73 M (AN END), s11 74 P (PARABLE). Half A = img 17-44, half B = img 45-72. P = plain, M = marked.

| # | operation | operand | page(s) | section, kind | half | exact parameters |
|---|---|---|---|---|---|---|
| 1 | reflection top-bottom | five-dot figure | 24 -> 40 | s2 M -> s5 P | A | y' = 3675 - y (axis y 1837.5), exact |
| 2 | reflection left-right + translation | five-dot figure | 24 -> 73 | s2 M -> s10 M | A -> end | axis x 1201, then up 419 px |
| 3 | rotation 180 deg (pairwise, = 1 then 2) | five-dot figure | 40 -> 73 | s5 P -> s10 M | A -> end | centre (1200.7, 1627.8), max error 0.8 px |
| 4 | scaling | three-dot row | 50 -> 56 | s7 M | B | x0.47, same orientation; gaps 417/478 (7:8); both after a paragraph end, before a red drop cap |
| 5 | mirror copy left/right | vine frames | 57-72 | s8 M, s9 P | B | axis x 1204-1206, mirrored overlap 0.983 |
| 6 | translated copy left/right (no flip) | tree, insect frames | 25-31, 41-43 | s3 M, s5 P | A | axis x 1156-1192, same-orientation overlap 0.75-0.985 |
| 7 | translated copy, two heights | crosses | 17 | s1 P | A | y 640 / 1684, axis x 1199.5 |
| 8 | repetition (frame run) | frame drawing | 17-19, 20-24, 25-31, 41-43, 57-72 | s1 P, s2 M, s3 M, s5 P, s8 M + s9 P | A x4, B x1 | 3, 5, 7, 3, 16 pages; scroll pieces 875 px apart; first copy re-drawn (17, 20, 25) or shifted 1 px (42) |
| 9 | spiral layout | 4x4 number block | 32 | s4 M | A | clockwise from row 2 col 2 |
| 10 | subtraction (+ Fibonacci index, prime) | 3301 | 32 | s4 M | A | value = abs(3301 - p_(F(n)+1)); first term 3299 red |
| 11 | single number | 7 | s3 | s3 M | A | pairs with 9-10 (number pair s3+s4) |
| 12 | numbering | list items | 53-55 | s7 M | B | red numerals 1-5 |
| 13 | base conversion | number block | 66-68 | s8 M | B | base-60 digits; pairs with 12 (s7+s8) |
| 14 | hash block | hex digits | 73 | s10 M | end | after a 10-dot lattice, as 13 after img 66's |
| 15 | colour switch red/black | runes, ornaments | all openings; 24, 70 | all | A, B | red = starts (213 runes, 13 drop caps, 3299, 1-5), red lattices = ends; red closing lines 24 (s2 M), 70 (s8 M) |
| 16 | lattice 13 (4-5-4) | ornament | 17-74 | all | A, B | 28 in LP2, one layout |
| 17 | lattice 10 (3-4-3) | ornament | 53, 55, 66, 73 | s7 M, s8 M, s10 M | B, end | only around lists and data blocks |
| 18 | lattice 23 | ornament | 74 | s11 P | end | once, last mark of the book |
| 19 | lattice 11 (3-5-3) | ornament | LP1 1-16 | LP1 | - | template only |
| 20 | modular addition | runes (value mod 29) | 17-72 | all | A, B | random-like key on continuous stream, doublet suppression |
| 21 | modular addition | runes | 73 | s10 M | end | key phi(p) mod 29, F unshifted at rune 56 |
| 22 | identity (no cipher) | runes | 74 | s11 P | end | plaintext |
| 23 | permutation | words | 17-72 | all | A, B | random-like, before encryption |
| 24 | stippling | insect | 74 | s11 P | end | 4x4 px dots, 814 pieces (128 / 511 / 175) |
| 25 | grey tone | insects, figures, tree | 25-27, 31, 39, 41-43, 49, 72 | s3 M, s4 M, s5 P, s6 P, s9 P | A and B (revised T346) | grey 184-228 (img 72 mean 204, img 49 187) |

## Only one half
- Half A only: top-bottom flip (1), translated left/right copies within a page (6, 7; but half B copies whole drawings between pages, 27, 28), spiral layout and 3301 subtraction (9, 10), the lone 7 (11), re-drawn first copies (8).
- Half B only: scaling (4), true mirror frames (5), numbered list (12), base-60 (13), 10-dot lattice in LP2 (17).
- So frames are copied unflipped in A and mirrored in B. Each half has one number pair (A: 7 + spiral, B: list + base-60).

## Only one section kind
- Marked only: all number and data operations (9-14), the 10-dot lattice (17), both red closing lines (15).
- Plain only: 23-dot lattice (18), stippling (24), plaintext identity (22).
- Mixed: reflections 1 and 3 link a marked and a plain section; frames run over both kinds.

## Closure
- Five-dot figure: the flips V (24->40) and H (24->73) and their product, a 180 deg rotation (40->73, centre x 1200.7 = page centre), all occur. With identity the set {I, V, H, rotation 180} is closed. No fourth copy exists, so the closure is pairwise, across three figures.
- Three-dot row: identity and one scaling (0.47); no flip, no second scale.
- Vines: identity and H; closed under H. Half A frames: identity and translation only, no flip.

## Chains (operations applied in sequence to one operand)
- img 32: n -> F(n) -> +1 -> p_k -> 3301 - p_k -> abs -> clockwise spiral from row 2 col 2, first term coloured red.
- Five dots: 24 -> left-right flip -> translate up 419 -> 73; 24 -> top-bottom flip -> 40; 40 -> 180 deg -> 73.
- AN END key: primes -> phi -> mod 29 -> add to plaintext (with the F rule).
- LP2 text: words -> permute -> add key mod 29 -> suppress doublets.

## Addendum: letter operations (solved pages; parameters from decryption-schema/README.md, all 9 sections re-decrypted 100%)
Alphabet = 29 runes, x in 0..28. img = transcription page + 2 (page 0 = img 1).
| # | operation | operand | page(s) | exact parameters |
|---|---|---|---|---|
| L1 | reflection of the alphabet | runes | p0 (img 1) | x -> 28 - x (Atbash) |
| L2 | reflection then translation | runes | p4-7 (img 6-9, Koan) | x -> 28 - x, then shift 3 mod 29 |
| L3 | periodic translation | runes | p1-2 (img 3-4) | p = c - k, k = DIVINITY (period 8), continuous; fixed point: literal F not shifted, key not advanced (11 times: 48, 74, 84, 132, 159, 160, 250, 421, 443, 465, 514) |
| L4 | periodic translation | runes | p12-13 (img 14-15) | k = FIRFUMFERENFE (period 13); literal F at 49, 58 |
| L5 | identity | runes | p3, p8-11, p14 (img 5, 10-13, 16); p72 (img 74, PARABLE) | none |
| L6 | aperiodic translation | runes | p71 (img 73, AN END) | k_i = phi(p_i) mod 29 over primes; literal F at rune 56 |
| L7 | permutation, then aperiodic translation, then doublet suppression | words, runes | LP2 img 17-72 | random-like key, mod 29, continuous; no restarts |

## Figures and letters side by side
| page / section | figure operations | letter operations |
|---|---|---|
| img 1 (LP1 WARNING) | two dots on centre line | reflection (L1) |
| img 3-4 (trees) | tree picture run | periodic translation, period 8, F fixed point (L3) |
| img 6-9 (tablet, Koan) | tablet picture run | reflection + translation 3 (L2) |
| img 10-13 (women) | picture run; 10-dot lattices at list | identity (L5) |
| img 14-15 (lying man) | picture run | periodic translation, period 13 (L4) |
| LP2 s1 17-19 P | crosses: translated copies, run 3 | L7 |
| s2 20-24 M | scrolls run 5; five dots (img 24) = origin figure | L7 |
| s3 25-31 M | trees: unflipped copies, run 7 | L7 |
| s4 32-39 M | spiral layout + 3301 - p chain (img 32) | L7 |
| s5 40-43 P | five dots flipped top-bottom (img 40); insects unflipped copies, run 3 | L7 |
| s6 44-49 P | none | L7 |
| s7 50-56 M | three-dot row scaled 0.47 (50 -> 56); list 1-5; 10-dot | L7 |
| s8 57-70 M | vines mirrored left-right; base-60 block; 10-dot | L7 |
| s9 71-72 P | vines mirrored | L7 |
| s10 img 73 M (AN END) | five dots flipped left-right + up 419 px (= img 40 turned 180 deg) ; 10-dot; hex block | aperiodic translation phi(p) (L6), F fixed point |
| s11 img 74 P (PARABLE) | stippled insect; 23-dot | identity (L5) |

## Where both families meet
- Reflection appears in both families: the alphabet reflection x -> 28 - x (img 1, Koan img 6-9) and the figure reflections (five dots 24 -> 40, 24 -> 73, vines). They never sit on the same page: alphabet reflection only in LP1, figure reflection only in LP2 and img 73.
- Reflection then translation appears in both: Koan letters (28 - x, then +3) and the img 73 dots (left-right flip, then up 419 px).
- On one page together: AN END (img 73) has a figure reflection + translation and a letter aperiodic translation. PARABLE (img 74) has letter identity and no figure transform (single drawing). LP1 img 1 has letter reflection and the two-dot mark on the centre line.
- LP2 letters are one operation chain (L7) on every page, whatever the figure operation; the figure operations change from section to section.
- Fixed point (unshifted F) appears with periodic and aperiodic translations in LP1 and AN END, never in LP2 (doublet suppression instead).

## Addendum 2026-10-17 (SG2, Sacred geometry thread)
| # | operation | operand | page(s) | section, kind | half | exact parameters |
|---|---|---|---|---|---|---|
| 26 | column tripling | 13-dot ornament (b a b) | 74 | s11 P | end | 23-dot ornament = 13-dot with its centre column tripled (b a b -> b a a a b); columns a 5 dots/19 px, b 4 dots/17 px, 15 px apart; mean residual 0.65 px |
| 27 | translated copy + scale, grey | tree | 49 -> 72 | s6 P -> s9 P | B | 72 -> 49: width 0.938, height 1.021 (uneven or re-drawn, T349), no flip; img 49 blurred fill, img 72 thin outline (Sacred geometry survey N2; grey confirmed T346) |
| 28 | translated copy | winged cicada | 70 -> 72 | s8 M -> s9 P | B | moved, same height y 2706 under 4 text lines (survey; Everything connected batch 7) |
