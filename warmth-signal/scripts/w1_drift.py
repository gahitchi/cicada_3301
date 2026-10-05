"""Check the drift-tolerant meter: the right key decoded without knowing the skip rule should now read hot; a seed off by one stays cold."""
import json, numpy as np
from w1_meter import meter_key, M
from bench import lm, cipher
rng = np.random.default_rng(244); N = 12956; out = []
for rep in range(3):
    p = lm.heldout_text(N, rng); seed = 1000 + rep
    u = np.random.default_rng(seed).random(2 * N); src = cipher.KeySource(draws=u)
    c, used, ev = cipher.encrypt(p, src, coin='independent', q=0.8, rng=np.random.default_rng(rep))
    for name, k in (('right key stream', src.k), ('seed off by one', np.floor(np.random.default_rng(seed + 1).random(2 * N) * M)),
                    ('right key, first 60% only then random', np.r_[src.k[:int(0.6 * used)], rng.integers(0, M, 2 * N)]),
                    ('random key', rng.integers(0, M, 2 * N))):
        m = meter_key(c, k)
        out.append(dict(rep=rep, case=name, discards=ev['discards'], **m))
        print(rep, '%-40s f %.3f longest %5d LLR %9.1f final offset %d (true discards %d)' % (name, m['f'], m['longest'], m['llr'], m['final_offset'], ev['discards']), flush=True)
json.dump(out, open('../results/w1_drift.json', 'w'), indent=1)
