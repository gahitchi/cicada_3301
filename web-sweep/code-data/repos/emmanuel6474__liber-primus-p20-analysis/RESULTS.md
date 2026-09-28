# Results

## Boundary finite search

Across 34,020 admissible assignments:

```text
p4/d4 = 0
p4/d5 = 0
p5/d4 = 0
p5/d5 = 0
p5/d6 = 0
p6/d5 = 0
p6/d6 = 5
```

The five `p6/d6` fits occur at interpolation complexity. For c18, the exact finite-population calculation gives

```text
E[H]      = 4.938307446654086
P(H >= 5) = 0.5523905497673823
P(H = 5)  = 0.17869293855580615
```

See `analysis/33_boundary_complete_crossvalidation.json` and `analysis/35_exact_null_independent_verifier.json`.

## 272 family

```text
u83/c5    0 lexical payload hits
u90/c8    0 lexical payload hits
u116/c19  0 lexical payload hits
u136/c29  THREW, one new Q edge required; not fixed
u152/c40  TRUTH, complete differential recovery
u162/c43  DESTROY, complete differential recovery
```

## Atlas routing

The retained 272 cells match one noncentral lane exactly:

```text
[5, 8, 19, 29, 40, 43]
```

with row action

```text
identity, mirror, identity, center, mirror, identity, mirror
```

The same action partitions all 42 noncentral cells into seven lanes.

## Geometry-only state test

A 2D affine reset model using row, column, absolute row/column, row orientation, lane coordinate/radius, center flag and center side has zero global fits for every tested same-subset model using one through five features plus an intercept. Geometry is therefore insufficient as the tested static state-reset law.

## Plaintext and rune counts

```text
fixed plaintext runes         18
including u152 phase branch   22
reference ledger positions    81
menu-invariant additions       2
absolute-valued positions     83
complete blind lines           0
solved pages                   0
```
