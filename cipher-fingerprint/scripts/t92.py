"""T92 driver (see ../PREREG_T92_prime_streams_rule_aware.md). usage: t92.py controls | real | null"""
import sys, os, ctypes, json, random, re, math, time, zlib
import numpy as np
from multiprocessing import Pool
import fplib as F, gen
HERE = os.path.dirname(os.path.abspath(__file__)); RES = F.HERE + '/results/t92'; os.makedirs(RES, exist_ok=True)
if not os.path.exists(HERE + '/librab.so') or os.path.getmtime(HERE + '/librab.so') < os.path.getmtime(HERE + '/rab.c'):
    os.system('gcc -O3 -march=native -shared -fPIC -o %s/librab.so %s/rab.c' % (HERE, HERE))
lib = ctypes.CDLL(HERE + '/librab.so')
lib.decode1.restype = ctypes.c_float; lib.scan.restype = ctypes.c_int
I8 = lambda a: np.ascontiguousarray(a, dtype=np.int8).ctypes.data_as(ctypes.c_void_p)

# ---- detectors: book-spelling (digraph) and letter-level trigram models, add-0.1 smoothing, trained on P&P + Moby Dick ----
def letters_runes(w):
    t = re.sub('[^A-Z]', '', w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return [F.L2I[ch] for ch in t if ch in F.L2I]
def train(digraph):
    seq = []
    for f in ('pp.txt', '2701.txt'):
        for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
            seq += F.runes_of(w) if digraph else letters_runes(w)
    T = np.full((29, 29, 29), 0.1)
    s = np.array(seq); np.add.at(T, (s[:-2], s[1:-1], s[2:]), 1)
    return np.log(T / T.sum(axis=2, keepdims=True)).astype(np.float32)
LM_BOOK = train(True); LM_LET = train(False)
def lmscore(LM, v):
    v = np.asarray(v); return float(LM[v[:-2], v[1:-1], v[2:]].mean()) if len(v) > 2 else -9
lib.set_lm(LM_BOOK.ravel().ctypes.data_as(ctypes.c_void_p))
PR = np.array(gen.PR[:400000] % 29, dtype=np.int8); lib.set_p(I8(PR), len(PR))
W = {'DIVINITY': np.array(gen.DIVINITY, dtype=np.int8), 'FIRFUMFERENFE': np.array(gen.FIRF, dtype=np.int8)}

def starts():
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]
    s |= {i for i in range(F.N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s)

def keyval(o, d, a, ws, ph, Wn, t):
    idx = o + d * t
    if idx < 0 or idx >= len(PR): return None
    v = int(PR[idx]) + a + (ws * int(W[Wn][(t + ph) % len(W[Wn])]) if ws else 0)
    return v % 29
def encrypt(p, prev, o, d, a, ws, ph, Wn, mode, gap, rng, q=0.8):
    out = []; t = 0
    enc = lambda x, k: (x + k) % 29 if mode == 0 else ((x - k) % 29 if mode == 1 else (k - x) % 29)
    for x in p:
        c = enc(x, keyval(o, d, a, ws, ph, Wn, t))
        if c == prev and rng.random() < q:
            while c == prev: t += gap; c = enc(x, keyval(o, d, a, ws, ph, Wn, t))
        out.append(c); prev = c; t += 1
    return out

def set_ct(ct): lib.set_ct(I8(ct), len(ct))
def scan_job(args):
    ct, start, Wn, olo, ohi, thr = args
    set_ct(ct)
    cap = 200000; hits = np.zeros(8 * cap, dtype=np.float32); best = ctypes.c_float()
    L = len(W[Wn]) if Wn else 1; Wa = W[Wn] if Wn else np.zeros(1, np.int8)
    n = lib.scan(start, 60, olo, ohi, 1 if Wn else 0, L, I8(Wa), ctypes.c_float(-4.0), ctypes.c_float(thr),
                 hits.ctypes.data_as(ctypes.c_void_p), cap, ctypes.byref(best))
    h = hits[:8 * n].reshape(-1, 8)
    return start, Wn, best.value, [(float(r[0]), start, Wn, *[int(x) for x in r[1:]]) for r in h]
def decode_full(ct, cand, n=300):
    s1, start, Wn, o, d, a, ws, ph, mode, gap = cand
    set_ct(ct); out = np.zeros(400, dtype=np.int8); nsk = ctypes.c_int()
    L = len(W[Wn]) if Wn else 1; Wa = W[Wn] if Wn else np.zeros(1, np.int8)
    s = lib.decode1(start, n, o, d, a, ws, ph, L, I8(Wa), mode, gap, out.ctypes.data_as(ctypes.c_void_p), ctypes.byref(nsk))
    m = min(n, len(ct) - start); pl = out[:m].astype(int)
    return dict(stage1=s1, book=lmscore(LM_BOOK, pl), letter=lmscore(LM_LET, pl), skips=nsk.value, start=start, W=Wn, o=o, dir=d, a=a, ws=ws, ph=ph,
                mode=mode, gap=gap, text=''.join(F.LAT[x] if len(F.LAT[x]) == 1 else '(' + F.LAT[x] + ')' for x in pl[:120]))
def search(ct, st, thr=-3.6, keep=2000, tag=''):
    jobs = []
    for s in st:
        for lo in range(0, 20000, 2500): jobs.append((ct, s, None, lo, lo + 2500, thr))
        for Wn in W: jobs.append((ct, s, Wn, 0, 1000, thr))
    allh = []; best = -9; t0 = time.time()
    with Pool(4) as P:
        for k, (s, Wn, b, h) in enumerate(P.imap_unordered(scan_job, jobs)):
            best = max(best, b); allh += h; allh.sort(key=lambda x: -x[0]); allh = allh[:keep]
            if k % 20 == 0: print(tag, k, '/', len(jobs), 'stage1 best %.3f' % best, round(time.time() - t0), flush=True)
    res = [decode_full(ct, c) for c in allh]
    res.sort(key=lambda r: -r['book'])
    return best, res

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'calib':
        rng = random.Random(5); by = F.pool('holmes')
        eng = F.text_stream('holmes', 300, rng); print('held-out English book %.3f letter %.3f' % (lmscore(LM_BOOK, eng), lmscore(LM_LET, eng)))
        print('random %.3f' % lmscore(LM_BOOK, [rng.randrange(29) for _ in range(300)]))
    if what == 'controls':
        rng = random.Random(92); st = starts(); out = []
        lpseq = gen._lprun()
        for n in range(6):
            s = rng.choice(st[1:]); Wn = [None, None, None, None, 'DIVINITY', 'FIRFUMFERENFE'][n]
            o = rng.randrange(1000 if Wn else 20000); d = rng.choice([1, -1]) if o > 400 else 1
            a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2]); ws = rng.choice([1, -1]) if Wn else 0; ph = rng.randrange(len(W[Wn])) if Wn else 0
            if n % 2 == 0: p = list(F.text_stream('holmes', 300, rng))
            else: a0 = rng.randrange(len(lpseq) - 300); p = lpseq[a0:a0 + 300]
            ct = F.REAL.copy(); c = encrypt(p, int(ct[s - 1]), o, d, a, ws, ph, Wn, mode, gap, rng); ct[s:s + 300] = c
            truth = dict(start=s, W=Wn, o=o, dir=d, a=a, ws=ws, ph=ph, mode=mode, gap=gap)
            best, res = search(ct, [s], tag='control%d' % n)
            top = res[0]; ok = all(top[k] == v for k, v in truth.items()) and top['book'] > -3.0
            print('CONTROL', n, 'truth', truth, '| top', {k: top[k] for k in truth}, 'book %.3f letter %.3f' % (top['book'], top['letter']), 'PASS' if ok else 'FAIL', flush=True)
            out.append(dict(truth=truth, top=top, second=res[1] if len(res) > 1 else None, passed=ok))
        json.dump(out, open(RES + '/controls.json', 'w'), indent=1)
    if what in ('real', 'null'):
        if what == 'real': ct = F.REAL.copy()
        else:
            rng = random.Random(921); p = F.plaintext(F.pool('holmes'), rng); ct = gen.make('F1 iid', p, rng, 0.8)
        st = starts(); print(what, 'starts', len(st), flush=True)
        best, res = search(ct, st, tag=what)
        json.dump(dict(stage1_best=best, top=res[:200]), open(RES + '/%s.json' % what, 'w'), indent=1)
        print(what, 'stage1 best %.3f' % best, 'stage2 best book %.3f letter %.3f' % (res[0]['book'], max(r['letter'] for r in res)))
        for r in res[:5]: print(r)
