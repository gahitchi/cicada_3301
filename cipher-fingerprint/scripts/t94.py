"""T94 escape vs key (see ../PREREG_T94_escape_vs_key.md). Uses short-word-cribs swlib read-only."""
import os, sys, json, random, numpy as np
os.environ['KJV'] = '/tmp/claude-0/-home-claude/556963f7-4153-532b-af83-29e5022ea380/scratchpad/kjv_30.txt'
sys.path.insert(0, '/mnt/project-files/short-word-cribs/scripts')
import swlib as L
import fplib as F
rows, DS, U = L.real_dataset(); PR = L.priors(rows)
c = F.REAL; N = F.N
slot = {}
for wi, w in enumerate(DS['words']):
    for r in range(w['L']): slot[w['start'] + r] = (wi, r)
cribs = sorted(slot)
esc = [i for i in range(1, N) if c[i] == c[i - 1] and i in slot]
pairs_all = [i for i in cribs if i - 1 in slot and slot[i - 1][0] == slot[i][0]]
esc_pairs = [i for i in esc if i in pairs_all]
VOW = [L.L2I[x] for x in 'A E I O U Y EO OE AE IA EA'.split()]
def keymass(i, m, cv=None):
    """vector over key values: prior mass of k(c_i, p_i) at slot i (c_i may be overridden)"""
    wi, r = slot[i]; w = DS['words'][wi]; C, P = PR[w['L']]
    cc = c[i] if cv is None else cv
    return np.bincount(L.implied_key(m, np.full(len(C), cc), C[:, r]), P, minlength=29)
def pairdiff(i, m, cv=None):
    wi, r = slot[i]; w = DS['words'][wi]; C, P = PR[w['L']]
    ci = c[i] if cv is None else cv[1]; cp = c[i - 1] if cv is None else cv[0]
    k1 = L.implied_key(m, np.full(len(C), ci), C[:, r]); k0 = L.implied_key(m, np.full(len(C), cp), C[:, r - 1])
    return np.bincount((k1 - k0) % 29, P, minlength=29)
def h1stat(M, size):
    # M: [n, 29] per-escape key masses; maximise sum log(29/size * M[:,K].sum(1)) over |K| = size (greedy + swaps)
    K = []
    for _ in range(size):
        best = max((v for v in range(29) if v not in K), key=lambda v: np.log(M[:, K + [v]].sum(1) + 1e-12).sum()); K.append(best)
    f = lambda K: np.log(29 / size * M[:, K].sum(1) + 1e-12).sum()
    cur = f(K); imp = True
    while imp:
        imp = False
        for a in range(size):
            for v in range(29):
                if v in K: continue
                K2 = K[:a] + [v] + K[a + 1:]; s = f(K2)
                if s > cur + 1e-9: K, cur, imp = K2, s, True
    return float(cur), sorted(K)
D5 = [0, 1, 2, 27, 28]
def h2stat(Dm, D): return float(np.log(29 / len(D) * Dm[:, D].sum(1) + 1e-12).sum())
def stats(E, EP, override=None):
    out = {}
    for m in ('vig', 'beau'):
        M = np.array([keymass(i, m) for i in E]) if override is None else override['M'][m]
        for s in (6, 7): out['H1 %s |K|=%d' % (m, s)] = h1stat(M, s)[0]
        Dm = np.array([pairdiff(i, m, (0, 0)) for i in EP]) if override is None else override['D'][m]   # evaluated as a doublet (c[i-1] == c[i])
        out['H2 %s D={0}' % m] = h2stat(Dm, [0]); out['H2 %s D=+-2' % m] = h2stat(Dm, D5)
    if override is None:
        pr = []
        for i in E:
            wi, r = slot[i]; C, P = PR[DS['words'][wi]['L']]; pr.append((P[C[:, r] == 0].sum(), P[np.isin(C[:, r], VOW)].sum()))
        pr = np.array(pr); out['H3 plain F'] = float(pr[:, 0].mean()); out['H3 plain vowel'] = float(pr[:, 1].mean())
    return out
if __name__ == '__main__':
    print('escapes on cribs', len(esc), 'same-word pairs', len(esc_pairs), 'crib runes', len(cribs), 'same-word crib pairs', len(pairs_all))
    rng = random.Random(94); NN = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    real = stats(esc, esc_pairs)
    nul = [stats(rng.sample(cribs, len(esc)), rng.sample(pairs_all, len(esc_pairs))) for _ in range(NN)]
    res = {}
    for k, v in real.items():
        a = np.array([x[k] for x in nul]); res[k] = dict(real=v, null_mean=float(a.mean()), P=float((1 + (a >= v).sum()) / (NN + 1)))
    # H3 two-sided
    for k in ('H3 plain F', 'H3 plain vowel'):
        a = np.array([x[k] for x in nul]); v = real[k]; res[k]['P_low'] = float((1 + (a <= v).sum()) / (NN + 1))
    # power: plants on the real escape slots
    pw = {}
    for m in ('vig',):
        hits1 = hits2 = 0
        n1 = np.array([x['H1 %s |K|=6' % m] for x in nul]); n2 = np.array([x['H2 %s D={0}' % m] for x in nul])
        thr1 = np.quantile(n1, 0.999); thr2 = np.quantile(n2, 0.999)
        for t in range(300):
            K = rng.sample(range(29), 6); Ms = []; Ds = []
            for i in esc:
                wi, r = slot[i]; C, P = PR[DS['words'][wi]['L']]; j = rng.choices(range(len(C)), P)[0]
                cv = (C[j, r] + rng.choice(K)) % 29 if m == 'vig' else (rng.choice(K) - C[j, r]) % 29
                Ms.append(keymass(i, m, cv))
            # planted H2 D={0}: escapes only where the key did not change, i.e. where the plaintext doubled; escape slots drawn
            # from all same-word crib pairs with probability = prior P(p[i-1] == p[i]) at that slot
            wts = []
            for i in pairs_all:
                wi, r = slot[i]; C, P = PR[DS['words'][wi]['L']]; wts.append(P[C[:, r - 1] == C[:, r]].sum() + 1e-12)
            for i in rng.choices(pairs_all, wts, k=len(esc_pairs)): Ds.append(pairdiff(i, m, (0, 0)))
            hits1 += h1stat(np.array(Ms), 6)[0] > thr1; hits2 += h2stat(np.array(Ds), [0]) > thr2
        pw[m] = dict(H1_K6=hits1 / 300, H2_D0=hits2 / 300)
    print(json.dumps(res, indent=1)); print('power', pw)
    json.dump(dict(n_escapes_on_cribs=len(esc), n_same_word=len(esc_pairs), results=res, power=pw), open(F.HERE + '/results/t94.json', 'w'), indent=1)
