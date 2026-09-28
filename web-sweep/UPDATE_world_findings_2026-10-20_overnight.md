# Outside Liber Primus activity, 12 Oct to 20 Oct 2026 (overnight check)

Follows `UPDATE_world_findings_2026-10-12.md`. Window: 12 Oct 10:00 UTC to 19 Oct 23:00 UTC. Reachable hosts only. CicadaSolvers material was not used.

## Result in one line

There is no new transcription, no new official Cicada message, no decryption, and no new measurable structural observation. The only new structural claim is an extension of the 27x27 grid claim. It was checked below and is already closed in our map.

## Searched

| Source | What was looked at | New items |
|---|---|---|
| GitHub, 13 known LP repos (git fetch, all branches) | commits after 12 Oct | 2retooz (about 60 commits, 17-20 Oct), Parcae (5, CUDA Hill2/Hill3 kernels, no results), iBotPeaches (6, tooling and image archive), HhWolfling (2, "1033 Newton sieve" and "lore gateway", no testable claim). Dukotah, Wulfic, Leo-Y-Zhang, mariostabile1, TheronEagle, Pitchfork-and-Torch, VinnyMo: 0 commits |
| GitHub topics liber-primus, cicada3301, liber-primus-solver; web search for new repos | new repos | 0 new research repos. wazar/cicada3301 is a fork of mariostabile1 (last commit 17 Sep) |
| r/cicada (arctic-shift archive) | posts after 11 Oct | 10 posts, all removed by automod or by reddit, 0 comments. Titles: "2.0", "The mystery thickens...", music-on-the-website clues, a Reels look-alike account, "cryptographic fragment, no search results", and a link to cicada3301official.com |
| r/CicadaSolvers, r/LiberPrimus | posts after 15 Sep | 1 post (19 Oct, "Help recovering an exact Welsh corpus used in Liber Primus research", removed). This probably comes from the Welsh scorer test in Dukotah's paper. r/LiberPrimus: 0 |
| cicada3301official.com | site | "Cicada 3301 Metaverse LLC, Utah". No PGP signature, no LP content. Already judged not Cicada in the 30 Sep digest (S-015) |
| Hacker News, Bluesky, Mastodon tag | items after 1 Oct | 0 relevant (Bluesky hits for "liber primus" are BBC Radio 3 music listings) |
| News and web search | articles | UA Traveler feature (7 Apr 2026, retelling, last signed message 4 Apr 2017); no October articles with new facts |
| YouTube (descriptions only) | LP videos | "Cicada 3301 SOLVED" (5 Apr 2026) claims a November 2025 decryption, but gives no text or method. "Compass Cipher" (11 Oct 2025) has no pages and no method. Neither is new or checkable |

Not reachable here: reddit post bodies (removed before the archive captured them, and reddit.com is blocked), TikTok, Discord.

## The one new structural claim: 2retooz 27x27 grid, 17-20 Oct

**Claim.** Runes 1-729 (pages 0-2) laid out as a 27x27 grid. The plaintext now reads "AS I GO, THE WEATHER TURNS COLD. I MAY CRY NOW. THE IDEA OF THE END IS DEATH. SEE YOU SOON, THEN." The new part is a set of rules that "predict the next key's Möbius signature", (μ(φ(k1)), μ(φ(k2)), μ(φ(k3))). Each next key is three runes taken from a grid triple. The repo says the rules reproduce 16 of 16 recorded transitions, and it states a prediction for the step after THEN.

**Already in our map.** We confirmed runes 1-729 are exactly section 1 (T236 context). T236 closed the 27x27 grid as a key source (synthetic maps reproduce the motifs). The community-retry report judged the word finds an overfit (about 12,000 grid routes per 3-rune word). It also clashes with T255-T265: word order is shuffled book-wide before encryption, so grammatical sentences in printed reading order are not expected.

**Cheap check (raw counts) of the new "signature prediction".**
- μ(φ(k)) over the rune indices k = 1..28 gives 16 zeros, 9 values of +1 and 3 values of −1. Index 0 has no totient, so it is left out.
- Over all three-rune keys from those indices there are only 27 possible signatures. (0,0,0) comes from 4,096 of the 21,952 index triples, and each signature with a single nonzero component comes from 2,304.
- The rules use more than one free setting, all fitted to the same 16 transitions. Two modes (Direct and Reflected), two offsets (+0 and +1), switch thresholds at running totals 7, 14 and 21, and a choice between a 90° and a 180° rotation to select the cell. The middle component is not predicted: their own text says "the signature equation supplies the middle value".
- Each key was itself picked after the fact from the grid's triples, so its signature was free to fit the rule.
- Verdict: the 16 of 16 is fitted, not predicted. Their stated next prediction, after THEN, is the only out-of-sample part, and it can only be scored once they publish the next word. Nothing to add to our map. The lane stays closed.

## Map status

No change. No item here touches the structural picture: real English words, a real punctuation frame, word order shuffled book-wide, and one homogeneous cipher with the skip rule.
