# What is new about Cicada / Liber Primus since our sweep (30 Sep to 12 Oct 2026)

Previous sweep: `DIGEST_web_sweep_2026-09-30.md` (cutoff 30 Sep 2026). This update covers 30 Sep to 12 Oct 2026.

## Bottom line

- Nobody has published a decryption of any unsolved LP2 page.
- There is no new signed Cicada message. "#Cicada3301 is back" (r/cicada, 10 Oct) was removed by the moderators, has 0 comments and no signature anywhere. Every other "solved" post since 30 Sep was also removed.
- The real activity is in four GitHub research repositories. One of them (Dukotah) published a methods paper with a lesson that bears directly on our own decryption tests. Nothing found contradicts our structural picture.

## 1. Dukotah, "Every Negative Was an English-Only Negative" (PAPER.md, 5 Oct, corrected 7 Oct)

Source: github.com/Dukotah/cicada3301, release v2026.10.7. About 10^10 pre-registered decodes over 30 rounds, every one NULL. The paper is about the power of the instruments, not about a solve.

| Their claim | Against our picture |
|---|---|
| A **rigid** decoder (key i on rune i) scores the correct key as noise once the skip rule has fired. Only a skip-aware decoder sees it (98.9% recovery). | Already ours: the bench decoders and W1 are drift-tolerant (bench/cipher.py, warmth.py). Our key-free power limit (alignment dies past about 36 runes) is the same effect. |
| Their English quadgram scorer has power 1.0 on English and on LP1's own plaintext, 0.33 on Latin and 0.00 on Welsh or vowel-dropped English. So every negative is an English-only negative. | **Applies to us.** W1/W3 and the lab scorers are English. Our structural result (real English words, apostrophes at word ends, English punctuation frame, T255-T265) makes English the right register, so this is less of a hole for us than it was for them. Vowel-dropped or respelled English is still a blind spot, and it matters because we already list "respelled" as one reason the quote scans found nothing. |
| **Transition-model error.** Their decoder is exact for only one rejection loop. `skip_by_two` (a rejection that consumes two key draws, a one-character change to the loop) also reproduces LP2's doublet rate (0.84% against 0.66% observed), and under it the correct key is unrecoverable at any search depth. | **Partly ours.** bench/cipher.py has the coin models `independent`, `same` (the coin is the next draw of the same generator, so one extra draw is used per collision, which is close to skip_by_two), `rigid` and `none`. Locked-doublet (T190 M2b) and counting escapes (T150) are listed there as not modelled yet. One cheap check is open: does our skip-aware decoder recover a planted key under an exact skip_by_two loop, and under "redraw until it differs"? |
| **The transcription is independently confirmed.** A template reader built without the canon agrees at 0.9973 per slot over 13,121 slots (604/604 lines), with no rune-identity errors. At most 1 rune is missing and at most 1 extra (95%). | Agrees with our atomic/ template match and with the 30 Sep finding that every public transcription equals the canon. What it leaves open: the 15 big illuminated initials, and a "mid-size mark" class 35-94 px tall. |
| All 2^32 Python 2.7 Mersenne Twister integer seeds tried once: NULL. They retract "seeded PRNGs closed": PHP mt_rand went untested for months. | We close Python 32-bit seeds at page 0. PHP is ours at the red headings (T120-T122); the PHP page-0 sweep is still held. Same gap on both sides. |
| Verdict: "OTP-class". The cipher text cannot tell a true pad from a keystream made from a short seed. The author's opinion is that a /dev/urandom pad is more likely than not, and the paper marks this as opinion, not a measurement. | Same as our key class ("machine-made numbers"). |
| Machine-applied filter: lag-2..8 bleed z +0.65, and 4 of the 86 doublets cross line breaks. | Same as T207/T91. |

## 2. Wulfic/Cicada3301-Liber_Primus: 8 new stages AA-AH (all 12 Oct)

All are pre-registered with controls. All are NULL.

| Stage | Claim | Against ours |
|---|---|---|
| AA (C21) | No keyless sliding-context cipher (window up to 2) | Inside T91's 108 exclusions |
| AB (C22), AF (C26) | No key restart at sections, paragraphs, clauses, lines or pages, with or without a constant shift per unit, under any alphabet | Same as T222-T224, T238, T251, T254, T260. Their "any alphabet" version extends ours a little. |
| AC (C23) | No periodic key with period 11 to 11,781 and no reused key stretch of 3,000+ runes (straight alphabets) | Their own caveat: "key in step", so **not drift-aware**. Under the skip rule this has little power past short spans. It does not close our undecidable lane "short pad reused cyclically, period above 97". T111 (drift-aware reuse) is still our stronger test. |
| AD (C24) | LP2's ciphertext is not its own key at any lag | Autokey and ciphertext-key family, already closed |
| AE (C25) | No periodic key of period 11 to 4,907 under any alphabets | Same "in step" limit. It does not close "shared key under an arbitrary alphabet". |
| AG (C27), AH (C28) | No base-29 constant (pi, e, phi, sqrt 3301...), prime or integer concatenation; no totient, sigma or prime-gap stream, raw or chained, start below 1000, drift-tolerant | Same as our 18 math streams and the totient lane |

Earlier Wulfic stage O (1 Oct, §14) supports our model: the replacement key value is independent of the next key value, which is what a fresh draw or a coin gives. A deterministic "skip to the next value with a key that repeats 19% of the time" is excluded (LLR -21.3).

## 3. 2retooz 27x27 grid repo (updated 11 Oct)

The plaintext they propose for pages 0-2 is now longer: "AS I GO, THE WEATHER TURNS COLD / I MAY CRY NOW / THE IDEA OF THE END IS DEATH / SEE YOU SOON". The support is numerology (sums of 233, 232, 51, 343; "YOU" from 103 x 7 x 3). The method is the one T236 closed (29% of synthetic maps match) and the one community-retry judged an overfit (about 12,000 grid routes per 3-rune word). There is also a **structural contradiction**: our T255-T265 find that word order is shuffled book-wide before encryption, so a grammatical sentence in printed reading order should not exist. Unverified, and not reopened.

## 4. Other new items (no content for us)

- **ToldByNun/Parcae** (new, 15 Sep to 12 Oct, 419 commits): a C++20/CUDA toolkit for classical cipher searches with frozen solved pages as oracles. No findings published. It is a tool only, and we already have our own bench.
- **HhWolfling/Gematria-Primus-Lattice-Resonance** (9 Oct, 3 commits): an "acoustic lattice" framing with no testable claim.
- **iBotPeaches/cicada_3301** (11 Oct): tooling and maintenance only. **VinnyMo/cicadaCrypt** (2 Oct): README refresh. **Leo-Y-Zhang**, **mariostabile1**, **Pitchfork-and-Torch**: no commits since 30 Sep. **TheronEagle** (30 Sep): fixed an off-by-14 block-to-page bug in their own code and found a defect in their scorer, no new result.
- **r/cicada since 30 Sep:** 17 posts. Every content post was removed (page 9 "prime streams", page 18-20, page 56, "104-token structure" on 50 pages, "TEST THE KNOWLEDGE applies to LP", "Cicada solved???", "#Cicada3301 is back"). None has comments. The bodies were not captured by the archive, so their content cannot be read from here. r/CicadaSolvers has had no posts since 19 Sep in the archive.
- **Media:** a YouTube video essay "Masterwork or Wasted Talent?" (7 Oct), a Boing Boing feature (June 2026), a substack series (nahgcorp, undated). All are retellings, with no new facts.
- **Not found:** any new Zenodo, arXiv or academic paper on LP2 since 30 Sep. No HN items since 30 Sep.

## 5. What would be worth doing (our own, cheap)

1. **Decoder-loop check (minutes).** Plant a known key under an exact `skip_by_two` loop and under a "redraw until different" loop, and check whether bench/cipher.py's skip-aware decoder and W1 recover it. If not, add both loops as coin models, so that every later decryption null covers them. This is Dukotah's model-error point applied to our bench.
2. **Register check of our scorers (minutes).** Measure the power of W1/W3 on vowel-dropped and respelled English at our decision bar. It bounds what our quote-scan and decryption nulls can say.
Neither is a structural test. Our structural picture stands as it was.

## Blocked here (only the user can fetch)

The removed r/cicada post bodies (reddit.com is blocked, and the archives captured only "[removed]"). The TikTok links ("supposed 4chan op?" 8 Oct, "Guys could this be true?" 4 Oct). They are probably not worth fetching.

Sources: github.com/Dukotah/cicada3301 (PAPER.md, AGENTS.md); github.com/Wulfic/Cicada3301-Liber_Primus (reference/findings/lp2_logic_findings_2026-09-29.md §25-§32); github.com/2retooz270703/Liber-Primus-27x27-Map-3-Rune-Nodes-Totient-Decryption; github.com/ToldByNun/Parcae; github.com/topics/liber-primus and /topics/cicada3301; arctic-shift r/cicada and r/CicadaSolvers archive API; hn.algolia; web search.
