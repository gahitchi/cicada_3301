"""Calibrate W1 on planted ciphers: a guess that is right on a share f of runes, either scattered or in stretches."""
import json, numpy as np
from w1_meter import meter, old_score, M
from bench import lm
rng = np.random.default_rng(241); N = 12956
rows = []
for mode in ('scattered', 'stretches'):
    for f in (0.0, 0.01, 0.02, 0.03, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0):
        for t in range(6):
            p = lm.heldout_text(N, rng); k = rng.integers(0, M, N); c = (p + k) % M
            g = rng.integers(0, M, N)
            if mode == 'scattered':
                right = rng.random(N) < f
            else:  # stretches of 20-200 runes until share f is covered
                right = np.zeros(N, bool) if f < 1 else np.ones(N, bool)
                while right.mean() < f:
                    L = int(rng.integers(20, 201)); a = int(rng.integers(0, N - L + 1)); right[a:a + L] = True
            g[right] = k[right]; d = (c - g) % M
            m = meter(d, switch=0.01 if mode == 'stretches' else 0.3)
            rows.append(dict(mode=mode, f_true=float(right.mean()), f_hat=m['f'], longest=m['longest'], llr=m['llr'], old=old_score(d)))
        r = [x for x in rows if x['mode'] == mode and abs(x['f_true'] - f) < 0.06 and x['f_true'] <= f + 0.06][-6:]
        print('%-9s f=%.2f  f_hat %.3f +- %.3f  LLR %8.1f +- %6.1f  old score %.3f (bar -3.0: %s)' % (
            mode, f, np.mean([x['f_hat'] for x in r]), np.std([x['f_hat'] for x in r]), np.mean([x['llr'] for x in r]),
            np.std([x['llr'] for x in r]), np.mean([x['old'] for x in r]), 'pass' if np.mean([x['old'] for x in r]) > -3.0 else 'fail'), flush=True)
json.dump(rows, open('../results/w1_calibration.json', 'w'), indent=1)
