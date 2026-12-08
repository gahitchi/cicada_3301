# T394 Title positions in the book-wide 12-word cycle (8 Dec 2026)
Prereg: PREREG_T394_title_phase_2026-12-08.md. Script scripts/t394.py. Run: under 1 min.
Title phases (word index mod 12), s1-s9: 0, 2, 0, 4, 9, 5, 7, 1, 10.
- All 9: largest shared phase M = 2 (s1, s3 at 0); distinct phases D = 8. Uniform null: M reached by 98,466 of 100,000, D by 15,482.
  Sentence-start null: 98,219 and 16,865.
- Half A (s1-s6): M 2, D 5; reach 77,519 / 70,192 (uniform), 76,648 / 71,721 (sentence starts).
- Half B (s7-s9): M 1, D 3; reach 100,000 / 76,475 and 100,000 / 76,823.
- Verdict by the frozen rule: NO PATTERN. Titles neither cluster on one phase nor avoid each other's phases.
Reading: the phases cannot tell "titles sat inside the blocks" from "titles placed after the reorder". With 9 titles over 12
phases this test only had power for strong clustering (4+ on one phase). Closed lane: title phase in the 12-cycle.
