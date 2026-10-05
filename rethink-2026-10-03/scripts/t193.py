"""T193: one program shuffles all LP2 words with a seeded standard PRNG, then draws the key from the same generator.
The key starts after the shuffle's consumption O (exact per library), so every earlier sweep (key at unit 0) missed it.
python3 t193.py real | control J | null K      (PREREG_T193_shuffle_then_encrypt.md)"""
import sys, json, ctypes, random, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/book-seeded-prng/scripts')
import bsplib as B
HERE = '/mnt/project-files/rethink-2026-10-03/'
B.lib = ctypes.CDLL(HERE + 'scripts/libbsp193.so'); B.lib.decode.restype = ctypes.c_float
NW = 8000
NWORDS = 2896
WIN = 60
SEEDS = json.load(open('/mnt/project-files/book-seeded-prng/results/seeds.json'))
NUMS = [int(x) for x in SEEDS['numbers']]; STRS = list(SEEDS['strings'])
ABANDON, THR, WORC = -0.3, -0.35, 1.0
FAMS = ['py3', 'py2', 'php7', 'ruby', 'rubyg', 'java', 'perl', 'glibc', 'msvc']


def raw(fam, w):
    W = np.zeros(NW, dtype=np.uint64); k = np.array(w, dtype=np.uint32); f = B.FAM[fam]
    B.lib.gen_raw(f['raw'], f['init'] if f['init'] < 2 else 0, k.ctypes.data_as(ctypes.c_void_p), len(k), W.ctypes.data_as(ctypes.c_void_p), NW)
    return W


def used_py3_shuffle(W, n):
    pos = 0
    for i in range(n - 1, 0, -1):
        m = i + 1; k = m.bit_length()
        while True:
            r = int(W[pos]) >> (32 - k); pos += 1
            if r < m: break
    return pos


def used_py3_sample(W, n):
    pos = 0
    for i in range(n):
        m = n - i; k = m.bit_length()
        while True:
            r = int(W[pos]) >> (32 - k); pos += 1
            if r < m: break
    return pos


def used_php7(W, n):
    pos = 0; U = 0xFFFFFFFF
    for left in range(n - 1, 0, -1):
        umax = left + 1
        r = int(W[pos]); pos += 1
        if umax & (umax - 1):
            lim = U - (U % umax) - 1
            while r > lim: r = int(W[pos]); pos += 1
    return pos


def used_ruby_masked(W, n):
    pos = 0
    for i in range(n, 1, -1):
        lim = i - 1; mask = (1 << lim.bit_length()) - 1
        while True:
            v = int(W[pos]) & mask; pos += 1
            if v <= lim: break
    return pos


def used_java(W, n):
    pos = 0
    for b in range(n, 1, -1):
        bits = int(W[pos]) >> 17; pos += 1
        if b & -b == b: continue
        while True:
            val = bits % b
            if bits - val + (b - 1) < 2 ** 31: break
            bits = int(W[pos]) >> 17; pos += 1
    return pos


def offsets(fam, W, n=NWORDS):
    """centre offsets: every library shuffle (and hand-written loops) a program in this language would use"""
    if fam == 'py3': c = [used_py3_shuffle(W, n), used_py3_sample(W, n)]
    elif fam == 'py2': c = [2 * (n - 1), 2 * n]
    elif fam == 'php7': c = [used_php7(W, n)]
    elif fam in ('ruby', 'rubyg'): c = [used_ruby_masked(W, n), 2 * n]
    elif fam == 'java': c = [used_java(W, n)]
    else: c = [n - 1, n]               # perl List::Util (Drand01 per element), C hand loops rand()%(i+1) or rand()%n
    s = set()
    for x in c: s.update(range(x - WIN, x + WIN + 1))
    return sorted(s)


PROGS = {f: B.programs(f) for f in FAMS}


def jobs():
    J = []
    for fam in FAMS:
        seeds = ([('str', s) for s in STRS] if fam in ('py3', 'py2') else []) + (NUMS if fam != 'py2' else [])
        for a in range(0, len(seeds), 400): J.append((fam, seeds[a:a + 400]))
    return J


def init(ct): B.setup(ct)


def work(job):
    fam, seeds = job; P = PROGS[fam]
    maps = np.array([p[0] for p in P], dtype=np.int32); cfs = np.array([p[1] for p in P], dtype=np.int32); cms = np.array([p[2] for p in P], dtype=np.int32)
    hits = np.zeros(7 * 2000, dtype=np.float32); best = -99.0; out = []; nc = 0
    for sd in seeds:
        w = B.init_words(fam, sd)
        if w is None: continue
        W = raw(fam, w); offs = np.array(offsets(fam, W), dtype=np.int32); b = ctypes.c_float(-99)
        nh = B.lib.sweep_offsets(W.ctypes.data_as(ctypes.c_void_p), NW, offs.ctypes.data_as(ctypes.c_void_p), len(offs),
                                 maps.ctypes.data_as(ctypes.c_void_p), cfs.ctypes.data_as(ctypes.c_void_p), cms.ctypes.data_as(ctypes.c_void_p), len(P),
                                 0, 300, ctypes.c_float(ABANDON), ctypes.c_float(WORC), ctypes.c_float(THR), hits.ctypes.data_as(ctypes.c_void_p), 2000, ctypes.byref(b))
        best = max(best, b.value); nc += len(offs) * len(P) * 3
        for h in hits[:7 * nh].reshape(-1, 7):
            out.append(dict(score=float(h[0]), uni=float(h[1]), orc=float(h[2]), off=int(offs[int(h[4])]), mode=int(h[5]), prog=list(P[int(h[6])]),
                            fam=fam, seed=sd if not isinstance(sd, tuple) else 'str:' + sd[1]))
    return best, out, nc


def search(ct, fams=None, procs=4, seeds_only=None):
    t0 = time.time(); best = -99.0; hits = []; nc = 0
    J = [j for j in jobs() if fams is None or j[0] in fams] if seeds_only is None else seeds_only
    with Pool(procs, initializer=init, initargs=(ct,)) as pool:
        for b, o, n in pool.imap_unordered(work, J):
            best = max(best, b); hits += o; nc += n
    hits.sort(key=lambda h: -h['score'])
    return dict(best=best, n_candidates=nc, n_hits=len(hits), top=hits[:50], seconds=round(time.time() - t0))


def surrogate(k):
    rng = random.Random(7000 + k); pl = B.plain_aligned(0, B.N, rng)
    c = np.zeros(B.N, dtype=np.int8); prev = -1
    for i, p in enumerate(pl):
        while True:
            x = (int(p) + rng.randrange(29)) % 29
            if x != prev or rng.random() > 0.8: break
        c[i] = x; prev = x
    return c


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'real':
        r = search(B.REAL); json.dump(r, open(HERE + 'results/t193_real.json', 'w'), indent=1)
        print('REAL best %.3f candidates %d hits %d %ds' % (r['best'], r['n_candidates'], r['n_hits'], r['seconds']), flush=True)
    elif what == 'null':
        k = int(sys.argv[2]); r = search(surrogate(k)); r['top'] = r['top'][:3]
        json.dump(r, open(HERE + 'results/t193_null_%02d.json' % k, 'w'), indent=1)
        print('NULL %d best %.3f %ds' % (k, r['best'], r['seconds']), flush=True)
    elif what == 'control':
        j = int(sys.argv[2]); rng = random.Random(9100 + j); fam = FAMS[j % len(FAMS)]
        pool = [('str', s) for s in STRS] if fam == 'py2' else ([('str', s) for s in STRS] + NUMS if fam == 'py3' else NUMS)
        seed = rng.choice(pool); prog = rng.choice(PROGS[fam]); mode = rng.randrange(3)
        W = raw(fam, B.init_words(fam, seed)); cent = offsets(fam, W)
        O = cent[len(cent) // 2] if rng.random() < 0.5 else rng.choice(cent)          # exact shuffle offset, or anywhere in the window
        pl = B.plain_aligned(0, 300, rng); ext = np.array([rng.random() for _ in range(320)])
        c, used = B.encrypt(prog, mode, np.ascontiguousarray(W[O:]), pl, 0.8, ext)
        ct = B.REAL.copy(); ct[:300] = c
        sj = [(fam, [seed] + rng.sample(pool, 30))]
        r = search(ct, seeds_only=sj); top = r['top'][0] if r['top'] else None
        tseed = seed if not isinstance(seed, tuple) else 'str:' + seed[1]
        ok = bool(top and top['seed'] == tseed and top['off'] == O and top['mode'] == mode and top['prog'][0] == prog[0])
        json.dump(dict(fam=fam, seed=tseed, prog=list(prog), mode=mode, off=O, top=r['top'][:3], passed=ok), open(HERE + 'results/t193_control_%02d.json' % j, 'w'), indent=1)
        print('CONTROL %d %s off %d prog %s mode %d -> %s score %.3f %s' % (j, fam, O, prog, mode, (top['seed'] if top else None, top['off'] if top else None),
              top['score'] if top else -99, 'PASS' if ok else 'FAIL'), flush=True)
