# PREREG T401 - do the front-leaning signals fade smoothly or in a step? (written 8 Dec 2026 before running)
Signals and contributions exactly as T399: S1 step 12, S2 in-word lag-6 shortfall, S4 doublet-gap correlation (affine dropped:
T399 showed it is book-wide). Position x = rune stream position 0-12,955, scaled to 0-1.
Per signal: (a) slope t of an OLS line of contribution on x, oriented so a front-stronger fade is positive;
 (b) G = SSE(line) - SSE(best single step), step cut scanned every 25 runes with >= 1,000 runes each side (one parameter
     each: line slope vs step height). G > 0 favours a step.
Joint: T = sum of the three slope t; Gj = sum of G / residual variance per signal.
Nulls (2,000 draws each, residuals rotated by a random offset per signal, positions fixed):
 N0 no trend: contributions rotated as they are. FADE if T is reached by <= 100 of 2,000.
 N-line: fitted line + rotated residuals. N-step: fitted best step + rotated residuals.
Shape rule: STEP if Gj is above the 95th percentile of N-line AND within the 5-95 band of N-step; SMOOTH if Gj is below the
5th percentile of N-step AND within the 5-95 band of N-line; else UNDECIDED (the data cannot tell the two).
Halves check: slope t inside half A (img 17-44) and inside half B (img 45-72), joint. A smooth fade predicts positive in both;
a step near img 44-51 predicts near zero in both. Reported as counts against N0 restricted to each half.
Run: under 10 minutes.
