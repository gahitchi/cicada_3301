"""Full-size file-specific nulls for the one cell above the bar (Interconnectedness low5): whole-stream shuffles, 3 signs x 2 reps."""
import sys, json, os; sys.argv = ['x']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test as T, numpy as np
from multiprocessing import Pool
def one(a):
    sg, rep = a; fn = T.OUT + 'null3_icn_low5_%s_%d.json' % a
    if os.path.exists(fn): return json.load(open(fn))
    K = np.random.default_rng(3301 + rep * 7 + T.SIGNS.index(sg)).permutation(T.key('interconnectedness', 'low5', 0))
    r = T.X.align(T.C, K, sg, 0); o = dict(sign=sg, rep=rep, N=int(len(K)), score=r['score'])
    json.dump(o, open(fn, 'w')); print(o, flush=True); return o
if __name__ == '__main__':
    with Pool(2) as p: p.map(one, [(s, r) for s in T.SIGNS for r in range(2)])
    print('DONE')
