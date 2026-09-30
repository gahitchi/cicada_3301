"""T147 two-ended decoder for the T151 mirror (see ../PREREG_T147_mirror_decoder.md).
python3 t147.py controls|nulls|real|all MODE [procs]   (MODE word|letter)"""
import sys, os, json, random, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/mnt/project-files/directions/scripts'); sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts')
import fplib as F
import t147lm as M
RES = '/mnt/project-files/directions/t147'; os.makedirs(RES, exist_ok=True)
N = F.N; A_REAL = 21; EPS = 0.028; BEAM = 20000; KGAP = 4
WS = np.r_[True, F.WORD[1:] != F.WORD[:-1]]; WE = np.r_[F.WORD[1:] != F.WORD[:-1], True]; WL = F.WLEN[F.WORD]
I0 = int(F.WSTART[np.argmin(np.abs(F.WSTART - 1715))]); I1 = 3140; SWIN = (6318, 6350)
C4 = 29 ** 4
_LM = {}
def lm(mode):
    if mode not in _LM:
        if mode == 'word':
            z = np.load(M.OUT + '/word.npz'); _LM[mode] = {k: z[k] for k in z.files}
        else:
            z = np.load(M.OUT + '/letter5.npz'); _LM[mode] = {k: z[k] for k in z.files}
    return _LM[mode]
def trans(L, side, st, x):
    """next state and log-prob for letters x from states st (broadcast)."""
    if 'F_nxt' in L:
        return L[side + '_nxt'][st, x], L[side + '_lp'][st, x]
    h = st.astype(np.int64) * 29 + x; return (h % C4).astype(np.int32), L[side + '_lp'][h]
def ctx0():
    h = 0
    for ch in 'THAT': h = h * 29 + F.L2I[ch]
    return h
def decode(c, a, i0, i1, swin, mode, beam=BEAM, eps=EPS, K=KGAP, breaks=True):
    L = lm(mode); word = mode == 'word'
    Sv = np.arange(swin[0], swin[1] + 1, dtype=np.int64); nB = len(Sv)
    Ls = np.zeros(nB, np.int32); Rs = np.zeros(nB, np.int32); sc = np.zeros(nB)
    if not word: Ls[:] = ctx0(); Rs[:] = ctx0()
    lM, lG = np.log(1 - 2 * eps), np.log(eps); X = np.arange(29); L29 = np.log(29)    # Amendment 1: log-LR vs the null, log 29 per matched pair
    hist = []
    for i in range(i0, i1 + 1):
        if word and WS[i]: Ls[:] = L['F_root'][WL[i]]
        r = Sv - i
        R0 = Rs.copy()
        if word:
            m = WE[r]; R0[m] = L['R_root'][WL[r[m]]]
        nL, lL = trans(L, 'F', Ls[:, None], X[None, :])                     # (B,29)
        s = (c[i] + c[r] - a) % 29; y = (s[:, None] - X[None, :]) % 29
        nR, lR = trans(L, 'R', R0[:, None], y)
        scM = sc[:, None] + lL + lR + lM + L29
        scG = sc[:, None] + lL + lG
        lpR0 = L['R_lp'][R0] if word else L['R_lp'][(R0.astype(np.int64)[:, None] * 29 + X[None, :])]
        z = np.argpartition(-lpR0, K - 1, axis=1)[:, :K]                    # right-gap letters: top K
        R1, lz = trans(L, 'R', R0[:, None], z)
        r1 = r - 1
        if word:
            m = WE[r1]; R1 = np.where(m[:, None], L['R_root'][WL[r1]][:, None], R1)
        s1 = (c[i] + c[r1] - a) % 29; y1 = (s1[:, None, None] - X[None, None, :]) % 29
        nR1, lR1 = trans(L, 'R', R1[:, :, None], y1)
        scR = sc[:, None, None] + lz[:, :, None] + lL[:, None, :] + lR1 + lG + L29
        allsc = np.concatenate([scM.ravel(), scG.ravel(), scR.ravel()])
        allsc[~np.isfinite(allsc)] = -np.inf
        nb = len(sc); kM, kG = nb * 29, nb * 29
        top = min(3 * beam, int(np.isfinite(allsc).sum()))
        sel = np.argpartition(-allsc, top - 1)[:top]
        sel = sel[np.isfinite(allsc[sel])]
        mv = np.where(sel < kM, 0, np.where(sel < kM + kG, 1, 2)).astype(np.int8)
        par = np.empty(len(sel), np.int64); xs = np.empty(len(sel), np.int64); ks = np.zeros(len(sel), np.int64)
        q = sel[mv == 0]; par[mv == 0] = q // 29; xs[mv == 0] = q % 29
        q = sel[mv == 1] - kM; par[mv == 1] = q // 29; xs[mv == 1] = q % 29
        q = sel[mv == 2] - kM - kG; par[mv == 2] = q // (K * 29); ks[mv == 2] = (q // 29) % K; xs[mv == 2] = q % 29
        newL = nL[par, xs]
        newR = np.where(mv == 0, nR[par, xs], np.where(mv == 1, R0[par], nR1[par, ks, xs]))
        newS = Sv[par] + np.where(mv == 0, 0, np.where(mv == 1, 1, -1))
        yy = np.where(mv == 0, y[par, xs], np.where(mv == 2, y1[par, 0, xs], -1)).astype(np.int8)
        zz = np.where(mv == 2, z[par, ks], -1).astype(np.int8)
        rr = np.where(mv == 2, r1[par], r[par]).astype(np.int16)
        newsc = allsc[sel]
        key = (newL.astype(np.int64) * (2 ** 21) + newR.astype(np.int64)) * 4096 + (newS - swin[0] + 2048)
        o = np.argsort(-newsc, kind='stable'); _, first = np.unique(key[o], return_index=True); keep = o[first]
        keep = keep[np.argsort(-newsc[keep])][:beam]
        Ls, Rs, Sv, sc = newL[keep].astype(np.int32), newR[keep].astype(np.int32), newS[keep], newsc[keep]
        hist.append((par[keep].astype(np.int32), mv[keep], xs[keep].astype(np.int8), yy[keep], zz[keep], rr[keep]))
    b = int(np.argmax(sc)); best = float(sc[b]); Sfin = int(Sv[b])
    left = {}; right = {}; moves = [0, 0, 0]
    for k in range(len(hist) - 1, -1, -1):
        par, mv, xs, yy, zz, rr = (h[b] for h in hist[k]); i = i0 + k
        left[i] = int(xs); moves[int(mv)] += 1
        if mv == 0: right[int(rr)] = int(yy)
        if mv == 2: right[int(rr)] = int(yy); right[int(rr) + 1] = int(zz)
        b = int(par)
    return dict(score=best, S_final=Sfin, moves=moves, left=left, right=right)
def lat(xs): return ''.join(F.LAT[x] if len(F.LAT[x]) == 1 else F.LAT[x][0] for x in xs)
def render(res, wordlevel=True):
    li = sorted(res['left']); ri = sorted(res['right'], reverse=True)
    def words(idx, d):
        out, cur, last = [], '', None
        for i in idx:
            if last is not None and F.WORD[i] != F.WORD[last]: out.append(cur); cur = ''
            ch = F.LAT[d[i]]; cur += ch if len(ch) == 1 else ch[0]; last = i
        out.append(cur); return ' '.join(out)
    return words(li, res['left']), words(ri[::-1], res['right'])
# ---------------- controls / synthetic nulls ----------------
def encrypt(p, K, q, rng):
    c = np.zeros(N, np.int64); kidx = np.zeros(N, np.int64); t = 0
    for i in range(N):
        k = K[t]; ti = t; t += 1; x = (p[i] + k) % 29
        if i and x == c[i - 1] and rng.random() < q:
            while x == c[i - 1]: k = K[t]; ti = t; t += 1; x = (p[i] + k) % 29
        c[i] = x; kidx[i] = ti
    return c, kidx
_HB = None
def holmes_pool():
    global _HB
    if _HB is None:
        import collections
        by = collections.defaultdict(list); seq = []
        for w in M.holmes_words():
            r = M.lrunes(w)
            if r: by[len(r)].append(r); seq += r
        _HB = (by, np.array(seq, np.int64))
    return _HB
def plain(mode, rng):
    by, seq = holmes_pool()
    if mode == 'word': return F.plaintext(by, rng)
    a = rng.randrange(len(seq) - N - 1); return seq[a:a + N].copy()
def synth(mode, seed, mirror):
    rng = random.Random(seed); p = plain(mode, rng)
    K = [rng.randrange(29) for _ in range(15000)]; Mc = None
    if mirror:
        Mc = 6500 + rng.randrange(-30, 31)
        for j in range(Mc // 2): K[Mc - j] = (A_REAL - K[j]) % 29
    c, kidx = encrypt(p, K, 0.8, rng)
    info = dict(seed=seed)
    if mirror:
        pos = {int(t): i for i, t in enumerate(kidx)}; j0 = int(kidx[I0]); t = Mc - j0
        while t not in pos: t -= 1
        St = I0 + pos[t]; off = rng.randrange(-8, 9); info.update(M=Mc, S_true=St, swin=(St + off - 16, St + off + 16))
    else: info['swin'] = SWIN
    return p, c, info
def accuracy(res, p):
    l = np.mean([p[i] == x for i, x in res['left'].items()]); r = np.mean([p[i] == x for i, x in res['right'].items()])
    return float(l), float(r)
def job(spec):
    kind, mode, arg = spec; t0 = time.time()
    if kind in ('control', 'synth'):
        p, c, info = synth(mode, arg, kind == 'control')
        res = decode(c, A_REAL, I0, I1, info['swin'], mode)
        info['acc_left'], info['acc_right'] = accuracy(res, p)
    elif kind == 'wrong_a':
        res = decode(F.REAL, arg, I0, I1, SWIN, mode); info = dict(a=arg)
    elif kind == 'wrong_centre':
        res = decode(F.REAL, A_REAL, I0, I1, (SWIN[0] + arg, SWIN[1] + arg), mode); info = dict(dS=arg)
    elif kind == 'real':
        res = decode(F.REAL, A_REAL, I0, I1, SWIN, mode); info = {}
    lw, rw = render(res)
    info.update(kind=kind, mode=mode, score=res['score'], S_final=res['S_final'], moves=res['moves'], secs=round(time.time() - t0),
                left_text=lw[:600], right_text=rw[-600:])
    if kind == 'real': info.update(left_full=lw, right_full=rw)
    return info
def specs(what, mode):
    out = []
    if what in ('controls', 'all'): out += [('control', mode, 1000 + k) for k in range(4)]
    if what in ('nulls', 'all'):
        out += [('wrong_a', mode, a) for a in (3, 8, 13, 17, 26)] + [('wrong_centre', mode, d) for d in (700, 1400, 2100, 2800, 3500, 4200)]
        out += [('synth', mode, 2000 + k) for k in range(6)]
    if what in ('real', 'all'): out += [('real', mode, None)]
    return out
if __name__ == '__main__':
    what, mode = sys.argv[1], sys.argv[2]; procs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    if what == 'time':
        t0 = time.time(); p, c, info = synth(mode, 1000, True); r = decode(c, A_REAL, I0, I0 + int(sys.argv[3]), info['swin'], mode)
        print(info, r['score'], r['moves'], accuracy(r, p), round(time.time() - t0, 1)); print(*render(r), sep='\n'); sys.exit()
    fn = RES + '/%s_%s.json' % (what, mode); out = []
    with Pool(procs) as P:
        for info in P.imap_unordered(job, specs(what, mode)):
            out.append(info); print({k: v for k, v in info.items() if k not in ('left_full', 'right_full', 'left_text', 'right_text')}, flush=True)
            json.dump(out, open(fn, 'w'), indent=1)
