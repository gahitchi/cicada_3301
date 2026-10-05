# T267b: how much power did exact-decoder gates (T200 style: 40-rune score >= -3.1, then 300-rune >= -3.0) keep on
# skip_by_two plants when the decoder modelled only one-key discards?
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import cipher, lm
rng = np.random.default_rng(2671); R = []
for t in range(60):
    p = lm.heldout_text(300, rng); k = rng.integers(0, 29, 3000); src = cipher.KeySource(keys=k)
    c, used, ev = cipher.encrypt(p, src, coin='pair', q=0.8, rng=rng)
    r40 = cipher.decrypt(c[:40], src, coin='independent'); r300 = cipher.decrypt(c, src, coin='independent')
    rp = cipher.decrypt(c, src, coin='pair')
    R.append(dict(s40=r40['score'], s300=r300['score'], s300_pair=rp['score'], discards=ev['discards']))
s40 = np.array([r['s40'] for r in R]); s300 = np.array([r['s300'] for r in R]); sp = np.array([r['s300_pair'] for r in R])
out = dict(n=len(R), stage1_pass=float((s40 >= -3.1).mean()), stage2_pass=float(((s40 >= -3.1) & (s300 >= -3.0)).mean()),
           pair_decoder_pass=float((sp >= -3.0).mean()), median_s300_indep=float(np.median(s300)), median_s300_pair=float(np.median(sp)))
print(out); json.dump(dict(summary=out, rows=R), open('result_gates.json', 'w'), indent=1)
