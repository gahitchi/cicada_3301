# T257: does any part of LP2 read like ordered prose? Per segment (and per picture-run block), LP2's (s1 MI, s4 final, s5 initial)
# vs ordered prose A and globally shuffled B at the same word count; Gaussian log-likelihood ratio A:B per part and summed.
import sys, csv, json, numpy as np
sys.path.insert(0, '../T255'); import test as T
ROOT = '/mnt/project-files/'
rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
rows.sort(key=lambda r: int(r['word_gid']))
L = np.array([int(r['length']) for r in rows]); cl = np.unique([int(r['clause_gid']) for r in rows], return_inverse=True)[1]
seg = np.array([int(r['segment']) for r in rows])
def st(L, cl):
    x = np.minimum(L, 12); last = np.r_[cl[1:] != cl[:-1], True]; first = np.r_[True, cl[1:] != cl[:-1]]
    return [T.mi(x[:-1], x[1:]), float(x[last].mean() - x.mean()), float(x[first].mean() - x.mean())]
rng = np.random.default_rng(2572); C = T.corpora(); names = sorted(C)
def sims(n, kind, ns=300):
    out = []
    for i in range(ns):
        l, c = T.chunk(C[names[i % len(names)]], rng, n); c = np.unique(c, return_inverse=True)[1]
        out.append(st(*T.construct(l, c, kind, rng)))
    return np.array(out)
def ll(v, S):
    mu = S.mean(0); cov = np.cov(S.T); d = v - mu
    return float(-0.5 * d @ np.linalg.solve(cov, d) - 0.5 * np.linalg.slogdet(cov)[1])
res = []; tot = 0
for s in np.unique(seg):
    ix = np.flatnonzero(seg == s); n = len(ix)
    if n < 60: continue
    v = np.array(st(L[ix], np.unique(cl[ix], return_inverse=True)[1])); A = sims(n, 'A'); B = sims(n, 'B')
    llr = ll(v, A) - ll(v, B); tot += llr
    # how often does a true A chunk of this size give llr <= observed and B chunk give >= observed (calibration)
    la = np.array([ll(a, A) - ll(a, B) for a in A[:100]]); lb = np.array([ll(b, A) - ll(b, B) for b in B[:100]])
    r = dict(segment=int(s), words=n, first_page=int(rows[ix[0]]['page_start']), stats=[round(x, 3) for x in v], llr_A_vs_B=round(llr, 2),
             frac_A_chunks_below=float((la <= llr).mean()), frac_B_chunks_above=float((lb >= llr).mean()))
    res.append(r); print(r, flush=True)
print('total llr A vs B', round(tot, 2))
json.dump(dict(parts=res, total_llr=tot), open('result_sections.json', 'w'), indent=1)
