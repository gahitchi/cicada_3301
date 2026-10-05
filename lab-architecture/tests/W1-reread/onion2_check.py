"""Structure-matched baseline for the onion-2 W1 reading (f 0.156, LLR +1.5): the matched key stretch is period-4, so compare with
the same 200-rune window read under the real file's own key at 300 other offsets (same structure, wrong place)."""
import sys, json, numpy as np; sys.argv = ['x']
exec(open('/mnt/project-files/lab-architecture/tests/W1-reread/reread.py').read().split("\nif __name__")[0])
on2 = reduce(by(S + 'neuroretransmit/2014/003-second-onion/01.bin'), 'low5')[::-1]
k = (28 * on2.astype(np.int64) + 16) % 29; ei = 7497; i0 = ei - W + 1; c = (-C[i0:ei + 1]) % 29
rng = np.random.default_rng(3); res = []
for j0 in rng.integers(0, len(k) - W - 800, 300):
    m = warmth.meter_key(c, (-k[j0:j0 + W + 700]) % 29, max_off=600); res.append(m['llr'])
res = np.array(res); out = dict(real_llr=1.49, other_offsets_mean=float(res.mean()), sd=float(res.std()), max=float(res.max()), P=float(np.mean(res >= 1.49)))
json.dump(out, open('/mnt/project-files/lab-architecture/tests/W1-reread/onion2_check.json', 'w'), indent=1); print(out)
