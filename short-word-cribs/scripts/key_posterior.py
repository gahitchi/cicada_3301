"""Partial key stream read from short words: prior-weighted key distribution at every crib rune (no key model assumed)."""
import sys, csv, numpy as np
sys.path.insert(0, '/mnt/project-files/short-word-cribs/scripts')
import swlib as L

rows, DS, U = L.real_dataset(); PR = L.priors(rows)
OUT = '/mnt/project-files/short-word-cribs/results'
for m in L.MODELS:
    with open(f'{OUT}/key_posterior_{m}.csv', 'w', newline='') as f:
        wr = csv.writer(f)
        wr.writerow(['i', 'page', 'line', 'col', 'word_len', 'pos', 'cipher', 'top_plain_reading', 'p_top_reading',
                     'k1', 'p1', 'k2', 'p2', 'k3', 'p3', 'entropy_bits'])
        for w in DS['words']:
            C, P = PR[w['L']]
            K = L.implied_key(m, w['c'][None, :], C)
            top = int(P.argmax())
            for r in range(w['L']):
                d = np.bincount(K[:, r], P, minlength=29); d /= d.sum(); o = np.argsort(-d)[:3]
                H = float(-(d[d > 0] * np.log2(d[d > 0])).sum())
                i = w['start'] + r; s = U[i]
                wr.writerow([i, s['page'], s['line'], s['col'], w['L'], r, L.LAT[w['c'][r]],
                             '-'.join(L.LAT[v] for v in C[top]), round(float(P[top]), 3),
                             *sum(([int(k), round(float(d[k]), 3)] for k in o), []), round(H, 2)])
print('ok')
