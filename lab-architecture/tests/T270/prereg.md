# T270 pre-registration (12 Oct 2026, 12:30 local): does LP2's sentence frame fingerprint a Gutenberg book?
Structure: LP2 keeps a real punctuation frame (T256) while its words are shuffled, probably across the book (T265, ~7:1).
If the frame is the source text's own, the SEQUENCE of sentence sizes (words between sentence marks, 168 sentences) is the
source's sequence, whatever happened to the words. A per-sentence bag scan (T266) only works if words stayed inside their sentence;
this scan works under a book-wide shuffle too.
Run inside T266's library pass (tests/T266/scan.py; books already done get a sequence-only backfill pass, seqonly_0.jsonl).
Source segmentations: sentences on . ! ? and clauses on . ! ? ; : ; two tokenizations (hyphen split / kept); empty parts dropped.
Statistic: per book, the longest run of consecutive sentences whose word counts equal a consecutive run of LP2's sizes.
Null: 20 random orderings of LP2's own sentence sizes, same scan; library-wide maximum run for each.
Control: a 168-sentence stretch of Moby-Dick's sentence sizes (local copy) must come back as one run (smoke: 168/168).
Decision: LP2's library-wide best run above every one of the 20 permuted sequences' best runs (P < 0.05), and >= 3 longer than
their median; the matching passage is then read by eye.
