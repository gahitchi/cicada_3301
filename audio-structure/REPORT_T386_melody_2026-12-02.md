# T386 LP2 contents read as sound (2 Dec 2026)

User: "not necessarily its structure behaves like a wave, but its contents". Each rune -> gematria prime (2..109), read (a) as pitch, (b) as a waveform. LP2 9 sections (cut by red-run counts); controls LP1 solved pages (9 segments >= 60 runes) as cipher runes and as plaintext. Run ~20 min. Scripts scripts/melody.py, melody_nodbl.py; raw output T386_melody_output.txt.
Interval rules (fixed before the run): consonant = ratio of neighbouring primes within 15 cents of unison/octave class, fifth, fourth, major/minor third, major/minor sixth (exact repeats counted apart as "unison"); smooth = move of 1-2 places in the rune order; turns = up/down changes.

## Own measurement (12,947 LP2 steps; 2,968 LP1 steps)
| Count | LP2 cipher | plain shuffles | shuffles keeping the doublet rule |
|---|---|---|---|
| consonant | 1,949 | median 1,909 (50/300 reach) | median 1,966 (134/200 reach) |
| exact repeats | 86 | median 445 | (rule built in) |
| smooth steps | 1,774 | median 1,690 (3/300 reach) | median 1,745 (49/200 reach) |
| turns | 8,728 | median 8,478 (0/300 reach) | median 8,744 (125/200 reach) |

- Against plain shuffles LP2 has more smooth steps and turns; all of it goes away once the shuffles also avoid repeated runes (the known doublet-skip rule). LP1 cipher behaves the same way.
- LP1 plaintext (English) does differ: consonant 395 vs median 492 (0/200 shuffles as low), smooth 511 vs 440 (0/200 as high). English letters make a "melody" with fewer consonant leaps and more small steps.
- Waveform: best single sine per LP2 section has periods 55, 34, 22, 37, 45, 50, 23, 53, 2; largest power 6.3, below the shuffle median 7.2 (81/100 reach). Phase agreement across the 9 sections, periods 2-60: best period 18, 44/100 shuffles reach it. LP1 cipher and plaintext likewise inside shuffles.

## Inference
- LP2's rune stream, heard as primes, is noise apart from the doublet rule: no consonance, no smooth contour, no shared tone or phase between sections.
- The English plaintext underneath has a measurable "melody" signature (fewer consonant leaps, more small steps), and the cipher wipes it out, as a random-looking shift should. So any sound-like content would sit in the plaintext, which needs the key; the cipher layer carries none.
- Assumptions: gematria prime as pitch value; the rune order (futhorc) for "smooth"; 15-cent tolerance; LP1 as stand-in for LP2's plaintext.
