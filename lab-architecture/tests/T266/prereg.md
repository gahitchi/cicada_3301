# T266 pre-registration (6 Oct 2026, 13:15 local): is each LP2 sentence a shuffled sentence from some Gutenberg book?
Structure (T255-T265): real words in a real sentence frame, word order destroyed. T247 (warmth thread) ruled out LP2 as ONE contiguous
shuffled Gutenberg passage. This covers a looser source: each LP2 sentence keeps the multiset of word lengths of a source sentence
(or clause), wherever and in whatever order those sentences sit in the library.
Targets: the 91 LP2 sentences of >= 12 words (letter spelling as in T247, lengths capped at 20).
Library: the 57,747 English GITenberg books from T247. Source segmentations: sentences split on . ! ? and clauses split on . ! ? ; :
Two tokenizations (hyphenated compounds split / kept whole), as T247.
Score: for each target, the smallest L1 distance between its bag of lengths and the bag of any library sentence with the same word count.
Decoys (null): 20 copies of LP2 with its lengths shuffled across the book under the same sentence frame (construction B), same scan.
Controls: 6 shuffled sentences from Moby-Dick, Pride and Prejudice and Sherlock Holmes (local copies; these books are in the library)
must come back at distance 0.
Decision: an LP2 sentence is a hit if its distance is 0 (or below every decoy sentence of the same word count) for n >= 20 words;
across sentences, LP2's count of distance-0 sentences vs the decoys' distribution (P < 0.01).
