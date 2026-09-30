"""T141 feasibility (thread "Where to move next", 2026-09-30): how many exact key values does it take to recover the full internal state of
Perl's drand48 (48-bit LCG, key = int(rand(29)) = floor(29*X/2^48)) with a lattice, independent of seed and of where the stream started?
Planted streams only; no real crib is used here. Needs fpylll (pip install fpylll cysignals)."""
import random, json, sys
from fpylll import IntegerMatrix, LLL, CVP
A, Cc, M = 0x5DEECE66D, 0xB, 1 << 48
def keys_from(x, n):
    out = []
    for _ in range(n):
        x = (x * A + Cc) % M; out.append((29 * x) >> 48)
    return out
def recover(ks):
    """state X_1 (first output state) from consecutive keys, or None."""
    n = len(ks); Ai, Bi = [1], [0]
    for i in range(1, n): Ai.append(Ai[-1] * A % M); Bi.append((Bi[-1] * A + Cc) % M)
    lo = [-(-k * M // 29) for k in ks]; hi = [-(-(k + 1) * M // 29) for k in ks]
    B = IntegerMatrix(n, n)
    for j in range(n): B[0, j] = Ai[j]
    for i in range(1, n): B[i, i] = M
    LLL.reduction(B)
    T = [((lo[i] + hi[i]) // 2 - Bi[i]) for i in range(n)]
    v = CVP.closest_vector(B, T)
    x1 = v[0] % M
    return x1 if keys_back(x1, n) == ks else None
def keys_back(x1, n):
    out = [(29 * x1) >> 48]; x = x1
    for _ in range(n - 1):
        x = (x * A + Cc) % M; out.append((29 * x) >> 48)
    return out
if __name__ == '__main__':
    rng = random.Random(141); res = {}
    for n in range(8, 21):
        ok = 0; T = 40
        for t in range(T):
            x0 = rng.randrange(M); ks = keys_from(x0, n)
            r = recover(ks)
            truth = (x0 * A + Cc) % M
            ok += (r == truth)
        res[n] = ok / T; print('n=%2d exact key values: state recovered in %d/%d planted streams' % (n, ok, T), flush=True)
    json.dump(res, open('/mnt/project-files/directions/results/t141_lcg_state_recovery.json', 'w'), indent=1)
