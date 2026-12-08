# PREREG T403 - is s9 a text continuation of s8? (written 8 Dec 2026 before running)
s9 = 66 words / 308 runes. Trait vector per stretch: mean word length; share of 1-2 rune words; share of 8+ rune words;
doublets per rune slot; in-word lag-5 equal per slot; in-word lag-6 equal per slot.
Distance d(X, Y) = sum over traits of ((X - Y) / sd)^2, sd = spread of that trait over all 66-word windows of s1-s8.
Power gate (fixed now): IN = d(window, rest of s8) for 66-word windows inside s8 (step 11 words); OUT = d(window, s8) for
66-word windows in s1-s7 (step 11). Gate passes only if the share of OUT pairs above the IN median (a separation score) is
>= 0.70. If the gate fails, the text cannot tell "s8-like" from "book-like" at this size: UNDECIDABLE.
If the gate passes: CONTINUATION if d(s9, s8) <= IN 75th percentile; DISTINCT if d(s9, s8) >= OUT 75th percentile; else UNDECIDED.
Side facts reported (no rule): which neighbour pair (s1/s2 ... s8/s9) has the smallest d between its two sections; whether red
text runs across the boundary (s8 ends with a red sentence on img 70 l5-8, s9 opens with a red title).
Halves: s8 and s9 are both half B; repeat = gate and d also computed with windows from half B only (s6 img 45-49, s7).
Run: under 2 minutes.
