# T285: LP2 has too few 2-rune words (15.5% vs 21.8-27.9% in 32 English books, LP1 24.1%). Which simple change to English
# reproduces LP2's whole length mix: (a) deleting a share of 2-rune words, (b) joining a share of word pairs (dropped breaks),
# (c) joining only pairs that contain a 1-2 rune word? Fit share per model, compare chi2 to LP2 (both halves).
import io, contextlib, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('c', '/mnt/project-files/lab-architecture/tests/T284/commas.py')
with contextlib.redirect_stdout(io.StringIO()): C = u.module_from_spec(s); s.loader.exec_module(C)
K = 14; rng = np.random.default_rng(285); L = C.L
def hist(w): return np.bincount(np.minimum(w, K - 1), minlength=K)[1:]
def chi(obs, w):
    e = hist(w) / len(w) * obs.sum(); m = e > 0; return float(((obs[m] - e[m]) ** 2 / e[m]).sum())
def delete2(w, p): return w[~((w == 2) & (rng.random(len(w)) < p))]
def join(w, p, short=False):
    out = []; i = 0
    while i < len(w):
        if i + 1 < len(w) and rng.random() < p and (not short or min(w[i], w[i + 1]) <= 2): out.append(w[i] + w[i + 1]); i += 2
        else: out.append(w[i]); i += 1
    return np.array(out)
W = np.concatenate([w for w, _ in C.B.values()])[:400000]
res = {}
for name, f, grid in (('delete 2-rune', delete2, np.arange(0, 0.6, 0.02)), ('join any pair', join, np.arange(0, 0.4, 0.01)),
                      ('join short pairs', lambda w, p: join(w, p, True), np.arange(0, 0.8, 0.02)), ('none', lambda w, p: w, [0])):
    best = min(((chi(hist(L), f(W, p)), p) for p in grid))
    w = f(W, best[1]); r = dict(chi2=best[0], share=float(best[1]), chi2_H1=chi(hist(C.H1), w), chi2_H2=chi(hist(C.H2), w),
            mean_len=float(w.mean()), len2=float(np.mean(w == 2)))
    res[name] = r; print(name, {k: round(v, 3) for k, v in r.items()})
print('LP2 mean len %.3f len2 %.3f; df ~12' % (L.mean(), np.mean(L == 2)))
json.dump(res, open('short_result.json', 'w'), indent=1)
