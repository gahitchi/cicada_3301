# LP2's quotations against 7.3 billion words of English, in order (5 Oct 2026, 11:40-12:45 local)

Thread "anything we can do while the tests run?" Plaintext side only: no key tests. Scripts in scripts/, outputs in results/.

## Why the quotes, and why not the coordinator's default
- Default asked for: whole LP2 as a shuffled passage of 19th-c. prose outside Gutenberg. Reachable hosts are GitHub and Google's public
  `books` bucket only. Blocked: British Library books, HathiTrust, Internet Archive, Wikisource/Wikiquote dumps, Hugging Face, Standard Ebooks listing;
  Wright American Fiction (2,887 US novels 1851-75) sits behind Git LFS (blocked). The default could therefore only be run on ELTeC-eng (100 novels).
- Sharper test that the reachable data allows: LP2's 4 long quotations (p55 14 words, p57 13, p57-58 34, p68 14) matched IN ORDER by word
  lengths (letter spelling). T170 found no word order in LP2 as a whole, but the quotes are the one place order probably survived
  (p55 and p68 open with the same 5 lengths 5,7,2,3,4; P ~6e-4). Quotes are borrowed text by nature. Never scanned in order beyond ~6.6M words before.

## Data
- All English Project Gutenberg (GITenberg mirror): 57,747 books, 3.65 billion words, two tokenizations (hyphen split / joined). 189 missing.
- Google Books "Reframing the Victorians" keyword snippets (gs://books/victorian, 39 files: heaven, hell, sin, sacred, doubt, despair, hope,
  revelation, virtue, vice, science, progress ...): 136.9 million OCR snippets from 1789-1914 books, mostly not on Gutenberg; 3.61 billion words.
  Snippets are ~26 usable words, so the 34-word quote can only match a 26-word stretch there.
- ELTeC-eng level1: 100 English novels 1840-1920.

## Method
Score = number of aligned words with equal length (Hamming), best over every position. Null: per quote 10 permutations of its own lengths and
10 English windows from texts not in Gutenberg (Gospel of Thomas/Lambdin, Book of Lies, Corpus Hermeticum/Mead, EWT web English), run through the same
scan. Controls: 14- and 34-word windows of Moby-Dick and Pride and Prejudice planted as queries: each found exactly (14/14, 34/34) in its own book and
duplicate editions, nowhere else.

## Results: NULL everywhere
| Quote | words | Gutenberg best | decoys' best (20) | P | Victorian best | decoys | P |
|---|---|---|---|---|---|---|---|
| p55 | 14 | 13 | 11-14 | 0.57 | 12 | 10-13 | 0.95 |
| p57 | 13 | 11 | 10-12 | 0.95 | 11 | 10-12 | 0.67 |
| p57-58 | 34 | 20 | 19-24 | 0.95 | 19 | 18-22 | 0.91 |
| p68 | 14 | 12 | 11-14 | 0.91 | 11 | 11-13 | 1.00 |

- The 34-word quote is the decisive one: a true source scores 34 (control), chance scores ~20. Not in any Gutenberg book in order, and no 26-word
  stretch of it in the Victorian snippets (a true snippet would score ~24-26 even with some OCR noise, decoys reach 22).
- The 13/14-word quotes have no power for exact matches at this library size: decoys themselves reach 14/14 by chance. Their null says only "nothing stands out".
- ELTeC whole-LP2 bag scan: best distance 64 (Vanity Fair), at chance (Gutenberg per-book 1st percentile 82; a true source gives ~0). Quotes on ELTeC: chance.

## Reading
- If the quotations keep their order and letter spelling, they are not from any Gutenberg book, and the long one not from the 1789-1914 Google Books
  snippet set. With T247 this leaves: quotes written by Cicada (as in LP1, whose quotes were the koans' dialogue), a source outside both libraries,
  or a text spelled differently (GP digraph runes) or reordered inside the quotes.
- Not covered: rune spelling with TH/NG/EA as one rune (W3 says letter spelling fits LP2 far better); the British Library / HathiTrust / Internet Archive
  books, reachable only if those hosts are opened.
