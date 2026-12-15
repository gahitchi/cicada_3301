# T411: can T359's scramble test tell a fixed 12-word-block reorder from a book-wide shuffle? (pipeline null)

Written 15 Dec 2026 19:58 local, before running. First test under the adopted method rules.

Question: T359 called LP2's word scramble "book-wide" because no unit (sentence etc.) keeps words together. Would a fixed reorder inside 12-word blocks (T374's local reading) also pass T359 as "book-wide"? If so, T359 never decided between them.

Pipeline null (assumptions named): plaintext stand-in = LP1 solved plaintext word lengths (runes with a plain value, img 0-16 and 73-74), LP1's own clause marks as sentence frames, frames fixed on positions and words refilled. Encryption stage left out: the additive stream and skip rule do not change word lengths. Variants: V1 book-wide shuffle; V2 one fixed random order of 12 applied to every 12-word block (new random order per simulation); V3 a new order inside each 12-word block.

1. Measure: T359's two sentence-unit statistics: (a) mean adjacent z-product inside sentences minus across sentence edges; (b) size-weighted spread of sentence mean word length. Reference only: lag-1 and lag-12 correlation.
2. Family size: 2 (a, b). A run is "flagged as not book-wide" if a or b beats the 97.5th point of its V1 distribution (two stats, 0.05 split).
3. Null: V1, 1,000 draws. Planted: V2 and V3, 300 draws each.
4. Power: share of V2 draws flagged. Rule fixed now: power >= 0.8 -> T359 can exclude a local reorder (on this stand-in); power < 0.8 -> T359's "book-wide" verdict is UNDERPOWERED against local reorder, and root cause 1 stays undecided.
5. LP2 side: s1-s6 only (img 17-49), LP2 clause marks, same a and b vs 2,000 shuffles inside s1-s6; halves img 17-44 / 45-49 not meaningful (s1-s6 ends at img 49), so halves are not used as a gate here; reported as counts only.
Cost: under 2 minutes.
