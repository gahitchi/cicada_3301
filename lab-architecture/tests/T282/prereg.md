# T282 prereg: sacred-parameter shuffle chains of up to 3 steps (13 Oct 2026 18:40 local, before any T281/T282 LP2 number)

Origin: user 13 Oct: "i don't think they used just a two step one. they must have linked it to something sacred to them.
every number has a meaning and everything is connected." Coordinator: chains may be longer, every parameter from a fixed list.

## Sacred list (sacred.py, fixed now)
The 29 Gematria Primus values (primes 2-109, incl. 13, 17, 29); 3301; 1033; totients phi(3301)=3300, phi(1033)=1032,
phi(29)=28; signing key id 0x7A35090F; GP sums of the solved keys DIVINITY (376) and CIRCUMFERENCE (398) and their rune
lengths (8, 13); GP sums of LP1's red headings (A WARNING 332, WELCOME 317, SOME WISDOM 468, KOAN 146, AN INSTRUCTION 451,
THE LOSS OF DIVINITY 643, AN END 311, PARABLE 449, INTUS 175). Nature constants (user): golden ratio, pi, e.
Keys for keyed columnar: DIVINITY, CIRCUMFERENCE and the 9 LP1 headings (rune order, GP index).
FLAGGED post-hoc group (separate pass, cannot pass the gate): 729, 1145, 1729, 1903, 1021, 1433, 1680, 3008, 308.

## Operations (each forward or inverted), on a unit of n words
stride p (i*p mod n); columnar read with p columns (2 <= p <= n/2); keyed columnar by a key word; powers of g mod q
(g, q from the list, q prime > n, g a primitive root of q); (i+1)^e mod q (e, q from the list, gcd(e, q-1) = 1);
frac(i*a) for the 3 nature constants; sort by totient; primes-first; reversal; identity.
## Chains
Up to 3 steps, one step per level: inside each sentence (168), inside each red section (9), across the book; all 6 orders of
the levels (unit sizes taken as printed). Identity at a level gives the 1- and 2-step chains.
## Score, null, gate
Mean English adjacent length PMI of the restored order (as T281). Null: per-chain score under a random shuffle is the same
for every chain (content-free chains), so P = M x tail(z) with M = number of chains, z from 20,000 random shuffles of LP2
(Bonferroni, conservative), checked against 4 full searches of shuffled LP2. FOUND if P < 0.01 for a chain built only from
the list above, and planted 3-step sacred chains (8 patterns x 2 texts) score above the gate >= 80%. Otherwise NOT FOUND,
with the power stated. Power caveat stated in advance: LP2's word lengths carry limited order information, so the bar rises
with the number of chains searched.

## Amendment 1 (18:44 local, still before any LP2 number): search size and tiers
Counting distinct operations showed the full list gives 2,230 / 1,628 / 298 distinct steps per level (6.5e9 chains), far beyond what
LP2's word lengths can resolve. Fixed now:
- Moduli for powers and x^e are Cicada primes only (1033, 3301).
- Tier 1 (main): 3-step chains with core numbers only (3301, 1033, 13, 17, 29, 3300, 1032, 28) + keys + parameter-free and nature
  steps: 82 x 82 x 72 steps x 6 orders = 2.9e6 chains. Empirical null: 4 full searches on shuffled LP2.
- Tier 2: full list, up to 2 steps (any two levels, both orders).
- Tier 3: full list, 3 steps (358 x 386 x 298 x 6 = 2.5e8 chains). Analytic null only; power expected about 50% (bar z ~6.9).
- Per tier P = M x normal tail of the best chain's z (z from 20,000 shuffles); the gate is P x 3 < 0.01 (three tiers).
  The normal tail is checked against the empirical tier-1/2 null maxima.
- Post-hoc numbers: tier-2 style pass with POSTHOC added, reported separately, never gate-eligible.
