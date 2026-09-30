# T38 quotes as quotations (exploratory, NOT pre-registered; matcher written before any null was seen)
7 LP2 quote spans (atomic/derived/quotes.json). Word-rune-length skeleton matched against 3.86M words (19 Gutenberg texts incl. KJV, Blake,
Milton, Whitman x2, Shakespeare; 18 philosophy/scripture texts incl. Upanishads, Tao Te King, Marriage of Heaven and Hell, Imitation of Christ,
Meditations, Enchiridion, Consolation, Book of Tea, Siddhartha, Prophet, Emerson's Nature), every English word allowed every rune spelling (digraphs optional).
Short quotes (2, 4, 5 words) match thousands of places: no information. Long quotes (13, 14, 14, 34 words): no full match anywhere.
Longest partial run vs 40 shuffled-skeleton nulls: p55 11/14 (P 0.22), p57a 10/13 (P 0.049), p57-58 9/34 (P 1.0), p68 8/14 (P 0.95). NULL.
Not covered (network blocks Gutenberg/sacred-texts): Liber AL, Emerson's Essays, Zarathustra, Gita, Dhammapada, Koran, Gospel of Thomas.
# T40 adjudicator languages and spellings
The detector LM (t24/prep.py) is letter-level English (TH = 2 runes). Mean 150-rune score: English letter-level -2.32, Latin (letters) -2.93,
Latin (digraphs) -3.13, English digraph (LP2 solved style) -2.96, Old English letters -3.15, Old English digraphs -3.88, random -4.7.
Stage-1 abandon (<-3.45 at rune 26) would drop: English letter 0%, English digraph 15%, Latin 5-21%, OE letters 23%, OE digraphs 89%.
Every sweep's stage-2 best was -3.78..-3.92, so any letter-English, Latin or digraph-English decryption that survived stage 1 would have topped the lists.
Re-score: digraph-English trigram LM (held-out digraph English -2.33, random -5.6, planted control -2.23) on the top 30 stage-1 survivors of every
page-0 full-seed sweep (T24, T24b, T31: 18 generators, 5,910 candidates): best -4.21. NULL.
Limit: earlier nulls have about 85% recall for LP2-style digraph spelling, not 99%; Old English with digraphs was effectively not searched.
# Redraw rule (map section 7 rank 1)
86 surviving doublets (0.193 of chance). Same word 0.182 vs across words 0.230, same line 0.192 vs line breaks 0.196: no boundary exceptions,
consistent with a memoryless probability-q redraw. Lag-1 differences: no +1 nudge (diff1 459 vs 460 expected); chi2 41.4/27 df (P ~0.04, logged).
Lag-2 equality 0.987. Redraw-key, skip-plaintext and insert-null all give identical ciphertext statistics, so the variant cannot be settled key-free.
