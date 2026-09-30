# PREREG T142: recover a 48-bit generator state from a heading crib (2026-09-30, written before the real run)

Thread "Where to move next". Script: `scripts/t142_heading_crib_state_recovery.py` (feasibility: `scripts/t141_lcg_state_recovery.py`).

## Idea

Every generator sweep so far enumerated **seeds** at chosen **starts** (page 0, page/section/heading starts). For generators whose whole internal state is
48 bits and whose key value is the top part of that state, a short exact crib gives the state directly with a lattice, whatever the seed (including an
automatic or /dev/urandom seed) and wherever the stream started. T141 (planted): 12 consecutive exact key values recover a drand48 state 40/40 times
(10 values: 19/40; 11: 36/40).

Generators covered: Perl `int(rand(29))` and C `(int)(drand48()*29)` (drand48; Perl was in Cicada's 2014 toolchain: `Crypt::RSA::ES::OAEP` in the
signed welcome message), and Java `(int)(nextDouble()*29)` / `Math.random()*29` (same LCG constants). Not covered: Mersenne Twister languages
(Python, PHP, Ruby: 19,968-bit state), Java `nextInt(29)` (a remainder, not an interval), glibc `random()`.

## Crib

LP2 page 3 opens with a red heading of letter lengths [2, 11, 3]. LP1 has a section headed **AN INSTRUCTION** (2, 11 letters). Crib = `ANINSTRUCTION`
in letter-level runes at stream index 729 (13 runes; checked: the ciphertext there is the red heading, no doublet inside). Solved LP1 titles are
enciphered with the page key from offset 0 (Dukotah GATE-2), so the heading is part of the key stream. **This crib is a guess. A null closes these
generators only if the heading really is AN INSTRUCTION.**

## Hypotheses

3 signs x consumption models (drand48: external coin, coin per collision, coin at every loop test; Java: those plus 1-unit coin) x 0-2 redraw events
between the 13 key values (1,911 hypotheses). Each gives interval constraints on 13 states; lattice CVP (fpylll); a state must reproduce all 13 key values.

## Gate

A surviving state passes if the T120 exact decoder, run from that state at index 729 with the matching program, scores > 0.00 over 300 runes
(T120 bar), and the decode is read before anything is claimed.

## Controls (run before the real crib)

14 plants from random 48-bit states with the crib as plaintext, every consumption model, with and without a forced redraw inside the crib.
Amendment made during the control run, before the real run: plants must have no doublet inside the crib (the real crib has none; a first plant that
did contain one produced a coin-only escape, which cannot occur in the real crib). Pass = true state recovered and decoding above 0.00; the label may
swap between drand48 and Java because they share the LCG. Result: 14/14.
