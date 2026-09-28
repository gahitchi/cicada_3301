"""T33 twisted periodicity: d = c[i+T] - a*c[i] (forward) and c[S-i] - a*c[i] (mirror); chain form on u=(dc-1) mod 28."""
import numpy as np, json, sys
from scipy.stats import chi2 as CHI
from crlib import *

def scan_fwd(x, m, Tmax, amin=1):
    n = len(x); A = np.arange(amin, m)[:, None]; best = []
    off = (np.arange(len(A)) * m)[:, None]
    for T in range(1, Tmax + 1):
        d = (x[None, T:] - A * x[None, :n - T]) % m
        h = np.bincount((d + off).ravel(), minlength=len(A) * m).reshape(len(A), m)
        N = n - T; e = N / m
        ch = ((h - e) ** 2 / e).sum(1)
        best.append((T, ch))
    return best

def scan_mir(x, m, smin=200):
    n = len(x); A = np.arange(1, m)[:, None]; off = (np.arange(m - 1) * m)[:, None]; out = []
    for S in range(smin, 2 * n - 2 - smin + 1):
        lo = max(0, S - (n - 1)); hi = min(n - 1, S)  # i in [lo,hi], j=S-i, use i<j pairs
        i = np.arange(lo, hi + 1); i = i[i < S - i]
        if len(i) < smin // 2: continue
        d = (x[None, S - i] - A * x[None, i]) % m
        h = np.bincount((d + off).ravel(), minlength=(m - 1) * m).reshape(m - 1, m)
        e = len(i) / m; out.append((S, ((h - e) ** 2 / e).sum(1)))
    return out

def summarize(res, m, label):
    allp = []; top = []
    for key, ch in res:
        p = CHI.sf(ch, m - 1)
        for a, pv in enumerate(p):
            if key == 1 and a == 0 and label.endswith('fwd'): continue  # T=1,a=1 is the known doublet deficit
            top.append((pv, key, a + 1))
    top.sort(); ncell = len(top)
    return {'label': label, 'cells': ncell, 'bar_p': 0.01 / ncell, 'min_p': top[0][0],
            'pass': bool(top[0][0] < 0.01 / ncell), 'top5': [(float(p), int(k), int(a)) for p, k, a in top[:5]],
            'leads_p<1e-3_expected': ncell * 1e-3, 'leads_p<1e-3': sum(1 for t in top if t[0] < 1e-3)}

if __name__ == '__main__':
    mode = sys.argv[1]
    c, page, word = load_lp2()
    out = {}
    if mode == 'real':
        streams = {'real': c}
    elif mode == 'null':
        streams = {f'null{s}': null_stream(len(c), seed=200 + s) for s in range(3)}
    else:  # controls
        ew = english_words(14000, start=50000); rng = np.random.default_rng(7)
        def irred(t):  # x^3 - t0 x^2 - t1 x - t2 has no root in GF(29)
            return all((x**3 - t[0]*x*x - t[1]*x - t[2]) % 29 for x in range(29))
        while True:
            taps = rng.integers(1, 29, size=3)
            if irred(taps): break
        seed = rng.integers(29, size=3)
        K = list(seed)
        for j in range(3, 40000): K.append(int((taps[0]*K[j-1] + taps[1]*K[j-2] + taps[2]*K[j-3]) % 29))
        K = np.array(K); R = rng.integers(29, size=40000); R2 = R.copy()
        for j in range(1000, 40000): R2[j] = (7 * R2[j - 1000] + 3) % 29
        streams = {}
        for nm, key in (('lfsr3', K), ('reuse1000x7', R2)):
            # (a) drift: key skip on redraw; (b) no drift: redraw uses +1 bump that does not consume key
            streams[nm + '_drift'] = encrypt(ew, lambda j, key=key: key[j], f_literal=False)[0][:12956]
            cc = []; prev = -1; rr = np.random.default_rng(3); pe = np.concatenate([np.array(w) for w in ew])
            for j, p in enumerate(pe[:12956]):
                x = (p + key[j]) % 29
                while x == prev and rr.random() > 0.18: x = (x + 1 + rr.integers(28)) % 29
                cc.append(x); prev = x
            streams[nm + '_nodrift'] = np.array(cc)
        out['control_params'] = {'taps': taps.tolist(), 'seed': seed.tolist()}
    for nm, x in streams.items():
        out[nm + '_fwd'] = summarize(scan_fwd(x, 29, 6000), 29, nm + ' fwd')
        print(out[nm + '_fwd'], flush=True)
        if mode != 'controls':
            u = (np.diff(x) - 1) % 28
            out[nm + '_chain'] = summarize(scan_fwd(u, 28, 6000), 28, nm + ' chain')
            print(out[nm + '_chain'], flush=True)
            out[nm + '_mir'] = summarize(scan_mir(x, 29), 29, nm + ' mirror')
            print(out[nm + '_mir'], flush=True)
    json.dump(out, open(f'../results/t33_{mode}.json', 'w'), indent=1, default=float)
