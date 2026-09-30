"""Positive controls for T100-T103 (planted keys on NT text in LP2's layout). Usage: controls.py NNULL"""
import sys, json, random, numpy as np
sys.path.insert(0, '/mnt/project-files/short-word-cribs/scripts')
import swlib as L

NNULL = int(sys.argv[1]) if len(sys.argv) > 1 else 20
rows, real, U = L.real_dataset(); PR = L.priors(rows)
plain, wid = L.control_plain(len(U), seed=1)
rng = random.Random(7)
pr = L.sieve(200000)
keys12 = rng.sample(range(29), 12)
bpage = {p: rng.randrange(29) for p in set(r['page'] for r in U)}
plants = {
    'T100': (lambda n, s, prev: rng.choice(keys12), 0.81),
    'T101': (lambda n, s, prev: ((prev or 0) + 7) % 29, 0.0),
    'T102': (lambda n, s, prev: (5 * int(s['col']) + bpage[s['page']]) % 29, 0.0),
    'T103': (lambda n, s, prev: (int(pr[n]) - 1) % 29, 0.81),
}
fam = {'T100': lambda d: L.t100(d, PR), 'T101': lambda d: L.t101(d, PR), 'T102': lambda d: L.t102(d, PR),
       'T103': lambda d: L.t103(d, PR, variants=('segment',), models=('vig',))[0]}
out = {}
for T, (kf, rd) in plants.items():
    c = L.encrypt(plain, kf, U, random.Random(3), redraw=rd)
    ds = L.dataset_from_slots(U, c, wid)
    f = fam[T]
    real_s = {k: v for k, v in f(ds).items() if k != '_pi'}
    nulls = []
    nr = random.Random(11)
    for _ in range(NNULL if T != 'T103' else max(5, NNULL // 4)):
        nulls.append({k: v for k, v in f(L.shuffled(ds, nr)).items() if k != '_pi'})
    z = {}
    for k in real_s:
        a = np.array([n[k] for n in nulls]); z[k] = float((real_s[k] - a.mean()) / (a.std() + 1e-9))
    best = max(z, key=z.get)
    out[T] = {'best_variant': best, 'z': round(z[best], 1), 'beats_all_nulls': bool(real_s[best] > max(n[best] for n in nulls)),
              'n_null': len(nulls), 'n_short_words': len(ds['words'])}
    print(T, out[T], flush=True)
json.dump(out, open('/mnt/project-files/short-word-cribs/results/controls.json', 'w'), indent=1)
