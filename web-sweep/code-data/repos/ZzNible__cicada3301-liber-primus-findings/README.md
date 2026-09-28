# Cicada 3301 / Liber Primus — Reproducible Research Findings

This repository is a **sanitized public research release** derived from a larger private reproducibility lab devoted to Cicada 3301 and the unsolved Liber Primus material.

It does **not** claim to solve the remaining Liber Primus pages.

The purpose of this release is narrower: preserve several reproducible findings, important negative results, provenance improvements, and explicit limits so that future researchers do not need to rediscover the same ground.

## Bottom line

No unknown plaintext, key, cipher reset, or decryption mechanism was established.

The strongest surviving results are:

1. **Adjacent-equality suppression is real.** The canonical LP2 stream has 12,956 Gematria Primus runes and only 86 adjacent self-repeats over 12,954 valid transitions. Many simple explanations were tested and rejected in scoped domains.
2. **A narrow lag-5 signal survives conditioning.** Within semantic words, equality at distance 5 remains elevated after conditioning on word geometry, global rune multiplicities, and the observed adjacent-equality suppression. The preregistered familywise result over distances 2..12 is about `p = 0.0086`. This does **not** establish a period-5 cipher.
3. **The pre-Onion7 / Onion7 material boundary is physically real.** Multiple representation features change at the independently established sequential `16 -> 17` package boundary, including a red terminal-glyph regime and the disappearance of a specific isolated vertical two-dot glyph class under a frozen out-of-sample detector.
4. **Onion7 provenance was strengthened.** A 2014 Git history preserves the 58 Onion7 JPEGs byte-for-byte identical to the canonical sequence, and first-person testimony from the repository maintainer supports direct acquisition from the onion. Exact transport metadata remain unavailable.
5. **Several attractive numerical stories fail prospective scrutiny.** In particular, the combined seven-number basket `{31,71,167,761,1229,3259,9133}` was not prospectively fixed before its reported `6/7` boundary alignment and should not be treated as confirmatory evidence.

## Status vocabulary

- `ESTABLISHED`: reproduced and documented fact.
- `SIGNAL`: real anomaly; interpretation not established.
- `HYPOTHESIS`: falsifiable explanation not yet established.
- `OPEN`: compatible with the data, without positive evidence.
- `REJECTED`: falsified within a stated domain.
- `COINCIDENCE`: interesting relation without established intentionality/significance.

See `FINDINGS.md`, `NEGATIVE_RESULTS.md`, and `REPRODUCIBILITY.md`.
