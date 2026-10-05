"""T151 robustness checks (Amendment 5 + coordinator suggestions): real-ciphertext block-shuffle surrogates, leave-one-chunk-out, oracle pairs."""
import sys, json, random, csv, numpy as np
LIBDIR = sys.argv[1]; sys.argv = ['x', 'none', LIBDIR]
exec(open('/mnt/project-files/sacred-numbers/scripts/t151.py').read().split("if __name__ == '__main__':")[0])
c = F.REAL.copy(); N = F.N; E21 = np.roll(ES, 21); out = {}
real = mlr(c, E21, 1); out['real_s21'] = real; print('real s21', real)
# (1) block-shuffle surrogates of the REAL ciphertext (keep every local quirk, break long anti-diagonals)
for B in (256, 1024):
    vals = []
    for r in range(100):
        rng = random.Random(r); blocks = [c[i:i + B] for i in range(0, N, B)]; rng.shuffle(blocks); vals.append(mlr(np.concatenate(blocks), E21, 1))
    vals = np.array(vals); out['blockshuffle_%d' % B] = dict(mean=float(vals.mean()), max=float(vals.max()), P=float((1 + (vals >= real).sum()) / 101))
    print('block', B, out['blockshuffle_%d' % B], flush=True)
# (2) leave-one-chunk-out: randomise 150-rune chunks inside 1,700-4,600 and see how much the score drops
loo = []
for a in range(1700, 4600, 150):
    x = c.copy(); x[a:a + 150] = np.random.default_rng(a).integers(0, 29, 150); loo.append((a, mlr(x, E21, 1)))
out['leave_one_out'] = loo; print('LOO', [(a, round(v, 2)) for a, v in loo])
json.dump(out, open(RES + '/checks.json', 'w'), indent=1)
