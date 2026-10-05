# lab-architecture/

The design: [LAB_ARCHITECTURE_2026-10-03.md](LAB_ARCHITECTURE_2026-10-03.md).

| Path | What |
|---|---|
| `registry/SCHEMA.md` | the one-record-per-test format |
| `registry/factors.json` | controlled vocabulary for what a test covered |
| `registry/records/*.json` | one record per past test (back-filled 2026-10-03 from the research map, reports, memory and the user's checkpoints) |
| `registry/ID_BLOCKS.md` | claim a block of test ids before starting new tests |
| `tree/priors.json` | prior belief over how LP2 was made: the lab's and the user's, side by side |
| `lab.py` | queries: `check`, `covered`, `odds`, `gaps` (run `python3 lab.py` for help) |
| `bench/` | shared test bench: `data` (the one loader), `gp`, `lm` (trigram scorer), `cipher` (skip rule, 4 coin models, 3 signs, exact Viterbi decoder), `gens` (library-exact generators via the T120 C engine), `nulls` (with the skewed-stream guard), `controls`, `run` (the contract that writes registry records) |
| `bench/golden.py` | `python3 -m bench.golden`: 10 regression checks; run after any bench change |
| `tests/<ID>/` | new tests: prereg.md, test.py, result.json (copy `tests/TEMPLATE/`) |

## Starting a new test (my checklist)

1. `python3 lab.py covered <axis=value ...>` and `python3 lab.py gaps ...`: is it already covered, and how much belief does it touch?
2. Claim an id block in `registry/ID_BLOCKS.md`.
3. Copy `tests/TEMPLATE/`, write `prereg.md` before touching LP2.
4. Build on `bench/`; if a needed model is missing (a coin rule, a generator), add it to `bench/` with a golden check, not to the test script.
5. Key tests report warmth for their best candidate(s): `t.warmth(label, decrypt=...)` or `t.warmth(label, c=..., key=raw_draws)` (W1 meter, bench/warmth.py: f = share right, longest right stretch, LLR). `finish()` refuses a key test without one (pass `key_test=False` for key-free tests). Hand-written records add a `"warmth"` list the same way.
6. `run.Test(...).finish()` writes `result.json` and the registry record; add one change-log line to the research map as before.
7. Big null that would close a branch: one adversarial look at the instrument first (is the null right for this stream, can the decoder miss the true key under this coin model?).

Requires numpy (`python3 -m pip install numpy` in a fresh container).

Existing folders are read, never changed. The Markdown research map stays the human-readable index until the user agrees to generate it from the registry.
