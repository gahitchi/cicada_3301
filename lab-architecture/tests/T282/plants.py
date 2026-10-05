# T282 plants: 3-step / 2-step sacred chains laid onto English; check the search returns the planted chain.
import sys, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('rt', '/mnt/project-files/lab-architecture/tests/T282/run_tier.py'); R = u.module_from_spec(s); s.loader.exec_module(R)
E, CH = R.E, R.CH; N = CH.N
def plant(tier, order, picks, rng, text):
    LV = R.levels(tier); cf = R.configs(tier, LV)[picks.get('cfg', 0)]
    a, b, c = order.split('>'); U = {lv: cf[lv][0][cf[lv][1].index(picks[lv])] if picks.get(lv) else cf[lv][0][0] for lv in (a, b, c)}
    Q = U[c][U[b][U[a]]]; P = E.NM.chunk(CH.RC[text], rng); X = np.empty_like(P); X[Q] = P
    best, tot = R.search(E.NM.cap(X), tier, LV); return dict(tier=tier, order=order, picks=picks, text=text, top=best[:2], truth_found=best[0][2:] == tuple(picks.get(x, 'id') for x in (a, b, c)))
if __name__ == '__main__':
    rng = np.random.default_rng(2820); names = sorted(CH.RC); out = []
    T1 = [('sentences>sections>book', {'sentences': 'rev/0', 'sections': 'stride/13/0', 'book': 'proot/17/3301/1'}),
          ('book>sections>sentences', {'book': 'key/DIVINITY/0', 'sections': 'nat/golden/1', 'sentences': 'stride/17/0'})]
    T2 = [('sections>book>sentences', {'cfg': 0, 'sections': 'stride/376/0', 'book': 'col/643/1'})]
    for tier, L in (('1', T1), ('2', T2)):
        for i, (o, p) in enumerate(L):
            r = plant(tier, o, p, rng, names[i]); out.append(r); print(r, flush=True)
    json.dump(out, open(R.OUT + 'plants.json', 'w'), indent=1)
