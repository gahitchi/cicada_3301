# Test record format (one JSON file per test, records/<id>.json)

Ids: the test's own T number ("T190", "T12f", "T33-community" when two threads reused a number), or "M-<research-map row>" (for example "M-E2") for a lane the map records without a T number, or "U-<slug>" for an unnumbered check found elsewhere.

```json
{
  "id": "T190",
  "title": "Math streams behind a secret alphabet",
  "origin": "this project | user prior research | Dukotah | community",
  "thread": "Where to move now",
  "date_local": "2026-10-02 22:54",
  "files": {"prereg": "next-move-2026-10-02/PREREG_...md", "report": "next-move-2026-10-02/REPORT_...md", "scripts": "next-move-2026-10-02/scripts/"},
  "map_rows": ["B2"],
  "question": "one sentence: what would have been true if it hit",
  "coverage": {"key_class": ["math_sequence"], "key_material": ["lp_numbers_artwork"], "alphabet": ["secret_order"], "coin_model": ["locked_doublet", "independent_coin"], "stream_start": ["arbitrary_offset", "section_starts"]},
  "range": "free text: exact parameter range (seeds, offsets, lists)",
  "instrument": ["grouped_ioc"],
  "null": "what null distribution was used (per-stream shuffle, keyspace, page shuffle...)",
  "controls": {"planted": 6, "recovered": 6, "note": "weakest kappa 1.75"},
  "power": 0.95,
  "power_basis": "controls | measured curve | estimate | unknown",
  "blind_spots": ["G1", "G4"],
  "result": "NULL | HIT | PARTIAL | FACT | CHANCE | OVERFIT | EXPLAINED | NOT_RUN | RETRACTED",
  "best": "best real score vs null",
  "residues": ["R3"],
  "warmth": [{"label": "best cell", "f": 0.01, "longest": 0, "llr": -3.2}],   // W1 reading of the best candidate(s); required for key tests from 4 Oct 2026
  "supersedes": [], "superseded_by": [],
  "backfilled": true,
  "confidence": "high | medium | low: how sure the back-fill is about range and power",
  "notes": ""
}
```

Rules
- `coverage` uses only values from `factors.json`. An axis left out means the test did not restrict it (it covered every value of that axis); list an axis whenever the test only covered some values.
- `power`: share of planted controls recovered at the stated range (power_basis "controls"), a measured curve, or a stated estimate. `null` if unknown. Never round a weak control up.
- `blind_spots`: research-map §6 ids (G1-G9) that apply to this instrument, plus "G10+" for new ones described in notes.
- A record is a summary with pointers, not a copy of the report.
