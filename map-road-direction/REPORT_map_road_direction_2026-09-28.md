# "Its words are the map, their meaning is the road, and their numbers are the direction"
Thread: map, road, direction (2026-09-28). Pre-registration: `PREREG_T50-T53.md` (T50-T54). Scripts: `scripts/`. Results: `results/`.

## 1. Where the sentence comes from
- PGP-signed message, key 7A35090F, signature time 2016-01-01 00:01:07 UTC, hidden with OutGuess in `4gq25.jpg`
  (`external/primary/signed-messages/messages/2016-01-liber-primus.asc`; reproduced in `primary/2014-2017/micheloosterhof_cicada-2016/stage01/`).
- Exact text: "Hello. / The path lies empty; epiphany seeks the devoted. / Liber Primus is the way.  Its words are the map, their / meaning is the road, and their numbers are the direction. / Seek and you will be found. / Good luck. / 3301 / Beware false paths.  Verify OpenPGP 7A35090F."
  Note "Seek and you will be found" (not "find"). One trailing space after "their" (line-wrap, not a prime whitespace signature like the 2012-14 messages).
- It is the last authenticated Cicada message about LP before the 2017 "beware false paths" warning. No new material followed.

## 2. What the words point at inside the book (checked facts)
- **"their numbers" = the Gematria Primus values.** The solved WARNING page says: "DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN, EITHER THE WORDS OR THEIR NUMBERS, FOR ALL IS SACRED." The 2016 message reuses "the words ... their numbers" from that page.
- **The book itself shows words standing in for numbers.** The KNOW THIS palindrome on p3 (a 5x5 square whose rows sum to 1033) prints some entries as runic words whose GP sum equals the mirrored number: SHADOWS = CABAL = 341, AETHEREAL = 366, BUFFERS = MOURNFUL = 199, VOID = 130, CARNAL = ANALOG = 320, OBSCURA = 245, FORM = 91 (centre), MOBIUS = 226. The numbers 272, 138, 131, 151 and 18 are never given as words.
- Number blocks in the book: p3 (1033 square), p14 (3301 square, all numbers), p30 = LP2 p15 (16 numbers = 3301 - p at Fibonacci-indexed prime indices, ledger R14), p51-53 small digits, p64-66 base-60 block, p71 AN END hash.

## 3. Results
| Test | Question | Result |
|---|---|---|
| T50a | Are clause GP sums prime more than chance in the solved aphoristic pages, with the vocabulary held fixed (word shuffle)? | **Yes: 37 of 55 prime vs 8.1 ± 2.7 expected, P < 0.0002 (z ≈ 11).** Per page: WARNING 9/10, PARABLE 4/4, p14 5/6, p11 5/8, p3 4/6. |
| T50a koans / divinity | Same in the narrative pages | No: koans 4/29 (null 4.2, P 0.63); Loss of Divinity 4/16 (P 0.15). |
| T50b | Other levels (word, paragraph, segment, page) | No signal. The habit lives at clause level only. |
| T50c | Does it survive re-spelling the same clauses one rune per letter? | **No: 11/55 vs 8.3, P 0.20.** The primes were tuned to the exact rune spelling that was printed. |
| T51 | Do Cicada's own English messages (78 distinct sentences, 2012-2017) carry it? | No: 12/78 vs 10.8, P 0.39 (letter-level spelling P 0.11). Controls: pipeline on solved aphoristic text P 0.0002; IRC chat P 0.81. The 2016 message has 1 prime sentence of 8 (the key sentence itself, 2819), which is chance level. |
| T52 | Do the book's number blocks (p3, p14, p30) mark LP2 cipher words or clauses by GP sum? | No: all six cells P ≥ 0.15 (planted control P 0.0005). |
| T54 | Is the 2016 message itself the key? Full text, core sentence and each sentence; GP and letter spelling; runes, primes mod 29, totients mod 29, word sums, running sums; forward and reversed; repeating; skip-aware decoder at all 56 LP2 page starts | **Null.** 216 keys, best −3.319 (S7 "Beware false paths", GP runes, p58). Null streams best −3.307 / −3.333 / −3.355, shuffled keys −3.351. Pass bar −3.0; English ≈ −2.1. Controls recovered all five derivations (−2.00 to −2.49). |

## 4. What this means for the user's reading
- "Their numbers are the direction" as "the numbers prove whether a plaintext is real" is **supported for the kind of text Cicada wrote as aphorisms**: in those pages two clauses in three sum to a prime, against about one in seven by chance. It is a real, authored checksum and it needs no language model.
- It is **not universal**: the koan and Loss of Divinity narratives and Cicada's signed English messages do not have it. So a true LP2 plaintext may or may not carry it, depending on genre. LP2 clauses are long (median 47 runes, ledger R10), which reads like prose.
- It is **spelling-exact**: re-spelling kills it. A candidate must be scored in the runes it decrypts to. That is automatic for a real decrypt.
- "Its words are the map" is literal in one place: the p3 palindrome, where words and numbers are interchangeable by GP sum. That map does not reach into the LP2 ciphertext (T52), which is expected if the words of the map are in the plaintext.
- "Their meaning is the road": instructions that name an order (JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE; LIKE THE INSTAR TUNNELING TO THE SURFACE; SHED OUR OWN CIRCUMFERENCES) cannot apply to the ciphertext order: doublet suppression exists only in printed reading order (map H2, vertical neighbours 1.01x), so the cipher ran in printed order. Word dividers are cleartext and word lengths fit ordered English (E3/T12), so the plaintext words are in order too.
- The 2016 message is not itself the key under any direct use tested in T54, and it was already null as a passphrase for crypto streams (map D4).

## 5. Checksum oracle (for candidate plaintexts)
`scripts/checksum_oracle.py`: `oracle(clauses)` takes the decrypted runes split at the page's clause marks. It returns the prime-clause count, the count expected from the candidate's own letter frequencies and clause lengths, and an exact p-value. Calibration: `results/oracle_calibration.json` (see section 6).

## 6. Oracle calibration
- Solved text through the oracle: aphoristic group 37/55 vs 8.0 expected (p 6e-20); koans 4/29 vs 4.1 (p 0.60); Loss of Divinity 4/16 vs 2.4 (p 0.21).
  Single pages: WARNING p 1e-6, p14 0.0004, PARABLE 0.0004, p11 0.002, p3 0.006, p2 0.008; narrative pages all > 0.07.
- False positives on random decrypts at LP2 clause lengths (uniform and English letter frequencies, 300 trials): 0.7% at p < 0.01, 0.3% at p < 0.001.
- LP2 has 168 clauses on pages 15-70 (median 56.5 runes). Random text gives about 22 prime clauses; 37 or more is needed for p < 0.001.
- Power for a whole-book candidate at p < 0.001: 100% if the true plaintext has the aphoristic rate (0.67) or 0.45, 99% at 0.30, 28% at 0.20.
- Power for one page (about 3 clauses) at p < 0.01: 31% at rate 0.67, 11% at 0.45, 4% at 0.30. **One page cannot be confirmed or rejected by the numbers alone.** Use it on long candidates or as a second opinion next to the English score.
- Note: a 1-rune clause always sums to a prime (every rune value is prime); the oracle's null handles this.

## 7. Leads logged (sub-threshold, per the user's instruction)
- T51b: Cicada messages in letter-level spelling 15/78 prime, P 0.11 (not a lead by itself).
- "Beware false paths" sums to 812 in GP, which is one of the p14 3301-square numbers. One coincidence among 8 sentences x 13 targets; recorded only.
- The five p3 numbers never shown as words (272, 138, 131, 151, 18) are the natural cribs if the map continues into LP2 plaintext: words with those GP sums. Not testable without a key.

## 8. The whole message, phrase by phrase (added 17:15 UTC)
| Phrase | What it echoes (checked unless marked inferred) | What it could point to | Status |
|---|---|---|---|
| "Hello." / "Good luck. 3301" | Standard opening and closing of every signed message 2012-2017 | Nothing specific | n/a |
| "The path lies empty" | "Path" recurs only in Cicada's warnings ("Beware false paths", 2016 and 2017). Inferred: the Visuddhimagga line "the path is, but no traveller on it is seen", i.e. nobody was progressing after 2014 | A status remark, not a method. A Buddhist text as running key is excluded by the IoC result (no natural-language running key fits) | Closed as key |
| "epiphany seeks the devoted" | Inverts "the devoted seek epiphany", the same subject/object swap as "seek and you will be found" (Matthew 7:7 says "find"). The LP koans teach the same reversal ("THE I IS THE VOICE") | Role reversal = subtract the other way (p = k - c, Beaufort) or read the other way | Beaufort and c+k are in every padscan run (modes 0-2); reversed book order in H1 and T54/T55 |
| "Liber Primus is the way" | WELCOME page: "FOR THOSE WHO FIND THEIR WAY HERE"; the 2014 message "Let the text guide you"; 2013 "You already have everything you need" | The key is inside the book, not outside | Tested as T55 (below) |
| "Its words are the map" | WARNING page: "EITHER THE WORDS OR THEIR NUMBERS"; p3 palindrome where words stand for numbers | Words and numbers interchangeable by GP sum | T52 null for LP2 ciphertext |
| "their meaning is the road" | Solved instructions: QUESTION ALL THINGS, JOURNEY DEEP WITHIN, SHED OUR CIRCUMFERENCES, PROGRAM YOUR MIND | Orders of reading | Excluded for the cipher step by H2 (anti-repeat only in printed order) |
| "their numbers are the direction" | WARNING page again; THE PRIMES ARE SACRED; THE TOTIENT FUNCTION IS SACRED | GP values as checksum (T50: real in aphoristic text) or as key (T54, T55) | Checksum established; key readings null |
| "Seek and you will be found" | AN END: "IT IS THE DUTY OF EVERY PILGRIM TO SEEK OUT THIS PAGE" (the deep-web page that hashes to the AN END hash); 2014 "We look forward to hearing from you" | Finding the AN END page gets you contacted | External; the hash has never been matched (ANOMALIES B9) |
| "Beware false paths. Verify OpenPGP 7A35090F." | Repeated alone in April 2017 | Authentication only | n/a |

### T55 result: the solved words' numbers as the key
Keys: solved runes' primes mod 29, totients mod 29, running sums, word sums (one per word, and spread over each word), clause sums, book order and reversed, every offset; plus the p3, p14 and p30 number blocks by rows, columns and digits, repeating.
Real best −3.317 (R2 reversed). Null streams −3.283 / −3.297 / −3.283. Controls −2.12 to −2.24 at a page start. **Null**: the real text scores below every null.

## 9. Buddhism, the Warning page, and "a page" as metaphor (added 17:55 UTC)
### Buddhist content in the solved pages (text checked; sources marked inferred)
- WARNING: "BELIEVE NOTHING FROM THIS BOOK EXCEPT WHAT YOU KNOW TO BE TRUE. TEST THE KNOWLEDGE." Inferred source: the popular paraphrase of the Kalama Sutta attributed to the Buddha ("Believe nothing ... unless it agrees with your own reason").
- WELCOME: "AN END TO ALL STRUGGLE AND SUFFERING ... ULTIMATELY YOU WILL DISCOVER AN END TO SELF" (cessation of suffering; no-self).
- LOSS OF DIVINITY: CONSUMPTION, PRESERVATION, ADHERENCE, and "NEVER BECOME ATTACHED TO WHAT YOU OWN" (craving, clinging, attachment to views).
- KOANS: Zen teaching form; "THE I IS THE VOICE OF THE CIRCUMFERENCE" and the student enlightened by seeing the I (no-self). 2013 message: "knock on the sky and listen to the sound" (inferred: a Zen saying).
- 2016: "the path lies empty" (inferred: "the path is, but no traveller on it is seen", Visuddhimagga).
The book mixes this with Gnostic and Christian words (DIVINITY, PILGRIM, "seek and you will find"), so Buddhism is one strand of its philosophy.

### The 2016 sentence is a gloss of one Warning sentence
WARNING: "DO NOT EDIT OR CHANGE [THIS BOOK] OR [THE MESSAGE CONTAINED WITHIN], EITHER [THE WORDS] OR [THEIR NUMBERS], FOR ALL IS SACRED."
2016: "[Liber Primus] is the way. [Its words] are the map, [their meaning] is the road, and [their numbers] are the direction."
Four items map one to one: book, message within = meaning, words, numbers. "Do not change the words or their numbers" is what a checksum protects, and the Warning itself has 9 of its 10 clause sums prime (T50).

### T56 Buddhist phrases and numbers as keys: null
630 keys (9 phrases incl. the eightfold path and the Heart Sutra mantra, 22 single words, 5 number sets; 5 derivations, 2 spellings, fwd/rev), skip-aware at every page start. Real best −3.345 (Visuddhimagga line, totients, reversed). Null streams −3.329 / −3.310 / −3.273. Long Buddhist texts as running keys were already excluded by the IoC result.

### T57 "the page" as a page of Liber Primus: no match
3,258 renderings (each page and the whole book as runes, Latin, GP numbers, solved plaintext, the known-plaintext file line by line, every page JPEG; with and without line endings) under SHA-512, SHA3-512 and BLAKE2b-512: no match to the AN END hash. (Whirlpool unavailable here; Leo's archive run covered SHA-512.)
Remaining metaphorical reading, untestable now: the "page" is the LP2 plaintext itself, reached by "journeying deep within". If so, the AN END hash is the final verifier of a full decryption, and a candidate plaintext should be hashed in these renderings.

## 10. Reading "the path" and "the page" figuratively (added 18:25 UTC)
Everything in this section is **interpretation**. Quotations from outside the book are from memory and were not checked against a text here; attributions marked "commonly attributed" are uncertain.

### Each phrase has a close parallel in a different tradition
| 2016 phrase | Parallel | Tradition |
|---|---|---|
| "The path lies empty" | "The Tao is empty, yet use never drains it" (Tao Te Ching 4); "the path is, but no traveller on it is seen" (Visuddhimagga) | Taoist, Buddhist |
| "epiphany seeks the devoted" | "What you seek is seeking you" (commonly attributed to Rumi); Plato's Phaedrus myth: the cicadas watch who stays devoted to philosophy and report them to the Muses | Sufi, Greek |
| "Liber Primus is the way" | "I am the way, the truth and the life" (John 14:6); Tao = "the way". The WARNING continues "FIND YOUR TRUTH ... EXPERIENCE YOUR DEATH" (way, truth, and life inverted) | Christian, Taoist |
| "words ... meaning ... numbers" | Sefer Yetzirah 1:1: the world made with three books: sefer (text), sippur (telling), sefar (number), through 32 paths of wisdom; Greek logos means word, reason and ratio at once | Kabbalist, Greek |
| "Seek and you will be found" | "When you come to know yourselves, then you will become known" (Gospel of Thomas 3); "Whoever finds the interpretation of these sayings will not experience death" (Thomas 1) | Gnostic |
| WARNING "Believe nothing ... except what you know to be true" | Kalama Sutta paraphrase commonly attributed to the Buddha | Buddhist |
| PARABLE "shed our own circumferences ... emerge" | Chinese jade cicadas and "the golden cicada sheds its shell" as rebirth | Taoist / Chinese |

The shared root they all state: what is sought is within the seeker, words only point at it (the finger and the moon), and it has to be verified by one's own experience. That is also the stance of the solved pages (DISCOVER TRUTH INSIDE YOURSELF, FIND THE DIVINITY WITHIN, JOURNEY DEEP WITHIN AND YOU WILL ARRIVE OUTSIDE).

### What "the page" could stand for
1. **The self.** "Within the deep web" = deep within; the page = one's own original face (the Zen koan the LP koan imitates: WHO ARE YOU). A hash fits this exactly: it cannot be turned back into what it came from, but it confirms the thing instantly once you hold it. Epiphany works the same way: you can't reason your way to it, you recognize it when it comes.
2. **Being found.** Seeking the page is what gets the seeker noticed (Phaedrus's cicadas; Thomas 3; Cicada's own recruitment). The page is where the seeker and the watcher meet.
3. **The plaintext of LP2 itself** (the practical version): the page you reach by going deep within the book, with the hash as the proof of a full solution.

### What the philosophy says about method (one concrete link)
In the solved pages the key is hidden inside the message it unlocks: DIVINITY opens the pages whose book speaks of THE LOSS OF DIVINITY, and CIRCUMFERENCE opens the koan about THE VOICE OF THE CIRCUMFERENCE (Dukotah's LP1 recon). "The key is within" is not only philosophy there; it is how LP1 was built. For LP2 the analogue is a key word taken from LP2's own unknown text. It can only be guessed by theme (Dukotah's 58 themed keys under the anti-repeat step were null).

### T58 and T59 results: null
- T58: 39 phrases and words from these traditions as repeating keys (GP and letter spelling, 5 derivations, fwd/rev), skip-aware at every page start.
- T59: Agrippa's seven planetary magic squares (all verified magic), rows and columns, values and values−1 mod 29, fwd/rev, repeating.
- 836 keys in all. Real best −3.344 (Moon square by rows). Null streams −3.285 / −3.315 / −3.348. Controls −2.15 to −2.62. Pass bar −3.0.

## 11. How the LP1 keys link to their sections, and what the rule predicts for LP2 (added 19:15 UTC)
### The rule (checked against the solved text; methods from decryption-schema/)
| Section (order) | Method | Where the key is printed | Relation |
|---|---|---|---|
| A WARNING (p0) | Atbash | no word | mirror of the alphabet |
| WELCOME (p1-2) | Vigenère DIVINITY, p = c − k, plaintext F skips the key | heading of the later plain section THE LOSS OF DIVINITY (p8); PARABLE "FIND THE DIVINITY WITHIN" (p72) | WELCOME's theme is the holy self ("EACH INTELLIGENCE IS HOLY") |
| SOME WISDOM (p3) | plain | names THE PRIMES and THE TOTIENT FUNCTION as sacred | key source for AN END |
| A KOAN (p4-7) | Atbash + 3 | no word (speculative: "THREE BEHAVIORS" on p8) | |
| THE LOSS OF DIVINITY (p8-11) | plain | its heading and first sentence name both word keys: "THE LOSS OF DIVINITY. THE CIRCUMFERENCE PRACTICES THREE BEHAVIORS" | key source for WELCOME and the second KOAN |
| A KOAN (p12-13) | Vigenère FIRFUMFERENFE (CIRCUMFERENCE with C→F) | p8 first sentence; the koan's own text "THE VOICE OF THE CIRCUMFERENCE"; PARABLE "SHED OUR OWN CIRCUMFERENCES" | the key is the koan's subject |
| AN INSTRUCTION (p14) | plain | "DISCOVER TRUTH INSIDE YOURSELF" | |
| unsolved LP2 (p15-70) | ? | ? | |
| AN END (p71) | φ(prime) stream | SOME WISDOM p3 | |
| PARABLE (p72) | plain | names CIRCUMFERENCES then DIVINITY, the reverse of p8's DIVINITY then CIRCUMFERENCE | closes the book as p8 opened the keys |

So: **every key is named in the book's unencrypted text, and each word key is the subject of the section it opens.** The plain sections are the map; understanding what a section is about (its meaning) tells you which printed word opens it. PARABLE's instruction "FIND THE DIVINITY WITHIN" is, read literally, how WELCOME was opened.

### What the rule predicts for LP2
LP2's own headings are encrypted, so their subjects are unknown; their shapes are in the atomic report (for example p69 is "A" + an 8-letter word). The only unencrypted LP2 text is PARABLE, whose unused nouns are INSTAR, SURFACE, TUNNELING, SHED, EMERGE, plus every other word printed in plain in the book.

### T60 result: null
All 251 distinct words of 3+ runes printed anywhere in the solved plaintext (headings and KNOW THIS words included) plus VITRIOL; spelled as printed, with C→F, and letter by letter; key and 28 − key (Atbash combined); forward and reversed; repeating. 1,468 keys, 60 windows (every page start and every red heading), skip-aware.
Real best −3.308 (PRESERVE). Null streams −3.283 / −3.068 / −3.349. Controls −2.25 to −2.36. **No printed word is LP2's key used the way LP1 used DIVINITY and CIRCUMFERENCE.** Either the key is a word not printed in plain (for example a word from LP2's own hidden text, as CIRCUMFERENCE was inside its own koan), or LP2 uses a stream like AN END's plus the anti-repeat step.

### Interpretation (user's questions)
- "Experience your death" as the death of how one knew things: Zen calls this the Great Death; the Masonic third degree stages a death and raising; the Gospel of Thomas says the one who finds the meaning "will not experience death". LP inverts it: the old way of knowing must die.
- Initiation: in the Masonic chamber of reflection the candidate sits alone with the word V.I.T.R.I.O.L. ("visit the interior of the earth; by rectifying you will find the hidden stone"), which matches the instar underground and JOURNEY DEEP WITHIN. Cicada's 2014 message: "Your enlightenment awaits you." (Checked in the signed messages.) VITRIOL was tested in T60 as a key: null.
- What to search for inside: the first koan strips away name, profession, species and "a consciousness inhabiting an arbitrary body" as "what you are, not who you are"; the second says "THE I IS THE VOICE OF THE CIRCUMFERENCE", so even the inner voice saying "I" is the shell. What remains is what the traditions call the original face, the Atman, the divine spark: FIND THE DIVINITY WITHIN.
- Gospel of Thomas 2 gives the sequence seek, find, be troubled, be astonished, rule over the All. Cicada worked this way in 2012-2014 (each solve led to new contact), so an external step after decoding is plausible but cannot be tested.

## 12. Tests from the reading of the decoded pages: T61, T63, T66, T67 (added 19:40 UTC)
The reading is in `READING_decoded_LP_2026-09-28.md`; pre-registrations in `PREREG_T50-T53.md` (written before running). All four are **null**, and every positive control was recovered.

| Test | What was tested | Real | Null / reference | Control | Verdict |
|---|---|---|---|---|---|
| T66 A | p3 square's five bare numbers (272, 138, 131, 151, 18) as GP sums of printed words | 4/5 hit (272 TELL, IMPOSE; 138 WHEN; 151 FIND; 18 OR) | 3.13 expected, P 0.38 | n/a | null |
| T66 B | p14 square's 13 numbers as printed words or 2-6-word phrases | 11/13 | 10.32 expected, P 0.48 | n/a | null |
| T67 | both squares as keys read clockwise and anticlockwise around the ring, spiralling in and out, mod 29 and minus 1 (16 keys), skip-aware at every page start | −3.483 | −3.299 / −3.413 / −3.449 | −2.08 to −2.43 | null |
| T63 | AN END's method run backwards: 41 T34b sequences (prime−1, phi, primes, Fibonacci, ...) reversed, S and −S, all 16,000 offsets, every page start | −3.177 (rad) | −3.029 / −3.124 | prime−1 and phi planted at random end indices: recovered at the exact offset (−2.10 to −2.60) | null |
| T61 | acrostic / telestich of the solved text: first rune of each word, last rune of each word, first rune of each clause, scored by an English trigram model against word-order shuffles | first P 0.63; last P 0.007; clause-first P 0.53 | see calibration below | fake section with a hidden acrostic: P 0.0005 | null after calibration |

**T61 calibration (added after the result, so post hoc).** The last-rune stream passed the pre-registered shuffle null (P 0.007), so I ran the same test on 100 ordinary War and Peace passages cut to the same section, clause and word shape. Ordinary English passes this null 14% of the time, because real word order ("of the", "in the", plural endings) orders last letters and the shuffle destroys that. Against ordinary English the LP value is unremarkable (P 0.18). The first-rune stream is lower than ordinary English (P 0.85). One section, THE LOSS OF DIVINITY, has a first-rune P of 0.002 on its own; ordinary English of the same shape reaches that 0.5% of the time, but it is the best of 9 sections (corrected about 0.05), and the initials come from the section's repeated phrases ("WE WILL NOT BE STRONG ENOUGH" twice, "BELONG AND BE RIGHT" twice, "YOU OWN" twice). They spell nothing. Logged as residue, not a lead.

**Pre-registration deviation.** T63's pre-registration says 42 sequences; the list it names (t34.VAL + t34.MODS) has 41. The run used that exact list.

**What this closes.** The squares carry no hidden word layer beyond chance, and read as rings or spirals they are not LP2's key. AN END's stream family does not open LP2 backwards from the end. The solved text hides no acrostic or telestich. The reading stays interpretation; none of its four concrete readings produced a key or crib for the Mathematical analysis thread.

Scripts: `scripts/t61.py`, `t61b.py`, `t61c.py`, `t63.py`, `t66.py`, `t67.py`. Results: `results/t61*.json`, `t63_*.json`, `t66.json`, `t67_*.json`.
