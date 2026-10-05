# The red-opening rule: how the solved book marks a cipher change, and what it predicts for LP2

Thread "something quick while the lab works", 5 Oct 2026, 13:40 local. Structure first: this is a claim about
how the book is built, not a decryption.

## Question

In the 17 solved pages both the layout and the cipher are known. Which visible feature of the page tells you
that the cipher has changed? Then: where does that same feature fall in LP2?

Data: `atomic/` (runes.csv red/dropcap/page/line, derived/lp2_red_spans.json),
`decryption-schema/results/sections.json` (9 solved sections, method and key each).
Scripts and intermediate tables in this folder's `results/`.

## What the solved book does

The 9 solved sections are **page-aligned without exception**: every method or key change happens at a page
boundary, never inside a page. Within a section the key stream runs straight on across page breaks
(DIVINITY uses 504 key positions continuously over pages 1-2).

Candidate markers checked: a large red drop cap anywhere on the page; a drop cap on the page's first line;
any red ink on the page's first line; picture runs (already known from T181); the dot ornaments.

One of them separates perfectly:

> **A new cipher run begins exactly on those pages whose first line carries red ink.**

| | red ink on line 0 | no red ink on line 0 |
|---|---|---|
| begins a new cipher run | **9** (p0, 1, 3, 4, 8, 12, 14, 71, 72) | 0 |
| continues the previous run | 0 | **8** (p2, 5, 6, 7, 9, 10, 11, 13) |

17 of 17 pages classified correctly. Under the hypergeometric null (9 red-opening pages among 17, 9 run
starts) a perfect split has P = 1/C(17,9) = **4.1e-5**; about five layout features were tried, so the
Bonferroni-corrected figure is ~2e-4. The count of red runes on line 0 is 5-16 on every run start and
exactly 0 on every continuation page, so no threshold was tuned.

Two near-misses that make the rule sharper, not weaker:

- A **drop cap** alone does not do it. Pages 3 and 8 start a run with a red heading and no drop cap;
  pages 2 and 11 carry a drop cap mid-page and the cipher does not change there.
- **Mid-page red headings never change the cipher.** There are 11 of them in the solved pages, and they all
  fall inside a run; page 2 line 7 opens a new titled passage ("you are a being unto yourself") while the
  DIVINITY key runs straight through it. So a new *passage* is not a new *key*; only a new *page opening
  in red* is.

This is consistent with, and sharper than, T181's finding that an LP1 picture run is a cipher run: the
pictures change on the same page boundaries, but the red opening is the feature that is right 17/17.

## What LP2 shows

LP2 has 19 red heading events over 56 pages. **9 of them sit on a page's first line**; placed without regard
to page starts (uniform over the lines of the page they are on) the expected number is 1.88, and
P(>= 9) = **3.3e-5** (Poisson-binomial). So LP2's red headings respect page openings the same way the solved
pages do - the habit survives into the unsolved half. The other 10 are mid-page
(p18 l6, p21 l4, p22 l9, p30 l5, p48 l5, p54 l6, p68 l5-l8).

Carrying the solved rule over gives a predicted partition of LP2 into 9 cipher runs:

| run | master pages | LP2 pages | images | runes | pages |
|---|---|---|---|---|---|
| 1 | 15-17 | 0-2 | 17-19 | **729** | 3 |
| 2 | 18-22 | 3-7 | 20-24 | 1145 | 5 |
| 3 | 23-29 | 8-14 | 25-31 | 1729 | 7 |
| 4 | 30-37 | 15-22 | 32-39 | 1903 | 8 |
| 5 | 38-41 | 23-26 | 40-43 | 1021 | 4 |
| 6 | 42-47 | 27-32 | 44-49 | 1433 | 6 |
| 7 | 48-54 | 33-39 | 50-56 | 1680 | 7 |
| 8 | 55-68 | 40-53 | 57-70 | 3008 | 14 |
| 9 | 69-70 | 54-55 | 71-72 | 308 | 2 |

Total 12,956, the whole unsolved stream. (p65 carries artwork and no runes.)

Independent check: run 1 comes out at exactly 729 runes = 3^6, reproducing the section-1 boundary that was
found by a different route (T236). The rule was not fitted to that.

## Why this is not what has been tested

The partitions tried so far are not this one:

- The **13 drop caps** (T223, T251) include the five mid-page drop caps (p18 l6, p21 l4, p30 l5, p48 l5,
  p54 l6). The solved book says a mid-page drop cap is *not* a cipher boundary (11/11 mid-page red headings
  sit inside a run). A partition with five wrong cut points will fail even if the right one is a restart.
- The **13 picture-run starts** (T254) overlap this set on 8 pages but not on all 9 and add others.
- Page 30 opens in red with **no** drop cap, exactly like solved pages 3 and 8, so it belongs in the set and
  is missing from the drop-cap partition.

A 9-section partition is also much cheaper to attack than a 13-section one: fewer sections means more depth
per section, which is where T238/T251 ran out of power.

## Caveats

- The rule is one-directional in LP1 only in the weak sense that nothing contradicts it; but note that run
  starts p3 and p8 are not drop-cap pages, so LP2 could in principle have further boundaries marked some
  other way (or not marked at all). Run 8 (14 pages, 3,008 runes) is far longer than any solved run (max 4
  pages, 778 runes), which is the one place to suspect an unmarked boundary.
- All of this is post hoc on the solved pages: the features were chosen after seeing them. The LP2 side
  (headings on page openings, P 3.3e-5) is a pre-specified prediction of the rule and it holds.

## Handoff to the lab (registry-ready)

Claim: *the cipher stream restarts (new key, new method, or a shift) at exactly the 9 LP2 pages that open in
red: master pages 15, 18, 23, 30, 38, 42, 48, 55, 69.* Grounds: 17/17 on the solved book, P 4.1e-5.
Suggested test: the T251 word-scored depth attack over this 9-section partition with a per-section shift,
and the T238 shared-key-restarted-per-unit HMM with these 9 units. Both were run on 13-section partitions
that the solved book says contain wrong cut points.
