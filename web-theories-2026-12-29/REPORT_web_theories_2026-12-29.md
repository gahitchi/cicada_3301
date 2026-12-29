# Web theories on Liber Primus, swept and checked (29-30 Dec 2026)

Ask (user, 30 Dec 01:40 local): "search all over the web for clues, hypothesis, theories and check them all".
Window: everything since our 22 Dec survey, plus older pages never catalogued before (fan wiki "Ideas and Suggestions" page, mortlach's 2016 forum posts, a 2021 r/cicada notes post, artwaste, Wrinck, cicadanotebook).
Marks: **MEASURED HERE** = counted today on our transcription (LP2 12,956 runes, 2,896 words). **THEIRS** = their number, not rerun. Halves = img 17-44 / 45-72.
Prereg: `PREREG_T418.md` (written before any count). Scripts: `scripts/t418.py`; outputs: `out_A.txt` ... `out_I.txt`. No key search.

## 1. Headline
- No decryption anywhere, no signed Cicada message. Every claim since 22 Dec is either a negative (tens of billions of trials: aadct 21.5B, y22t19053 6x10^11 PRNG streams, Wrinck 15.6B, hhall15 OpenPuff + generators) or a known overfit (2retooz pages 3-7 on a 17x7 grid).
- About 40 distinct ideas found. About 30 were already closed in our files or by others. 9 were new and key-free; all 9 tested here.
- **One holds on both halves:** lag-5 echoes come in 2-rune blocks (A).
- **Two hints that miss the gate:** words of 9+ runes almost never start and end on the same rune (B); prime clause sums slightly high, and one clause sums to exactly 1033 (H).
- **Five fail:** sum mod 4 split (C), mortlach's chained exponentiation (D), spaces as key positions (E), base-60 block as an image (G), doublet numerology (I). One reproduces a known layout fact (F).

## 2. The 9 checks (MEASURED HERE)
Gate: beat the null at top 1 in 100 and point the same way in both halves.

| id | claim (source) | LP2 count | halves | null | verdict |
|---|---|---|---|---|---|
| A | lag-5 echoes come in 2-rune blocks (FlareZ123 #3616; aadct #79) | when w[i]=w[i+5] inside a word, w[i+1]=w[i+6] too in **9 of 67**; plain in-word lag-5 rate is 104 of 2,105. Words with 2+ echoes: 9, of which 8 have them side by side | A 4/41, B 5/26; 2+ echo words A 4 of 5 adjacent, B 4 of 4 | within-word rune shuffle: 0 of 2,000 reach 9 (median 1). Control (planted 2-rune copies): found 184/200 | **HOLDS** (confirms theirs). Post-hoc in origin |
| B | a word's first rune = its last rune (fan wiki); rare in long words (FlareZ123) | 9+ runes: **1 of 187** vs 6.4 from same-span stream windows; 2-4 runes 53/1,681 vs 44.9; 5-8 runes 39/945 vs 33.7 | 9+: A 1/99 vs 3.5, B 0/88 vs 2.9 | Poisson on 6.4: about 1 in 80 | **HINT** (misses gate; length cut chosen by them after looking) |
| C | word-sum mod 4 splits the even class (aadct #79, Wrinck) | sum%4=0: 47/550 vs sum%4=2: 26/504; odd classes 1 vs 3: 11/497 vs 20/554 | A 28/264 vs 14/299; B 19/286 vs 12/205 (B nearly equal) | label shuffle by length: 110/2,000 reach | **FAILS** (parity is the cut, not mod 4) |
| D | mortlach 2016: c[i] = m^e + c[i-1] mod 29, so a doublet appears exactly where the plaintext rune is F | predicts about 209 doublets (LP1 plaintext stand-in has 48 F in 2,977 runes); LP2 has 86. Doublets at word starts 23/86, word starts are 2,895/12,955 of positions | A 9/45, B 14/41 at word start | location map: uniform coin beats F map by 44.7 nats | **FAILS** |
| E | count spaces as runes (fan wiki untried list): a period-5 key running over runes + separators | cross-word equal pairs by spaced distance 3-8: 188/5,624, 235/7,540, **305/8,497 (d5)**, 289/9,185, 359/9,846, 377/10,236; all near 1/29. d2 (adjacent across a space) 23/2,895 | A d5 152/4,412, B 153/4,082 | 1/29 | **FAILS** (no echo through spaces; the doublet filter treats the space as nothing) |
| F | page overlay: 30 pages regular line spacing, 28 irregular (fan wiki) | their 28 irregular pages vs our 28 least regular by line-gap spread: 22 shared; median spread 15.4 px vs 0.6 px | - | page label shuffle 0/5,000 | **REPRODUCES**, but it is our known layout (pages with gaps at openings, drawings, number blocks); nothing new |
| G | base-60 block (pages 49-51, 256 bytes) as a 16x16 greyscale or 8x8 RGBA picture (fan wiki) | neighbour correlation across -0.051, down -0.003; 8x8x4 -0.036 | - | 2,153 and 4,806 of 5,000 byte shuffles reach | **FAILS** (no picture) |
| H | excess of prime GP-sum clauses (pastebin AI log, "possibly a 1033 sum") | **31 of 168** clauses prime vs median 22; **one clause sums to exactly 1033** (clause 134, img 30, 21 runes, 6 words, stream 3,211-3,231); none to 3301 | A 14/85, B 17/83 | runes shuffled, clause lengths kept: 58/2,000 reach 31; a 1033 or 3301 clause in 111/2,000 | **HINT** (misses gate; matches our older J8 null) |
| I | 89 repeated pairs with GP sum 4337, a twin prime (fan wiki) | 86 doublets on our transcription; GP sum of the doubled rune 4,200, not prime | - | none | **FAILS** (older transcription; numerology) |

Family: 9 checks, 13 gated statistics. A clears the gate even if the 13 are counted together (0 of 2,000 shuffles).

### What A adds
Others found it; this is our first count. When a word repeats a rune 5 places back, the next rune repeats too far more often than chance, in both halves, and 8 of the 9 words with more than one echo have them side by side. So the echo is a copy of a 2-rune piece from 5 places back, not single runes. FlareZ123 fits it as "copy a 2-rune block from 5 back at about 0.4 per 100 positions" (THEIRS). This sharpens our T416-T417 reading (some words reuse a 5-rune key from the word before): a reused key would copy a run of positions, which fits blocks rather than single runes. Not a mechanism yet.

## 3. Everything else found, and where it already stands
| idea (source) | status |
|---|---|
| doublet deficit matches the lag-6 affine excess per position (FlareZ123 #3616) | ours T410: not the same pairs; theirs is the aggregate per position, not pair-level. Left as is |
| doublet = key skip, missed 1 in 6 (dbourdeau #3028) | same as our redraw reading (C-015, 459 vs 459) |
| 616 bijective architectures; "F7_v2_CleanTwin" two-layer cipher reproduces all 12 LP2 fingerprints (Wrinck W34) | existence result only, no key; matches Dukotah R48 "one law" |
| word-boundary shift destroys lag-5; no cross-word lag-5 (Wrinck W35) | agrees with ours and with E above |
| raw 0-28 order beats relabelings, mostly via parity (Wrinck W39) | agrees with our 22 Dec relabel check (0/2,000) |
| w[-1] mod 8 = 5 at k = 5 (Wrinck W38-B) | they falsified it themselves |
| line-initial EA skew 38/594 (aadct #78) | our A14: glyph-width wrap |
| tor2web Wayback holds real 2014 Cicada onion pages; wildcard CDX listing works (Dukotah #93) | AN END page hunt; archive.org is blocked here, user-only |
| artwork: left flower 3+2, 10-dot marks on p36/38/49/56, ghost layer, p55 tree as 26-node network (Dukotah #33) | flowers confirmed T389; 10-dot = our ornament grammar; ghost layer = our grey pages; network reading is interpretation |
| T7 doublet-gap order, C5b/C32 challenges | ours T390 (half A only, underpowered) |
| 2retooz pages 3-7 17x7 grid "opening sentence" | overfit family closed (T236, map J7) |
| nexon33: page 32 seed from Fibonacci-Lucas skip indices | key search, unmeasured, excluded by our rules |
| AHMADALIPARR repo (PGP fingerprint "invariants") | no LP content |
| cicadanotebook 26 Dec: Blake link "under investigation"; tree photo fit sessions 415-433 | nothing testable yet; Blake MHH as running key closed (map B5) |
| mortlach 2016 fixed exponent c = m^3301 mod 29 | a fixed substitution; excluded by flat statistics |
| OEIS A061474 (digits alternating sum 5) as a stream key | number-stream key search; closed lane (OEIS/math streams) |
| "PRIMALITY" as a keyword beside DIVINITY (r/cicada 2021) | in our keyword lists (image-key T183) |
| pages with equal rune counts as pads for each other; OutGuess output as pads (r/cicada 2021) | cross-page pads swept by njloof (74.5M alignments); OutGuess lane closed (G) |
| one method per chapter (r/cicada 2021) | section restarts closed (B1, T412 untestable key-free) |
| Fibonacci tree 13 branches, dots 5 and 3 = 15 chapters, page x -> 57-x, Genesis 32:26 counts | numerology/page lanes closed (T40-T42, H1 reversed orders) |
| crib words DIVINITY, PILGRIM, KOAN; I/A one-rune words | crib scans closed (T100-T103, T407) |
| hash page: SHA-512/Whirlpool of lines | T184 closed |
| headings as cribs; p53 51-rune red passage (artwaste) | T407 title crib scan closed |
| AI "Zero fingerprints" thread (X, imjustnewatai) | X unreachable; title only says per-word 5-rune keys would leave traces. Our T417 found such sharing (471/11,306 vs far pairs) |
| blogs and explainers (brainbound, futureassistants, monokro, boxentriq, nahgcorp, liber-primus-site, uranometria, RiskAverse page) | general statements, no testable specifics |

## 4. Not reached
deynesdev/liber-primus-research (fetch limit twice), fan wiki Talk and main pages (site error; the Ideas page was read), X posts, reddit archive APIs (server error), libredd, religiousforums, theconspiratory. Reddit itself and archive.org stay blocked here.

## Sources
github.com/FlareZ123/liber-primus/issues/3616 · github.com/Dukotah/cicada3301/issues (13, 31, 33, 70, 76-79, 82-93) · github.com/dbourdeau/cyphersolver/issues/3028 · github.com/Wrinck/liber-primus-lp2-cryptanalysis · github.com/aadct/cicada3301-lp2-exclusions · github.com/hhall15/liber-primus-lp2 · github.com/nexon33/cicada3301 · github.com/AHMADALIPARR/Cicada-3301-2026 · uncovering-cicada.fandom.com/wiki/Liber_Primus_Ideas_and_Suggestions · calypne.boards.net/thread/78 (mortlach) · cicada3301.boards.net/thread/19 · red.ks32.dev r/cicada nx5ls7 (2021) · artwaste.land/strata/liber-primus-measured · cicadanotebook.com · pastebin.com/ndrbx8aF · mae3301.github.io/magic-squares · DEF CON 31 slides · riskaversetechnology.company/work/liber-primus · liber-primus-site.vercel.app · uranometria.pages.dev · boxentriq · brainbound.blog · futureassistants.co.uk · nahgcorp.substack.com · oeis.org/A061474
