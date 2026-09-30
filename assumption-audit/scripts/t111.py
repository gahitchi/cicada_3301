"""T111 driver: python3 t111.py controls | null | real   (see ../PREREG_T110-T112.md)"""
import sys, os, json, random, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t111lib as T, fplib as F
RES = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/results/t111'; os.makedirs(RES, exist_ok=True)
EB = T.E_lang(T.eng_freq(True)); EL = T.E_lang(T.eng_freq(False)); EQ = T.E_eq(2.9)
NAMES = ['drift_book', 'drift_letter', 'drift_eq', 'exact_book', 'exact_eq']
def stats(c):
    zb, Lb = T.exact_lag(c, EB); ze, Le = T.exact_lag(c, EQ)
    return dict(drift_book=T.klr(c, EB), drift_letter=T.klr(c, EL), drift_eq=T.klr(c, EQ), exact_book=zb, exact_eq=ze, lag_book=Lb, lag_eq=Le)
def null_job(seed):
    rng = random.Random(seed); p = T.eng(rng); return stats(T.null(p, rng))
def plain(kind, rng):
    p = T.eng(rng)
    if kind == 'irrational': return T.irrational(p, rng)
    if kind == 'digits': return np.array([rng.randrange(10) for _ in range(F.N)])
    return p
SCEN = [('periodic', 761, 'adv', 'english'), ('periodic', 1033, 'adv', 'english'), ('periodic', 1729, 'adv', 'english'), ('periodic', 3301, 'adv', 'english'),
        ('periodic', 3301, 'adv2', 'english'), ('periodic', 1033, 'adv', 'irrational'), ('periodic', 3301, 'adv', 'digits'),
        ('page', 0, 'adv', 'english'), ('page', 0, 'adv', 'digits'), ('reuse1500', 0, 'adv', 'english'),
        ('locked', 3301, 'skipplain', 'english'), ('locked', 6000, 'null', 'english'), ('locked', 3301, 'skipplain', 'irrational'), ('lockedpage', 0, 'null', 'english')]
def ctl_job(args):
    (kind, P, rule, pk), rep = args; rng = random.Random(hash((kind, P, rule, pk, rep)) % 2**31); p = plain(pk, rng)
    if kind == 'periodic': c = T.periodic(p, rng, P, rule)
    elif kind == 'page': c = T.page_restart(p, rng, rule)
    elif kind == 'reuse1500': c, _ = T.reuse_once(p, rng, 1500, rule)
    elif kind == 'locked': c = T.run_locked(p, [rng.randrange(29) for _ in range(P)], rng, rule)
    elif kind == 'lockedpage':      # one seed restarted at every page start, locked rule
        K = [rng.randrange(29) for _ in range(400)]; c = np.zeros(F.N, int); ps = np.nonzero(F.starts('page'))[0].tolist() + [F.N]
        for a, b in zip(ps[:-1], ps[1:]): c[a:b] = T.run_locked(p[a:b], K, rng, rule)
    return '%s P=%d %s %s' % (kind, P, rule, pk), stats(c)
if __name__ == '__main__':
    what = sys.argv[1]; procs = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    if what == 'null':
        out = []; t0 = time.time()
        with Pool(procs) as P:
            for k, r in enumerate(P.imap_unordered(null_job, range(500))):
                out.append(r)
                if k % 50 == 0: print('null', k, round(time.time() - t0), flush=True)
        json.dump(out, open(RES + '/null.json', 'w'))
        for s in NAMES: v = np.array([r[s] for r in out]); print(s, 'mean %.2f sd %.2f max %.2f' % (v.mean(), v.std(), v.max()))
    if what == 'controls':
        jobs = [(s, rep) for s in SCEN for rep in range(5)]; res = {}
        with Pool(procs) as P:
            for name, r in P.imap_unordered(ctl_job, jobs): res.setdefault(name, []).append(r); print(name, {k: round(v, 2) for k, v in r.items()}, flush=True)
        json.dump(res, open(RES + '/controls.json', 'w'), indent=1)
    if what == 'real':
        r = stats(F.REAL); nul = json.load(open(RES + '/null.json'))
        out = {}
        for s in NAMES:
            v = np.array([x[s] for x in nul]); P = (1 + (v >= r[s]).sum()) / (1 + len(v))
            out[s] = dict(real=r[s], null_mean=float(v.mean()), null_max=float(v.max()), P=float(P)); print(s, out[s])
        out['lags'] = dict(book=r['lag_book'], eq=r['lag_eq'])
        out['PASS'] = any(out[s]['P'] < 0.002 for s in NAMES); print('PASS' if out['PASS'] else 'NULL', out['lags'])
        json.dump(out, open(RES + '/real.json', 'w'), indent=1)
