import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/lab-architecture'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T237'); sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T211')
from multiprocessing import Pool
from bench import data, lm, warmth
from fitem import fit_em
import t211lib
U = np.asarray(t211lib.U, float); C = data.lp2().c.astype(np.int64)[:729]
SHAPES = {'27x27': (27, 27), '9x81': (9, 81), '81x9': (81, 9)}
def orders(nr, nc):
    G = np.arange(nr * nc).reshape(nr, nc); bo_r = G.copy(); bo_r[1::2] = bo_r[1::2, ::-1]; bo_c = G.T.copy(); bo_c[1::2] = bo_c[1::2, ::-1]
    base = {'rows': G.ravel(), 'cols': G.T.ravel(), 'boustro_rows': bo_r.ravel(), 'boustro_cols': bo_c.ravel()}
    out = dict(base); out.update({k + '_rev': v[::-1] for k, v in base.items()}); return out
def synth(rng, order=None):
    p = np.array(lm.heldout_text(734, rng))[:729]
    if order is not None: q = np.empty(729, np.int64); q[order] = p; p = q        # plaintext written in `order`
    return p
def enc(rng, p, key):
    out = np.zeros(len(p), np.int64); last = -1
    for i in range(len(p)):
        y = int((p[i] + key[i]) % 29)
        while y == last and rng.random() < 0.8: y = int((y + rng.integers(1, 29)) % 29)
        out[i] = y; last = y
    return out
def job(spec):
    kind, shape, sign, seed = spec; rng = np.random.default_rng(seed); nr, nc = SHAPES[shape]; idx = np.arange(729); rows, cols = idx // nc, idx % nc
    O = orders(nr, nc)
    if kind == 'real': c = C
    elif kind == 'null': c = enc(rng, synth(rng), rng.integers(0, 29, 729))
    else: c = enc(rng, synth(rng, O['cols']), (rng.integers(0, 29, nr)[rows] + rng.integers(0, 29, nc)[cols]) % 29)
    if sign == 'beau': c = (-c) % 29
    ll, p = fit_em(c, rows, cols, None, 'vig', rng, U, restarts=30)
    sc = {k: warmth.meter(p[o])['llr'] for k, o in O.items()}; best = max(sc, key=sc.get)
    return dict(kind=kind, shape=shape, sign=sign, seed=seed, llr=sc[best], reading=best, all=sc)
if __name__ == '__main__':
    specs = [('real', s, g, 0) for s in SHAPES for g in ('vig', 'beau')] + [('control', s, 'vig', 25300 + k) for s in SHAPES for k in range(3)] + [('null', s, 'vig', 25400 + k) for s in SHAPES for k in range(100)]
    with Pool(4) as pool: R = pool.map(job, specs, chunksize=4)
    summ = {}
    for s in SHAPES:
        nl = np.array([r['llr'] for r in R if r['kind'] == 'null' and r['shape'] == s])
        for g in ('vig', 'beau'):
            r = [x for x in R if x['kind'] == 'real' and x['shape'] == s and x['sign'] == g][0]
            summ[f'{s}_{g}'] = dict(real=r['llr'], reading=r['reading'], null_mean=float(nl.mean()), null_max=float(nl.max()), P=float(np.mean(nl >= r['llr'])))
        summ[f'{s}_controls'] = [dict(llr=x['llr'], reading=x['reading'], recovered=bool(x['llr'] > nl.max())) for x in R if x['kind'] == 'control' and x['shape'] == s]
    json.dump(dict(summary=summ, rows=R), open('/mnt/project-files/lab-architecture/tests/T253/result.json', 'w'), indent=1); print(json.dumps(summ, indent=1))
