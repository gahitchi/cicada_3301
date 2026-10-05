# Architecting the LP2 research lab

**Status 2026-10-03 ~13:35 local:** steps 1-4 built. Registry (217 records) and belief tree with `lab.py` (see GAPS_first_run_2026-10-03.md); bench in `bench/` with 10 passing golden checks; run contract in `bench/run.py`; test template in `tests/TEMPLATE/`. The user decided (13:28): the lab is organised for Claude's use, Claude decides. Not built: dashboard (step 5), handoff intake (step 6), regenerating the research map from the registry (step 7).

Thread "Architecting the research lab", 2026-10-03 13:10 local (UTC+2). Asked by gahitchi: "what if we started architecting better the whole research lab?"

Nothing here moves, renames or edits an existing folder. Everything new lives in `lab-architecture/`. Migrating old work is listed as an option at the end and waits for the user's word.

---

## 1. Where the lab is today (measured, not guessed)

About 130 numbered tests (ids run to T193, with gaps where threads reserved blocks) plus about 100 unnumbered lanes in the research map, across about 30 threads, 1.2 GB and 5,587 files in the shared folder. A scan of the folder on 2026-10-03:

| What | Count | What it means |
|---|---|---|
| Python scripts (outside `external/`) | 206 | each thread writes its own |
| Scripts that load the rune stream themselves (`chars.csv`, `runes.csv`, `cribs_lp2.json`, `lp2_pages.json`) | 43 | 43 places where the wrapped-word bug can come back |
| Scripts with their own copy of the Gematria Primus table | 19 | |
| Scripts with their own shuffle / null code | 35 | 35 places where the uniform-null-on-skewed-streams bug can come back |
| C sources | 14 | |
| Pre-registrations / reports | 41 / 46 | in 20+ folders, free-form Markdown |
| Closed-lane index | 1 Markdown file, 386 lines, 73 KB | read by hand before every new idea |
| Distinct test ids named in that index | 105 of 130 | about 25 numbered tests (mostly after 28 Sep) are findable only through the change log, memory or their own folder |

What already works and must be kept: the doctrine (pre-register, shuffle gate P < 0.01, planted controls, order-free first stage, residue ledger), the atomic dataset as the single source of the text, the habit of one report per test, and the research map's blind-spot list (G1-G9).

What costs us now:

1. **"Is this closed?" is a reading job.** The map is prose. To check a new idea a thread reads 73 KB and judges by eye whether its parameter range was covered. Ranges are written differently in every row, so overlaps and gaps are invisible. This is the step where circling happens.
2. **Every test rebuilds the bench.** Loader, alphabet, decoder, scorer, null and controls are rewritten per thread. The two expensive bugs we already paid for (wrapped words cut at line ends; uniform null on a skewed stream giving fake hits in T190) are both bench bugs, not idea bugs, and each lives on in dozens of private copies.
3. **"Closed" has no strength attached.** A lane closed by a test with 95% power and one closed by a test with 22% power look the same in the map. G1-G9 say which instruments are blind to what, but nothing links a closed lane to the blind spots of the instrument that closed it. So "a few percent" total odds is a feeling, not a sum.
4. **The next test is picked by intuition each time.** There is no explicit picture of the space of possible LP2 constructions, how much belief each part holds, and how much a test would remove. Strategy threads (Deep review, Where to move, Rethinking) each rebuild that picture from scratch.
5. **Handoffs are checked by hand** against T70-T75, the map and Dukotah's syntheses.
6. **The user sees state through memory notes and thread replies.** There is no one page that shows what is open, what is running and what each result did to the odds.

---

## 2. The design in one picture

Five parts. Each one is a small, plain artefact a thread can use without the others.

```
            ┌──────────────────────────────────────────────┐
            │  A. Hypothesis tree  (what could LP2 be?)    │  belief per branch
            └───────────────┬──────────────────────────────┘
                            │ each test targets one or more leaves
            ┌───────────────▼──────────────────────────────┐
            │  B. Test registry  (what was tried, at what  │  one JSON record per test,
            │     range, with what power)                  │  T1..T193 back-filled
            └───────┬──────────────────────────┬───────────┘
                    │ written by               │ read by
            ┌───────▼─────────┐        ┌───────▼───────────────┐
            │ C. Bench        │        │ D. Queries + intake   │
            │ (one loader,    │        │ "is X covered?",      │
            │  decoder, nulls,│        │  handoff diff, gaps   │
            │  controls, run  │        └───────┬───────────────┘
            │  contract)      │                │
            └─────────────────┘        ┌───────▼───────────────┐
                                       │ E. Lab dashboard      │
                                       │ (one page, phone-     │
                                       │  friendly)            │
                                       └───────────────────────┘
```

### A. Hypothesis tree: the space of LP2 constructions, with belief attached

A single file `lab-architecture/tree/tree.json` describing every way LP2 could have been made, as a tree of choices. Top levels, built from what we know:

1. **Plaintext layer.** Real English text in reading order (now near-dead after T170/T192) / real text with whole-text word shuffle / decoy word breaks / not text at all.
2. **Key source.** In-book material (solved pages, headings, drawings, numbers) / Cicada external material (published files, AN END page) / private material never released / a seeded program.
3. **Key derivation.** Used as-is / mapped (hash, generator seed, alphabet order) / generator family (LCG, drand48, MT variants, glibc, MSVC, crypto streams) with seed space and restart rule.
4. **Cipher.** Additive mod 29 with the skip rule (fixed by T91) and its coin model / optional secret alphabet (T190).

Each leaf carries:
- a **prior** (our belief before testing; the user's beliefs are a stated input, e.g. "key inside the book" gets weight they choose, shown separately from ours);
- the **tests that touched it** (links into B) with each test's **power** on that leaf;
- the **posterior** after those tests, computed as prior x (1 − power) for each null and renormalised.

What this buys: the "where to move" question becomes a lookup. The best next test is the one with the largest *belief removed per hour of compute* (leaf posterior x test power / cost), and the honest total odds become a number we can show and argue with. When the user names a new idea, it gets placed as a new leaf with a prior; we see at once whether any existing test already covers it.

The tree is a reasoning tool, not an oracle. Priors are judgement; the page will show them as such, and the user can change any of them.

### B. Test registry: one machine-readable record per test

`lab-architecture/registry/T###.json`, one file per test, so threads never collide on a shared file. Fields:

```json
{
  "id": "T190",
  "title": "Math streams behind a secret alphabet",
  "thread": "Where to move now",
  "date_local": "2026-10-02 22:54",
  "prereg": "next-move-2026-10-02/PREREG_T190_keyed_alphabet_sacred_streams.md",
  "report": "next-move-2026-10-02/REPORT_T190_and_where_to_move_2026-10-02.md",
  "leaves": ["key.inbook.math_stream", "cipher.secret_alphabet"],
  "coverage": {"streams": ["primes", "totient", "..."], "offsets": "0..40000",
               "alphabet": "any", "coin": ["locked", "M2b"], "direction": ["fwd"]},
  "instrument": "grouped IoC (sigma-free)",
  "null": "per-stream shuffle, 1,000 draws",
  "controls": {"planted": 6, "recovered": 6, "weakest": "kappa 1.75"},
  "power": 0.95,
  "blind_spots": ["G8"],
  "result": "NULL",
  "best": "kappa 1.0146 vs null max 1.0161",
  "residues": []
}
```

Rules: `coverage` uses a small fixed vocabulary per leaf type (generator, seed range, start positions, coin model, direction, text unit, language), so ranges from different tests can be compared by a script. `power` is the planted-control recovery rate at the stated range, or the measured power curve when one exists. Tests run before this registry are back-filled from the research map, memory and reports, with `"backfilled": true` and a confidence note.

What this buys: the closed-lane check becomes a query instead of a read; coverage gaps (for example "MT seeds at headings: yes; MT seeds at page 0 with coin-aware decoder: no") show up as empty cells; and every "closed" carries its strength.

The Markdown research map stays as the human-readable view. Later it can be regenerated from the registry, but not before the user agrees.

### C. The bench: one shared library and one run contract

A Python package `lab-architecture/bench/` that new tests import instead of rewriting:

| Module | Contents | Bug it retires |
|---|---|---|
| `data` | the one LP2 stream loader (from `atomic/runes.csv`, word ids from `word_gid`, never from line splits), pages, clauses, red headings, cribs, solved LP1 plaintext | wrapped-word bug |
| `gp` | the Gematria Primus table, rune ↔ value ↔ Latin, both spellings | 19 copies |
| `cipher` | skip-aware encrypt / decrypt with every coin model we know (keyskip, locked, M2b, cm0-cm3), secret alphabet option | decoder drift between threads |
| `score` | English trigram, IoC, grouped IoC, word-shape, prime-clause oracle; each returns score plus its blind-spot tag | |
| `nulls` | per-stream shuffle, page shuffle, keyspace null, block shuffle; picks the right null for a skewed stream by default and refuses a uniform null on a stream whose skew exceeds a threshold | uniform-null bug |
| `controls` | plant a known key / text through the same pipeline and report recovery; standard set of planted texts | |
| `run` | the run contract (below) and checkpointing for long runs | |
| `golden/` | regression checks: LP1 pages decrypt with their printed keys; rune counts 12,880 / 12,956; M(64) = 58; T192 LP2 z = −1.44 reproduces; T190 artefact reappears under a uniform null and vanishes under the per-stream null | catches a broken bench before it produces a fake null |

**Run contract.** A test is a folder with `prereg.md`, `test.py` and an output `result.json` that follows the registry schema. `bench.run` refuses to write `"result": "NULL"` unless the planted controls ran in the same job and passed, and refuses `"result": "HIT"` unless the shuffle gate was applied with the matching null. It writes the registry record itself, so registration is a side effect of running, not a chore.

Old tests are not rewritten. The bench is used for new tests from the day it exists; a few closed lanes with low power can be re-run on it when the tree says they are worth it.

### D. Queries and handoff intake

Small command-line tools over A and B:

- `lab covered "MT19937 seed restart at heading, PHP 5"` → matching tests, their ranges, power, and what remains uncovered.
- `lab gaps` → leaves with high posterior and no test with power above 0.5.
- `lab next` → candidate tests ranked by belief removed per hour.
- `lab intake <handoff>` → extracts claims and tests from a user handoff, matches each against the registry, and lists: already covered (with the test id), contradicts a result (with the test id), genuinely new. This replaces the manual T70-T75 / Dukotah / map cross-check that every handoff thread does today.

### E. The lab dashboard

One private page (a published Artifact backed by a small shared database), readable on the phone:

- the tree, each branch shaded by remaining belief, with the user's priors and ours side by side;
- running tests with their expected finish time in local time;
- the last ten results and what each did to the odds;
- the residue ledger as a short list of open oddities;
- a box where the user drops a new idea; it lands as a candidate leaf for the next thread to place.

Threads update it by writing registry records; nobody edits the page by hand.

---

## 3. Process changes (no code)

1. **Test ids by thread block.** Each new thread takes the next free block of ten ids (T200-T209, T210-T219, ...) recorded in `lab-architecture/registry/ID_BLOCKS.md`, so two threads never pick the same number.
2. **Power before odds.** Every report states power at the tested range, not only "controls recovered". Where power is below 0.5 the lane is marked PARTIAL, not CLOSED.
3. **Instrument review before a big null.** A null that would close a whole tree branch gets one adversarial check of the instrument (is the null right for this stream? could the decoder miss the true key with this coin model?) before it is reported. Both paid-for bugs would have been caught at this step.
4. **Strategy threads start from the tree.** A "where to move" thread reads `lab gaps` and `lab next` first, then argues with them; it does not rebuild the picture.
5. **Long runs go through the queue with checkpoints and a stated ETA and odds,** as the user already asks.

---

## 4. First steps, ordered by what each one buys

| # | Step | Buys | Effort | Touches existing folders? |
|---|---|---|---|---|
| 1 | **Registry schema + back-fill of all ~130 numbered tests and ~100 map lanes** from the research map, reports and memory, with power where known | Closed-lane check by query; coverage gaps visible for the first time; "closed" gets a strength | one thread, a few hours | No (reads only) |
| 2 | **Hypothesis tree v1** with priors (ours, plus the user's stated beliefs) linked to registry records; first `lab gaps` / `lab next` output | The "where next" answer becomes computed and arguable; honest total odds as a number | 1-2 hours after step 1 | No |
| 3 | **Bench core**: `data`, `gp`, `cipher`, `nulls`, `controls` + golden checks | Retires the two known bug classes; new tests take minutes to write | a few hours | No (imports `atomic/` read-only) |
| 4 | **Run contract** (`bench.run`) writing registry records | Registration and controls become automatic | about an hour after step 3 | No |
| 5 | **Dashboard** page fed from registry and tree | User sees the whole state on the phone in one place | about an hour | No |
| 6 | **Handoff intake** tool | Next user handoff is checked in minutes, not a thread | about an hour after step 1 | No |
| 7 | *(Ask first)* Regenerate the Markdown research map from the registry; point memory's tool list at the bench | One source of truth instead of two | short | Yes, needs the user's go |

Steps 1 and 2 are where the value is. Steps 3-4 pay off over every future test. Step 5 is what the user will actually look at.

**What this does not do.** Better architecture does not by itself raise the odds of decrypting LP2; it lowers the cost of each test, stops repeat bugs from producing false nulls, and makes the choice of the next test explicit. The likely first real payoff is step 2 surfacing a high-belief leaf that no strong test has touched, or showing that a lane we treat as closed was closed at low power.
