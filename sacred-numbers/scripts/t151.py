"""T151 mirrored key, drift-aware (see ../PREREG_T150-T151.md).  python3 t151.py controls|null|real LIBDIR [procs]"""
import sys, os, json, random, re, ctypes, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F, gen
RES = '/mnt/project-files/sacred-numbers/results/t151'; os.makedirs(RES, exist_ok=True)
LIB = ctypes.CDLL(sys.argv[2] + '/libmr.so'); LIB.mlr.restype = ctypes.c_double
PAR = dict(Dmin=20, eps1=0.028, eps2=0.01, delta=1e-3, rho=1e-3)
def eng_freq(files=('pp.txt', '2701.txt')):          # as T111 eng_freq(digraph=True): book spelling, P&P + Moby-Dick
    cnt = np.zeros(29)
    for f in files:
        for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
            for x in F.runes_of(w): cnt[x] += 1
    return cnt / cnt.sum()
f = eng_freq()
ED = np.array([29 * sum(f[x] * f[(x - d) % 29] for x in range(29)) for d in range(29)])   # p - p' distribution
ES = np.array([29 * sum(f[x] * f[(d - x) % 29] for x in range(29)) for d in range(29)])   # p + p' distribution
def mlr(c, E, form, occ=False):
    c = np.ascontiguousarray(np.asarray(c) % 29, dtype=np.int8); E = np.ascontiguousarray(E, dtype=np.float64); n = len(c)
    o = np.zeros(2 * n - 1 - 2 * PAR['Dmin']) if occ else None
    v = LIB.mlr(c.ctypes.data_as(ctypes.c_void_p), n, PAR['Dmin'], E.ctypes.data_as(ctypes.c_void_p), form, ctypes.c_double(PAR['eps1']),
                ctypes.c_double(PAR['eps2']), ctypes.c_double(PAR['delta']), ctypes.c_double(PAR['rho']), o.ctypes.data_as(ctypes.c_void_p) if occ else None)
    return (v, o) if occ else v
def stats(c):
    r = {}
    for form, E in ((0, ED), (1, ES)):
        for a in range(29): r['%s%d' % ('d' if form == 0 else 's', a)] = mlr(c, np.roll(E, a), form)
    best = max(r, key=r.get); return dict(best=r[best], arg=best, all=r)
def eng(rng): return F.plaintext(F.pool('holmes'), rng)
def null_job(seed):
    rng = random.Random(10_000 + seed); p = eng(rng); c = gen.make('F1 iid', p, rng, 0.8); s = stats(c); s.pop('all'); return s
def lambda_null2(seed): return null_job(20_000 - 10_000 + seed + 10_000)
def mirror_key(rng, M, form, a):
    K = [rng.randrange(29) for _ in range(30000)]
    for j in range(M // 2):
        K[M - 1 - j] = (K[j] + a) % 29 if form == 'd' else (a - K[j]) % 29
    return K
def ctl_job(args):
    kind, rep = args; rng = random.Random(hash((kind, rep)) % 2**31); p = eng(rng)
    if kind == 'palin a0': c = gen.run(p, rng, 0.8, gen.seqkey(mirror_key(rng, 13400, 'd', 0)))
    elif kind == 'diff a7': c = gen.run(p, rng, 0.8, gen.seqkey(mirror_key(rng, 13400, 'd', 7)))
    elif kind == 'sum a11': c = gen.run(p, rng, 0.8, gen.seqkey(mirror_key(rng, 13400, 's', 11)))
    elif kind == 'page palin':
        Ks = [mirror_key(rng, int(np.sum(F.PAGE == pg) * 1.03), 'd', 0) for pg in range(F.PAGE.max() + 1)]
        def kf(st, i, pp, cc):
            v = Ks[F.PAGE[i]][st['t']]; st['t'] += 1; return v
        c = gen.run(p, rng, 0.8, kf, restart='page')
    elif kind == 'stretch1500':
        K = [rng.randrange(29) for _ in range(30000)]; a = rng.randrange(0, 4000); b = rng.randrange(a + 2000, 13000 - 1500)
        K[b:b + 1500] = K[a:a + 1500][::-1]; c = gen.run(p, rng, 0.8, gen.seqkey(K))
    s = stats(c); s.pop('all'); return kind, s
KINDS = ['palin a0', 'diff a7', 'sum a11', 'page palin', 'stretch1500']
if __name__ == '__main__':
    what = sys.argv[1]; procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4; t0 = time.time()
    if what == 'controls':
        res = {}
        with Pool(procs) as P:
            for k, s in P.imap_unordered(ctl_job, [(k, r) for k in KINDS for r in range(3)]):
                res.setdefault(k, []).append(s); print(k, s, round(time.time() - t0), flush=True)
        json.dump(res, open(RES + '/controls.json', 'w'), indent=1)
    if what == 'null':
        out = []
        with Pool(procs) as P:
            for k, s in enumerate(P.imap_unordered(null_job, range(int(sys.argv[4]) if len(sys.argv) > 4 else 200))):
                out.append(s)
                if k % 20 == 0: print('null', k, s, round(time.time() - t0), flush=True)
        json.dump(out, open(RES + '/null.json', 'w'))
        v = np.array([x['best'] for x in out]); print('null mean %.2f sd %.2f max %.2f' % (v.mean(), v.std(), v.max()))
    if what == 'null2':                       # Amendment 5: 300 more nulls, seeds 20,000+
        out = []
        with Pool(procs) as P:
            a0, a1 = int(sys.argv[4]), int(sys.argv[5])
            for k, s in enumerate(P.imap_unordered(lambda_null2, range(a0, a1))):
                out.append(s)
                if k % 20 == 0: print('null2', k, s, round(time.time() - t0), flush=True)
                json.dump(out, open(RES + '/null2_%d_%d.json' % (a0, a1), 'w'))
        v = np.array([x['best'] for x in out]); print('null2 mean %.2f sd %.2f max %.2f' % (v.mean(), v.std(), v.max()))
    if what == 'real':
        s = stats(F.REAL); nul = json.load(open(RES + '/null.json')); v = np.array([x['best'] for x in nul])
        P = (1 + (v >= s['best']).sum()) / (1 + len(v))
        ctl = json.load(open(RES + '/controls.json')); cmin = min(x['best'] for L in ctl.values() for x in L)
        out = dict(real=s['best'], arg=s['arg'], P=float(P), null_mean=float(v.mean()), null_max=float(v.max()), controls_min=cmin,
                   PASS=bool(P < 0.01 and s['best'] > v.max()), all=s['all'])
        print({k: v for k, v in out.items() if k != 'all'}); json.dump(out, open(RES + '/real.json', 'w'), indent=1)

# ---------- T151b: mirror inside each page / segment (Amendment 1) ----------
def unit_stats(c, unit):
    st = list(np.nonzero(F.starts(unit))[0]) + [F.N]; old = dict(PAR); PAR.update(Dmin=2, rho=0.05); r = {}
    try:
        for form, E in ((0, ED), (1, ES)):
            for a in range(29):
                Ea = np.roll(E, a); r['%s%d' % ('d' if form == 0 else 's', a)] = sum(mlr(c[x:y], Ea, form) for x, y in zip(st[:-1], st[1:]) if y - x > 8)
    finally: PAR.clear(); PAR.update(old)
    b = max(r, key=r.get); return dict(best=r[b], arg=b)
LIB2 = ctypes.CDLL(sys.argv[2] + '/libmr2.so'); LIB2.mlr2.restype = ctypes.c_double
def mlr2(c, E, form, W=12):
    c = np.ascontiguousarray(np.asarray(c) % 29, dtype=np.int8); E = np.ascontiguousarray(E, dtype=np.float64); n = len(c)
    return LIB2.mlr2(c.ctypes.data_as(ctypes.c_void_p), n, 2, n - 1 - W, n - 1 + W, E.ctypes.data_as(ctypes.c_void_p), form,
                     ctypes.c_double(PAR['eps1']), ctypes.c_double(PAR['eps2']), ctypes.c_double(1e-3))
def unit_stats_c(c, unit):
    st = list(np.nonzero(F.starts(unit))[0]) + [F.N]; r = {}
    for form, E in ((0, ED), (1, ES)):
        for a in range(29):
            Ea = np.roll(E, a); r['%s%d' % ('d' if form == 0 else 's', a)] = sum(mlr2(c[x:y], Ea, form) for x, y in zip(st[:-1], st[1:]) if y - x > 8)
    b = max(r, key=r.get); return dict(best=r[b], arg=b, d0=r['d0'])
def b_stats(c): return dict(page=unit_stats_c(c, 'page'), segment=unit_stats_c(c, 'segment'))   # Amendment 2: T151c
def unit_palin_key(unit, rng, form='d', a=0):
    u = {'page': F.PAGE, 'segment': F.SEG}[unit]
    Ks = [mirror_key(rng, int(np.sum(u == g) * 1.03) + 1, form, a) for g in range(u.max() + 1)]
    def kf(st, i, pp, cc):
        v = Ks[u[i]][st['t']]; st['t'] += 1; return v
    return kf
def b_ctl_job(args):
    kind, rep = args; rng = random.Random(hash(('b', kind, rep)) % 2**31); p = eng(rng)
    unit, form, a, q = {'page palin': ('page', 'd', 0, 0.8), 'segment palin': ('segment', 'd', 0, 0.8), 'page sum a11': ('page', 's', 11, 0.8),
                        'page palin q0': ('page', 'd', 0, 0.0)}[kind]
    return kind, b_stats(gen.run(p, rng, q, unit_palin_key(unit, rng, form, a), restart=unit))
def b_null_job(seed):
    rng = random.Random(50_000 + seed); p = eng(rng); return b_stats(gen.make('F1 iid', p, rng, 0.8))
if __name__ == '__main__' and sys.argv[1].startswith('b_'):
    what = sys.argv[1]; procs = int(sys.argv[3]); t0 = time.time()
    if what == 'b_controls':
        res = {}
        with Pool(procs) as P:
            for k, s in P.imap_unordered(b_ctl_job, [(k, r) for k in ['page palin', 'segment palin', 'page sum a11', 'page palin q0'] for r in range(3)]):
                res.setdefault(k, []).append(s); print(k, s, round(time.time() - t0), flush=True)
        json.dump(res, open(RES + '/b_controls.json', 'w'), indent=1)
    if what == 'b_null':
        out = []
        with Pool(procs) as P:
            for k, s in enumerate(P.imap_unordered(b_null_job, range(500))):
                out.append(s)
                if k % 50 == 0: print('null', k, s, round(time.time() - t0), flush=True)
        json.dump(out, open(RES + '/b_null.json', 'w'))
        for u in ('page', 'segment'): v = np.array([x[u]['best'] for x in out]); print(u, 'null mean %.2f sd %.2f max %.2f' % (v.mean(), v.std(), v.max()))
    if what == 'b_real':
        s = b_stats(F.REAL); nul = json.load(open(RES + '/b_null.json')); out = {}
        for u in ('page', 'segment'):
            v = np.array([x[u]['best'] for x in nul]); P = (1 + (v >= s[u]['best']).sum()) / (1 + len(v))
            out[u] = dict(real=s[u]['best'], arg=s[u]['arg'], P=float(P), null_mean=float(v.mean()), null_max=float(v.max()))
        out['PASS'] = any(out[u]['P'] < 0.005 and out[u]['real'] > out[u]['null_max'] for u in ('page', 'segment'))
        print(out); json.dump(out, open(RES + '/b_real.json', 'w'), indent=1)
