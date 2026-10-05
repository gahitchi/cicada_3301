import numpy as np, pandas as pd, random, json
from t170 import *
corp = load_corpus()
mf = Model(list(corp.values())); mb = Model([v[::-1] for v in corp.values()])
w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid'); u = w[(w.page_start >= 15) & (~w.solved)]
def units_lp2():   # pages (page of a clause's first word), each a list of clauses
    pages, cl, prev_c = {}, [], None
    for L, cg, pg in zip(u.length, u.clause_gid, u.page_start):
        if cg != prev_c: cl.append((pg, [])); prev_c = cg
        cl[-1][1].append(tok(L))
    for pg, c in cl: pages.setdefault(pg, []).append(c)
    return [pages[k] for k in sorted(pages)]
def rot(c, k): k %= max(len(c), 1); return c[k:] + c[:k]
def inter(c): return c[0::2] + c[1::2]
def deinter(c):
    h = (len(c) + 1) // 2; a, b = c[:h], c[h:]; out = []
    for i in range(h):
        out.append(a[i]);
        if i < len(b): out.append(b[i])
    return out
def midout(c):
    n = len(c); m = n // 2; order = [m]
    for d in range(1, n):
        for j in (m - d, m + d):
            if 0 <= j < n and len(order) < n and j not in order: order.append(j)
    return [c[j] for j in order]
def inv_midout(c):
    n = len(c); m = n // 2; order = [m]
    for d in range(1, n):
        for j in (m - d, m + d):
            if 0 <= j < n and len(order) < n and j not in order: order.append(j)
    out = [None] * n
    for i, j in enumerate(order): out[j] = c[i]
    return out
W = {'rev': lambda c: c[::-1], 'inter': inter, 'deinter': deinter, 'midout': midout, 'inv_midout': inv_midout,
     **{f'rot{k:+d}': (lambda k: lambda c: rot(c, k))(k) for k in (1, -1, 2, -2, 3, -3)},
     'rot_half': lambda c: rot(c, len(c) // 2)}
INV = {'rev': 'rev', 'inter': 'deinter', 'deinter': 'inter', 'midout': 'inv_midout', 'inv_midout': 'midout', 'rot+1': 'rot-1', 'rot-1': 'rot+1',
       'rot+2': 'rot-2', 'rot-2': 'rot+2', 'rot+3': 'rot-3', 'rot-3': 'rot+3', 'rot_half': None}
def flat(pages): return join([c for p in pages for c in p])
def cands(pages):
    out = {'identity': flat(pages)}
    for k, f in W.items(): out['clause_' + k] = flat([[f(c) for c in p] for p in pages])
    out['page_clauses_reversed'] = flat([p[::-1] for p in pages])
    out['page_words_reversed'] = flat([[c[::-1] for c in p[::-1]] for p in pages])
    out['text_clauses_reversed'] = flat([[c for p in pages for c in p][::-1]])
    return out
def score(seq, n=1000):
    a = stats(mf, seq, n); b = stats(mb, seq, n)
    return dict(z_fwd=round(a['zN'], 2), z_bwd=round(b['zN'], 2), best=max(a['zN'], b['zN']))
if __name__ == '__main__':
    res = {}
    # controls: English chunk cut into LP2-shaped pages/clauses by its own sentences, scrambled by inverse of each within-clause candidate
    e = clauses(chunks(corp['emerson'], 2896)[4]); ep = [e[i:i + 3] for i in range(0, len(e), 3)]
    for k in W:
        if INV[k] is None: continue
        scr = [[W[INV[k]](c) for c in p] for p in ep]
        restored = flat([[W[k](c) for c in p] for p in scr])
        res['control_clause_' + k] = dict(scrambled=score(flat(scr), 300), restored=score(restored, 300))
        print('control', k, res['control_clause_' + k], flush=True)
    for k, s in cands(units_lp2()).items():
        res['LP2_' + k] = score(s); print('LP2', k, res['LP2_' + k], flush=True)
    json.dump(res, open(ROOT + 'lp2-structure/results/t173.json', 'w'), indent=1)
