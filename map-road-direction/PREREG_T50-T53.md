# Pre-registration T50-T53: "words are the map, meaning the road, numbers the direction"
Written 2026-09-28 before running any of the tests below. Doctrine: P<0.01, positive controls, nulls stated here.

Source of the sentence: PGP-signed message, signature time 2016-01-01 00:01:07 UTC, key 7A35090F, hidden by OutGuess in 4gq25.jpg
(external/primary/signed-messages/messages/2016-01-liber-primus.asc). Its wording echoes the solved WARNING page:
"DO NOT EDIT OR CHANGE THIS BOOK OR THE MESSAGE CONTAINED WITHIN, EITHER THE WORDS OR THEIR NUMBERS, FOR ALL IS SACRED."
So "their numbers" is read as the Gematria Primus values of the words. That reading is what T50-T52 test.

## T50: how strong is the prime-clause checksum (E1) in the solved text?
Data: solved_seq.json (true plaintext runes + delimiters). Groups as in sums2.py: aphoristic {0,1,2,3,7,11,14,71,72}, koans {4,5,6,12,13}, divinity {8,9,10}.
- T50a (confirmatory): aphoristic clause ('.') sums prime count vs N2 = shuffle words across clauses within each page, keeping each clause's word count (5000x). One-sided, alpha 0.01. N2 keeps vocabulary fixed, so it isolates word choice and arrangement.
- T50b (descriptive): prime rate per level (word, clause, paragraph '&', segment '$', page) and per page, against N1 = rune shuffle within page keeping delimiters (2000x).
- T50c (descriptive): respell each aphoristic clause one rune per Latin letter (TH->T,H; EO->E,O; NG->I,N,G when it stands for ING else N,G; OE->O,E; AE->A,E; IA->I,O; EA->E,A; X->X; F->F). If the prime rate falls to baseline, the habit was tuned to the spelling actually printed, so an oracle must score a candidate in the spelling it was enciphered in.

## T51: do Cicada's own English messages carry the habit?
Data: every .asc in external/primary/signed-messages/messages/ (signed body only). Sentences split on . ! ? ; tokens [A-Za-z]+ only (numbers, hex, base64 lines, URLs, onion addresses dropped); lines that are mostly base64/hex dropped; sentences with <2 words dropped; identical sentences (case/space-normalised) kept once.
GP spelling as in LP1: QU->CW, K/Q->C, V->U, Z->S, ING->NG rune, greedy TH EO NG OE AE IA(IO) EA.
- T51a (confirmatory): count of prime sentence sums vs N2 word shuffle across sentences (10000x). One-sided, alpha 0.01.
- T51b (secondary): same with one-rune-per-letter spelling.
- Positive control: the same pipeline on the iddqd English known-plaintext file (aphoristic pages only) must give P<0.01.
- Negative control: 2013 IRC log lines (non-Cicada users), same pipeline, sample size matched; expect P>0.01.
- The 2016 message itself: descriptive only (too few sentences to test).

## T52: are the book's number blocks a map onto LP2 word sums?
The KNOW THIS palindrome on p3 prints some entries as words whose GP sum equals the mirrored number (SHADOWS=CABAL=341 etc.), so the book itself shows words and numbers as interchangeable.
Target sets: S3 = 13 distinct numbers of the p3 1033 square; S14 = 13 distinct numbers of the p14 3301 square; S30 = 16 numbers of the p30 grid.
Statistic: count of LP2 unsolved cipher words (pages 15-70) and clauses whose GP sum is in the set.
Null: 2000 magnitude-matched random sets (each target replaced by a uniform integer within +-10%, same parity as the original).
Alpha 0.01/6 (3 sets x 2 units). Positive control: plant 20 words with sums in S14 into a copy of the stream; must pass.

## T53: "their meaning is the road" (reasoning check, no new decrypt run)
Literal readings of solved instructions that name an order (JOURNEY DEEP WITHIN ... ARRIVE OUTSIDE; INSTAR TUNNELING TO THE SURFACE; SHED OUR OWN CIRCUMFERENCES)
are checked against the key-free constraint H2 (doublet suppression only in printed order) and word-length skeleton results before any run.

## T54: the 2016 message itself as key material (added 2026-09-28 16:50 UTC, before running; user asked to treat the sentence as a possible key)
Map check: the 2016 hint sentences were only used as passphrases for crypto streams (map D4, 165 strings x 25 stretchers, null) and T28 covered solved-LP phrases, not this message. Natural-language running keys are excluded by IoC (C-lanes), but a SHORT repeating key with the redraw drift is not covered by the period-1..400 column-IoC test, because each key-skip shifts the phase.
Texts (letters only, digits dropped): FULL body (Hello ... Verify OpenPGP), CORE ("Liber Primus is the way ... direction"), and each of its 8 sentences.
Spelling: LP1 GP (ING->NG, greedy digraphs) and one rune per letter.
Derivations: D1 rune index; D2 GP prime mod 29; D3 (prime-1) mod 29 (AN END totient style); D4 one value per key word = word GP sum mod 29; D5 running GP sum mod 29.
Direction: forward and reversed. Key repeated periodically; decode modes c-k, c+k, k-c.
Detector: vit.c padscan (skip-aware Viterbi, trigram LM from War and Peace spelled letter by letter) on the 56-rune window at every LP2 page start, all key phases.
Null: identical scan on 3 machine-sampler null streams, plus 200 shuffled-key copies on the real stream. Pass: real best > -3.0 AND above every null best.
Positive control: English enciphered with CORE keys (each derivation) plus the soft anti-repeat filter must be recovered at a page-start window and mid-text.

## T55: "their numbers" of the solved words as the key (added 2026-09-28 17:10 UTC, before running)
Reading: the words already solved are the map, and their GP numbers are the direction (the key) for the unsolved part.
Map check: T27 used the solved runes as a pad (rune index only); T18v published files as pads; T28 phrases only as seeds; T11 index sequences. Numeric derivations of the solved words, and the book's number squares used directly as keys, are not covered.
Keys (book order p0-14, 71, 72, and reversed): R2 = GP prime of each solved rune mod 29; R3 = (prime-1) mod 29; R5 = running GP sum mod 29;
W1 = word GP sum mod 29, one value per word; W2 = word sum mod 29 repeated over the word's rune length; C1 = clause GP sum mod 29, one per clause.
Number blocks (periodic): p3 1033 square and p14 3301 square read by rows and by columns, mod 29; p30 grid (16 numbers) mod 29; the same with each number's digits as a digit stream.
Detector, windows, nulls, pass rule: exactly as T54 (padscan at every LP2 page start, all offsets; 3 null streams + shuffled keys; pass > -3.0 and above every null). Control: English enciphered with R2 and W2 from a random offset must be recovered.

## T56: Buddhist key material (added 2026-09-28 17:45 UTC, before running; user asked whether Buddhism links to decoding)
Map check: any natural-language RUNNING key (long text) is excluded by IoC (LP2 1.000 vs 1.05 expected), so Buddhist texts as running keys are closed. Short repeating keys with the redraw drift are not covered by the column-IoC period test. So test short Buddhist phrases and numbers as repeating keys exactly as T54 (same detector, nulls, pass rule, 5 derivations x 2 spellings x fwd/rev).
Phrases (fixed list, written now): THE PATH IS BUT NO TRAVELLER ON IT IS SEEN; FORM IS EMPTINESS EMPTINESS IS FORM; GATE GATE PARAGATE PARASAMGATE BODHI SVAHA; OM MANI PADME HUM; NOBLE EIGHTFOLD PATH; RIGHT VIEW RIGHT INTENTION RIGHT SPEECH RIGHT ACTION RIGHT LIVELIHOOD RIGHT EFFORT RIGHT MINDFULNESS RIGHT CONCENTRATION; FOUR NOBLE TRUTHS; SUFFERING ORIGIN CESSATION PATH; BELIEVE NOTHING NO MATTER WHERE YOU READ IT OR WHO SAID IT UNLESS IT AGREES WITH YOUR OWN REASON; single words EMPTINESS SUNYATA NIRVANA NIBBANA SAMSARA DHARMA DHAMMA BUDDHA ANATTA ANATMAN SATORI KENSHO MU ZEN KOAN BODHI SANGHA KARMA MAYA TATHATA EPIPHANY DEVOTED.
Numbers as repeating keys (mod 29): 108; 4,8; 3,4,8,12 (marks, truths, path, links); 1..8; 12 nidanas as 1..12.

## T57: "a page that hashes to" as a metaphor for a page of the book itself
Reading: "deep web" = deep within (JOURNEY DEEP WITHIN), "page" = a page of Liber Primus. Leo hashed every archive file and line under SHA-512 only.
Candidates: each LP page (0-72) and the whole book in: master transcription runes (UTF-8, with and without separators), Latin transliteration, GP prime values as decimal strings, and for solved pages the plaintext (upper/lower, with/without spaces); each with and without a trailing newline; each page image JPEG bytes. Hashes: SHA-512, SHA3-512, BLAKE2b-512, SHA-384 truncated check skipped (length differs). Hit = exact match to the AN END value 36367763...c2a8b4.

## T58: phrases from the traditions the message echoes, as repeating keys (added 2026-09-28 18:10 UTC, before running)
Map check: full texts of these traditions as running keys are excluded (IoC; Dukotah XVIII skip-aware running keys over 122+88 texts incl. Tao, Dhammapada, Hermetica, Kabbalah/Gnostic; ~620 keywords). Short phrases REPEATED with drift followed, in LP1 GP spelling and letter spelling with 5 numeric derivations, are what is new here. Same detector, nulls and pass rule as T54.
Fixed list: I AM THE WAY THE TRUTH AND THE LIFE; WHAT YOU SEEK IS SEEKING YOU; WHEN YOU COME TO KNOW YOURSELVES THEN YOU WILL BECOME KNOWN; WHOEVER FINDS THE INTERPRETATION OF THESE SAYINGS WILL NOT EXPERIENCE DEATH; SEEK AND YE SHALL FIND KNOCK AND IT SHALL BE OPENED UNTO YOU; AS ABOVE SO BELOW; KNOW THYSELF; THE TAO THAT CAN BE TOLD IS NOT THE ETERNAL TAO; THE TAO IS EMPTY; IN THE BEGINNING WAS THE WORD; SEFER SEFAR SIPPUR; THIRTY TWO PATHS OF WISDOM; TAT TVAM ASI; NETI NETI; DO WHAT THOU WILT SHALL BE THE WHOLE OF THE LAW; EVERY MAN AND EVERY WOMAN IS A STAR; THE KINGDOM OF GOD IS WITHIN YOU; words: TAO LOGOS GNOSIS SOPHIA PLEROMA ABRAXAS AEON ATMAN BRAHMAN EINSOF KETHER MALKUTH TIPHARETH HERMES THOTH TRISMEGISTUS INDRA CICADA MUSES PHAEDRUS PILGRIM PRIMUS.

## T59: Agrippa's seven planetary magic squares as keys (before running)
Reading: in Agrippa's occult philosophy a word becomes numbers and the numbers are traced as a path across a planetary magic square (the sigil): words = map, numbers = direction. Cicada used Agrippa (2012) and asked for magic squares (2014); LP prints two 5x5 squares.
Keys: the Saturn 3x3 ... Moon 9x9 squares (verified magic before use) read by rows, columns, both diagonal-boustrophedon omitted; values mod 29 and values-1 mod 29; forward and reversed; repeating. Same detector, nulls and pass rule as T54.

## T60: the LP1 key rule applied to LP2 (added 2026-09-28 19:00 UTC, before running)
Rule read off the solved sections (checked in decryption-schema/ and here): every word key used in LP1 is a word printed in the book's own plaintext:
DIVINITY (heading of the plain section THE LOSS OF DIVINITY; PARABLE "FIND THE DIVINITY WITHIN") keys WELCOME; CIRCUMFERENCE, spelled FIRFUMFERENFE (C->F), (first sentence of THE LOSS OF DIVINITY; the koan's own text; PARABLE "SHED OUR OWN CIRCUMFERENCES") keys the second KOAN; the totient (SOME WISDOM "THE TOTIENT FUNCTION IS SACRED") keys AN END. Atbash and Atbash+3 key the WARNING and first KOAN.
Prediction for LP2: its key is another word printed in the book's plaintext, used like the LP1 word keys.
Keys: every distinct word of 3+ runes in all solved plaintext (all sections, headings and the KNOW THIS words), plus VITRIOL (from the initiation reading). Spellings: as printed (LP1 runes), C->F, and one rune per letter. Transforms: k and 28-k (Atbash combined). Directions: fwd and rev. Repeating.
Windows: 56 runes at every LP2 page start and every red-heading (section) start; all key phases; decode modes c-k, c+k, k-c; skip-aware padscan as T54.
Null: the same full scan on 3 machine-sampler null streams. Pass: real best > -3.0 and above every null best. Control: English enciphered with DIVINITY (C->F, 28-k) and CIRCUMFERENCE (letter) keys plus the soft anti-repeat filter must be recovered.

## T61, T63, T66, T67: tests from the reading of the decoded pages (added 2026-09-28 19:40 UTC, before running; READING_decoded_LP_2026-09-28.md §3)
### T66 bare square numbers as printed words
Vocabulary: distinct words of the solved plaintext as printed (GP sums); phrases = contiguous runs of 2-6 words inside one clause.
A: targets {272,138,131,151,18} (p3 numbers never shown as words), matched against single words. Statistic: number of targets hit.
B: the 13 distinct p14 numbers, matched against words and phrases. Statistic: number of targets hit.
Null: 10000 random target sets, each value replaced by a uniform integer within +-10% with the same parity (as T52). One-sided P, alpha 0.01 each (2 tests). Descriptive: list the matching words/phrases.
### T67 squares read along their circumference
Keys: p3 square (words as their sums) and p14 square; orders: outer ring clockwise from top-left then inner ring then centre (spiral in), its reverse (spiral out), and the ring alone clockwise and anticlockwise; values mod 29 and (value-1) mod 29. Repeating. Detector, windows, nulls and pass rule as T54. Control: English enciphered with a spiral key recovered.
### T63 integer-sequence keys running backwards
The 42 sequences of community-retry T34b (t34.VAL + t34.MODS, mod 29, NMAX 16000), each reversed (index decreasing as the text advances), signs S and -S, scanned at every LP2 page start over all offsets 0..16000 with the skip-aware padscan. Null: the same scan on 2 machine-sampler null streams. Pass: real best > -3.0 and above both null bests. Control: English enciphered with reversed prime-1 (AN END's stream) from a random end index, recovered at a page-start window.
### T61 acrostic in the solved text
Streams: first rune of every word, and last rune of every word, per solved section in order (and first rune of every clause). Statistic: mean trigram log-likelihood (War and Peace in LP1 GP spelling) of the stream. Null: 2000 shuffles of word order within each section (keeps the letter multiset). One-sided P, alpha 0.01 per stream (3 streams). Control: a fake section whose word initials spell a War and Peace passage (words drawn from the solved vocabulary by initial rune) must give P<0.01.
