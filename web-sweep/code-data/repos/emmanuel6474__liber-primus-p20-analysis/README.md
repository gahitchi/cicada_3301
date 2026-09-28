# Liber Primus P20 analysis

Status: **partial**. This repository contains reproducible analyses for the 812-rune P20 section. It does not claim a complete line or page decode.

## Quick start

```bash
python verify.py
```

For a fresh run of the bundled analyses:

```bash
python -m pip install -r requirements.txt
python analysis/run_full.py
python verify.py
```

The exhaustive finite-field searches may take several minutes.

## Current results

- 812 runes are represented as 177 canonical units: 128 START and 49 EXCEPTION units.
- The 49 EXCEPTION units form a 7x7 atlas.
- START reproduces `WITHIN AND YOU` at `(p,delta)=(55,17)`, `TS8`, `sigma=34201`, with zero new M5 wires.
- The retained 272 family uses `source=compressed`, `destination=|centered|`, `method=invert_2`, `din=64`, `dout=32`.
- u162 emits the six plaintext differentials of `DESTROY`: `[24,26,1,17,28,23]`.
- u152 emits the three plaintext differentials of `TRUTH`: `[17,26,1]`; its absolute phase remains unresolved by the bundled model.
- The six retained 272 cells are `c5,c8,c19,c29,c40,c43`. They occupy one noncentral atlas lane under the row action `I,M,I,center,M,I,M`.
- The same row action partitions all 42 noncentral atlas cells into seven lanes.
- With an explicit local-adjacency assumption, the center row forms three mirror gates plus the c24 pivot. The dynamic state transform at these gates is unresolved.
- On eight bundled boundary contexts, 34,020 admissible state assignments contain no global fit in the tested sub-saturated static affine classes. Five fits appear only at saturation; the exact conditioned c18 tail for at least five hits is `0.5523905497673823`.
- Plaintext accounting: 18 fixed runes, 22 including u152 with unresolved phase, 83 absolute-valued positions in the bundled mixed-source ledger, 0 complete blind lines, 0 solved pages.

See `P20.md` for the method and plaintext table, `RESULTS.md` for numeric results, `NEGATIVE_RESULTS.md` for tested failures, and `PROVENANCE.md` for source limits.

## Layout

```text
README.md
P20.md
RESULTS.md
NEGATIVE_RESULTS.md
PROVENANCE.md
REPRODUCE.md
verify.py
data/
analysis/
  evidence/
.github/workflows/verify.yml
```

## Unresolved

The bundled data do not determine the dynamic boundary/frame operator, the absolute 272 phase in all cases, the `Q(15)=20` extension required by the u136 `THREW` candidate, a direct-family transfer law, or a complete escape/self-loop rule. The historical raw workspace required to regenerate every upstream solver output is not bundled; see `PROVENANCE.md`.
