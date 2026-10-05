# T271: was the word shuffle done inside each red-opening run (9 runs) or across the whole book?
# Within-run shuffles keep each run's own word-length mix (English style drifts between passages); a book-wide shuffle makes
# the runs exchangeable. Statistic: chi2 of run x length-class (1-2,3,4,5,6,7,8+), z against LP2's own global shuffles;
# English reference: 2,896-word chunks cut into runs of LP2's run sizes (in words), shuffled within runs (E-run construction).
import csv, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
rows = [r for r in csv.DictReader(open('/mnt/project-files/atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
rows.sort(key=lambda r: int(r['word_gid'])); L = np.array([int(r['length']) for r in rows]); pg = np.array([int(r['page_start']) for r in rows])
starts = [15, 18, 23, 30, 38, 42, 48, 55, 69]; run = np.searchsorted(starts, pg, side='right') - 1
sizes = np.bincount(run); edges = np.r_[0, np.cumsum(sizes)]
cls = lambda x: np.digitize(np.minimum(x, 8), [3, 4, 5, 6, 7, 8])
def chi(x, r):
    t = np.zeros((9, 7)); np.add.at(t, (r, cls(x)), 1); e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
    return float(((t - e) ** 2 / np.maximum(e, 1e-9)).sum())
rng = np.random.default_rng(271)
real = chi(L, run); null = np.array([chi(rng.permutation(L), run) for _ in range(2000)])
zl = (real - null.mean()) / null.std()
C = T.corpora(); names = sorted(C); eng = []
for i in range(200):
    l, _ = T.chunk(C[names[i % len(names)]], rng); l = l[:len(L)]
    nn = np.array([chi(rng.permutation(l), run) for _ in range(200)])
    eng.append((chi(l, run) - nn.mean()) / nn.std())
eng = np.array(eng)
out = dict(run_words=sizes.tolist(), lp2_chi2=real, lp2_z=float(zl), P_upper=float((null >= real).mean()),
           english_z_median=float(np.median(eng)), english_z_q05=float(np.quantile(eng, 0.05)), english_frac_below_lp2=float((eng <= zl).mean()))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
