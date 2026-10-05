"""W3 on the full panel: chunk-percentile for big texts, two-sample permutation for small ones."""
import numpy as np, json, corpora
from w3_lengths import hist, G, CAP
rng = np.random.default_rng(1)
C = corpora.everything(); lp2 = np.array(corpora.lp2()); N = len(lp2); o = hist(lp2)
rows = []
for k, v in C.items():
    v = np.array(v); h = hist(v); p = (h + .5) / (h + .5).sum(); g = G(o, p)
    if len(v) >= 3 * N:
        gs = []
        for s in range(0, len(v) - N + 1, N // 2):
            hr = hist(np.r_[v[:s], v[s + N:]]); gs.append(G(hist(v[s:s + N]), (hr + .5) / (hr + .5).sum()))
        gs = np.array(gs); pv = float((gs >= g).mean()); kind = 'chunks(%d)' % len(gs); typical = float(np.median(gs))
    else:   # two-sample: is LP2 a sample from the same distribution as this text?
        tab = np.vstack([o, h]); 
        def g2(t):
            e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum(); m = t > 0
            return 2 * float((t[m] * np.log(t[m] / e[m])).sum())
        g = g2(tab); pooled = np.r_[np.minimum(lp2, CAP), np.minimum(v, CAP)]; gs = []
        for _ in range(2000):
            rng.shuffle(pooled); gs.append(g2(np.vstack([hist(pooled[:N]), hist(pooled[N:])])))
        gs = np.array(gs); pv = float((gs >= g).mean()); kind = 'perm'; typical = float(np.median(gs))
    rows.append(dict(text=k, words=len(v), G=round(g, 1), typical_G=round(typical, 1), P_same=pv, null=kind,
                     one_letter=round(h[0] / h.sum(), 3), two_letter=round(h[1] / h.sum(), 3), mean_len=round(float(v.mean()), 2)))
rows.sort(key=lambda r: (-r['P_same'], r['G']))
json.dump(dict(lp2=dict(words=N, one_letter=round(o[0] / N, 3), two_letter=round(o[1] / N, 3), mean_len=round(float(lp2.mean()), 2)), rows=rows),
          open('../results/w3_panel.json', 'w'), indent=1)
print('LP2: 1-letter %.3f 2-letter %.3f mean %.2f' % (o[0] / N, o[1] / N, lp2.mean()))
for r in rows: print('%-26s %7d G %6.1f (same-source typical %5.1f) P %.3f %-11s 1L %.3f 2L %.3f mean %.2f' % (r['text'], r['words'], r['G'], r['typical_G'], r['P_same'], r['null'], r['one_letter'], r['two_letter'], r['mean_len']))
