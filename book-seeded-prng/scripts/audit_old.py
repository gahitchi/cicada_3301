"""Step 1: would the old generator sweeps (T17/T21 `decode`, T24/T31 rescore `decode3`) have recovered a TRUE seed if the cipher program
draws its coin from the same generator, or maps keys differently? Best case for the old pipelines: the true seed is handed to stage 2,
with the key list the old code used (consecutive key calls only). Pass = mean trigram log-prob > -3.0 over 150 runes (the T21 bar)."""
import sys, random, json, numpy as np; sys.path.insert(0, '.'); import bsplib as B
seq = B.SEQ_L
T = np.full((29,29,29), 0.1); np.add.at(T, (seq[:-2], seq[1:-1], seq[2:]), 1); LT3 = np.log(T / T.sum(2, keepdims=True))
Bg = np.full((29,29), 0.1); np.add.at(Bg, (seq[:-1], seq[1:]), 1); LT2 = np.log(Bg / Bg.sum(1, keepdims=True))
def pfun(mode, c, k): return (c-k) % 29 if mode == 0 else ((c+k) % 29 if mode == 1 else (k-c) % 29)
def lmstep(dec, x):
    if len(dec) >= 2: return LT3[dec[-2], dec[-1], x]
    if len(dec) == 1: return LT2[dec[-1], x]
    return -3.37
# ---- t17_dec.decode / decode3, verbatim logic (literal-F branch dropped: LP2 has no literal-F excess) ----
def decode(cipher, keys, mode, beam=16):
    states = [(0.0, 0, [], None)]
    for c in cipher:
        new = []
        for sc, j, dec, prev in states:
            if j+2 >= len(keys): continue
            p = pfun(mode, c, keys[j]); new.append((sc+lmstep(dec, p), j+1, dec+[p], c))
            if prev is not None:
                p2 = pfun(mode, c, keys[j+1]); p_rej = pfun(mode, prev, keys[j])
                if p2 == p_rej: new.append((sc+lmstep(dec, p2), j+2, dec+[p2], c))
        new.sort(key=lambda s: -s[0]); states = new[:beam]
    return (states[0][0]/len(cipher), states[0][2]) if states else (-99.0, [])
def decode3(cipher, keys, mode, beam=24, maxrej=3):
    states = [(0.0, 0, [], None)]
    for c in cipher:
        new = []
        for sc, j, dec, prev in states:
            if j+2*maxrej+2 >= len(keys): continue
            p = pfun(mode, c, keys[j]); new.append((sc+lmstep(dec, p), j+1, dec+[p], c))
            if prev is not None:
                p_rej = pfun(mode, prev, keys[j]); r = 1
                while r <= maxrej:
                    if r > 1 and pfun(mode, prev, keys[j+r-1]) != p_rej: break
                    p2 = pfun(mode, c, keys[j+r])
                    if p2 == p_rej: new.append((sc+lmstep(dec, p2), j+r+1, dec+[p2], c))
                    r += 1
                r = 1; jj = j
                while r <= maxrej:
                    if pfun(mode, prev, keys[jj]) != p_rej: break
                    p2 = pfun(mode, c, keys[jj+2])
                    if p2 == p_rej: new.append((sc+lmstep(dec, p2), jj+3, dec+[p2], c))
                    jj += 2; r += 1
        new.sort(key=lambda s: -s[0]); states = new[:beam]
    return (states[0][0]/len(cipher), states[0][2]) if states else (-99.0, [])
def keylist(fam, W, m, n=600):
    import ctypes
    out = []; pos = 0
    for _ in range(n):
        k = ctypes.c_int(); pos = B.lib.keycall_ext(m, W.ctypes.data_as(ctypes.c_void_p), pos, ctypes.byref(k))
        if pos < 0: break
        out.append(k.value)
    return out
# old mode convention: 'sub' p = c - k, i.e. our mode 0 (c = p + k)
rng = random.Random(120); REPS = 30; res = {}
for fam in ('py3', 'php7', 'java', 'perl', 'glibc', 'msvc'):
    for prog in B.programs(fam):
        m, cf, cm = prog; ok1 = ok3 = new = 0; sc1 = []; sc3 = []
        for r in range(REPS):
            seed = rng.randrange(1 << 31); W = B.raw(fam, B.init_words(fam, seed))
            pl = B.holmes(150, rng); ext = np.array([rng.random() for _ in range(200)])
            c, _ = B.encrypt(prog, 0, W, pl, 0.8, ext); keys = keylist(fam, W, m)
            s1, _ = decode(list(c), keys, 0); s3, _ = decode3(list(c), keys, 0)
            ok1 += s1 > -3.0; ok3 += s3 > -3.0; sc1.append(s1); sc3.append(s3)
        res['%s map%d cm%d' % (fam, m, cm)] = dict(decode_T21=ok1/REPS, decode3_T24rescore=ok3/REPS, med1=float(np.median(sc1)), med3=float(np.median(sc3)))
        print(fam, prog, 'T21 decode %.2f  decode3 %.2f  (median %.2f / %.2f)' % (ok1/REPS, ok3/REPS, np.median(sc1), np.median(sc3)), flush=True)
json.dump(res, open('../results/audit_old_decoders.json', 'w'), indent=1)
