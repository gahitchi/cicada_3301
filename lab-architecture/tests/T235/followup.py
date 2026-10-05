"""T235 follow-up (pre-declared before looking at text): the reversed-question running key scored P 0.046 on 12 shuffles.
Extend its null to 60 shuffles of the same key; and print the best alignment's rigid decode for inspection."""
import sys, json, numpy as np
exec(open('/mnt/project-files/lab-architecture/tests/T235/test.py').read().split("if __name__")[0])
def nj(k):
    rng = np.random.default_rng(23500 + k); K = rng.permutation(KEY[::-1].copy()); return X.best_affine4(C, K)['score']
if __name__ == '__main__':
    with Pool(4) as p: nul = np.array(p.map(nj, range(60)))
    r = X.best_affine4(C, KEY[::-1].copy()); real = r['score']
    out = dict(real=r, null=(float(nul.mean()), float(nul.std()), float(nul.max())), P_emp=float(np.mean(nul >= real)))
    a, b, sg = r['a'], r['b'], r['sign']; ei, ej = r['end']; K = (a * KEY[::-1]) % 29
    seg = []
    for d in range(70):
        i, j = ei - d, ej - d
        if i < 0 or j < 0: break
        x = (C[i] - K[j] - b) % 29 if sg == 'vig' else (K[j] + b - C[i]) % 29; seg.append(gp.lat([int(x)]))
    out['rigid_tail_decode'] = '-'.join(reversed(seg))
    json.dump(out, open(OUT + 'followup.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
