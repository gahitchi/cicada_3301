"""T88: the 39|40 seam rule h(a+b) = h(|a-b|) on carriers not used (words, lines, F, page GP) and on LP1 rune counts."""
import json, sys, random, numpy as np, pandas as pd
sys.path.insert(0, '/mnt/project-files/state-machine/scripts')
from smlib import h
from rlib import R
cat = pd.read_csv('/mnt/project-files/page-numerology/catalogue_pages.csv')
F = R[R.value == 0].groupby('page').size(); cat['F'] = cat.page.map(F).fillna(0).astype(int)
def H(n): return h(n) if n >= 2 else None
def seams(vals):
    n = 0
    for a, b in zip(vals, vals[1:]):
        d = abs(a - b)
        if d >= 2 and H(a + b) == H(d): n += 1
    return n
rnd = random.Random(88)
def test(sets, N=5000):
    real = sum(seams(v) for v in sets); null = []
    for _ in range(N):
        t = 0
        for v in sets: w = v[:]; rnd.shuffle(w); t += seams(w)
        null.append(t)
    null = np.array(null); return dict(real=real, null_mean=float(null.mean()), P=float((1 + (null >= real).sum()) / (N + 1)))
L2 = cat[(cat.page >= 15) & (cat.runes > 0)].sort_values('page'); L1 = cat[cat.page < 15].sort_values('page')
out = dict(instrument_check_LP2_runes=test([list(L2.runes)]),
           per_carrier={c: seams(list(L2[c])) for c in ['words', 'lines', 'F', 'gp_sum']},
           T88_LP2_other_carriers=test([list(L2[c]) for c in ['words', 'lines', 'F', 'gp_sum']]),
           T88_LP1_runes=test([list(L1.runes)]),
           seam_pages_other_carriers=[(int(a), int(b), c) for c in ['words', 'lines', 'F', 'gp_sum'] for (a, x), (b, y) in
                                      zip(L2[['page', c]].values[:-1], L2[['page', c]].values[1:]) if abs(x - y) >= 2 and H(x + y) == H(abs(x - y))])
print(json.dumps(out, indent=1)); json.dump(out, open('../results/t88_seam.json', 'w'), indent=1)
