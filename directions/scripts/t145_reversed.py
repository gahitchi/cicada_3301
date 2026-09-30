"""T145 (thread "Where to move next", 2026-10-01): reversed encryption direction for T92 (prime/totient streams, English beam), T131 (layered
book keywords x T130 streams) and T112 (prime streams, language-free stage 1). See ../PREREG_T145_reversed_direction.md.
The engines are used unchanged; only the ciphertext (reversed), the start list (rune 0 + unit ends), the oracle rows and the direction of the
English models change.  Usage: python3 t145_reversed.py controls92 | real92 | controls131 | real131 | controls112 | real112"""
import sys, os, json, random, time, re, ctypes
import numpy as np
from multiprocessing import Pool
OUT = '/mnt/project-files/directions/t145'; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F
N = F.N
REV = F.REAL[::-1].copy()
WORD_REV = F.WORD[::-1].copy()
def unit_starts():
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]
    s |= {i for i in range(N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s)
ST_R = sorted({0} | {N - s for s in unit_starts() if s > 0})          # rune 0 of REV + every unit end
def log(name, *a):
    msg = ' '.join(str(x) for x in a); print(msg, flush=True)
    open(OUT + '/%s.log' % name, 'a').write(msg + '\n')

# ======================= T92 reversed =======================
def _t92():
    sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts'); import t92 as T, gen
    def rtrain(digraph):
        seq = []
        for f in ('pp.txt', '2701.txt'):
            for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
                seq += F.runes_of(w) if digraph else T.letters_runes(w)
        s = np.array(seq[::-1]); M = np.full((29, 29, 29), 0.1); np.add.at(M, (s[:-2], s[1:-1], s[2:]), 1)
        return np.log(M / M.sum(axis=2, keepdims=True)).astype(np.float32)
    T.LM_BOOK = rtrain(True); T.LM_LET = rtrain(False)             # decoded text of a reversed-direction cipher is reversed English
    T.lib.set_lm(np.ascontiguousarray(T.LM_BOOK).ravel().ctypes.data_as(ctypes.c_void_p))
    return T, gen
def controls92():
    T, gen = _t92(); rng = random.Random(1452); st = [s for s in ST_R if s + 300 <= N and s > 0]; out = []; lpseq = gen._lprun()
    for n in range(3):
        s = rng.choice(st); Wn = [None, None, 'DIVINITY'][n]
        o = rng.randrange(1000 if Wn else 20000); d = rng.choice([1, -1]) if o > 400 else 1
        a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2]); ws = rng.choice([1, -1]) if Wn else 0; ph = rng.randrange(len(T.W[Wn])) if Wn else 0
        if n == 1: a0 = rng.randrange(len(lpseq) - 300); p = list(lpseq[a0:a0 + 300])[::-1]
        else: p = list(F.text_stream('holmes', 300, rng))[::-1]
        ct = REV.copy(); c = T.encrypt(p, int(ct[s - 1]), o, d, a, ws, ph, Wn, mode, gap, rng); ct[s:s + 300] = c
        truth = dict(start=s, W=Wn, o=o, dir=d, a=a, ws=ws, ph=ph, mode=mode, gap=gap)
        best, res = T.search(ct, [s], tag='c92-%d' % n)
        top = res[0]; ok = all(top[k] == v for k, v in truth.items()) and top['book'] > -3.0
        log('t92rev', 'CONTROL', n, 'truth', truth, '| top', {k: top[k] for k in truth}, 'book %.3f' % top['book'], 'PASS' if ok else 'FAIL')
        out.append(dict(truth=truth, top=top, passed=ok))
    json.dump(out, open(OUT + '/t92rev_controls.json', 'w'), indent=1); log('t92rev', 'controls %d/3' % sum(o['passed'] for o in out))
def real92():
    T, gen = _t92(); st = [s for s in ST_R if s + 60 <= N]; log('t92rev', 'real starts', len(st))
    best, res = T.search(REV.copy(), st, tag='real92')
    json.dump(dict(stage1_best=best, top=res[:200]), open(OUT + '/t92rev_real.json', 'w'), indent=1, default=str)
    log('t92rev', 'REAL stage1 best %.3f stage2 best book %.3f letter %.3f' % (best, res[0]['book'] if res else -9, max((r['letter'] for r in res), default=-9)))
    for r in res[:5]: log('t92rev', r)

# ======================= T112 reversed =======================
def _t112():
    sys.path.insert(0, '/mnt/project-files/assumption-audit/scripts'); import t112 as U
    return U
def zioc(r): return (r['ioc'] - 1) / np.sqrt(56 / (r['n'] * (r['n'] - 1))) if r['n'] > 1 else 0.0
def controls112():
    U = _t112(); rng = random.Random(1453); st = [s for s in ST_R if s + 300 <= N and s > 0]; out = []
    for n, kind in enumerate(['english', 'anagram', 'substitution', 'latin']):
        s = rng.choice(st); o = rng.randrange(20000); d = rng.choice([1, -1]) if o > 400 else 1
        a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2])
        p = U.plain_class(kind, 300, rng)[::-1].copy()
        ct = REV.copy(); c = U.encrypt(p, int(ct[s - 1]), lambda t: U.keyval('p', o, d, a, 0, 0, None, t), mode, gap, rng); ct[s:s + 300] = c
        truth = dict(start=s, stream='p', W=None, o=o, dir=d, a=a, ws=0, ph=0, mode=mode, gap=gap)
        U.W = {}                                   # prime stream alone (no word-key jobs), as registered
        best, res = U.search(ct, [s], tag='c112-' + kind, streams=('p',))
        byioc = sorted(res, key=lambda r: (-round(r['ioc'], 4), -r['uni'], -r['rev'])); top = byioc[0]
        cls = lambda m: 1 if m == 1 else 0
        same = all(top[k] == v for k, v in truth.items() if k not in ('a', 'mode')) and cls(top['mode']) == cls(truth['mode'])
        bar = zioc(top) >= 12 or top['uni'] >= 0.10 or top['rev'] >= -3.0 or top['fwd'] >= -3.0
        ok = same and bar
        log('t112rev', 'CONTROL', kind, 'truth', truth, '| top', {k: top[k] for k in truth}, 'z %.1f ioc %.2f uni %.2f rev %.2f fwd %.2f' % (zioc(top), top['ioc'], top['uni'], top['rev'], top['fwd']), 'PASS' if ok else 'FAIL')
        out.append(dict(kind=kind, truth=truth, top=top, passed=ok))
    json.dump(out, open(OUT + '/t112rev_controls.json', 'w'), indent=1, default=str); log('t112rev', 'controls %d/4' % sum(o['passed'] for o in out))
def real112():
    U = _t112(); U.W = {}; st = [s for s in ST_R if s + U.N1 <= N]; log('t112rev', 'real starts', len(st))
    best, res = U.search(REV.copy(), st, tag='real112', streams=('p',))
    for r in res: r['z'] = zioc(r)
    summ = {d: max(r[d] for r in res) for d in ('z', 'ioc', 'uni', 'rev', 'fwd')}
    long_ = [r for r in res if r['n'] >= 250]
    summ250 = {d: max((r[d] for r in long_), default=-9) for d in ('uni', 'rev', 'fwd')}
    json.dump(dict(stage1_best=best, best=summ, best_n250=summ250, top=sorted(res, key=lambda r: -r['z'])[:300]), open(OUT + '/t112rev_real.json', 'w'), indent=1, default=str)
    log('t112rev', 'REAL stage1 best IoC %.3f stage2 best' % best, summ, 'n>=250', summ250)
    for d in ('z', 'uni', 'rev', 'fwd'):
        r = max(res, key=lambda r: r[d]); log('t112rev', 'best by', d, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})

# ======================= T131 reversed =======================
def _t131():
    sys.path.insert(0, '/mnt/project-files/cipher-design/scripts'); import t131 as L, cdz as C
    B = C.B
    if getattr(C, '_rev', False): return L, C, B
    C._rev = True
    ORC_REV = np.zeros_like(B.ORC); ORC_REV[:N] = B.ORC[:N][::-1]
    orig_setup = C.setup
    def setup_rev(ct=None):
        orig_setup(REV if ct is None else ct)
        C.lib.set_orc(np.ascontiguousarray(ORC_REV).ctypes.data_as(ctypes.c_void_p), 0)
    C.setup = setup_rev
    B.STARTS = [s for s in ST_R if s < N - 100]                        # run_config iterates B.STARTS
    return L, C, B
def aligned_rev(B, st, n, rng, digraph=False):
    full = B.plain_aligned(0, N, rng, digraph)[::-1]
    return full[st:st + n].astype(np.int8)
def transform_rev(pl, st, kind, rng):
    pl = pl.copy(); W = WORD_REV[st:st + len(pl)]
    if 'sub' in kind: perm = list(range(29)); rng.shuffle(perm); pl = np.array([perm[x] for x in pl], np.int8)
    if 'ana' in kind:
        for w in np.unique(W):
            ix = np.nonzero(W == w)[0]; v = pl[ix].copy(); rng.shuffle(v); pl[ix] = v
    return pl
def _c131(job):
    L, C, B = _t131()
    j, cfg, key, sn, prog, mode, st, kind, sd = job; rng = random.Random(sd)
    pl = transform_rev(aligned_rev(B, st, C.NRUN, rng, digraph=bool(j % 2)), st, kind, rng)
    u, m, cf, cm = prog; W = np.ascontiguousarray(C.units(C.STREAMS[sn](key.encode()), u))
    if cfg[0] == 'inner':
        off = L.inner_off(cfg[1], cfg[2], st, cfg[3])[st:st + C.NRUN]; c = L.plant_encrypt(W, (m, cf, cm), mode, pl, off, rng)
        ct = REV.copy().astype(np.int8); ct[st:st + C.NRUN] = c
    else:
        c = L.plant_encrypt(W, (m, cf, cm), mode, pl, np.zeros(C.NRUN, int), rng); ct0 = REV.copy().astype(np.int8); ct0[st:st + C.NRUN] = c
        A = np.array(L.alphabet(cfg[1])); ct = (A[ct0] if cfg[2] == 'enc' else np.argsort(A)[ct0]).astype(np.int8)
    best, bio, hits = L.run_config(cfg, key, ct)
    top = max(hits, key=lambda h: (h['score'] if h['score'] > 0 else -9) + 10 * (h['ioc'] >= C.ITHR)) if hits else None
    ok = bool(top and top.get('stream') == sn and tuple(top['prog'])[1:] == (m, cf, cm) and top['start'] == st)
    return dict(j=j, cfg=cfg, key=key, stream=sn, prog=prog, mode=mode, start=st, kind=kind, best=best, bestioc=bio, top=top, ok=ok)
def controls131():
    L, C, B = _t131(); rng = random.Random(1451); ks = L.stream_keys(); cf = L.configs(); jobs = []
    st_ok = [s for s in B.STARTS if s > 0 and s + C.NRUN <= N]
    for j, (side, kind) in enumerate([('inner', 'plain'), ('inner', 'sub'), ('outer', 'ana'), ('outer', 'plain')]):
        cfg = rng.choice([c for c in cf if c[0] == side])
        jobs.append((j, cfg, rng.choice(ks), rng.choice(C.SNAMES), rng.choice(C.PROGS), rng.randrange(3), int(rng.choice(st_ok)), kind, rng.randrange(10**9)))
    with Pool(4) as p: res = p.map(_c131, jobs)
    json.dump(res, open(OUT + '/t131rev_controls.json', 'w'), indent=1, default=str)
    for r in res: log('t131rev', 'CONTROL', 'PASS' if r['ok'] else 'FAIL', r['kind'], r['cfg'], r['stream'], r['prog'], r['start'], 'best %.3f ioc %.3f' % (r['best'], r['bestioc']), 'top', r['top'])
    log('t131rev', 'controls %d/%d' % (sum(r['ok'] for r in res), len(res)))
def _j131(args):
    L, C, B = _t131(); ci, cfg = args; f = OUT + '/t131rev_cfg_%03d.json' % ci
    if os.path.exists(f): return json.load(open(f))
    t = time.time(); b, bi, hits = -9, 0, []; bk = None
    for key in [None] + L.stream_keys():
        x, xi, h = L.run_config(cfg, key, REV.astype(np.int8))
        if x > b: b, bk = x, key
        bi = max(bi, xi); hits += [dict(hh, key=key) for hh in h]
    r = dict(cfg=cfg, best=b, best_key=bk, bestioc=bi, hits=hits, sec=time.time() - t)
    json.dump(r, open(f, 'w'), default=str); return r
def real131():
    L, C, B = _t131(); cf = L.configs(); res = []
    with Pool(4) as p:
        for i, r in enumerate(p.imap_unordered(_j131, list(enumerate(cf)))):
            res.append(r); log('t131rev', '%d/%d %s best %.3f (%s) ioc %.3f hits %d %.0fs' % (i + 1, len(cf), r['cfg'], r['best'], str(r['best_key'])[:30], r['bestioc'], len(r['hits']), r['sec']))
    b = max(res, key=lambda r: r['best']); bi = max(res, key=lambda r: r['bestioc'])
    npass = sum(1 for r in res for h in r['hits'] if h['score'] > 0.0 or h['ioc'] >= 1.40)
    log('t131rev', 'REAL best %.3f (%s, %s) best IoC %.3f (%s) candidates over the bars %d' % (b['best'], b['cfg'], b['best_key'], bi['bestioc'], bi['cfg'], npass))
if __name__ == '__main__':
    globals()[sys.argv[1]]()
