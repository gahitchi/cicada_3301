"""T225 (own assumption): LP2 is keyed by its own printed runes from elsewhere in the book: one part of LP2 is the running key of
another part (k = a*c' + b, any a, b, sign; forward or reversed; any offset; skip rule). A ciphertext key is uniform, so the IoC
argument against running keys does not apply, and the key is literally "inside the book". Halves are used so a stretch is never
its own key. Kernel: T202 sw4 (all shifts per pass, 28 multipliers x vig/beau)."""
import sys, json, os, zlib, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture/tests/T202'); sys.path.insert(0, '/mnt/project-files/lab-architecture')
from multiprocessing import Pool
import t202lib as X
from bench import data, lm, cipher, controls
L2 = data.lp2(); C = L2.c.astype(np.int64); n = len(C); h = n // 2; OUT = '/mnt/project-files/lab-architecture/tests/T225/jobs/'
CFG = {'A_key_fwd': (slice(h, n), C[:h]), 'A_key_rev': (slice(h, n), C[:h][::-1]), 'B_key_fwd': (slice(0, h), C[h:]), 'B_key_rev': (slice(0, h), C[h:][::-1])}
def job(spec):
    kind, cfg, k = spec; fn = OUT + f'{kind}_{cfg}_{k}.json'
    if os.path.exists(fn): return json.load(open(fn))
    rng = np.random.default_rng(zlib.crc32(fn.encode())); tsl, K = CFG[cfg]; tgt = C[tsl]
    if kind == 'null':
        tgt, _, _ = cipher.encrypt(lm.heldout_text(len(tgt), rng), cipher.KeySource(keys=rng.integers(0, 29, 2 * len(tgt))), rng=rng)
    elif kind == 'control':
        a = int(rng.integers(1, 29)); b = int(rng.integers(0, 29)); off = int(rng.integers(0, len(K) - 600)); at = int(rng.integers(10, len(tgt) - 300))
        sg = ('vig', 'beau', 'varb')[k % 3]
        tgt, _, _ = controls.plant(cipher.KeySource(keys=(a * K[off:off + 600] + b) % 29), at, n=150, rng=rng, sign=sg, ct=tgt)
    r = X.best_affine4(tgt, K); r.update(kind=kind, cfg=cfg, k=k)
    if kind == 'control': r.update(off=off, at=at, a_plant=a)
    json.dump(r, open(fn, 'w')); print(kind, cfg, k, round(r['score'], 1), r['end'], r['a'], r['sign'], flush=True); return r
if __name__ == '__main__':
    specs = [('real', c, 0) for c in CFG] + [('null', c, k) for c in ('A_key_fwd', 'B_key_fwd') for k in range(12)] + [('control', c, k) for k, c in enumerate(CFG)]
    with Pool(4) as p: R = p.map(job, specs, chunksize=1)
    nv = np.array([r['score'] for r in R if r['kind'] == 'null']); beta = nv.std() * np.sqrt(6) / np.pi; mu = nv.mean() - 0.5772 * beta
    real = [r for r in R if r['kind'] == 'real']; top = max(real, key=lambda r: r['score'])
    bo = (mu - beta * np.log(-np.log(np.random.default_rng(5).random((20000, 4))))).max(1)
    ctrl = [r for r in R if r['kind'] == 'control']
    res = dict(real=[(r['cfg'], round(r['score'], 1)) for r in real], null_mean=nv.mean(), null_max=nv.max(), P=float(np.mean(bo >= top['score'])),
               controls=[(r['cfg'], round(r['score'], 1), r['end'], r['at'], bool(r['score'] > nv.max() and r['at'] <= r['end'][0] <= r['at'] + 160)) for r in ctrl])
    json.dump(res, open('/mnt/project-files/lab-architecture/tests/T225/result.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
