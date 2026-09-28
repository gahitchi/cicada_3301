# How Liber Primus was released (2014), reconstructed

Sources: scream314/cicada3301 `2014.md` and `liber_primus.md` (walkthrough with command logs, fetched 2026-09-28); signed messages and signature times in `external/primary/ibotpeaches/messages/2014/` and `external/primary/signed-messages/SIGNATURE-TIMELINE.json` (all valid under 7A35090F); onion dumps in `external/primary/onion-pages/`. Book content per image from `decryption-schema/`.

## The release, batch by batch

| Step | Where | How it was hidden | LP images | What those images are | Cipher of the batch | Dates (UTC) |
|---|---|---|---|---|---|---|
| Start | imgur image from tweet 1231507051321 | OutGuess → book code in Emerson's *Self-Reliance* → onion 1 | — | — | — | 6 Jan ~07:30; signed 04:59 |
| Onion 1 auqgnxjtvdbll3pv | page "For Every Thing That Lives Is Holy", 1033.jpg | OutGuess → RSA → onion 2 | — | (Blake image, not LP) | — | 6 Jan; signed 07:35 |
| Onion 2 cu343l33nqaekrnw | `<!--Patience is a virtue-->` (GP sum 761), hex grew 2 chars at a time for ~23 h, then `<!--761-->` | bits inverted → 3 JPEGs (third byte-reversed) | **00, 01, 02** | title "Liber Primus", A WARNING, title "Intus" | cleartext / Atbash / cleartext | signed 7 Jan 03:16:41–48 |
| Onion 3 fv7lyucmeozzd5j4 | `<!--1033-->`, growing hex; server-status page leaked the Linode host | hex → JPEGs, one reversed with out-of-band data (the 1033 square) | **05**, then **03, 04** | SOME WISDOM + 1033 square (05); WELCOME (03–04) | plain / Vigenère DIVINITY | 03 signed 10 Jan 05:42 |
| Onion 4 avowyfgl5lkzfj3n | `<!--3301-->`, 256-byte hex; back online 29 Jan 00:05 with a gzip (made 24 Jan 15:10) | gzip → 4 JPEGs | **06–09** | the first KOAN | Atbash + 3 | — |
| Onion 5 q4utgdi2n4m4uim5 | MP3 (Interconnectedness), then portrait → Gödel, Escher, Bach book code | — | — | (not LP) | — | signed 18–19 Jan; portrait 31 Jan |
| Onion 6 ut3qtzbrvs7dtvzp, part 1 | hex after an HTML comment | 4 JPEGs, in order | **10–13** | THE LOSS OF DIVINITY | plain | signed 19 Jan 07:39 |
| Onion 6, part 2 | after submitting three magic squares (order 5 summing to 3301, etc.) and your own hidden service | shown as **107.jpg, 167.jpg, 229.jpg** | **14–16** | KOAN 2 (14–15); AN INSTRUCTION + 3301 square (16) | Vigenère FIRFUMFERENFE / plain | form signed 25 Jan 08:26; onion 6 down 11 Feb 02:00 |
| Onion 7 ky2khlqdf7qdznac | message.txt.asc uploaded by Cicada **into each solver's own hidden service** on 2 May ~10:00 (user agent "Cicada/33.01 CicaDOS 1.033") | page title `133`, `<div id="331">`, files **0.jpg–57.jpg** | **17–74** (all of LP2) | 56 unsolved pages, then AN END, then PARABLE | unsolved / φ(prime) stream / plain | signed **2 Apr 08:49:51**, site files last modified 2 Apr 08:33:19, delivered **2 May** |

Correction to earlier replies: LP2 was **signed and uploaded on 2 April 2014 but delivered on 2 May 2014**, exactly one month later.

## Regularities

**Checked facts**
1. **Every batch ends exactly on a section end, and each batch is one or two sections with one cipher each.** Onion 3 and onion 6 part 2 have the same shape: a Vigenère section followed by a plain page carrying a magic square (1033, then 3301). Onion 2's comment gives 761, onion 3's 1033, onion 4's 3301: the three signature numbers, in increasing order.
   *Test:* 16 possible cut points between the 17 LP1 images, 8 of them section ends; the chance that 4 cuts all land on section ends is 70/1820 = **P 0.038**. Below the 0.01 gate, and a publisher splitting a book by section is the ordinary explanation.
2. **107, 167 and 229 are the 28th, 39th and 50th primes: equally spaced, 11 apart, in prime index.** Their sum is **503**, a prime and one side of the 2012 image (509 × 503).
   *Test:* among the 62 primes below 300, 930 of the 37,820 increasing triples are equally spaced in index, **P ≈ 0.025**. The sum being 503 is one more coincidence on top, which a null can't score, because 503 was picked after seeing it. Logged as residue R27; not found in any of our sources.
3. **Onion 7's page title is 133 and its div id is 331**, the digits of 1033/3301 without the zero, and 331 is the 67th prime. The delivered message carries trailing spaces of 2, 3, 5, … 37 (the primes, OEIS A194954).
4. **LP2 was renumbered from 0** (0.jpg–57.jpg) while LP1 kept one sequence across onions. LP2 arrived as one block, so the book splits cleanly into LP1 (17 images, spread over 5 onions as a trail) and LP2 (58 images, one delivery).

**Interpretation (not testable)**
- The release logic is a trail: each onion's content hides the next address, and each LP batch is a reward for solving a stage, sized to one or two sections. LP2 broke that pattern. It was pushed to solvers who had passed every stage, which is the only point in the puzzle where Cicada reached out to solvers rather than waiting to be found.
- The one-month gap (signed 2 Apr, delivered 2 May) and the prime spacing of 107/167/229 fit the user's view that details were chosen. No test here can separate that from chance.
