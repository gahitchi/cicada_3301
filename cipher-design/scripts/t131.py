"""T131 (thread "How would an expert design the cipher", 2026-09-30): layered ciphers keyed from the book.
(a) INNER: a periodic Vigenere keyword layer (solved-LP keys and book key words) added before the collision check, on top of a keystream.
(b) OUTER: a keyword-mixed rune alphabet applied to the finished ciphertext (after the collision check; the only outer layer that keeps the doublet
    fingerprint is a fixed one-to-one substitution).
Keystreams: the 11 T130 crypto streams, CPython 3 random seeded with the key, and the prime and totient streams of part one.
Usage: python3 t131.py controls | run [nproc]"""
import sys, os, json, ctypes, random, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cdz
B = cdz.B; F = B.F; lib = cdz.lib
OUT = cdz.OUT + '/t131'; os.makedirs(OUT, exist_ok=True)
lib.keycall_ext.restype = ctypes.c_int
KW = ['DIVINITY', 'FIRFUMFERENFE', 'CIRCUMFERENCE', 'CICADA', 'LIBERPRIMUS', 'INSTAREMERGENCE', 'KOAN', 'INTUS', 'KNOWTHIS', 'GEMATRIAPRIMUS',
      'SELFRELIANCE', 'THETOTIENTFUNCTIONISSACRED', 'ALLTHINGSSHOULDBEENCRYPTED', 'FINDTHEDIVINITYWITHINANDEMERGE', 'LIBERPRIMUSISTHEWAY']
KWR = {w: F.runes_of(w) for w in KW}
def alphabet(w):
    a = list(dict.fromkeys(KWR[w])); return a + [x for x in range(29) if x not in a]
ALPHAS = [(w, d) for w in KW for d in ('enc', 'dec')]          # c' = A[c] ('enc') or c' = A^-1[c] ('dec')
def outer_inverse(ct, w, d):
    A = np.array(alphabet(w)); inv = np.argsort(A)
    return (inv[ct] if d == 'enc' else A[ct]).astype(np.int8)       # undo the outer layer
def stream_keys():
    d = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))
    ks = [k for k, v in d['strings'].items() if v in ('lp:keyword', 'lp:title', 'lp-runes:keyword', 'lp-runes:title', 'msg-name')]
    return list(dict.fromkeys(ks + ['29', '761', '1033', '1729', '3301', '1595277641', '845145127']))
NUMS = [29, 761, 1033, 1729, 3301, 1595277641, 845145127]
# ---- extra streams: CPython 3 random (string or int seed), primes, totients ----
PY3 = [(m, 0, cm) for m in (0, 1, 2) for cm in (0, 1, 2, 3)]
def _primes(n):
    s = np.ones(200000, bool); s[:2] = False
    for i in range(2, 448):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0][:n].astype(np.uint64)
PR = _primes(1400); TOT = PR - 1
def sweep_all(key, starts_off):
    """starts_off: list of (start, off-array or None). Runs T130 streams + py3 (+ primes/totient once per config, key None)."""
    best, bio, hits = -9.0, 0.0, []
    for st, off in starts_off:
        if off is not None: lib.set_off(off.ctypes.data_as(ctypes.c_void_p), len(off))
        S = np.array([st], np.int32)
        if key is None:
            for nm, W in (('primes', PR), ('totient', TOT)):
                b, i, h = _sweep(W, [(10, 7, 0)], S); best, bio = max(best, b), max(bio, i); hits += [dict(x, stream=nm) for x in h]
            continue
        b, i, ns, h = cdz.sweep_key(key.encode(), S); best, bio = max(best, b), max(bio, i); hits += h
        seeds = [('str', key)] + ([int(key)] if key.isdigit() else [])
        for sd in seeds:
            W = B.raw('py3', B.init_words('py3', sd), 1400)
            b, i, h = _sweep(W, PY3, S); best, bio = max(best, b), max(bio, i); hits += [dict(x, stream='py3:%s' % (sd if isinstance(sd, int) else 'str')) for x in h]
    return best, bio, hits
def _sweep(W, progs, S):
    W = np.ascontiguousarray(W, dtype=np.uint64); maps = np.array([p[0] for p in progs], np.int32); cfs = np.array([p[1] for p in progs], np.int32)
    cms = np.array([p[2] for p in progs], np.int32); H = np.zeros(5 * 64, np.float32); b = ctypes.c_float(-9); bi = ctypes.c_float(0); ns = ctypes.c_long(0)
    nh = lib.sweep_stream(W.ctypes.data_as(ctypes.c_void_p), len(W), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                          cms.ctypes.data_as(ctypes.c_void_p), len(progs), S.ctypes.data_as(ctypes.c_void_p), len(S), cdz.NRUN, ctypes.c_float(cdz.A40),
                          cdz.P40, cdz.P100, ctypes.c_float(cdz.THR), ctypes.c_float(cdz.ITHR), H.ctypes.data_as(ctypes.c_void_p), 64,
                          ctypes.byref(b), ctypes.byref(bi), ctypes.byref(ns))
    return b.value, bi.value, [dict(score=float(h[0]), ioc=float(h[1]), start=int(S[int(h[2])]), sign=int(h[3]), prog=progs[int(h[4])]) for h in H[:5 * nh].reshape(-1, 5)]
def inner_off(w, sgn, st, phase_mode):
    k = KWR[w]; L = len(k); off = np.zeros(B.N, np.int8)
    idx = np.arange(B.N)
    ph = (idx - st) % L if phase_mode == 'restart' else idx % L
    off[:] = (sgn * np.array(k)[ph]) % 29
    return off
# ---- configurations ----
def configs():
    out = []
    for w in KW:
        for sgn in (1, -1):
            for pm in ('restart', 'global'): out.append(('inner', w, sgn, pm))
    for w, d in ALPHAS: out.append(('outer', w, d, None))
    return out
def run_config(cfg, key, ct=None):
    kind = cfg[0]; base = B.REAL if ct is None else ct
    if kind == 'inner':
        _, w, sgn, pm = cfg; cdz.setup(base)
        so = [(int(st), inner_off(w, sgn, int(st), pm)) for st in B.STARTS] if pm == 'restart' else [(int(st), None) for st in B.STARTS]
        if pm == 'global': off = inner_off(w, sgn, 0, 'global'); lib.set_off(off.ctypes.data_as(ctypes.c_void_p), len(off))
        r = sweep_all(key, so)
    else:
        _, w, d, _ = cfg; cdz.setup(outer_inverse(np.asarray(base), w, d)); z = np.zeros(B.N, np.int8); lib.set_off(z.ctypes.data_as(ctypes.c_void_p), len(z))
        r = sweep_all(key, [(int(st), None) for st in B.STARTS])
    z = np.zeros(B.N, np.int8); lib.set_off(z.ctypes.data_as(ctypes.c_void_p), len(z))
    return r
# ---- planting (python encoder, same program semantics as bsp.c encrypt, with the inner offset) ----
def keycall(m, W, pos):
    o = ctypes.c_int(); p = lib.keycall_ext(m, W.ctypes.data_as(ctypes.c_void_p), pos, ctypes.byref(o)); assert p > 0; return p, o.value
def coin(cf, W, pos):
    if cf == 8: return (int(W[pos]) & 255) / 256.0, pos + 1
    return (int(W[pos]) & 0xffffffff) / 4294967296.0, pos + 1
def enc(mode, p, k): return (p + k) % 29 if mode == 0 else ((p - k) % 29 if mode == 1 else (k - p) % 29)
def plant_encrypt(W, prog, mode, pl, off, rng, q=0.8):
    m, cf, cm = prog; lib.set_keylimit(len(W)); pos, prev, c = 0, -1, []
    for i, p in enumerate(pl):
        pos, k = keycall(m, W, pos); cc = (enc(mode, p, k) + off[i]) % 29
        while True:
            if cm == 3: u, pos = coin(cf, W, pos); red = u < q and cc == prev
            elif cc != prev: red = False
            elif cm == 0: red = rng.random() < q
            else: u, pos = coin(cf, W, pos); red = u < q
            if not red: break
            pos, k = keycall(m, W, pos); cc = (enc(mode, p, k) + off[i]) % 29
        c.append(cc); prev = cc
    lib.set_keylimit(6000); return np.array(c, np.int8)
def _control(job):
    j, cfg, key, sn, prog, mode, st, kind, sd = job; rng = random.Random(sd)
    pl = cdz.transform(B.plain_aligned(st, cdz.NRUN, rng, digraph=bool(j % 2)), st, kind, rng)
    u, m, cf, cm = prog; W = np.ascontiguousarray(cdz.units(cdz.STREAMS[sn](key.encode()), u))
    if cfg[0] == 'inner':
        off = inner_off(cfg[1], cfg[2], st, cfg[3])[st:st + cdz.NRUN]; c = plant_encrypt(W, (m, cf, cm), mode, pl, off, rng)
        ct = B.REAL.copy(); ct[st:st + cdz.NRUN] = c
    else:
        c = plant_encrypt(W, (m, cf, cm), mode, pl, np.zeros(cdz.NRUN, int), rng); ct0 = B.REAL.copy(); ct0[st:st + cdz.NRUN] = c
        A = np.array(alphabet(cfg[1])); ct = (A[ct0] if cfg[2] == 'enc' else np.argsort(A)[ct0]).astype(np.int8)
    best, bio, hits = run_config(cfg, key, ct)
    top = max(hits, key=lambda h: (h['score'] if h['score'] > 0 else -9) + 10 * (h['ioc'] >= cdz.ITHR)) if hits else None
    ok = bool(top and top.get('stream') == sn and tuple(top['prog'])[1:] == (m, cf, cm) and top['start'] == st)
    return dict(j=j, cfg=cfg, key=key, stream=sn, prog=prog, mode=mode, start=st, kind=kind, best=best, bestioc=bio, top=top, ok=ok)
def controls(nproc=4):
    rng = random.Random(131); ks = stream_keys(); cf = configs(); jobs = []
    for j, kind in enumerate(['plain', 'ana', 'sub', 'sub+ana'] * 3):
        cfg = rng.choice([c for c in cf if c[0] == ('inner' if j % 2 == 0 else 'outer')])
        jobs.append((j, cfg, rng.choice(ks), rng.choice(cdz.SNAMES), rng.choice(cdz.PROGS), rng.randrange(3), int(rng.choice(B.STARTS)), kind, rng.randrange(10**9)))
    with Pool(nproc) as p: res = p.map(_control, jobs)
    json.dump(res, open(OUT + '/controls.json', 'w'), indent=1, default=str)
    print('controls %d/%d' % (sum(r['ok'] for r in res), len(res)))
    for r in res: print(r['ok'], r['kind'], r['cfg'], r['stream'], r['prog'], r['mode'], r['start'], 'top', r['top'])
def _job(args):
    ci, cfg = args; f = OUT + '/cfg_%03d.json' % ci
    if os.path.exists(f): return json.load(open(f))
    t = time.time(); b, bi, hits = -9, 0, []; bk = None
    for key in [None] + stream_keys():
        x, xi, h = run_config(cfg, key)
        if x > b: b, bk = x, key
        bi = max(bi, xi); hits += [dict(hh, key=key) for hh in h]
    r = dict(cfg=cfg, best=b, best_key=bk, bestioc=bi, hits=hits, sec=time.time() - t)
    json.dump(r, open(f, 'w'), default=str); return r
def run(nproc=4):
    cf = configs()
    with Pool(nproc) as p:
        for i, r in enumerate(p.imap_unordered(_job, list(enumerate(cf)))):
            print('%d/%d %s best %.3f (%s) ioc %.3f hits %d %.0fs' % (i + 1, len(cf), r['cfg'], r['best'], str(r['best_key'])[:30], r['bestioc'], len(r['hits']), r['sec']), flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'controls': controls()
    elif sys.argv[1] == 'run': run()
    elif sys.argv[1] == 'time':
        t = time.time(); r = run_config(configs()[0], 'DIVINITY'); print('inner restart %.2fs' % (time.time() - t), r[:2])
        t = time.time(); r = run_config(configs()[-1], 'DIVINITY'); print('outer %.2fs' % (time.time() - t), r[:2])
