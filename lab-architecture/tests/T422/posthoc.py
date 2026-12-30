# T422 POST-HOC runs (added after seeing T422_output.txt; labelled so in the report)
import numpy as np, json, t422 as T
from multiprocessing import Pool
src = open(T.__file__).read()
full = {**T.BASE, 'order': 'split', 'mix': 0.2, 'echo': 'copy2', 'near': 'skip1', 'first': 0.9, 'aff': 0.03}
def patched(old, new):
    ns = {'__name__': 'x', '__file__': T.__file__}; assert old in src; exec(src.replace(old, new), ns); return ns
GIB = patched("    R = rng.random; K", "    ws = [list(rng.integers(0, 29, len(w))) for w in ws]\n    R = rng.random; K")
NOF = patched("if flag and sum(c) % 2 != (0 if m else 1): continue", "")
CNT = patched("if y is None: y = (v + (base", "tot[0] += 1; tot[1] += y is not None\n                if y is None: y = (v + (base"); CNT['tot'] = [0, 0]
def jg(s): return GIB['measure'](GIB['build'](full, np.random.default_rng([4229, 1, s])))
def jn(s): return NOF['measure'](NOF['build'](full, np.random.default_rng([4229, 2, s])))
def jl(s): return T.measure(T.build(full, np.random.default_rng([4229, 3, s])))
if __name__ == '__main__':
    with Pool(4) as p:
        for nm, j in (('lean machine (2-rune echo, no lag-6 avoidance)', jl), ('same, plaintext = random runes', jg), ('same, parity not forced', jn)):
            X = np.array(p.map(j, range(300))); lo, hi = np.percentile(X, [2.5, 97.5], axis=0); inn = ((T.REAL >= lo) & (T.REAL <= hi))[:T.nC]
            Z = X[:, :12]; iC = np.linalg.pinv(np.cov(Z.T)); d = lambda z: (z - Z.mean(0)) @ iC @ (z - Z.mean(0)); dr = d(T.REAL[:12])
            print(nm, 'cells', inn.sum(), '/33 out', [T.CELLS[i] for i in range(T.nC) if not inn[i]], 'joint %.1f odder %d/300' % (dr, sum(d(z) >= dr for z in Z)))
    i1, i2 = T.KEYS.index('H1'), T.KEYS.index('H2')
    for f, i, s in (('near_2-rune_pieces', i1, 'as low'), ('S6_avoid6_FULL', i1, 'as high'), ('echo_key5', i2, 'as low'), ('S6_avoid6_FULL', i2, 'as high'), ('echo_copy2', i2, 'as high')):
        x = np.load('/tmp/t422_%s.npy' % f)[:, i]; print(f, T.KEYS[i], 'LP2 %.3f' % T.REAL[i], s, int((x <= T.REAL[i]).sum() if s == 'as low' else (x >= T.REAL[i]).sum()), '/300')
        if f == 'echo_key5':
            X = np.load('/tmp/t422_echo_key5.npy')
            for h in 'ab': k = T.KEYS.index('H2' + h); print('  key5 half', h, 'LP2 %.3f' % T.REAL[k], 'as low', int((X[:, k] <= T.REAL[k]).sum()), '/300; copy2 as high', int((np.load('/tmp/t422_echo_copy2.npy')[:, k] >= T.REAL[k]).sum()))
    for i in range(20): CNT['build'](full, np.random.default_rng([4229, 4, i]))
    print('rune choices that ignored the plaintext (copy/affine): %d of %d = 1 in %.0f' % (CNT['tot'][1], CNT['tot'][0], CNT['tot'][0] / CNT['tot'][1]), '(discarded attempts included)')
