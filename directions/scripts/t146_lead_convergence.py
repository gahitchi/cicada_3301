"""T146: do the logged leads converge (shared places, common centre, matching spacings)? See ../PREREG_T146_lead_convergence.md.
Usage: python3 t146_lead_convergence.py"""
import json, random, itertools, sys
import numpy as np
N = 12956; M = 20000; OUT = '/mnt/project-files/directions/t146'
import os; os.makedirs(OUT, exist_ok=True)
LEADS = {'A': [5448, 12001, 6555, 12950, 6985, 8016, 10671, 12764], 'B': [9811, 12522], 'C': [3162], 'D': [8059, 9519],
         'E': [7236, 7268], 'F': [8513]}                     # E is an interval (start, end)
sys.path.insert(0, '/mnt/project-files/cipher-fingerprint/scripts'); import fplib as Fp
G = np.array([i for i in range(5, N) if Fp.REAL[i] == Fp.REAL[i - 5] and Fp.WORD[i] == Fp.WORD[i - 5]])
assert len(G) == 104
SP = {'A': [6553, 6395, 1031, 2093], 'B': [2711], 'D': [1460], 'R3': [142], 'R28': [5], 'R24': [729, 1145, 1729, 9, 1894, 1021, 1524, 1589, 3316]}
W1, T2, TS, W5 = 22, 10, 2, 22
MIR = (6308, 6343)

def dist(X, Y, L):
    a, b = L[X], L[Y]
    def iv(K, v): return (v[0], v[1]) if K == 'E' else None
    best = 10**9
    for x in (a if X != 'E' else [None]):
        for y in (b if Y != 'E' else [None]):
            if X == 'E': d = 0 if L['E'][0] <= y <= L['E'][1] else min(abs(y - L['E'][0]), abs(y - L['E'][1]))
            elif Y == 'E': d = 0 if L['E'][0] <= x <= L['E'][1] else min(abs(x - L['E'][0]), abs(x - L['E'][1]))
            else: d = abs(x - y)
            best = min(best, d)
    return best
def anchors(L):
    out = []
    for k, v in L.items(): out += [(x, k) for x in ([(v[0] + v[1]) // 2] if k == 'E' else v)]
    return out
def S1(L): return sum(dist(X, Y, L) <= W1 for X, Y in itertools.combinations(sorted(L), 2))
def pairsums(L):
    an = anchors(L); return sorted((a[0] + b[0], ''.join(sorted({a[1], b[1]}))) for a, b in itertools.combinations(an, 2))
def S2(L):
    ps = pairsums(L); best = 0; j = 0
    for i in range(len(ps)):
        while ps[i][0] - ps[j][0] > 2 * T2: j += 1
        best = max(best, len({lab for _, lab in ps[j:i + 1]}))
    return best
def S2m(L):
    return len({lab for s, lab in pairsums(L) if MIR[0] <= s <= MIR[1] and 'C' not in lab})
def S3(sp):
    n = 0
    for X, Y in itertools.combinations(sorted(sp), 2):
        for s in sp[X]:
            for t in sp[Y]: n += abs(s - t) <= TS
    return n
def S5(L, g):
    n = 0
    for e in g:
        hit = False
        for k, v in L.items():
            if k == 'E': hit |= v[0] - W5 <= e <= v[1] + W5
            else: hit |= any(abs(e - x) <= W5 for x in v)
        n += hit
    return n
def stats(L, sp, g): return dict(S1=S1(L), S2=S2(L), S2m=S2m(L), S3=S3(sp), S5=S5(L, g))
def shift(L, rng):
    out = {}
    for k, v in L.items():
        lo, hi = -min(v), N - 1 - max(v); r = rng.randint(lo, hi); out[k] = [x + r for x in v]
    return out
def null_sp(rng):
    rd = lambda: abs(rng.randrange(N) - rng.randrange(N))
    cuts = sorted(rng.sample(range(1, N), 8)); seg = list(np.diff([0] + cuts + [N]))
    return {'A': [rd() for _ in range(4)], 'B': [rd()], 'D': [rd()], 'R3': [rng.randint(2, 200)], 'R28': [rng.randint(1, 12)], 'R24': seg}
def null_dist(rng, L0):
    rows = []
    for _ in range(M):
        rows.append(stats(shift(L0, rng), null_sp(rng), (G + rng.randrange(N)) % N))
    return rows
def evaluate(real, rows):
    keys = list(real); arr = {k: np.array([r[k] for r in rows]) for k in keys}
    P = {k: (1 + (arr[k] >= real[k]).sum()) / (1 + M) for k in keys}
    # null min-P via ranks within the null
    pn = np.ones(M)
    for k in keys:
        srt = np.sort(arr[k]); ge = M - np.searchsorted(srt, arr[k], side='left'); pn = np.minimum(pn, ge / M)
    fam = (1 + (pn <= min(P.values())).sum()) / (1 + M)
    return P, fam
if __name__ == '__main__':
    rng = random.Random(146); rows = null_dist(rng, LEADS)
    summ = {k: dict(mean=float(np.mean([r[k] for r in rows])), q99=float(np.quantile([r[k] for r in rows], 0.99))) for k in rows[0]}
    print('null', summ, flush=True)
    res = {'null': summ, 'controls': {}}
    # controls (positions changed as pre-registered; same null)
    def mv(L, k, d): L = {kk: list(v) for kk, v in L.items()}; L[k] = [x + d for x in L[k]]; return L
    c1 = mv(LEADS, 'B', 6985 + 10 - 9811); c1 = mv(c1, 'D', 3162 + 10 - 8059); c1 = mv(c1, 'F', 7236 - 10 - 8513)
    c0 = 5000
    c2 = mv(LEADS, 'B', c0 - (9811 + 12522) // 2); c2 = mv(c2, 'D', c0 + 1 - (8059 + 9519) // 2); c2 = mv(c2, 'A', c0 - 1 - (6985 + 8016) // 2)
    sp3 = {k: list(v) for k, v in SP.items()}; sp3['D'] = [2712]; sp3['A'] = [6553, 6395, 1729, 2093]
    for name, L, sp in (('colocation', c1, SP), ('common_centre', c2, SP), ('spacing', LEADS, sp3)):
        st = stats(L, sp, G); P, fam = evaluate(st, rows); res['controls'][name] = dict(stats=st, P=P, family_P=fam)
        print('CONTROL', name, st, {k: round(v, 5) for k, v in P.items()}, 'family P %.5f' % fam, 'PASS' if fam < 0.01 else 'FAIL', flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == 'controls_only':
        json.dump(res, open(OUT + '/controls.json', 'w'), indent=1, default=float); sys.exit()
    st = stats(LEADS, SP, G); P, fam = evaluate(st, rows)
    noC = {k: v for k, v in LEADS.items() if k != 'C'}
    rows_noC = null_dist(random.Random(1460), noC); stC = stats(noC, SP, G); PC, famC = evaluate(stC, rows_noC)
    res['real'] = dict(stats=st, P=P, family_P=fam, PASS=fam < 0.01); res['real_without_C'] = dict(stats=stC, P=PC, family_P=famC)
    print('REAL', st, {k: round(v, 5) for k, v in P.items()}, 'family P %.5f' % fam, 'PASS' if fam < 0.01 else 'NULL')
    print('REAL without C', stC, {k: round(v, 5) for k, v in PC.items()}, 'family P %.5f' % famC)
    # descriptive: what is close to what
    det = dict(close_pairs=[(X, Y, dist(X, Y, LEADS)) for X, Y in itertools.combinations(sorted(LEADS), 2)],
               mirror_sums=[(s, lab) for s, lab in pairsums(LEADS) if 6200 <= s <= 6450],
               spacing_near=[(X, s, Y, t) for X, Y in itertools.combinations(sorted(SP), 2) for s in SP[X] for t in SP[Y] if abs(s - t) <= 20],
               G_near=[int(e) for e in G if any((LEADS['E'][0] - 22 <= e <= LEADS['E'][1] + 22) if k == 'E' else any(abs(e - x) <= 22 for x in v) for k, v in LEADS.items())])
    res['descriptive'] = det; print('descriptive', det)
    json.dump(res, open(OUT + '/t146.json', 'w'), indent=1, default=float)
