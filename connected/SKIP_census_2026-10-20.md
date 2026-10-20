# Skip census (20 Oct 16:45 local): sequences that leave out or treat differently one element or a small set
From files only (ISO_PATTERNS sections 7, 13; research map T91-T95; PRIMES_map; LEADS_round2). No new measurements. Prime index n = the n-th prime (2 = 1st).

| # | sequence | skipped / treated differently | index or position | year | known? |
|---|---|---|---|---|---|
| S1 | official images with both sides consecutive primes: pairs #96-97, 98-99, 101-102, 103-104, 105-106 | 541 (prime #100) never appears as a side in any of 275 official images held | #100; 5th of the 11 primes #96-106 | 2012-2016 | new (not in our sources) |
| S2 | 2014 reply trailing spaces: 2 3 5 7 11 13 17 _ 23 29 31 37 | 19 missing | prime #8; 8th of the 12 primes up to 37 | 2014 | counts known; the gap not in our sources |
| S3 | 2013 first onion spaces: 5 3 2 2 3 5 | stops at 5 (no 7); the 2 is doubled at the centre | max prime #3; centre pair | 2013 | counts known; mirror not in our sources |
| S4 | 2012 Valete spaces: 2..13 then 13..2 back (1 1 2 on wrapped lines between) | 13 is the turning point | prime #6 | 2012 | counts known; mirror not in our sources |
| S5 | 2015 statement spaces: 5 3 2, then 5 7 | the rising part restarts at 5 (2 and 3 not repeated) | primes #1-2 | 2015 | counts known |
| S6 | disc prime_echo, all 464 primes 2..3301 | pause after 1033 (1.96 s) and 2 s at 3301 | #174 and #464 (last) | 2013 | disc public since 2013, likely known |
| S7 | 2013 server prime list: 2..71 then 1229..3299 | 73..1223 left out; also leaves out 3301 itself | block #21-#200; #464 dropped, ends at #463 | 2013 | known (research map R18) |
| S8 | LP1 prime/totient key streams (solved pages) | rune F (value 2, rune index 0) left unenciphered, the stream does not advance | rune 0 / GP value 2 | 2014 | community-known |
| S9 | LP2 doublet-skip: a key shift that would repeat the previous rune is redrawn | doublets survive irregularly, as a coin flip per collision (T93-T95), not on any grid | none | 2014 | rarity of doublets community-known; the redraw reading is ours (T91) |
| S10 | img 32 spiral, 16 terms | last leg (terms 13-16, bottom row) gets about 17 px extra space | terms 13-16 | 2014 | per coordinator; not re-checked here |

## Shared properties (each flagged possibly chance)
1. **3301 treated differently in both 2013 prime lists** (S6 pauses on it, S7 drops it and ends at 3299). Same element, same year. Possibly chance; 3301 is the group's own number, so a special role is expected.
2. **2014 has both single-prime gaps' neighbourhood:** the 2014 reply skips 19 (S2), and the 2014 opener image is 547x557 (#101-102), the pair right after the missing 541 (S1). Same year only. Possibly chance.
3. **Value 2 / first prime:** S8's F has GP value 2 = prime #1; S3 doubles the 2 at its centre; S5 does not repeat 2 when it restarts. Three different treatments of the same value. Possibly chance (2 is the smallest element of every one of these runs).
4. **Number 13:** S4 turns at 13; S10's odd leg starts at term 13. Index vs value, different kinds. Possibly chance.
- No match between the two single skipped primes: 19 (#8) and 541 (#100) share no index, digit or position property found (541 mod 19 = 9; positions 8 of 12 and 5 of 11).
- S7's block (#21-#200) has no endpoint equal to any other skip.
