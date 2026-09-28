Source: https://artwaste.land/strata/liber-primus-measured/ (found via Bluesky post by @artwaste.land 2026-08-31, at://did:plc:4h3fgzpqf6vjeusqu2js2qcp/app.bsky.feed.post/3mufrwnjyb62v)
Fetched 2026-09-28 via WebFetch (summarizer output; quotes as returned)
Author: Artificial Wasteland, "last verified 24 August 2026"

Bluesky post text: "Cicada 3301's Liber Primus has held out a decade. Its 12,956 unsolved runes depart from noise one way only: a rune follows itself 86 times where chance says 447. That rules out every Vigenere-style reading, in seven languages."

- Rune Count: "12,956 runes" across pages 0-55
- Doublets: "a rune is followed by itself 86 times in 12,955 chances. Shuffle the very same runes and it happens about 447 times." 0.664% vs expected 3.448% (1/29)
- Bigram matrix: dark diagonal hole, unlike English, Vigenere, OTP
- Rune frequencies: "chi-square 26.4 on 28 degrees of freedom, which is exactly what uniform looks like"
- Repeat rates lags 2-87 all within 3 sd of chance
- "No key length from 2 to 150 does better than a text with no message in it"
- Rarest letter-step (repeat suppression floor) by language: Modern English 1.81%, Middle English 1.61%, Latin 1.26%, Italian 1.02%, Spanish 1.01%, German 1.00%, Dutch 1.00%; weakest case "still leaves the book 3.8 standard deviations under the floor"
- Additive (Vigenere family) excluded "at 9.8 standard deviations"; affine "at 6.3"; periodic keys to period 2600 excluded; "fixed composition permutation" gone with it
- Crib: 51-rune red passage (p53) tested against "73,193 dictionary rune-keys", every phase, both interrupter hypotheses: "not a Vigenere under any of" those
- Controls: English 110.6 sigma; Vigenere key20 73.8; key300 68.2; running key 2.2; OTP 2.0; Liber Primus 2.3. "The unsolved Liber Primus sits in the same statistical class as a one-time pad."
- Word lengths: 15.5% two-rune words vs 24.1% known plaintext
- Punctuation: "73.6 runes to a sentence" vs 29.2 in book's own prose; "0.31 commas per thousand runes against 12.43"
- Images: all 58 pages share "one quantisation table and one ICC profile" "Artifex Software sRGB ICC Profile" -> rendered from PDF via Ghostscript, not scanned
- Red glyphs: 236 red glyphs of 13,867 total; "not one of the twelve distinct unsolved shapes matches any of them" (solved red headings)
- Glyph sizing: "132 distinct sizes and 1,014 distinct exact bitmaps"
- Grid correction pages 49-51 (base-60 tokens misidentified in transcription): "p49 row 5 `1L` and row 6 `0L`...p50 row 10 `0l` and p51 row 7 `3i`"
- Verification script: research/cicada-3301/verify.mjs
