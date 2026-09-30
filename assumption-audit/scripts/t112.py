"""T112: rerun of the T92 key space (prime / totient streams, +- DIVINITY / FIRFUMFERENFE) with a language-free stage 1, plus the streams
(p mod 1033) mod 29 and (p mod 3301) mod 29; stage-2 detectors that survive transposition, anagram, reversal, substitution, other languages
and numbers. See ../PREREG_T110-T112.md.  usage: t112.py speed | controls | real | null | rescore"""
import sys, os, ctypes, json, random, re, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F, gen
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); RES = ROOT + '/results/t112'; os.makedirs(RES, exist_ok=True)
if not os.path.exists(HERE + '/libgab.so') or os.path.getmtime(HERE + '/libgab.so') < os.path.getmtime(HERE + '/gab.c'):
    os.system('gcc -O3 -march=native -shared -fPIC -o %s/libgab.so %s/gab.c' % (HERE, HERE))
lib = ctypes.CDLL(HERE + '/libgab.so'); lib.decode1.restype = ctypes.c_float; lib.scan.restype = ctypes.c_int
I8 = lambda a: np.ascontiguousarray(a, dtype=np.int8).ctypes.data_as(ctypes.c_void_p)
N1, N2, ABANDON = 150, 300, 1.10

# ---------------- streams ----------------
PRIMES = np.array(gen.PR[:400000], dtype=np.int64)
STREAMS = {'p': PRIMES % 29, 'p%1033': (PRIMES % 1033) % 29, 'p%3301': (PRIMES % 3301) % 29}
W = {'DIVINITY': np.array(gen.DIVINITY, dtype=np.int8), 'FIRFUMFERENFE': np.array(gen.FIRF, dtype=np.int8)}
_cur = [None]
def set_stream(name):
    if _cur[0] != name: lib.set_p(I8(STREAMS[name]), len(STREAMS[name])); _cur[0] = name

# ---------------- detectors (stage 2) ----------------
def letters_runes(w):
    t = re.sub('[^A-Z]', '', w.upper().replace('K', 'C').replace('Q', 'C').replace('V', 'U').replace('Z', 'S'))
    return [F.L2I[ch] for ch in t if ch in F.L2I]
def _train_seq(digraph):
    seq = []
    for f in ('pp.txt', '2701.txt'):
        for w in re.findall(r"[A-Za-z]+", open(F.HERE + '/corpus/' + f, errors='ignore').read())[500:]:
            seq += F.runes_of(w) if digraph else letters_runes(w)
    return np.array(seq)
def _tri(s):
    T = np.full((29, 29, 29), 0.1); np.add.at(T, (s[:-2], s[1:-1], s[2:]), 1); return np.log(T / T.sum(axis=2, keepdims=True))
SEQ = {'book': _train_seq(True), 'letter': _train_seq(False)}
UNI = {k: np.log((np.bincount(s, minlength=29) + 1) / (len(s) + 29)) + np.log(29) for k, s in SEQ.items()}
TRI = {k: _tri(s) for k, s in SEQ.items()}; RTRI = {k: _tri(s[::-1].copy()) for k, s in SEQ.items()}
def ioc(v):
    v = np.asarray(v); n = len(v); c = np.bincount(v, minlength=29); return float((c * (c - 1)).sum() * 29 / (n * (n - 1)))
def trs(T, v): v = np.asarray(v); return float(T[v[:-2], v[1:-1], v[2:]].mean())
def detectors(v):
    v = np.asarray(v, dtype=np.int64)
    return dict(ioc=ioc(v), uni=max(float(UNI[k][v].mean()) for k in UNI), rev=max(trs(RTRI[k], v) for k in RTRI),
                fwd=max(trs(TRI[k], v) for k in TRI))

# ---------------- search ----------------
def set_ct(ct): lib.set_ct(I8(ct), len(ct))
def scan_job(args):
    ct, start, sname, Wn, olo, ohi, thr = args
    set_ct(ct); set_stream(sname)
    cap = 200000; hits = np.zeros(8 * cap, dtype=np.float32); best = ctypes.c_float()
    L = len(W[Wn]) if Wn else 1; Wa = W[Wn] if Wn else np.zeros(1, np.int8)
    n = lib.scan(start, N1, olo, ohi, 1 if Wn else 0, L, I8(Wa), ctypes.c_float(ABANDON), ctypes.c_float(thr),
                 hits.ctypes.data_as(ctypes.c_void_p), cap, ctypes.byref(best))
    h = hits[:8 * n].reshape(-1, 8)
    return best.value, [(float(r[0]), start, sname, Wn, *[int(x) for x in r[1:]]) for r in h]
def decode_full(ct, cand, n=N2):
    s1, start, sname, Wn, o, d, a, ws, ph, mode, gap = cand
    set_ct(ct); set_stream(sname); out = np.full(400, -1, dtype=np.int8); nsk = ctypes.c_int()
    L = len(W[Wn]) if Wn else 1; Wa = W[Wn] if Wn else np.zeros(1, np.int8)
    lib.decode1(start, n, o, d, a, ws, ph, L, I8(Wa), mode, gap, out.ctypes.data_as(ctypes.c_void_p), ctypes.byref(nsk))
    m = min(n, len(ct) - start); pl = out[:m].astype(int); pl = pl[:np.argmax(pl < 0)] if (pl < 0).any() else pl
    r = dict(stage1=s1, start=start, stream=sname, W=Wn, o=o, dir=d, a=a, ws=ws, ph=ph, mode=mode, gap=gap, skips=nsk.value)
    r['n'] = len(pl); r.update(detectors(pl) if len(pl) >= 100 else dict(ioc=0.0, uni=-9.0, rev=-9.0, fwd=-9.0)); r['text'] = ''.join(F.LAT[x] if len(F.LAT[x]) == 1 else '(' + F.LAT[x] + ')' for x in pl[:100])
    return r
def jobs_for(ct, st, thr, streams=('p', 'p%1033', 'p%3301')):
    jobs = []
    for s in st:
        for sn in streams:
            for lo in range(0, 20000 if sn == 'p' else 5000, 2500): jobs.append((ct, s, sn, None, lo, lo + 2500, thr))
        for Wn in W:
            for lo in (0, 250): jobs.append((ct, s, 'p', Wn, lo, lo + 250, thr))
    return jobs
def search(ct, st, thr=1.30, keep=2000, tag='', streams=('p', 'p%1033', 'p%3301'), procs=4):
    st = [s for s in st if s + N1 <= len(ct)]      # Amendment 3: a start needs a full stage-1 window
    jobs = jobs_for(ct, st, thr, streams); allh = []; best = -9; t0 = time.time()
    with Pool(procs) as P:
        for k, (b, h) in enumerate(P.imap_unordered(scan_job, jobs)):
            best = max(best, b); allh += h; allh.sort(key=lambda x: -x[0]); allh = allh[:keep]
            if k % 25 == 0: print(tag, k, '/', len(jobs), 'stage1 best IoC %.3f' % best, round(time.time() - t0), 's', flush=True)
    res = [decode_full(ct, c) for c in allh]
    return best, res

# ---------------- plaintext classes for controls ----------------
def ud_words(fn):
    ws = []
    for l in open(ROOT + '/corpus/' + fn, encoding='utf-8'):
        if l.startswith('# text = '): ws += re.findall(r"[^\W\d_]+", l[9:])
    return ws
def deaccent(w):
    import unicodedata
    w = w.replace('ß', 'ss').replace('æ', 'ae').replace('Æ', 'AE').replace('þ', 'th').replace('Þ', 'TH').replace('ð', 'th').replace('Ð', 'TH').replace('ƿ', 'w')
    return ''.join(ch for ch in unicodedata.normalize('NFD', w) if unicodedata.category(ch) != 'Mn')
def lang_stream(fn, n, rng):
    seq = []
    for w in ud_words(fn): seq += letters_runes(deaccent(w))
    a = rng.randrange(len(seq) - n); return np.array(seq[a:a + n])
def english(n, rng): return np.array(F.text_stream('holmes', n, rng))
def plain_class(kind, n, rng):
    if kind == 'english': return english(n, rng)
    if kind == 'anagram':                  # letters of each word shuffled (word lengths from the real stream's word breaks)
        p = english(n, rng); out = []; i = 0
        for L in F.WORDLENS:
            if i >= n: break
            w = list(p[i:i + L]); rng.shuffle(w); out += w; i += L
        return np.array(out[:n])
    if kind == 'columnar':                 # written in rows of 7, read column by column in a keyed order
        p = english(n, rng); cols = 7; order = list(range(cols)); rng.shuffle(order)
        return np.array([p[r * cols + c] for c in order for r in range((n + cols - 1) // cols) if r * cols + c < n])
    if kind == 'reversed': return english(n, rng)[::-1].copy()
    if kind == 'substitution':
        sub = list(range(29)); rng.shuffle(sub); return np.array([sub[x] for x in english(n, rng)])
    if kind == 'latin': return lang_stream('la_proiel-ud-test.conllu', n, rng)
    if kind == 'german': return lang_stream('de_gsd-ud-test.conllu', n, rng)
    if kind == 'digits':
        digs = rng.sample(range(29), 10); return np.array([digs[int(ch)] for ch in ''.join(str(rng.randrange(10**9)) for _ in range(n))[:n]])
    raise ValueError(kind)
CLASSES = ['english', 'anagram', 'columnar', 'reversed', 'substitution', 'latin', 'german', 'digits']

def keyval(sname, o, d, a, ws, ph, Wn, t):
    idx = o + d * t; S = STREAMS[sname]
    if idx < 0 or idx >= len(S): return None
    return (int(S[idx]) + a + (ws * int(W[Wn][(t + ph) % len(W[Wn])]) if ws else 0)) % 29
def encrypt(p, prev, key, mode, gap, rng, q=0.8):
    out = []; t = 0
    enc = lambda x, k: (x + k) % 29 if mode == 0 else ((x - k) % 29 if mode == 1 else (k - x) % 29)
    for x in p:
        c = enc(x, key(t))
        if c == prev and rng.random() < q:
            while c == prev: t += gap; c = enc(x, key(t))
        out.append(c); prev = c; t += 1
    return out

def starts():
    s = set(np.nonzero(F.starts('page'))[0]) | set(np.nonzero(F.starts('segment'))[0])
    red = [float(r['red'] or 0) > 0.5 for r in F._R]
    s |= {i for i in range(F.N) if red[i] and (i == 0 or not red[i - 1])}
    return sorted(int(x) for x in s)

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'speed':
        set_ct(F.REAL); t = time.time(); b, h = scan_job((F.REAL, 946, 'p', None, 0, 500, 1.3)); print('500 offsets', round(time.time() - t, 1), 's best %.3f hits %d' % (b, len(h)))
        rng = random.Random(1)
        for k in CLASSES:
            v = [detectors(plain_class(k, 300, rng)) for _ in range(20)]
            print(k, {d: '%.2f..%.2f' % (min(x[d] for x in v), max(x[d] for x in v)) for d in v[0]}, 'ioc150 min %.2f' % min(ioc(plain_class(k, 150, rng)) for _ in range(50)))
        v = [detectors([rng.randrange(29) for _ in range(300)]) for _ in range(200)]
        print('random', {d: '%.2f..%.2f' % (min(x[d] for x in v), max(x[d] for x in v)) for d in v[0]})

    if what == 'controls':
        rng = random.Random(112); st = starts(); out = []; allok = True
        for n, kind in enumerate(CLASSES):
            s = rng.choice(st[1:]); Wn = [None, None, None, 'DIVINITY', None, None, 'FIRFUMFERENFE', None][n]
            sname = 'p' if Wn else rng.choice(['p', 'p', 'p%1033', 'p%3301'])
            o = rng.randrange(500 if Wn else (20000 if sname == 'p' else 5000)); d = rng.choice([1, -1]) if o > 400 else 1
            a = rng.randrange(29); mode = rng.randrange(3); gap = rng.choice([1, 2]); ws = rng.choice([1, -1]) if Wn else 0; ph = rng.randrange(len(W[Wn])) if Wn else 0
            p = plain_class(kind, 300, rng)
            ct = F.REAL.copy(); c = encrypt(p, int(ct[s - 1]), lambda t: keyval(sname, o, d, a, ws, ph, Wn, t), mode, gap, rng); ct[s:s + 300] = c
            truth = dict(start=s, stream=sname, W=Wn, o=o, dir=d, a=a, ws=ws, ph=ph, mode=mode, gap=gap)
            best, res = search(ct, [s], tag='control-' + kind)
            byioc = sorted(res, key=lambda r: (-round(r['ioc'], 4), -r['uni'], -r['rev'])); top = byioc[0]
            # IoC cannot see the constant shift a or a negation (sign c-k vs k-c), so the key is matched up to those
            cls = lambda m: 1 if m == 1 else 0
            same = all(top[k] == v for k, v in truth.items() if k not in ('a', 'mode')) and cls(top['mode']) == cls(truth['mode'])
            bar = top['ioc'] >= 1.40 or top['uni'] >= 0.10 or top['rev'] >= -3.0
            ok = same and bar; allok &= ok
            print('CONTROL', kind, 'truth', truth, '| top', {k: top[k] for k in truth}, 'ioc %.2f uni %.2f rev %.2f fwd %.2f' % (top['ioc'], top['uni'], top['rev'], top['fwd']),
                  '| 2nd ioc %.2f' % byioc[1]['ioc'] if len(byioc) > 1 else '', 'PASS' if ok else 'FAIL', flush=True)
            out.append(dict(kind=kind, truth=truth, top=top, second=byioc[1] if len(byioc) > 1 else None, passed=ok))
        json.dump(out, open(RES + '/controls.json', 'w'), indent=1); print('ALL CONTROLS', 'PASS' if allok else 'FAIL')
    if what in ('real', 'null'):
        st = starts()
        if what == 'real': ct = F.REAL.copy()
        else:
            rng = random.Random(1121); p = F.plaintext(F.pool('holmes'), rng); ct = gen.make('F1 iid', p, rng, 0.8); st = st[::4]
        print(what, 'starts', len(st), flush=True)
        best, res = search(ct, st, tag=what)
        summ = {d: max(r[d] for r in res) for d in ('ioc', 'uni', 'rev', 'fwd')}
        os.rename(RES + '/%s.json' % what, RES + '/%s_v1_shortstart.json' % what) if os.path.exists(RES + '/%s.json' % what) and what == 'real' and not os.path.exists(RES + '/%s_v1_shortstart.json' % what) else None
        json.dump(dict(stage1_best=best, best=summ, top=sorted(res, key=lambda r: (-round(r['ioc'], 4), -r['uni']))[:300]), open(RES + '/%s.json' % what, 'w'), indent=1)
        print(what, 'stage1 best IoC %.3f' % best, 'stage2 best', summ, flush=True)
        for d in ('ioc', 'uni', 'rev', 'fwd'):
            r = max(res, key=lambda r: r[d]); print('best by', d, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    if what == 'rescore':
        import sys as _s; _s.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
        out = {}
        for nm in ('real', 'null'):
            J = json.load(open('/mnt/project-files/cipher-fingerprint/results/t92/%s.json' % nm))
            ct = F.REAL.copy() if nm == 'real' else None
            if nm == 'null':
                rng = random.Random(921); p = F.plaintext(F.pool('holmes'), rng); ct = gen.make('F1 iid', p, rng, 0.8)
            rows = []
            for c in J['top']:
                cand = (c['stage1'], c['start'], 'p', c['W'], c['o'], c['dir'], c['a'], c['ws'], c['ph'], c['mode'], c['gap'])
                rows.append(decode_full(ct, cand))
            out[nm] = dict(n=len(rows), best={d: max(r[d] for r in rows) for d in ('ioc', 'uni', 'rev', 'fwd')})
            print(nm, out[nm], flush=True)
        json.dump(out, open(RES + '/t112b_rescore.json', 'w'), indent=1)
