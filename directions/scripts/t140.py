"""T140 (thread "Where to move next", 2026-09-30): the pages 49-51 payload as key, and the reverse reading direction for T120/T130.
See ../PREREG_T140_payload_and_reverse_direction.md. Reuses T120 (bsplib/libbsp) and T130 (cdz/libcdz) unchanged; only the ciphertext,
the oracle row order and the start list change for the reversed runs.
Usage: python3 t140.py controls | payload | t120rev | t130rev"""
import sys, os, json, time, random, hashlib, ctypes
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts'); sys.path.insert(0, '/mnt/project-files/cipher-design/scripts')
os.chdir('/mnt/project-files/book-seeded-prng/scripts')                   # run.py reads ../results/seeds.json
import bsplib as B
import run as R
import cdz as C
OUT = '/mnt/project-files/directions/results'; os.makedirs(OUT, exist_ok=True)
N = B.N; F = B.F
REV = B.REAL[::-1].copy()
ORC_REV = np.zeros_like(B.ORC); ORC_REV[:N] = B.ORC[:N][::-1]
WORD_REV = F.WORD[::-1].copy()
def _all_unit_starts():
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]
    s |= {i for i in range(N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s)
ST_F = np.array(B.STARTS, np.int32)
ST_R = np.array(sorted(x for x in ({0} | {N - s for s in _all_unit_starts() if s > 0}) if x < N - 100), np.int32)
LN_F = np.array([min(300, N - s) for s in ST_F], np.int32); LN_R = np.array([min(300, N - s) for s in ST_R], np.int32)
DIRS = {'fwd': (B.REAL, B.ORC, ST_F, LN_F), 'rev': (REV, ORC_REV, ST_R, LN_R)}

# ---------------- payload forms ----------------
DK = '/tmp/claude-0/-home-claude/f8801f13-53a6-5088-8d76-3e7c5d2a4c3c/scratchpad/dk/liber-primus/analysis/'
def payloads():
    res = open(DK + 'round19/C1/payload_resolved.bin', 'rb').read(); canon = open(DK + 'pp49_51/canon_256.bin', 'rb').read()
    dec = open(DK + 'pp49_51/canon_256_decpref.bin', 'rb').read()
    own = bytes(json.load(open('/tmp/claude-0/-home-claude/f8801f13-53a6-5088-8d76-3e7c5d2a4c3c/scratchpad/base60_vals.json')))
    assert own == res and len(res) == 256
    return {'res': res, 'canon': canon, 'decpref': dec, 'res_rev': res[::-1]}
SYM = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwx'          # base 60: digit (0-4) then symbol, e.g. 3I = 198
def tokens(b): return [str(x // 60) + SYM[x % 60] for x in b]
def ascii_forms(b):
    t = tokens(b)
    return {'hex_lower': b.hex(), 'hex_upper': b.hex().upper(), 'tok_join': ''.join(t), 'tok_space': ' '.join(t),
            'tok_rows': '\n'.join(' '.join(t[i:i + 8]) for i in range(0, 256, 8))}
def cdz_keys():
    P = payloads(); ks = {k: v for k, v in P.items()}
    r = P['res']
    for i in range(4): ks['res_q%d' % i] = r[64 * i:64 * i + 64]
    ks['res_h0'] = r[:128]; ks['res_h1'] = r[128:]
    for k, s in ascii_forms(r).items(): ks['res_' + k] = s.encode()
    return ks
def bsp_seeds():
    """{family: [seed]}; seed = int, ('str', s), or ('words', [u32...]) for the Python 3 bytes form."""
    P = payloads(); ints = []
    for k, b in P.items(): ints += [int.from_bytes(b, 'big'), int.from_bytes(b, 'little')]
    strs = [('str', s) for s in ascii_forms(P['res']).values()]
    out = {}
    for fam in B.FAM:
        sd = list(ints)
        if fam == 'py3':
            sd += strs + [('words', B.words_of_int(int.from_bytes(b + hashlib.sha512(b).digest(), 'big'))) for b in P.values()]
        if fam == 'py2': sd = strs
        out[fam] = sd
    return out
def words(fam, sd):
    if isinstance(sd, tuple) and sd[0] == 'words': return sd[1]
    return B.init_words(fam, sd)
def sname(sd):
    if isinstance(sd, tuple): return sd[0] + ':' + (sd[1][:24] if sd[0] == 'str' else 'bytes+sha512 (%d words)' % len(sd[1]))
    return 'int:%d...(%d bits)' % (sd % 10**6, sd.bit_length())

# ---------------- extra streams for raw payload bytes (as T130b) ----------------
def add_self_streams():
    for hn, h in (('sha512', hashlib.sha512), ('sha256', hashlib.sha256), ('md5', hashlib.md5)):
        def f(s, h=h):
            out = s; d = s
            while len(out) < C.NB: d = h(d).digest(); out += d
            return out[:C.NB]
        C.STREAMS['self_then_%s_chain' % hn] = f
    C.SNAMES[:] = list(C.STREAMS)

# ---------------- engines with a chosen direction ----------------
def bsp_setup(ct, orc):
    B.setup(ct); B.lib.set_orc(np.ascontiguousarray(orc).ctypes.data_as(ctypes.c_void_p), 0)
def cdz_setup(ct, orc):
    C.setup(ct); C.lib.set_orc(np.ascontiguousarray(orc).ctypes.data_as(ctypes.c_void_p), 0)
_G = {}
def _binit(ct, orc, st, ln): bsp_setup(ct, orc); _G['st'] = st; _G['ln'] = ln
def _bwork(job):
    fam, seeds = job; P = R.PROGS[fam]; ST, LN = _G['st'], _G['ln']
    maps = np.array([p[0] for p in P], np.int32); cfs = np.array([p[1] for p in P], np.int32); cms = np.array([p[2] for p in P], np.int32)
    hits = np.zeros(7 * 2000, np.float32); best = -99.0; out = []
    for sd in seeds:
        w = words(fam, sd)
        if w is None: continue
        W = B.raw(fam, w); b = ctypes.c_float(-99)
        nh = B.lib.sweep_seed(W.ctypes.data_as(ctypes.c_void_p), maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p),
                              cms.ctypes.data_as(ctypes.c_void_p), len(P), ST.ctypes.data_as(ctypes.c_void_p), LN.ctypes.data_as(ctypes.c_void_p), len(ST),
                              ctypes.c_float(R.ABANDON), ctypes.c_float(R.WORC), ctypes.c_float(R.THR), hits.ctypes.data_as(ctypes.c_void_p), 2000, ctypes.byref(b))
        best = max(best, b.value)
        for h in hits[:7 * nh].reshape(-1, 7):
            out.append(dict(score=float(h[0]), uni=float(h[1]), orc=float(h[2]), norc=int(h[3]), start=int(ST[int(h[4])]), mode=int(h[5]),
                            prog=list(P[int(h[6])]), fam=fam, seed=sd if isinstance(sd, int) else ('str:' + sd[1] if sd[0] == 'str' else 'words')))
    return best, out, len(seeds) * len(P) * len(ST) * 3
def bsp_search(dirn, seedmap, procs=4, ct=None):
    ctv, orc, st, ln = DIRS[dirn]; ctv = ctv if ct is None else ct
    jobs = [(fam, sd[a:a + 500]) for fam, sd in seedmap.items() for a in range(0, len(sd), 500)]
    t0 = time.time(); best = -99.0; hits = []; n = 0
    with Pool(procs, initializer=_binit, initargs=(ctv, orc, st, ln)) as p:
        for b, o, k in p.imap_unordered(_bwork, jobs): best = max(best, b); hits += o; n += k
    hits.sort(key=lambda h: -h['score'])
    return dict(best=best, n_candidates=n, n_hits=len(hits), top=hits[:50], seconds=round(time.time() - t0))
def _cinit(ct, orc, st): cdz_setup(ct, orc); _G['st'] = st
def _cwork(job):
    name, key = job; b, bi, ns, hits = C.sweep_key(key, starts=_G['st'])
    for h in hits: h['key'] = name
    return name, b, bi, hits
def cdz_search(dirn, keyitems, procs=4, ct=None, tag=None):
    ctv, orc, st, ln = DIRS[dirn]; ctv = ctv if ct is None else ct
    t0 = time.time(); best, bk, bio, bik, allh = -9, None, 0, None, []
    with Pool(procs, initializer=_cinit, initargs=(ctv, orc, st)) as p:
        for i, (name, b, bi, h) in enumerate(p.imap_unordered(_cwork, keyitems, chunksize=8)):
            if b > best: best, bk = b, name
            if bi > bio: bio, bik = bi, name
            allh += h
            if tag and (i + 1) % 2000 == 0: print('%s %d/%d best %.3f ioc %.3f %ds' % (tag, i + 1, len(keyitems), best, bio, time.time() - t0), flush=True)
    allh.sort(key=lambda h: -(h['score'] if h['score'] > C.THR else -9) - 10 * (h['ioc'] >= C.ITHR))
    return dict(best=best, best_key=bk, bestioc=bio, bestioc_key=bik, n_hits=len(allh), top=allh[:50], seconds=round(time.time() - t0))

# ---------------- controls ----------------
def aligned(dirn, st, n, rng, digraph=False):
    full = B.plain_aligned(0, N, rng, digraph)
    if dirn == 'rev': full = full[::-1]
    return full[st:st + n].astype(np.int8)
def transform(pl, st, dirn, kind, rng):
    pl = pl.copy(); W = (WORD_REV if dirn == 'rev' else F.WORD)[st:st + len(pl)]
    if 'sub' in kind: perm = list(range(29)); rng.shuffle(perm); pl = np.array([perm[x] for x in pl], np.int8)
    if 'ana' in kind:
        for w in np.unique(W):
            ix = np.nonzero(W == w)[0]; v = pl[ix].copy(); rng.shuffle(v); pl[ix] = v
    return pl
def cdz_control(j, dirn, key, name, kind, rng):
    st = int(rng.choice(list(DIRS[dirn][2]))); sn = rng.choice(C.SNAMES); prog = rng.choice(C.PROGS); sign = rng.randrange(3)
    pl = transform(aligned(dirn, st, C.NRUN, rng, digraph=bool(j % 2)), st, dirn, kind, rng)
    c = C.encrypt_stream(key, sn, prog, sign, pl, rng); ct = DIRS[dirn][0].copy(); ct[st:st + C.NRUN] = c
    r = cdz_search(dirn, [(name, key)], procs=1, ct=ct); top = r['top'][0] if r['top'] else None
    ok = bool(top and top['stream'] == sn and tuple(top['prog']) == tuple(prog) and top['start'] == st and
              (top['sign'] == sign or ('sub' in kind and {top['sign'], sign} == {0, 2})))
    return dict(j=j, engine='T130', dirn=dirn, key=name, kind=kind, stream=sn, prog=list(prog), sign=sign, start=st, best=r['best'], bestioc=r['bestioc'], top=top, passed=ok)
def bsp_control(j, dirn, fam, seed, seedlist, rng):
    prog = rng.choice(R.PROGS[fam]); mode = rng.randrange(3); st = int(rng.choice(list(DIRS[dirn][2])))
    pl = aligned(dirn, st, 300, rng, digraph=rng.random() < 0.3); W = B.raw(fam, words(fam, seed))
    ext = np.array([rng.random() for _ in range(310)]); c, used = B.encrypt(prog, mode, W, pl, 0.8, ext)
    ct = DIRS[dirn][0].copy(); ct[st:st + 300] = c
    r = bsp_search(dirn, {fam: seedlist}, ct=ct); top = r['top'][0] if r['top'] else None
    want = seed if isinstance(seed, int) else ('str:' + seed[1] if seed[0] == 'str' else 'words')
    ok = bool(top and top['fam'] == fam and top['seed'] == want and top['mode'] == mode and top['start'] == st and top['prog'][0] == prog[0] and top['prog'][2] == prog[2])
    return dict(j=j, engine='T120', dirn=dirn, fam=fam, seed=sname(seed) if not isinstance(seed, int) or seed > 10**12 else seed, prog=list(prog), mode=mode,
                start=st, best=r['best'], top={k: v for k, v in top.items() if k != 'seed'} if top else None, passed=ok)
def controls():
    add_self_streams(); rng = random.Random(140); res = []
    P = payloads(); ks = cdz_keys(); T130K = C.keys(); BS = bsp_seeds()
    res.append(cdz_control(1, 'fwd', P['res'], 'res', 'plain', rng))
    res.append(cdz_control(2, 'rev', P['res'], 'res', 'ana', rng))
    pay_int = int.from_bytes(P['res'], 'big')
    res.append(bsp_control(3, 'rev', 'py3', pay_int, [('str', s) for s in R.STRS[:3000]] + R.NUMS + BS['py3'], rng))
    fam = rng.choice([f for f in B.FAM if f != 'py3']); pool = [('str', s) for s in R.STRS] if fam == 'py2' else R.NUMS
    seed = rng.choice(pool); res.append(bsp_control(4, 'rev', fam, seed, pool, rng))
    k = rng.choice(T130K); res.append(cdz_control(5, 'rev', k.encode(), k, 'sub', rng))
    json.dump(res, open(OUT + '/t140_controls.json', 'w'), indent=1, default=str)
    for r in res: print('CONTROL', r['j'], r['engine'], r['dirn'], 'PASS' if r['passed'] else 'FAIL', 'best %.3f' % r['best'], r.get('stream', r.get('fam')), r['prog'], r.get('sign', r.get('mode')), r['start'], '| top', r['top'] and {k: r['top'][k] for k in ('score', 'start') if k in r['top']}, flush=True)
    print('controls %d/%d' % (sum(r['passed'] for r in res), len(res)))
def payload_run():
    add_self_streams(); out = {}
    ks = list(cdz_keys().items()); BS = bsp_seeds()
    for dirn in ('fwd', 'rev'):
        rc = cdz_search(dirn, ks); rb = bsp_search(dirn, BS)
        out[dirn] = dict(t130=rc, t120=rb)
        print('PAYLOAD %s  T130 engine best %.3f (%s) ioc %.3f (%s) hits>bar %d | T120 engine best %.3f candidates %d' % (
            dirn, rc['best'], rc['best_key'], rc['bestioc'], rc['bestioc_key'], sum(h['score'] > C.THR or h['ioc'] >= C.ITHR for h in rc['top']), rb['best'], rb['n_candidates']), flush=True)
    json.dump(out, open(OUT + '/t140_payload.json', 'w'), indent=1, default=str)
def t120rev():
    seedmap = {}
    for fam, sd in R.jobs_for():
        seedmap.setdefault(fam, []).extend(sd)
    r = bsp_search('rev', seedmap); json.dump(r, open(OUT + '/t140_t120rev.json', 'w'), indent=1, default=str)
    print('T120 REVERSED best %.3f candidates %d hits(>-0.35) %d %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']), flush=True)
    for h in r['top'][:5]: print(' ', round(h['score'], 3), h['fam'], str(h['seed'])[:40], h['prog'], h['mode'], h['start'])
def t130rev():
    ks = [(k, k.encode()) for k in C.keys()]
    r = cdz_search('rev', ks, tag='T130rev'); json.dump(r, open(OUT + '/t140_t130rev.json', 'w'), indent=1, default=str)
    print('T130 REVERSED best %.3f (%s) ioc %.3f (%s) hits %d %ds' % (r['best'], r['best_key'], r['bestioc'], r['bestioc_key'], r['n_hits'], r['seconds']), flush=True)
if __name__ == '__main__':
    {'controls': controls, 'payload': payload_run, 't120rev': t120rev, 't130rev': t130rev}[sys.argv[1]]()
