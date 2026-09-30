# PREREG T147: can the mirrored key (T151) be turned into text?

Thread "Where to move next", 2026-10-01 about 16:50 UTC (18:50 UTC+2). Written before any decoder run, control or real.

The coordinator relayed the user's "continue however you want" with this task: attack the one live lead, the T151 mirror (sacred-numbers thread), from a second angle by decoding it. That thread is still re-checking the lead and owns its verdict. This test does not re-run the T151 detector or modify its files.

## 1. What the lead says, in decoder terms
- T151 best form is "sum, a = 21": E = roll(ES, 21) on c_i + c_i'. So for mirrored pairs, **p_i + p_i' ≡ c_i + c_i' − 21 (mod 29)**, whatever the key sign convention.
- The pairs follow the T151 track. The pair sum S = i + i' is about 6,333 near i = 1,865 and about 6,324 near i = 3,041; the right partner i' = S − i runs from about 4,468 down to 3,283. The centre is near rune 3,162.
- Discards shift S by ±1. A key value discarded on one side leaves its partner rune unpaired. This is T151's drift (eps1 0.028).
- So the plaintext is its own running key read backwards from the other end: two unknown texts, one constraint per pair.

## 2. Decoder
**Search:** a beam search that walks the left runes i = i0 … i1 and the right runes backwards from i' = S − i.
- Left track: i0 = the word start nearest 1,715; i1 = 3,140 (about 1,425 pairs, from 150 runes before the T151 track to just short of the centre).
- Initial S: every value in 6,318-6,350.
- Moves:
  - match: p_L + p_R = s, probability 1 − 2e;
  - left gap: the left rune is unpaired and S + 1, probability e;
  - right gap: the right rune is unpaired and S − 1, probability e.
  - e = 0.028 (T151's eps1). In a gap the unpaired rune takes a letter scored by its own side's model alone; the right-gap letter uses that model's top 4.
- Beam: 20,000 states, deduplicated on (left model state, right model state, S).

**Language models (letter-level spelling, T110/C8: K,Q→C, V→U, Z→S).**
- Training text: NLTK Gutenberg (18 texts), Brown, Pride and Prejudice, Moby-Dick, the solved LP plaintext and Cicada's signed messages.
- Sherlock Holmes is held out; every control and synthetic null is built from it.

**Primary (within-word only, as the coordinator asked):**
- Words sit on the printed word breaks on both sides. Each word is scored by a word-unigram probability conditioned on its length (vocabulary: words seen at least twice).
- The left side reads words forwards. The right side reads them backwards (reversed tries).
- Word order is not used, since T170 found LP2's word order is not English.
- The right word that the track starts in mid-way is unconstrained (−3.0 per letter).
- The short-word key oracle (T100-T103) is the length-conditioned word-frequency prior at 1-3 letter words (T144 showed its posteriors are exactly that prior). The length-conditioned word unigram is that oracle extended to every word length. It is used that way and is not added a second time.

**Secondary (covers T170's "decoy breaks" reading, model b):**
- The breaks are ignored. The text is scored by a letter 5-gram model over continuous text (Witten-Bell). The right side uses a model trained on reversed text.
- This uses letters across word joins, so it is only meaningful if the printed breaks are decoys laid over continuous English.

## 3. Statistic, nulls and controls
- **Statistic:** the best final beam score (both sides' log-probabilities plus the move penalties), per mode.
- **Nulls (17 per mode), same track length and decoder:**
  1. Wrong constant, real ciphertext, real S window, a ∈ {3, 8, 13, 17, 26}. 13 is T151's second-best constant.
  2. Wrong centre: real ciphertext, same left track, S window shifted by +700, +1,400, +2,100, +2,800, +3,500, +4,200.
  3. Synthetic: 6 ciphertexts from an i.i.d. key with the skip rule (q 0.8), held-out Holmes plaintext (word mode: Holmes words on the real word lengths; letter mode: continuous Holmes letters), a = 21, real S window.
- **Controls (4 per mode):**
  - Same plaintext construction as the synthetic nulls, but the key is mirrored (k[M − j] = 21 − k[j]) with M chosen so that the pairs pass through the T151 region.
  - Encryption uses the real skip rule (adv, q 0.8, continuous repeat check), with an encryptor that records each rune's key index so the true pairing is known.
  - The decoder's S window is the true S at i0 plus a random offset in −8…+8, ±16 (33 values, like the real window).
  - Reported: score and letter accuracy on both sides.

## 4. Decision (per mode)
- **Power:** the controls' scores must sit at least z = 4 above the 17 nulls (mean and sd of the nulls). Their decodes should be largely readable (letter accuracy is reported).
- **PASS (the mirror reads as text):** the real score is above every null and z ≥ 4 against them, and the decode reads as English. The reading is reported word for word.
- **FAIL (strong evidence against the mirror):** power shown, and the real score is within the null range (z < 2).
- **Inconclusive:** the controls do not separate from the nulls, or the real score falls between (2 ≤ z < 4).
- Primary mode decides. Secondary mode is reported alongside. If the secondary alone passes, that is a lead for the decoy-break reading, not a decode.

## 5. Run length and odds
- Building takes about an hour.
- Runs: (4 controls + 17 nulls + 1 real) × 2 modes, at about 3 minutes each on 4 cores, so about 40 minutes. Report expected around 21:30 UTC+2.
- Odds (judgement): low.
  - The mirror is still being re-checked by its own thread.
  - In the extended null as of 18:45 UTC+2, one of 470 null draws (2.78) was above the real T151 value (2.59). That is descriptive only; the sacred-numbers thread owns the verdict.
  - With word order gone, two English sides carry about 4.4-5 bits per pair against the 4.86 bits the constraint gives, so full decodes may be partial even if the mirror is real. The controls measure this.

## Amendment 1 (2026-10-01 17:00 UTC, 19:00 UTC+2; after the first word-mode controls, before any null or real result was read)
The first build scored paths by the plain sum of letter log-probabilities.
- Paths that skip right runes (left gaps) then pay for fewer letters, so the beam drifted off the track. It took 200-490 left gaps where about 40 are expected.
- Control letter accuracy was 20-73%. The nulls started under that build were stopped unread; their outputs are kept in t147/v0_flawed/.
- **Fix:** score as a log-likelihood ratio against the no-mirror null, the same quantity as T151's emission 29·P(p + p').
  - Each matched pair now adds log 29.
  - An unpaired rune adds only its letter's log-probability.
  - Moves and everything else are unchanged.
- The controls are re-run under the fix before anything else.

## Results (2026-10-01 17:40 UTC, 19:40 UTC+2): FAIL, the mirror does not decode

Power was shown in both modes, and the real pages score like the nulls. By the registered rule this is strong evidence against the T151 mirror.

| Mode | Controls (4 planted mirrored keys) | 17 nulls: mean / sd / max | Real | Real vs nulls |
|---|---|---|---|---|
| Word (primary) | +970 to +1,122; letter accuracy 89-95% on both sides; z 110-120 | −607.0 / 14.4 / −580.7 | **−597.0** | z 0.69; 5 of 17 nulls higher |
| Letter 5-gram (decoy breaks) | −113 to +0.1; accuracy 35-53%; z 14-29 | −222.3 / 7.7 / −203.1 | **−223.1** | z −0.10; 9 of 17 nulls higher |

- **Per pair:** controls gain about +0.7 nats per pair (word mode), while the real pages and every null lose about −0.42. The real decode also has the null signature: 162 left and 109 right gaps, against about 45 and 40 in the controls, with S wandering to 6,403.
- **Real decode (word mode, start):** OF OCCASIONALLY NOSE HALF LIFE AIM COMPANY GAIN EYE HORRIBLY LIE THE AND EUCLID DO SAILOR NOTCHED ... This is the word salad of rare words that the nulls also produce. Controls read back the planted Holmes words (e.g. OF CONSIDERABLE THAT WILL HAVE NEW GRIEVED HATH BUT SOUNDING THE WAS YOU LIVING ...).
- **Descriptive robustness runs** (not gating, t147/extra_real.json):
  - S window widened to 6,270-6,400: −603.5. A null with the same widened window, centre shifted +1,400, scores −617.9.
  - Only the T151 track (i 1,866-3,041, S 6,320-6,346): −496.8, i.e. −0.42 per pair, the null rate.
- **Reading:** if the key were mirrored around rune 3,162 with constant 21 and the plaintext were English words (in any order), this decoder would read it: about 92% of letters on planted pages, z > 100. It reads nothing. If the breaks are decoys over continuous English, the letter decoder would still separate a real mirror (z 14-29), and it sees nothing either. The T151 statistic (P 0.004 over 500, about 0.02 after its six tests) is best read as a chance excursion.
- **What is not covered:** a mirror with a plaintext that is not English words (T110 makes that unlikely), or a mirror elsewhere in the stream with another constant. T151's whole-stream search found none above chance.
- Files: t147/ (controls_*.json, nulls_*.json, real_*.json, extra_real.json, lm/, v0_flawed/). Scripts: scripts/t147lm.py, t147.py, t147_extra.py.
