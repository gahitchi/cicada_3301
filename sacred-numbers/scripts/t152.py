"""T152 sacred arithmetic streams / maps of the primes, rule-aware, language-free (see ../PREREG_T150-T151.md, T152).
usage: t152.py LIBDIR speed|controls|real|null [procs]"""
import sys, os, ctypes, json, random, re, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F, gen
RES = '/mnt/project-files/sacred-numbers/results/t152'; os.makedirs(RES, exist_ok=True)
lib = ctypes.CDLL(sys.argv[1] + '/libsgab.so'); lib.decode1.restype = ctypes.c_float; lib.scan.restype = ctypes.c_int
I8 = lambda a: np.ascontiguousarray(a, dtype=np.int8).ctypes.data_as(ctypes.c_void_p)
N1, N2, ABANDON, LEN = 150, 300, 1.10, 40000
def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]
PR = sieve(6_000_000).astype(np.int64)                     # 412,849 primes
p = PR[:LEN]
def phi_sigma(n):
    ph = np.arange(n + 1, dtype=np.int64); sg = np.zeros(n + 1, dtype=np.int64)
    for q in PR[PR <= n]: ph[q::q] -= ph[q::q] // q
    for d in range(1, n + 1): sg[d::d] += d
    return ph[1:], sg[1:]
PHI, SIG = phi_sigma(LEN)
STREAMS = {}
for m in range(2, 15): STREAMS['%d*p' % m] = (m * p) % 29
for e in (3, 5, 9, 11, 13, 15): STREAMS['p^%d' % e] = np.array([pow(int(x), e, 29) for x in p])
STREAMS['phi(n)'] = PHI % 29; STREAMS['sigma(n)'] = SIG % 29
STREAMS['sum p'] = np.cumsum(p) % 29; STREAMS['sum (p-1)'] = np.cumsum(p - 1) % 29
STREAMS['p_(p_n)'] = PR[p[p <= len(PR)] - 1][:LEN] % 29
STREAMS['p_n*p_n+1'] = (PR[:LEN] * PR[1:LEN + 1]) % 29
_cur = [None]
def set_stream(name):
    if _cur[0] != name: lib.set_p(I8(STREAMS[name]), len(STREAMS[name])); _cur[0] = name
def set_ct(ct): lib.set_ct(I8(ct), len(ct))
def ioc(v):
    v = np.asarray(v); n = len(v); c = np.bincount(v, minlength=29); return float((c * (c - 1)).sum() * 29 / (n * (n - 1)))
def iocz(v): n = len(v); return (ioc(v) - 1) / np.sqrt(56 / (n * (n - 1)))
def scan_job(args):
    ct, start, sname, olo, ohi, thr = args
    set_ct(ct); set_stream(sname); cap = 100000; hits = np.zeros(8 * cap, dtype=np.float32); best = ctypes.c_float()
    n = lib.scan(start, N1, olo, ohi, 0, 1, I8(np.zeros(1, np.int8)), ctypes.c_float(ABANDON), ctypes.c_float(thr), hits.ctypes.data_as(ctypes.c_void_p), cap, ctypes.byref(best))
    h = hits[:8 * n].reshape(-1, 8)
    return best.value, [(float(r[0]), start, sname, int(r[1]), int(r[2]), int(r[6]), int(r[7])) for r in h]
def decode_full(ct, cand, n=N2):
    s1, start, sname, o, d, mode, gap = cand
    set_ct(ct); set_stream(sname); out = np.full(400, -1, dtype=np.int8); nsk = ctypes.c_int()
    lib.decode1(start, n, o, d, 0, 0, 0, 1, I8(np.zeros(1, np.int8)), mode, gap, out.ctypes.data_as(ctypes.c_void_p), ctypes.byref(nsk))
    m = min(n, len(ct) - start); pl = out[:m].astype(int); pl = pl[:np.argmax(pl < 0)] if (pl < 0).any() else pl
    r = dict(stage1=s1, start=start, stream=sname, o=o, dir=d, mode=mode, gap=gap, skips=nsk.value, n=len(pl))
    r['ioc'] = ioc(pl) if len(pl) >= 100 else 0.0; r['z'] = iocz(pl) if len(pl) >= 100 else 0.0; r['pl'] = [int(x) for x in pl]
    return r
def starts():                                    # T112's starts (page, segment, red-heading starts) with a full 150-rune window
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]
    s |= {i for i in range(F.N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s if x + N1 <= F.N)
def search(ct, st, streams, thr=1.30, keep=2000, tag='', procs=4):
    jobs = [(ct, s, sn, lo, lo + 2500, thr) for s in st for sn in streams for lo in range(0, 20000, 2500)]
    allh = []; best = -9; t0 = time.time()
    with Pool(procs) as P:
        for k, (b, h) in enumerate(P.imap_unordered(scan_job, jobs, chunksize=4)):
            best = max(best, b); allh += h; allh.sort(key=lambda x: -x[0]); allh = allh[:keep]
            if k % 200 == 0: print(tag, k, '/', len(jobs), 'stage1 best %.3f' % best, round(time.time() - t0), 's', flush=True)
    res = [decode_full(ct, c) for c in allh]
    return best, sorted(res, key=lambda r: -r['z'])
def english(n, rng): return np.array(F.text_stream('holmes', n, rng))
def plain(kind, n, rng):
    e = english(n, rng)
    if kind == 'anagram':
        out = []; i = 0
        for L in F.WORDLENS:
            if i >= n: break
            w = list(e[i:i + L]); rng.shuffle(w); out += w; i += L
        return np.array(out[:n])
    if kind == 'substitution': sub = list(range(29)); rng.shuffle(sub); return np.array([sub[x] for x in e])
    if kind == 'latin':
        seq = []
        for l in open('/mnt/project-files/assumption-audit/corpus/la_proiel-ud-test.conllu', encoding='utf-8'):
            if l.startswith('# text = '):
                for w in re.findall(r"[^\W\d_]+", l[9:]): seq += F.runes_of(w)
        a = rng.randrange(len(seq) - n); return np.array(seq[a:a + n])
    return e
def encrypt(pl, prev, key, mode, gap, rng, q=0.8):
    out = []; t = 0; enc = lambda x, k: (x + k) % 29 if mode == 0 else ((x - k) % 29 if mode == 1 else (k - x) % 29)
    for x in pl:
        c = enc(x, key(t))
        if c == prev and rng.random() < q:
            while c == prev: t += gap; c = enc(x, key(t))
        out.append(c); prev = c; t += 1
    return out
if __name__ == '__main__':
    what = sys.argv[2]; procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4; names = list(STREAMS)
    if what == 'speed':
        set_ct(F.REAL); t = time.time(); b, h = scan_job((F.REAL, 946, '7*p', 0, 500, 1.3)); print('500 offsets', round(time.time() - t, 2), 's', b, len(h), len(names), 'streams')
        for k, v in STREAMS.items(): print(k, len(v), np.bincount(v, minlength=29).min(), np.bincount(v, minlength=29).max())
    if what == 'controls':
        rng = random.Random(152); st = starts(); out = []; ok_all = True
        for sname, kind in (('7*p', 'english'), ('p^5', 'anagram'), ('sum p', 'substitution'), ('phi(n)', 'latin')):
            s = rng.choice(st[1:-2]); o = rng.randrange(400, 19000); d = rng.choice([1, -1]); a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2])
            S = STREAMS[sname]; ct = F.REAL.copy()
            c = encrypt(plain(kind, 300, rng), int(ct[s - 1]), lambda t: (int(S[o + d * t]) + a) % 29, mode, gap, rng); ct[s:s + 300] = c
            best, res = search(ct, [s], [sname], tag='ctl ' + sname, procs=procs); top = res[0]
            same = top['o'] == o and top['dir'] == d and top['gap'] == gap and (top['mode'] == 1) == (mode == 1)
            ok = bool(same and top["z"] >= 12); ok_all &= ok
            print('CONTROL', sname, kind, dict(s=s, o=o, d=d, mode=mode, gap=gap), '| top', {k: top[k] for k in ('start', 'o', 'dir', 'mode', 'gap', 'z')}, 'PASS' if ok else 'FAIL', flush=True)
            out.append(dict(stream=sname, kind=kind, truth=dict(s=s, o=o, d=d, a=a, mode=mode, gap=gap), top={k: v for k, v in top.items() if k != 'pl'}, passed=ok))
        json.dump(out, open(RES + '/controls.json', 'w'), indent=1); print('ALL CONTROLS', 'PASS' if ok_all else 'FAIL')
    if what in ('real', 'null'):
        st = starts()
        if what == 'real': ct = F.REAL.copy()
        else:
            rng = random.Random(1521); ct = gen.make('F1 iid', F.plaintext(F.pool('holmes'), rng), rng, 0.8); st = st[::4]
        best, res = search(ct, st, names, tag=what, procs=procs)
        json.dump(dict(stage1_best=best, best_z=res[0]['z'], top=[{k: v for k, v in r.items() if k != 'pl'} for r in res[:300]], top_pl=res[0]['pl']), open(RES + '/%s.json' % what, 'w'), indent=1)
        print(what, 'stage1 best %.3f' % best, 'best', {k: v for k, v in res[0].items() if k != 'pl'}, flush=True)
