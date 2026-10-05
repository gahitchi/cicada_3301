# T284: do specific words stand in for commas? (user 14 Oct). LP has no commas. If a fixed word (or a few) marks each comma,
# LP2's word-length mix has a surplus at that word's length about the size of the comma count. Compare with English books
# (rune spelling, commas removed), per length; plant: a marker word of length k at every comma.
import re, glob, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('nm', '/mnt/project-files/nature-math/scripts/nm.py'); NM = u.module_from_spec(s); s.loader.exec_module(NM)
K = 14; OUT = '/mnt/project-files/lab-architecture/tests/T284/'
L = NM.lp2(); h = np.bincount(np.minimum(L, K - 1), minlength=K) / len(L)
H1, H2 = L[:len(L) // 2], L[len(L) // 2:]
def books():
    out = {}
    for f in sorted(glob.glob(NM.ROOT + 'warmth-signal/corpora_extra/*.txt')) + [NM.ROOT + v for v in NM.TEXTS.values()]:
        if any(p in f for p in NM.EXCL): continue
        raw = NM.strip_pg(open(f, errors='ignore').read()).replace("'", '').replace('’', '')
        toks = re.findall(r"[A-Za-z]+|,", raw)
        w = [NM.runelen(t) for t in toks if t != ',']; nc = toks.count(',')
        if len(w) > 20000: out[f.split('/')[-1][:-4]] = (np.array(w), nc / len(w))
    return out
B = books(); rows = []; rng = np.random.default_rng(284)
E = np.array([np.bincount(np.minimum(w, K - 1), minlength=K) / len(w) for w, _ in B.values()])
cr = np.array([c for _, c in B.values()])
mu, sd = E.mean(0), E.std(0, ddof=1); z = (h - mu) / sd
z1 = (np.bincount(np.minimum(H1, K - 1), minlength=K) / len(H1) - mu) / sd; z2 = (np.bincount(np.minimum(H2, K - 1), minlength=K) / len(H2) - mu) / sd
print('books', len(B), 'commas per word median %.3f (%.3f-%.3f)' % (np.median(cr), cr.min(), cr.max()))
print('len  LP2%   books%  sd   z   H1z  H2z')
for k in range(1, K): print('%2d  %5.1f  %5.1f  %4.1f  %+5.1f %+5.1f %+5.1f' % (k, 100 * h[k], 100 * mu[k], 100 * sd[k], z[k], z1[k], z2[k]))
# planted: book chunk of 2896 words, insert a marker of length k at each comma (scaled to keep 2896 words)
med = float(np.median(cr)); exp_markers = 2896 * med / (1 + med)
print('expected marker words if commas became words: ~%.0f (%.1f%% of LP2)' % (exp_markers, 100 * exp_markers / 2896))
json.dump(dict(lp2=h.tolist(), books_mu=mu.tolist(), books_sd=sd.tolist(), z=z.tolist(), z_h1=z1.tolist(), z_h2=z2.tolist(),
               commas_per_word=cr.tolist(), expected_markers=exp_markers), open(OUT + 'result.json', 'w'), indent=1)
