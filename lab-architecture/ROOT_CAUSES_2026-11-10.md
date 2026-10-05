# Why LP2 is built the way it is: root-cause reasoning (10 Nov 2026)
Everything under "Reasoning" is inference. The "Basis" lines name the measurements it rests on.

## 1. Frames kept, words refilled from the whole book
Basis:
- Every frame survived in place: red titles, sentence marks, commas, quote marks, list numbers, paragraph and section breaks (T262, T276, T286).
- The words inside every frame come from a book-wide pool, down to quotes and comma pieces (T255, T265, T271, T277, T359).

Reasoning:
- The maker wanted the shape of the text readable and its content unreadable.
- Keeping the frames lets a reader see a real book: titles, dialogue, a list, a closing line. Refilling them from the whole book removes every word-order foothold (common phrases, sentence openers, quoted speech) that a decipherer would use as a crib.
- A key alone would leave those footholds once part of the key fell. The shuffle removes them for good.
- Cost: even with the key, the plaintext would be word salad. So either the shuffle is reproducible (a permutation the maker can undo from a seed or rule), or the intended reading is not linear.
- Open question: is the layout the instruction for undoing it?

## 2. One random-looking additive stream, no restarts
Basis: an additive key mod 29 runs across the whole stream in reading order, with no change at any opening, page or section (T91, T207, T238, T260, T261). Periodic keys, running keys, math streams and common generators are excluded (research map).

Reasoning:
- A continuous pad-like stream is the strongest choice available with a 29-letter alphabet. LP1 used breakable keys and printed them in clear. LP2 switched to something with no statistical handle.
- That was a deliberate jump in difficulty, made once, for the whole unsolved part.
- The key is therefore either material we do not have (a pad), or the output of a program run with a seed.

## 3. The doublet rule leaks about 1 in 5, like a coin
Basis:
- A free key would give about 447 doubled runes; LP2 has 86.
- The leaks follow nothing countable: position in any frame, step sizes 2-40, the rune doubled, line or page place, primes, gaps (T150, T29, T95, T232, T356, T357).
- They ignore words (T356). They are rune identities, not letters (T93).

Reasoning:
- A rule applied by hand or by fixed logic would leak at a pattern, or not at all. A coin-like 0.2 means the decision uses information that is not in the printed text: the key value, the plaintext, or a second random draw.
- The likeliest single cause is a program step such as "if the output repeats the last rune, take the next key value", where the next value sometimes repeats the rune again or the check is skipped. That is a by-product of implementation, not a message.
- Practical meaning: the 86 leaks are noise from the machine that made LP2, not a channel. This matches T29.

## 4. Equal runes five apart inside words
Basis:
- The pattern is bound to the real words (T354). No LP1 method produces it (T355).
- In the full difference table only "equal" (up) and difference 19 (down) move, both at distance 5 (T358).
- It does not count from the word start, the sentence start or the absolute position (T358).

Reasoning:
- A key that repeats or steps by a fixed amount inside words would shift a whole row of differences, so that is ruled out.
- A single-alphabet span (Atbash-like) would show the plaintext's own repeat profile at every distance, not at 5 alone.
- What is left: a post-hoc pick among about 9 x 29 cells that sits at the edge of chance (the total outlier count equals chance, T358), or a small word-level effect of the hidden text that we cannot name without it.
- Best reading: a weak lead, likely incidental. It does not tell us the cipher's design.

## 5. What the mechanisms say together
- The visible layer is designed: layout grammar, red ink, ornaments, transformed drawings, numbers as operations.
- The hidden layer is machine-made and anonymous: a pad-like stream, a book-wide shuffle, coin-like leaks.
- LP1 showed its methods. LP2 shows only its form.
- Root cause, inferred: the maker moved all meaning that can be found without the key into the layout and drawings, and made the text itself resistant to any statistical approach. The route the maker left open is outside the cipher layer: the page structure, the operations shown in the drawings, or material we do not hold (the AN END hash page).
