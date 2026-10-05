# T403 (8 Dec 2026): slow drift in word length as a local-vs-random scramble test

Idea: a local scramble (fixed order inside 12-word blocks) keeps the plaintext's slow drift in word length
(stretches with longer or shorter words); a book-wide random scramble erases it. Statistic: variance of
window means (W = 24, 48, 96; primary W48), windows from each segment start; null = shuffle inside segment.
Run length: under 1 minute total.

## Control first (own measurement)
- LP1 plaintext (739 words, stand-in, assumption): W48 255/1000 shuffles reach it. No drift.
- Tiled to s1-s6 size, planted fixed 12-block order: detected 0/20; planted random: 1/20.
- English web text (UD EWT, 1,783-word stretches): drift detected 8/15, same with fixed-12 (8/15). So the
  measure works only when the text changes register; single-voice LP1-style prose has none at this size.
=> CONTROL FAILS for LP-like text. A null in LP2 decides nothing; only a positive would favour local.

## LP2 (own measurement, 2,000 shuffles)
- s1-s6 W48 546, W96 1105: no drift. W12-W20 high (111, 59, 22) = the known step-12 peak, not new.
- half A W48 456; half B W48 1169. Nothing.
Verdict: lane closed, cannot separate the two readings.

## Side observation (post-hoc, not checked for mechanism)
s7-s9 word lengths are spread MORE evenly than shuffles: W24 low tail 10/2000 (1990 above), W6-W36 all
lean the same way; both big segments lean (seg 14: 1743/2000 above at W24, seg 15: 1974). Lag profile:
lag 8 r -0.077 (10/2000 lower), lag 10 -0.063 (27/2000), sum lags 1-24 -0.24 (99/2000). Many looks
(4 sets x 3+ windows, lower tail unplanned); half B only by construction. Hint only.
Scripts: drift.py (control|lp2), t403b.py (EWT), t403c.py (scales), t403d.py (lags).
