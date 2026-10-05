# T255 pre-registration (5 Oct 2026, 13:40 local): how was LP2's visible word layer put together?

Structure question (no key, no decryption). LP2 shows its word breaks and its clause marks (sentence ends; LP1 shows clause marks
= sentence ends, commas dropped). Known: no English word order (T170), no style drift (T192). Which construction of the visible
word layer fits LP2 best?
- A ordered English prose (as written)
- E words shuffled inside each sentence (sentence marks real)
- F words shuffled inside page-size blocks of 53 words (sentence marks kept at their word positions)
- B words shuffled across the whole text (sentence marks kept at their word positions)
- C words and sentence marks both random (marks at random word positions, same number)
Statistics (fixed now), on word lengths in letters (cap 12) and sentence membership:
 s1 adjacent word-length mutual information; s2 summed MI at lags 2-5; s3 drift = dispersion of 100-word block means
 (variance ratio vs i.i.d.); s4 mean length of sentence-final words minus overall mean; s5 same for sentence-initial words;
 s6 coefficient of variation of words per sentence; s7 mean word length difference between long (>= median) and short sentences.
Sources: prose texts from warmth-signal/corpora_extra and the warmth thread's TEXTS (poetry, verse, plays, scripture and
the Cicada questions excluded), 2,896-word chunks from random sentence starts. 400 simulations per construction.
Decision: for each construction fit a multivariate normal to its simulated statistics; report each construction's
log-likelihood for LP2 and the per-statistic z. A construction is excluded when LP2 is outside its 99.9% region (chi2, 7 df) .
Calibration: LP1's solved text (ordered) and chunks of held-out prose must be classified A.
