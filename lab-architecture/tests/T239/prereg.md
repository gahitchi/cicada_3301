# T239 (4 Oct 2026, 23:00 local): a pad shorter than the book, reused in a cycle

Own assumption: the machine-made key is a fixed pad of length P (729 = 27^2 first, also 1024) reused cyclically through LP2 under
the skip rule, so key position = (rune index + redraws so far) mod P. Periods above 97 were never tested; key-free periodicity
dies under the drift (T210). Instrument: HMM over key position mod P with annealed EM on the pad posterior (cyc.py).

Power check only (no real run read): plants P=729 f 0.12, LLR 133-218; nulls LLR 58-104. A staged fit (3, 6, all blocks) and a
fit-on-half / decode-other-half variant both fail too (plants f 0.14-0.30, nulls the same). The fit cannot recover a planted
pad at depth ~17 once the drift path is unknown, so the test was not run on LP2. Recorded as no power; needs a better attack
(e.g. Gibbs over block heads with unknown block starts).
