"""T93 collision-representation test (see ../PREREG_T93_collision_representation.md)"""
import numpy as np, json, random, csv
import fplib as F, gen
LAT = F.LAT
OE_NAMES = 'feoh ur thorn os rad cen gyfu wynn haegl nyd is ger eoh peorth eolhx sigel tir beorc eh mann lagu ing ethel daeg ac aesc yr ior ear'.split()
CP = [ord(ch) for ch in "ᚠᚢᚦᚩᚱᚳᚷᚹᚻᚾᛁᛄᛇᛈᛉᛋᛏᛒᛖᛗᛚᛝᛟᛞᚪᚫᚣᛡᛠ"]
def spell(i, var):
    s = LAT[i]
    if var in ('b', 'c'):
        alt = {'NG': ['ING'], 'IA': ['IO'], 'C': ['K']}.get(s, [])
        return ([s] + alt) if var == 'c' else (alt or [s])
    return [s]
def S_of(name):
    S = np.zeros((29, 29), bool)
    for a in range(29):
        for b in range(29):
            if name == 'R1 identity': v = a == b
            elif name.startswith('R2'):
                var = name[2] if len(name) > 2 and name[2] in 'bc' else 'a'
                v = any(x[-1] == y[0] for x in spell(a, var) for y in spell(b, var))
            elif name == 'R3 first==first': v = LAT[a][0] == LAT[b][0]
            elif name == 'R4 last==last': v = LAT[a][-1] == LAT[b][-1]
            elif name == 'R5 shared letter': v = bool(set(LAT[a]) & set(LAT[b]))
            elif name == 'R6 OE name initial': v = OE_NAMES[a][0] == OE_NAMES[b][0]
            elif name == 'R7 utf8 last byte': v = CP[a] % 64 == CP[b] % 64
            S[a, b] = v
    return S
NAMES = ['R1 identity', 'R2 last->first', 'R2b last->first ING/IO/K', 'R2c last->first any spelling', 'R3 first==first', 'R4 last==last',
         'R5 shared letter', 'R6 OE name initial', 'R7 utf8 last byte']
def table(c):
    O = np.zeros((29, 29)); np.add.at(O, (c[:-1], c[1:]), 1); E = np.outer(O.sum(1), O.sum(0)) / O.sum(); return O, E
def ll(O, E, S):
    s = O[S].sum() / E[S].sum(); r = O[~S].sum() / E[~S].sum(); s = max(s, 1e-9)
    lam = np.where(S, s * E, r * E); return float((O * np.log(lam) - lam).sum()), s, r
def stats(c):
    O, E = table(c); base = ll(O, E, S_of('R1 identity'))[0]; out = {}
    D = np.eye(29, dtype=bool)
    for n in NAMES:
        S = SS[n]; L, s, r = ll(O, E, S)
        spared = D & ~S; offs = S & ~D
        out[n] = dict(gain=L - base, s=s, r=r, n_S=int(S.sum()), spared_diag_OE=float(O[spared].sum() / E[spared].sum()) if spared.any() else None,
                      supp_offdiag_OE=float(O[offs].sum() / E[offs].sum()) if offs.any() else None, n_offdiag=int(offs.sum()))
    return out
SS = {n: S_of(n) for n in NAMES}
if __name__ == '__main__':
    real = stats(F.REAL)
    # surrogates: i.i.d. key + identity redraw (T91 F1, fitted q), P&P plaintext
    q = json.load(open(F.HERE + '/results/matrix/F1_iid__pp.json'))['q']
    by = F.pool('pp'); rng = random.Random(93); sur = []
    for _ in range(2000): sur.append(stats(gen.make('F1 iid', F.plaintext(by, rng), rng, q)))
    # negative control: solved sections (no skip rule), cipher runes
    R = sorted([r for r in csv.DictReader(open(F.ROOT + '/atomic/runes.csv')) if r['kind'] == 'rune' and r['solved'] == 'True'], key=lambda r: int(r['rune_gid']))
    sol = np.array([int(r['value']) for r in R]); neg = stats(sol)
    res = {}
    for n in NAMES:
        g = np.array([x[n]['gain'] for x in sur]); P = (1 + (g >= real[n]['gain']).sum()) / (len(g) + 1)
        sd = real[n]['spared_diag_OE']; ok = n != 'R1 identity' and P < 0.0005 and (sd is None or sd > 0.6)
        res[n] = dict(real=real[n], P_gain=P, sur_gain_max=float(g.max()), negative_control=neg[n], PASS=bool(ok))
        print('%-30s |S| %3d  s %.2f  r %.3f  spared-diag O/E %s  suppressed-offdiag O/E %s (%d cells)  gain %.1f  P %.4f  | solved: s %.2f  %s' % (
            n, real[n]['n_S'], real[n]['s'], real[n]['r'], None if sd is None else round(sd, 2),
            None if real[n]['supp_offdiag_OE'] is None else round(real[n]['supp_offdiag_OE'], 2), real[n]['n_offdiag'], real[n]['gain'], P, neg[n]['s'], 'PASS' if ok else ''))
    O, E = table(F.REAL); d = np.diag(O); e = np.diag(E)
    chi = float(((d - d.sum() / e.sum() * e) ** 2 / (d.sum() / e.sum() * e)).sum())
    ds = []
    for _ in range(0): pass
    res['diag_per_rune'] = {LAT[i]: [int(d[i]), round(float(e[i]), 1)] for i in range(29)}
    res['diag_homogeneity_chi2_28df'] = chi
    print('diagonal survivors per rune, homogeneity chi2 %.1f on 28 df' % chi)
    json.dump(res, open(F.HERE + '/results/t93.json', 'w'), indent=1)
