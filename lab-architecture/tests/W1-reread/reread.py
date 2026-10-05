"""Re-read the best alignments of recent pad tests (T226, T233, T235) through the W1 drift-tolerant warmth meter (bench/warmth.py).
For each: 200 runes ending at the alignment end, key draws a*K+b from 220 before the key end; beau handled by negating c and key.
Baseline: the same windows with 20 random keys."""
import sys, json, numpy as np; sys.argv = ['x']
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202')
from bench import data, warmth
import t202lib as X
exec(open('/mnt/project-files/lab-architecture/tests/T226/test.py').read().split("def reduce")[0].split("def armor_blocks")[0])
exec("def reduce" + open('/mnt/project-files/lab-architecture/tests/T226/test.py').read().split("def reduce")[1].split("RED = ")[0])
C = data.lp2().c.astype(np.int64); W = 200
S = '/tmp/claude-0/-home-claude/8fed55f4-3109-5b55-9d54-769a168a427f/scratchpad/official/'
def by(p): return open(p, 'rb').read()
CANDS = []
T226P = None
def read(name, K, a, b, sign, ei, ej):
    k = (a * K.astype(np.int64) + b) % 29; i0 = max(0, ei - W + 1); j0 = max(0, ej - (ei - i0) - 30)
    c = C[i0:ei + 1]; kk = k[j0:j0 + W + 700]
    if sign == 'beau': c, kk = (-c) % 29, (-kk) % 29
    m = warmth.meter_key(c, kk, max_off=600)
    rng = np.random.default_rng(1); base = [warmth.meter_key(c, rng.integers(0, 29, W + 700), max_off=600) for _ in range(20)]
    return dict(name=name, f=round(m['f'], 4), longest=m['longest'], llr=round(m['llr'], 2), base_f_max=round(max(x['f'] for x in base), 4),
                base_llr_mean=round(float(np.mean([x['llr'] for x in base])), 2), base_llr_max=round(max(x['llr'] for x in base), 2))
if __name__ == '__main__':
    out = []
    sexa = reduce(by(S + 'scream314/assets/2014/stage11/ky2khlqdf7qdznac.onion/sexagesimal.bin'), 'rej232')[::-1]
    out.append(read('T233 sexagesimal rej232 rev', sexa, 1, 20, 'beau', 3055, 215))
    on2 = reduce(by(S + 'neuroretransmit/2014/003-second-onion/01.bin'), 'low5')[::-1]
    out.append(read('T233 onion2 01.bin low5 rev', on2, 28, 16, 'beau', 7497, 71228))
    import re
    exec(open('/mnt/project-files/lab-architecture/tests/T235/test.py').read().split("def srcs")[0].split("OUT = ")[1].split("\n", 1)[1])
    from bench import gp
    def runes(t): return np.array([int(x) for w in re.findall(r"[A-Za-z]+", t) for x in gp.letters(w.upper())], np.int64)
    KEY = np.concatenate([runes(t) for _, t in Q])[::-1]
    out.append(read('T235 questions reversed', KEY, 25, 21, 'vig', 12897, 491))
    og6 = reduce(open('/mnt/project-files/external/primary/iddqd/lp_outguessed/06.txt', 'rb').read(), 'rej232')[::-1]; r = X.best_affine4(C, og6, a_list=(1, 28))
    out.append(read('T226 outguess_06 rej232 rev', og6, r['a'], r['b'], r['sign'], r['end'][0], r['end'][1]))
    # control: plant 120 runes of English under a random key at 5000 and read with the right key
    from bench import lm
    rng = np.random.default_rng(9); p = np.array(lm.heldout_text(120, rng)); kr = rng.integers(0, 29, 2000); Cs = C.copy()
    Cs[5000:5120] = (p + kr[1000:1120]) % 29; C = Cs
    out.append(dict(read('CONTROL planted 120 runes, right key', kr, 1, 0, 'vig', 5119, 1119), note='rigid plant, no skips'))
    json.dump(out, open('/mnt/project-files/lab-architecture/tests/W1-reread/result.json', 'w'), indent=1); [print(o) for o in out]
