# Where to move next: an in-depth review of the unsolved Liber Primus pages

Thread "Where to move next", 2026-09-30. Written after reading every report and ledger in this project (research map through T131, the cipher
fingerprint, T110-T131 reports, all topic memories) and Dukotah's ledgers (LEDGER.json, ELIMINATION-LEDGER.md, PARKED.md, FOR-FUTURE-SOLVERS.md,
Campaign XX, B-05). Labels: **(checked)** = measured or read in a named source; **(judgement)** = my estimate with the reasons given;
**(interpretation)** = a reading of Cicada's symbols, not evidence.

---

## 0. The answer in brief

1. **The cipher itself is one layer (checked).** Whatever Cicada stacked, it collapses to: English spelled letter by letter, possibly shuffled or
   substituted inside words, plus one random-looking key added rune by rune, with a rule that throws away a key value when the output would repeat the
   previous rune. There is no room for a second key layer, a transposition across words, or a changing substitution on the ciphertext.
2. **So if Liber Primus is "layered", the layers are in the path to the key, not in the cipher.** That is how every earlier Cicada stage worked:
   simple ciphers, keys found by solving the step before. The user's founding hypothesis survives in that form, and the data cannot refute it.
3. **Expert failure does not imply complexity.** A single-layer cipher with a key nobody can enumerate defeats everyone equally. Dukotah reached the
   same verdict independently: a true pad and a keystream from a short secret seed cannot be told apart from the ciphertext.
4. **The "head start" idea fits the record only as missing key material (checked record, judgement on meaning).** LP2 was pushed on 2 May 2014 into
   every finalist's own hidden service, and every copy we know is rune-identical. Nothing public shows extra material sent to anyone. If some solvers
   did get a private key, the text alone cannot be broken, and the only test is historical evidence.
5. **Today's checks (T140-T142) are all null:** the pages 49-51 payload as key in every untested form, the reverse reading direction for the
   generator and crypto-stream searches, and a new crib attack that recovers Perl/Java generator states from the page 3 heading.
6. **The directions that create new information** (rather than re-searching the same key space) are: known plaintext from the texts Cicada draws on
   (needs uploads only the user can fetch), historical evidence about 2014 finalists, and the new crib attack as a ready tool for any crib that
   turns up. Everything else left is finite brute force with low odds.
7. **Honest bottom line (judgement):** the most likely truth is that the key is not public or is a true pad. The chance that any direction below
   decrypts a page is small, a few percent in total. The known-plaintext route is the one with real leverage, because a single match gives exact key
   values instead of another guess.

---

## 1. What is certain

| Fact | Evidence |
|---|---|
| LP2 (12,956 runes, pages 0-54 of the unsolved part) is an additive mod-29 stream over the Gematria Primus runes with a key that looks random at every lag and value | T91 fingerprint: 109 constructions tested, only this survives (cipher-fingerprint/) |
| A collision rule: when the output would equal the previous rune, the key value is discarded; about 1 collision in 6 escapes (86 doublets vs 447 expected, 0.19x) | T91, T93-T95; escape looks like a fair coin (not tied to rune, key, plaintext, position, block grid) |
| The rule runs on the continuous rune stream: equal suppression inside words (0.18x), across word breaks (0.23x), lines, clauses; not vertically (1.01x) | T130 design report, H2 |
| The plaintext is English spelled letter by letter (TH as two runes); word breaks are real English word breaks | T110: G 45 vs 228 for the best other language; 14 languages x 2 spellings |
| No key period up to 6,500, no reused stretch at any lag (drift-tolerant) | T111 |
| No book-printed or signed-message key works through any standard primitive: prime/totient streams (1.6B keys), 10 generators (25,817 seeds), 11 crypto streams (25,778 keys), 15 keyword layers x 261 stream keys | T92, T112, T120, T130, T131, all with planted controls including anagrammed and substituted plaintext |
| No published pad works (Cicada files, Marsaglia CD, onion files, artwork) | research map E, G; Dukotah R12-A1 |
| LP2 was signed 2 Apr 2014 and pushed on 2 May 2014 into each solver's own hidden service; five independent transcriptions are rune-identical | research-map/LP_release_2014.md; research map §5 |
| In LP1 every key was printed in clear somewhere in the book, and titles were enciphered with the page key from offset 0 | decryption-schema/; Dukotah GATE-2 |

---

## 2. What "layered" can and cannot mean here

The user's founding view: LP must be layered, because many professionals failed for many years. Here is exactly what the statistics allow.

**Layers that are impossible (checked):**
- *A second additive key* (Vigenère, stream, prime stream) on top of the first: adding two keys mod 29 gives one key. It is invisible as a layer and
  looks like one random key, which is what we see. So stacking additive ciphers adds no difficulty to the statistics and no new signature.
- *A transposition across words*: it would scramble English word lengths (T110 shows they are intact) and, if applied after the collision rule, would
  destroy the reading-order doublet suppression (H2: vertical neighbours 1.01x).
- *Any layer after the collision rule that changes from rune to rune*: it would erase the doublet suppression. Only a fixed one-to-one rune
  substitution can sit there (T131), and with a random key it is absorbed and undetectable.

**Layers that are possible and were modelled:** in-word anagram, letter substitution and reversal of the plaintext (the order-free IoC stage in T112,
T120, T130, T131 catches them for every key family tested; 8/8 and 12/12 controls).

**Layers that are possible and cannot be seen in the text at all:**
- *Layers in the key derivation*: the key stream comes out of several steps (a book item hashed, salted, iterated, fed to a generator, reseeded).
- *Layers in the puzzle path*: the key is the output of an earlier stage (a page to find, a message to decode, a file to obtain). This is how
  2012-2014 worked: every stage used a simple cipher and the difficulty was finding the key.

**Comparison that supports the user's instinct, and its limit (public record, judgement on relevance):** the Zodiac Z340 cipher stayed unsolved for
51 years because it *was* layered (a homophonic substitution plus a transposition). It fell in 2020 because the layers still left a statistical trace
(an excess of repeated symbol pairs at one fixed spacing, which pointed to the transposition). LP2 leaves no such trace: its only non-random feature is
the collision rule. So in LP2 the layering, if any, lives where statistics cannot see it: in the key path.

**Why expert failure is not evidence of complexity (checked, Dukotah D3 and B4):** a keystream derived by SHA-256 from a short secret seed, put
through the same collision rule, is statistically inseparable from a true one-time pad. Both defeat every analyst equally, however expert. What the
long failure does tell us: the key is not a guessable item run through a standard tool, which is exactly what the five closed engines above show.

---

## 3. The "head start" idea: what the record shows

The user's view (project chat 21:52): the first solvers may have had a head start through a few decisive hints that others never got.

**Checked record:**
- LP1 was released in batches along the January 2014 onion trail; each batch was a reward for solving a stage.
- LP2 broke that pattern: one block of 58 images, signed on 2 April, pushed on 2 May 2014 into every finalist's own hidden service (the one point where
  Cicada contacted solvers instead of waiting to be found). The same files reached everyone we have records of; all public copies are identical.
- After 2014 there are exactly three signatures under 7A35090F (SIGNATURE-TIMELINE.json): July 2015 (a denial of a news story), 1 January 2016, and
  4 April 2017 ("Beware false paths. Always verify PGP signature from 7A35090F."). The 2016 message reads: "The path lies empty; epiphany seeks the
  devoted. Liber Primus is the way. Its words are the map, their meaning is the road, and their numbers are the direction. Seek and you will be found."
- Community records (inherited, not verified by us) say the 2012 winners were taken private and some 2013 solvers reported invitations. No source we
  hold records anything sent to 2014 finalists after 2 May.

**What it would mean (judgement):** if a private hint was the decisive key, the unsolved text cannot be broken from what is public, and this is the
same case as "key material never published" below. Two points cut against it (interpretation of the 2016 wording): "the path lies empty" says that
twenty months after delivery nobody was on the path, so no favoured group had got through with a private hint; and the same public message told
everyone that the book is the way. A designer who had handed the key only to a few would have little reason to say either, unless "the way" is meant
spiritually.

**How to test it:** only with historical evidence (section 6, direction B).

---

## 4. Three explanations, with odds (judgement)

| | Explanation | Odds | Why |
|---|---|---|---|
| E1 | The key is derivable from public material by a method we have not modelled (a key-derivation step, a custom generator, a transformed book item, a multi-step path) | ~30% | LP1 printed every key in the book; the 2016 message points to the book; Cicada's puzzles were always meant to be solvable. Against: every direct reading of that rule is now closed |
| E1' | A modelled method with a detail we got wrong (direction, consumption order, start, an unusual reduction to 0-28) | ~5% | Our engines fix many details; T140 closed the reading direction for two families today |
| E2 | Key material exists but was never public or is lost (the AN END "page that hashes to" page, a private hint, unarchived onion content) | ~35% | The AN END page is the one object Cicada explicitly said exists and nobody has found; Cicada contacted finalists directly in 2014 |
| E3 | A true one-time pad (dice, /dev/urandom) with no intended cryptographic solution | ~30% | The key is flawless at every lag; mayfly artwork (interpretation: "ephemeral") |

One note on the AN END page: it is announced *after* LP2 in book order, so it is more naturally what LP2 leads to than what unlocks it. If LP2 leads
to it, LP2's key must have been reachable without it, which is an argument for E1 over E2 (judgement).

---

## 5. What was checked today (T140-T142, pre-registered, controls first)

| Test | What | Result | Files |
|---|---|---|---|
| Ledger check | Pages 49-51 payload against Dukotah | Mostly closed there: as PRF seed with a skip-aware beam (B-05, 70,680 decodes), as runic key (IX), as ciphertext under 73 keys with AES/RC4/ChaCha/XOR (XX), as RSA (E-01), as meta-parameters (E-02); contested bytes resolved (A-04) | Dukotah ledgers |
| **T140 A** | Payload in every form never run: seed of 10 standard generators (Python 3/2 int and bytes, Ruby, PHP, Java, Perl, glibc, MSVC), T130 streams with coin-in-stream models and IoC stage, quarters/halves, hex and printed base-60 tokens; both reading directions | **Null**: best -0.437 (T130 engine) and -0.520 (T120 engine) vs bar 0.00; IoC 1.25 vs 1.40 | PREREG_T140_*, results/t140_payload.json |
| **T140 B** | Reverse reading direction (encryption from the end, check against the rune to the right) for all T120 seeds and all T130 keys, starts at every unit end | **Both null.** T120 reversed: best -0.346 over 112M candidates (forward -0.34, nulls -0.34). T130 reversed: best -0.316, IoC 1.344, 0 candidates over the bars (forward -0.270, nulls -0.335..-0.345) | results/t140_t120rev.json, t140_t130rev.json |
| T140 controls | 5 plants incl. reversed, anagram, substitution | **5/5** | results/t140_controls.json |
| **T141** | Feasibility: recover a 48-bit drand48 state from exact key values with a lattice | 12 values: 40/40; 11: 36/40; 10: 19/40 | results/t141_*.json |
| **T142** | New attack: page 3 heading read as AN INSTRUCTION (LP1's heading, lengths 2+11) → 13 key values per sign → lattice → state of Perl `int(rand(29))` / C drand48 / Java `nextDouble()*29`, **any seed, any start**, 3 coin models, 0-2 redraws inside the crib (1,911 hypotheses) | **Null**: no state reproduces the crib. Controls 14/14 | PREREG_T142_*, results/t142_*.json |

What T142 closes: *if* the heading is AN INSTRUCTION, no Perl, C-drand48 or Java-nextDouble key stream produced page 3, whatever its seed
(including an automatic or /dev/urandom seed) and wherever the stream started. That was out of reach for every seed sweep so far (2^48 states).
If the heading is something else, it closes nothing. The tool is ready for any new crib.

---

## 6. Directions, ranked

### A. Known plaintext from the texts Cicada draws on (recommended first; needs the user)

- **Why it is open (checked):** the whole-stream word-shape scans (B13: 5.8M words, 91 texts, 3 spellings, incl. letter-level; T42: 7 quotes vs 6.6M
  words) did not include Liber AL, the Book of Lies, the Kybalion, the Corpus Hermeticum / Emerald Tablet, the Gospel of Thomas or Principia
  Discordia. Every host for them is blocked here and the fetch tool refuses verbatim copyrighted text; only the user can fetch them.
- **What to do:** upload plain-text copies; I run the letter-level word-shape scan of all 12,956 runes (and the 7 quoted passages) against them.
  Minutes.
- **What counts as progress:** a run of 15+ words whose letter lengths match a passage beyond the scan's null (P < 0.01). That gives exact key values
  over the whole passage: enough to run the T142 attack, to test any key family directly, and to look for structure in a known key stretch (the
  first time we would see real key values rather than posteriors).
- **Odds (judgement):** ~2% that such a quote exists and is found; low, but it is the only direction that adds information rather than guesses.

### B. Historical evidence about 2014 finalists (tests the user's own hypothesis; needs the user)

- **Why it is open:** no source reachable from here records what finalists received after 2 May 2014; Discord, reddit and archive.org are blocked.
- **What to do:** the user asks in the CicadaSolvers community (or reads their docs, the DEF CON 31 slides) whether any 2014 finalist reported
  material beyond the 2 May delivery (a message in their hidden service, an email, a key), and uploads anything found.
- **What counts as progress:** any authenticated (PGP 7A35090F) message or file not in our corpus. A "no one got anything" answer is also useful:
  it lowers E2 and raises E1/E3.
- **Odds:** cannot be estimated from here. It is the only way to test E2.

### C. Finish the reverse reading direction (compute, cheap)

- **Why it is open:** T120 and T130 reversed were run today (both null). T131 (keyword layers) and T92 (prime/totient streams) were never run reversed with the
  exact rule. Cicada reversed files in the 2014 trail (onion 2's third JPEG, onion 3's image), and "their numbers are the direction" invites it
  (interpretation).
- **What to do:** rerun T131 and T92 on the reversed stream with unit-end starts, same gates.
- **Cost:** about 1-3 hours on 4 cores. **Odds (judgement):** ~0.5%.

### D. The crib attack as a standing tool (ready; zero cost until a crib appears)

- **What it is:** `scripts/t142_heading_crib_state_recovery.py`. 12-13 exact plaintext runes recover the full state of any 48-bit LCG key source
  (Perl, C drand48, Java nextDouble/Math.random) regardless of seed or start. Extendable to 32-bit LCGs (MSVC, old bash, Delphi) by direct
  enumeration. Not applicable to Mersenne Twister languages (Python, PHP, Ruby).
- **Use it on:** any passage found by A, and any heading guess the user finds convincing (the other red headings have lengths p0 [8,5],
  p8 [4,8], p15 [4,5], p23 [2,6,3,5], p27 [3,12,4], p33 [2,8], p40 [3,5], p54 [1,8]; runes and positions in atomic/derived/lp2_red_spans.json).
- **Odds:** the same as the crib's chance of being right times the chance Cicada used such a generator (judgement: a few percent for Perl, given
  Perl in Cicada's 2014 toolchain).

### E. Passive watch (zero effort)

- A weekly routine that checks for a new message signed by 7A35090F and new activity in tweqx/3301-hash-alarm and
  cicada-solvers/Cicada-DWH-HashcatAttempts (the AN END page hunt). One of these firing would reopen everything. I can set it up on request.

### F. Finite brute force left open (the user's call; not recommended as the main path)

- Coin-aware full 2^32 seed sweeps for PHP `mt_rand` (never swept at 2^32 by anyone; Dukotah P-4 rates it the most plausible 2013 web language) and
  Perl at page 0. About 1-2 days each on 4 cores. Odds ~0.3-0.5% each (judgement). T142 already covers Perl at any seed and start if the page 3
  crib is right.

### G. Interpretation lane (marked as interpretation, for the user's reading)

- Mayflies drawn on LP2 pages (ephemeral life): an ephemeral key is a one-time key; this reading favours E3 or E2.
- Cuneiform margins (base 60) point to the pages 49-51 payload, which is written in base 60; the payload is now closed as a key in every tested form.
- "Their numbers are the direction": tested as keys (T50-T55) and now as reading direction (T140). What remains open is a direction *derived* from
  numbers we have not thought of.

### What to stop

- Running the same book phrases through yet another standard primitive: five engines are null with controls; each new primitive adds a sliver.
- New numerology residues without a pre-registered hypothesis: every one retested so far was chance.
- Blind seed sweeps beyond F.

---

## 7. Recommended order

1. **A** (upload the source texts; minutes of compute once they are here).
2. **B** in parallel (a question the user can ask the community).
3. **C** (1-3 hours of compute; can start on the user's word).
4. **E** (set up once).
5. **D** whenever a crib appears.
6. **F** only if the user wants the finite closures for their own sake.

## 8. Files

- This document; PREREG_T140_payload_and_reverse_direction.md; PREREG_T142_heading_crib_state_recovery.md
- scripts/t140.py, scripts/t141_lcg_state_recovery.py, scripts/t142_heading_crib_state_recovery.py (T142 needs `pip install fpylll cysignals`)
- results/t140_controls.json, t140_payload.json, t140_t120rev.json, t140_t130rev.json, t141_lcg_state_recovery.json, t142_controls.json, t142_real.json
