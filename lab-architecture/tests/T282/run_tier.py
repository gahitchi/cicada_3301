import sys, json, itertools, numpy as np, importlib.util as u
s = u.spec_from_file_location('en', '/mnt/project-files/lab-architecture/tests/T282/engine.py'); E = u.module_from_spec(s); s.loader.exec_module(E)
CH, SA, N, OUT = E.CH, E.SA, E.N, E.OUT
CORE = {k: v for k, v in SA.SACRED.items() if v in (3301, 1033, 13, 17, 29, 3300, 1032, 28)}
def specs(P):
    return [x for x in E.op_specs(P) if not (x[0] in ('proot', 'xe') and x[-1] not in (1033, 3301))]
IDLV = (np.arange(N)[None, :], ['id'])
def levels(tier):
    if tier == 'posthoc': P = {**SA.SACRED, **SA.POSTHOC}
    else: P = CORE if tier == '1' else SA.SACRED
    sp = specs(P); return {lv: E.level_perms(CH.UNITS[lv], sp) for lv in ('sentences', 'sections', 'book')}
def configs(tier, LV):
    """list of level dicts to run (3-step: one; <=2-step: three, each with one level fixed to identity)"""
    if tier in ('1', '3'): return [LV]
    return [{**LV, lv: IDLV} for lv in ('sentences', 'sections', 'book')]
def search(X, tier, LV, orders=None):
    best = []; tot = 0
    for cf in configs(tier, LV):
        for oi, order in enumerate(itertools.permutations(('sentences', 'sections', 'book'))):
            if orders is not None and oi not in orders: continue
            a, b, c = order; Ma, Na = cf[a]; Mb, Nb = cf[b]; Mc, Nc = cf[c]; XC = X[Mc]
            for jb in range(len(Mb)):
                inner = Mb[jb][Ma]
                for ja in range(len(Ma)):
                    S = XC[:, inner[ja]]; sc = CH.M[S[:, :-1], S[:, 1:]].mean(1); tot += len(sc); jc = int(sc.argmax())
                    if not best or sc[jc] > best[-1][0] or len(best) < 10:
                        best.append((float(sc[jc]), '>'.join(order), Na[ja], Nb[jb], Nc[jc])); best.sort(reverse=True); best = best[:10]
    return best, tot
if __name__ == '__main__':
    tier, mode, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]); orders = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
    LV = levels(tier); X = NM_cap = E.NM.cap(CH.LP)
    if mode == 'null': X = E.NM.cap(np.random.default_rng(seed).permutation(CH.LP))
    best, tot = search(X, tier, LV, orders)
    tag = f'{tier}_{mode}_{seed}' + (f'_o{sys.argv[4].replace(",", "")}' if orders else '')
    json.dump(dict(best=best, chains=tot, sizes={k: len(v[1]) for k, v in LV.items()}), open(OUT + f'res_{tag}.json', 'w'))
    print(tag, tot, best[:3], flush=True)
