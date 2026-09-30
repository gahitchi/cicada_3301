"""T95 surviving doublets on a block grid? (see ../PREREG_T95_doublet_blocks.md)"""
import csv, json, numpy as np, fplib as F
CH = [r for r in csv.DictReader(open(F.ROOT + '/atomic/chars.csv'))]
U = [r for r in CH if r['part'] == 'LP2' and not (r['kind'] == 'rune' and r['solved'] == 'True')]
# restrict to the unsolved LP2 region: from the first unsolved rune to the last
gids = [int(r['gid']) for r in F._R]; lo, hi = min(gids), max(gids)
reg = [r for r in CH if lo <= int(r['gid']) <= hi]
assert [int(r['gid']) for r in reg if r['kind'] == 'rune'] == gids
pos_all = {int(r['gid']): k for k, r in enumerate(reg)}
sub = [r for r in reg if r['kind'] in ('rune', 'word_sep', 'clause_sep')]; pos_sub = {int(r['gid']): k for k, r in enumerate(sub)}
def restart(rows, key):
    out, cnt, prev = {}, 0, None
    for r in rows:
        if r[key] != prev: cnt = 0; prev = r[key]
        out[int(r['gid'])] = cnt; cnt += 1
    return out
runes_rows = [r for r in reg if r['kind'] == 'rune']
CONV = {
 'C1 rune global': {g: i for i, g in enumerate(gids)},
 'C2 rune per segment': restart(runes_rows, 'segment'),
 'C3 rune per page': restart(runes_rows, 'page'),
 'C4 rune per line': restart(runes_rows, 'line_gid'),
 'C5 rune+sep global': pos_sub,
 'C6 rune+sep per page': restart(sub, 'page'),
 'C7 rune+sep per line': restart(sub, 'line_gid'),
 'C8 all chars global': pos_all}
KS = range(2, 13)
c = F.REAL
surv = [i for i in range(1, F.N) if c[i] == c[i - 1]]
IDX = {name: np.array([m[g] for g in gids]) for name, m in CONV.items()}   # convention index for every stream rune
def s1(P):
    return {(n, k): int(np.bincount(IDX[n][P] % k, minlength=k).max()) for n in CONV for k in KS}
def s2(P):
    g = np.diff(np.sort(P)); return {k: float((g % k == 0).mean()) for k in KS}
if __name__ == '__main__':
    rng = np.random.default_rng(95); NN = 20000
    real1 = s1(np.array(surv)); real2 = s2(np.array(surv))
    nul1 = []; nul2 = []
    for _ in range(NN):
        P = rng.choice(np.arange(1, F.N), size=len(surv), replace=False); nul1.append(s1(P)); nul2.append(s2(P))
    keys = list(real1); A = np.array([[x[k] for k in keys] for x in nul1], float)
    mu, sd = A.mean(0), A.std(0); zr = (np.array([real1[k] for k in keys]) - mu) / sd; zn = ((A - mu) / sd).max(1)
    j = int(zr.argmax()); Pfam = (1 + (zn >= zr[j]).sum()) / (NN + 1)
    B = np.array([[x[k] for k in KS] for x in nul2]); m2, s2d = B.mean(0), B.std(0)
    zr2 = (np.array([real2[k] for k in KS]) - m2) / s2d; zn2 = ((B - m2) / s2d).max(1); j2 = int(zr2.argmax()); P2 = (1 + (zn2 >= zr2[j2]).sum()) / (NN + 1)
    # power: plant a block rule (all survivors in one class) and a 50% version under C1 k=5
    allpos = np.arange(1, F.N); cls = allpos[IDX['C1 rune global'][allpos] % 5 == 0]
    thr = np.quantile(zn, 0.99); pw = {}
    for frac in (1.0, 0.5, 0.35):
        hits = 0
        for _ in range(200):
            nb = int(round(frac * len(surv))); P = np.concatenate([rng.choice(cls, nb, replace=False), rng.choice(allpos, len(surv) - nb, replace=False)])
            v = s1(P); z = ((np.array([v[k] for k in keys]) - mu) / sd).max(); hits += z > thr
        pw[frac] = hits / 200
    top = sorted(range(len(keys)), key=lambda i: -zr[i])[:6]
    out = dict(n_survivors=len(surv), S1_best=dict(conv=keys[j][0], k=keys[j][1], max_class=real1[keys[j]], expected=float(mu[j]), z=float(zr[j]), P_family=float(Pfam)),
               S1_top=[dict(conv=keys[i][0], k=keys[i][1], max_class=real1[keys[i]], expected=round(float(mu[i]), 1), z=round(float(zr[i]), 2)) for i in top],
               S2_best=dict(k=list(KS)[j2], share=real2[list(KS)[j2]], expected=float(m2[j2]), z=float(zr2[j2]), P_family=float(P2)),
               power_family_bar_0_01=pw,
               C1_k5_counts=np.bincount(IDX['C1 rune global'][surv] % 5, minlength=5).tolist())
    # descriptive: in-word lag-5 pairs by residue of first rune under the best convention
    n, k = keys[j]; W = F.WORD; pairs = [i for i in range(F.N - 5) if W[i] == W[i + 5] and c[i] == c[i + 5]]
    out['lag5_pairs'] = dict(n=len(pairs), counts_best_conv=np.bincount(IDX[n][pairs] % k, minlength=k).tolist(),
                             counts_C1_k5=np.bincount(IDX['C1 rune global'][pairs] % 5, minlength=5).tolist())
    json.dump(out, open(F.HERE + '/results/t95.json', 'w'), indent=1); print(json.dumps(out, indent=1))
