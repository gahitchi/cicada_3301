# T267: does the lab's skip-aware decoder (bench/cipher.decrypt) and the W1 key meter cover Dukotah's skip_by_two loop
# (a discard burns two key values)? Plant English under each loop, decode/meter under each model.
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import cipher, lm, warmth
rng = np.random.default_rng(267); out = []
for t in range(8):
    p = lm.heldout_text(240, rng)
    for enc in ('independent', 'pair'):
        k = rng.integers(0, 29, 2000); src = cipher.KeySource(keys=k)
        c, used, ev = cipher.encrypt(p, src, coin=enc, q=0.8, rng=rng)
        row = dict(trial=t, enc=enc, discards=ev['discards'], escapes=ev['escapes'])
        for dec in ('independent', 'pair'):
            r = cipher.decrypt(c, src, coin=dec, q=0.8)
            row['rec_' + dec] = None if r['p'] is None else round(float((r['p'] == p).mean()), 3)
            m = warmth.meter_key(c, k, pair=(dec == 'pair')); row['w1_' + dec] = dict(f=round(m['f'], 2), llr=round(m['llr'], 1))
        kr = rng.integers(0, 29, 2000)   # wrong key: W1 null
        for dec in ('independent', 'pair'):
            m = warmth.meter_key(c, kr, pair=(dec == 'pair')); row['w1null_' + dec] = round(m['llr'], 1)
        out.append(row); print(row, flush=True)
json.dump(out, open('result.json', 'w'), indent=1)
