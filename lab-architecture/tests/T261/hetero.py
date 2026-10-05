# T261: key-free structure check of the red-opening rule. If LP2's cipher changes (method, coin, key class) at the 9
# red-opening pages, the cipher text's own statistics should differ between those runs more than between runs cut at
# random page starts. Statistics: doublet rate (skip-rule escape), rune-frequency G statistic, adjacent-difference
# frequency G statistic (c[i]-c[i-1] mod 29), all as heterogeneity across runs.
import csv, json, numpy as np
R = [r for r in csv.DictReader(open('/mnt/project-files/atomic/runes.csv')) if r['kind'] == 'rune' and r['part'] == 'LP2' and r['solved'] == 'False']
R.sort(key=lambda r: int(r['rune_gid'])); c = np.array([int(r['value']) for r in R]); pg = np.array([int(r['page']) for r in R])
first = {}
for i, p in enumerate(pg): first.setdefault(int(p), i)
pages = sorted(first); RED = [15, 18, 23, 30, 38, 42, 48, 55, 69]
dbl = np.r_[0, (c[1:] == c[:-1]).astype(int)]; dif = np.r_[0, (c[1:] - c[:-1]) % 29]
def G(table):
    t = np.array(table, float) + 1e-9; e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
    return float(2 * (t * np.log(t / e)).sum())
def stats(cuts):
    b = [first[p] for p in cuts] + [len(c)]; runs = [(b[i], b[i + 1]) for i in range(len(cuts))]
    d = [[dbl[a + 1:z].sum(), (z - a - 1) - dbl[a + 1:z].sum()] for a, z in runs]
    f = [np.bincount(c[a:z], minlength=29) for a, z in runs]; g = [np.bincount(dif[a + 1:z], minlength=29) for a, z in runs]
    return dict(doublet_G=G(d), freq_G=G(f), diff_G=G(g)), [round(x[0] / (x[0] + x[1]), 4) for x in d]
real, rates = stats(RED)
rng = np.random.default_rng(261); null = []
inner = [p for p in pages if p != 15]
for _ in range(5000):
    cuts = [15] + sorted(rng.choice(inner, 8, replace=False).tolist()); null.append(stats(cuts)[0])
out = dict(real=real, doublet_rate_per_run=rates, boundary_doublets=[int(c[first[p]] == c[first[p] - 1]) for p in RED[1:]])
for k in real:
    v = np.array([n[k] for n in null]); out[k + '_P'] = float((v >= real[k]).mean()); out[k + '_null_mean'] = float(v.mean())
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
