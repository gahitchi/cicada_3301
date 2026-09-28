# Findings

## 1. Canonical LP2 adjacent-equality anomaly

**Status: ESTABLISHED anomaly / mechanism OPEN**

Canonical LP2 facts used in the private lab:

- 12,956 GP runes
- 12,954 valid adjacent transitions
- adjacent self-repeat count `K = 86`
- raw rune-stream SHA-256: `79b14e630946b64cdca838f328e73904f506df576d15e21fcb46271d4b4c8040`
- canonical structured-corpus SHA-256: `75772c127e85f73fa5b9838abdad2e6bcf80b352dd9b477d404d5cd29eb4a264`

The low adjacent-equality rate is a genuine property of the ciphertext. It is not, by itself, evidence for any specific cipher family.

## 2. Within-word lag-5 equality

**Status: SIGNAL**

On the exact 12,956-rune / 2,896-semantic-word corpus, observed within-word equality at lag 5 is `104 / 2105` opportunities.

A preregistered null preserved:

- exact semantic word lengths,
- global rune multiplicities,
- the observed adjacent-equality count.

Result:

- `Z(d5) = 3.75190`
- preregistered max-|Z| correction over `d = 2..12`: `p = 0.00860399`
- independent rerun blocks: about `0.00825` and `0.00912`
- synthetic positive-control power: `1.0`

Interpretation is deliberately limited: this is evidence that lag-5 equality is not a trivial consequence of the adjacent-doublet shortage under that null. It does **not** establish Vigenere period 5, a wheel, an order-5 permutation, or a key.

## 3. Material-package boundary at sequential 16 -> 17

**Status: ESTABLISHED package boundary; strong representation SIGNAL**

The sequential pages `17..74` are byte-identical to the preserved Onion7 `0.jpg..57.jpg` sequence under a +17 mapping. Pages `00..16` are outside that preserved package.

Multiple physical representation features change at exactly that boundary:

- red terminal glyph regime: eligible spans are `15/15` of one form before the boundary and `16/16` of another form after it;
- a frozen isolated-two-dot detector reproduces the pre-Onion7 colon-like physical class and returns **0 hits across all 58 Onion7 pages**;
- quote-frequency/physical quote morphology also differs by package, though content confounding prevents a causal package claim.

These are document-architecture results, not a cipher reset or plaintext result.

## 4. Onion7 provenance

**Status: ESTABLISHED scoped**

The public repository `micheloosterhof/cicada-2014` preserves a May 2014 `stage11` containing:

- the signed Onion7 message,
- an `index.html` referencing `0.jpg..57.jpg`,
- the complete 58-image Onion7 sequence.

Those 58 Git blobs are byte-identical to the canonical preserved LP2 sequence used by the lab.

The repository maintainer stated that he participated in the challenge and downloaded the files directly from the onion rather than receiving them from another solver. This is first-person provenance testimony, not raw packet-level proof. Exact client, headers, filesystem mtimes, and acquisition logs remain OPEN.

## 5. Seven-number basket

**Status: COINCIDENCE / retrospective SIGNAL**

Each number in `{31,71,167,761,1229,3259,9133}` has genuine historical Cicada provenance, but the exact union was not prospectively frozen before the first reported `6/7` LP2 boundary alignment.

Therefore the alignment must not be treated as confirmatory evidence for a hidden addressing scheme. Any future use of that basket requires an older independent source that fixes the exact selector before the LP2 observation.
