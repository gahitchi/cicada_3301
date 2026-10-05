"""W2 per page and per section: could one page or section carry a structured (non-flat) key that the whole-text reading hides?"""
import json, numpy as np
import w2_keyclass as W
CLS = ['decimal digit (0-9)', 'hex digit (0-15)', 'letter index A-Z (0-25)', 'uppercase ASCII codes mod 29 (65-90)',
       'GP prime of a random rune, mod 29', 'English text as running key (runes)', 'English text ASCII bytes mod 29', 'GP primes of English runes mod 29']
rng = np.random.default_rng(242); L = W.L; C = L.c
base = W.model('flat (true random, floats, big integers)', 'vig', 1500000)
models = {(k, s): W.model(k, s, 400000) for k in CLS for s in ('vig', 'beau', 'varb')}
out = {}
for unit in ('page', 'segment'):
    ids = getattr(L, unit); units = sorted(set(ids.tolist()))
    obs = np.array([[max(W.llr(C[ids == u], models[(k, s)], base) for s in ('vig', 'beau', 'varb')) for k in CLS] for u in units])
    # null: same-length stretches of Holmes under a flat key, 200 replicates of the whole scan
    lens = [int((ids == u).sum()) for u in units]; nullmax = []; nullz = {}
    sims = []
    for r in range(200):
        row = []
        for n in lens:
            a = int(rng.integers(0, len(W.P_TEST) - n - 1)); c = W.encrypt(W.P_TEST[a:a + n], rng.integers(0, 29, int(n * 1.3)), 'vig')
            row.append([max(W.llr(c, models[(k, s)], base) for s in ('vig', 'beau', 'varb')) for k in CLS])
        sims.append(row)
    sims = np.array(sims)                      # rep x unit x class
    mu, sd = sims.mean(0), sims.std(0) + 1e-9
    z = (obs - mu) / sd; zs = (sims - mu) / sd
    fam = zs.reshape(200, -1).max(1)
    i, j = np.unravel_index(z.argmax(), z.shape)
    out[unit] = dict(units=len(units), best_unit=int(units[i]), best_class=CLS[j], best_z=float(z.max()),
                     family_P=float((fam >= z.max()).mean()), z_by_class_max=dict(zip(CLS, z.max(0).round(2).tolist())))
    print(unit, json.dumps(out[unit], indent=1), flush=True)
json.dump(out, open('../results/w2_pages.json', 'w'), indent=1)
