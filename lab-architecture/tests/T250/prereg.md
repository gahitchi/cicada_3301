# T250 (5 Oct 2026, 07:15 local): shared key per page with the plaintext letter law learned (any language or plaintext-side substitution)

Own assumption: T238's shared-key-per-unit construction, but the plaintext is not plain English letters in GP order (another
language, or a substitution applied before the additive key). Instrument: T238 HMM-EM with the plaintext letter law re-estimated
every step; start by annealed Gibbs over page heads (first 30 runes x 55 pages) with the law re-estimated.
Power check only: plants (English through a random substitution, shared key + shift, skip rule) are not recovered (accuracy
0.04-0.05 up to the shift, same total likelihood as nulls). Reason, checked: on the heads, the learned-law objective is higher at
the fitted noise solution (-5,276) than at the true key (-5,317); with a free 29-letter law the heads are not identifiable.
Not run on LP2. Recorded as no power.
