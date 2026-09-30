# PREREG T70–T72 (state-machine methodology, thread "State-machine methodology")
Written 2026-09-30 before each run. Canonical corpus: /mnt/project-files/atomic/words.csv.
Operator (the PDD rule, unchanged): reverse each body word, out = key − cipher mod 29, key repeats and restarts at each word.
Handler h(n): prime → zero-based prime index, else φ(n); mod 153, 0 → 153. Dictionary: wordfreq top-20k English, all rune spellings, ≥3 runes.

T70 (run first): key null over all 29³ keys for the exact PDTH closure shapes (READ|x → a with WAY split d,c and P^d(a)=c; GAP shape M(P(P(w)))=w).
  NOTE: these shapes were chosen after seeing PDTH's output, so T70 is descriptive only. T71 is its look-elsewhere control.
T71: 48 closure shapes of the same kind and size scored symmetrically for every key; PDTH passes if P(keys ≥ PDTH count) < 0.01.

T72 (written before looking at the target body): three-dot transfer.
  Measured fact: the only two three-dot figures in the book (img 50 = page 48 / LP2 p33, img 56 = page 54 / LP2 p39) have gap ratios
  0.8734 and 0.8729 (7:8 = 0.875); img 56's figure is img 50's scaled by 0.469.
  Rule derived on img 56 (v6 §4.5): the section right after the three dots; key = its red drop-cap heading word; word at body rune offset 7+8 = 15 → WRONG.
  Transfer, frozen: on img 50 the section after the dots begins at page 48 line 5 with red span ᛝᚦᛇ · ᛁᚠᚳᛟᛇ.
    Primary key = the drop-cap word ᛝᚦᛇ (NG,TH,EO), exactly as IA,C,S. Body = words after the whole red span to the section end.
    Target = the body word starting at rune offset 15. Success = that output is a dictionary word (≥3 runes). No word start at 15 = fail.
    Secondary (reported, not scored): key = both red words concatenated (8 runes).
  Chance baseline = share of all 29³ keys that make the target word a dictionary word. No offsets, signs, directions or keys will be changed after the run.
