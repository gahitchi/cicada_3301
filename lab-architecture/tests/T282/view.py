# Look at what the top chains do to LP2: restored length sequence with each word's printed sentence mark carried along.
import sys, json, glob, numpy as np, importlib.util as u
s = u.spec_from_file_location('rt', '/mnt/project-files/lab-architecture/tests/T282/run_tier.py'); R = u.module_from_spec(s); s.loader.exec_module(R)
CH, E = R.CH, R.E; L = CH.LP; cl = CH.cl; N = len(L)
end = np.r_[cl[1:] != cl[:-1], True]                    # printed: word closes a sentence
LV3 = R.levels('3')
def restore(order, na, nb, nc):
    a, b, c = order.split('>'); nm = {a: na, b: nb, c: nc}
    U = {lv: LV3[lv][0][LV3[lv][1].index(nm[lv])] if nm[lv] != 'id' else np.arange(N) for lv in (a, b, c)}
    return U[c][U[b][U[a]]]
def describe(Q):
    x = L[Q]; e = end[Q]; X = np.minimum(x, 12)
    pairs = np.c_[Q[:-1], Q[1:]]; dist = np.abs(np.diff(Q))
    out = dict(mean_pmi=float(CH.M[X[:-1], X[1:]].mean()), mi=float(CH.T.mi(X[:-1], X[1:])),
               len_before_mark=float(x[e].mean() - x.mean()), len_after_mark=float(x[1:][e[:-1]].mean() - x.mean()),
               kept_printed_neighbours=int((dist == 1).sum()), median_jump=float(np.median(dist)),
               marks_in_a_row=int((e[:-1] & e[1:]).sum()))
    txt = ' '.join(f'{v}{"." if m else ""}' for v, m in zip(x[:120], e[:120]))
    return out, txt
if __name__ == '__main__':
    best = sorted(sum((json.load(open(f))['best'] for f in glob.glob(R.OUT + 'res_3_lp2_0_o*.json')), []), reverse=True)[:5]
    ref = describe(np.arange(N))[0]; print('PRINTED', ref)
    res = []
    for b in best:
        o, t = describe(restore(*b[1:])); res.append(dict(chain=b[1:], score=b[0], **o, first120=t)); print(b, o, '\n ', t, flush=True)
    json.dump(dict(printed=ref, top=res), open(R.OUT + 'view_tier3.json', 'w'), indent=1)
