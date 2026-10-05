"""Motif machinery for T236 (27x27 'three-generator / 2z-3z totient fork' claim, re-implemented from the repo's markdown definitions:
the repo has no code). A structure = three cells a-m-c on one straight line (8 directions) with equal step d >= 1.
A three-generator motif = three structures with the same end values (a at one end, c at the other), three DISTINCT centre values
that share one totient z = phi(m), so all three 'compile' to the same key a-phi(m)-c."""
import sys, itertools, numpy as np
from math import gcd
sys.path.insert(0, '/mnt/project-files/lab-architecture')
PHI = [0] + [sum(1 for k in range(1, n + 1) if gcd(n, k) == 1) for n in range(1, 29)]
DIRS = [(0, 1), (1, 0), (1, 1), (1, -1)]
def structures(G):
    """all equal-step triples, both orientations: list of (a, m, c, cell_a, cell_m, cell_c)."""
    n = G.shape[0]; out = []
    for r in range(n):
        for c in range(n):
            for dr, dc in DIRS:
                for d in range(1, n):
                    r2, c2 = r + 2 * d * dr, c + 2 * d * dc
                    if not (0 <= r2 < n and 0 <= c2 < n): break
                    A, M, Cc = (r, c), (r + d * dr, c + d * dc), (r2, c2)
                    out.append((G[A], G[M], G[Cc], A, M, Cc)); out.append((G[Cc], G[M], G[A], Cc, M, A))
    return out
def collinear_equal(p, q, s):
    """p, q, s distinct cells on one of the 4 axes with equal spacing in some order."""
    for x, y, z in itertools.permutations((p, q, s)):
        dr1, dc1 = y[0] - x[0], y[1] - x[1]; dr2, dc2 = z[0] - y[0], z[1] - y[1]
        if (dr1, dc1) == (dr2, dc2) and (dr1, dc1) != (0, 0) and (dr1 == 0 or dc1 == 0 or abs(dr1) == abs(dc1)): return True
    return False
def motifs(G, tie='c_mirror'):
    """three-generator motifs. tie: 'c_mirror' (three c-endpoints form an equal-step line, as SOON), 'a_mirror', 'any_mirror'
    (either end), 'none' (no geometric tie). Returns list of (a, c, z, centres, cells)."""
    S = structures(G); by = {}
    for s in S:
        a, m, c = int(s[0]), int(s[1]), int(s[2])
        if m == 0: continue
        by.setdefault((a, c, PHI[m]), []).append(s)
    res = []
    for (a, c, z), L in by.items():
        if len({int(s[1]) for s in L}) < 3: continue
        for t in itertools.combinations(L, 3):
            if len({int(s[1]) for s in t}) < 3: continue
            ce = [s[5] for s in t]; ae = [s[3] for s in t]
            okc = len(set(ce)) == 3 and collinear_equal(*ce); oka = len(set(ae)) == 3 and collinear_equal(*ae)
            ok = {'c_mirror': okc, 'a_mirror': oka, 'any_mirror': okc or oka, 'none': True}[tie]
            if ok: res.append((a, c, z, tuple(sorted(int(s[1]) for s in t)), tuple(sorted((s[3], s[4], s[5]) for s in t))))
    return res
def undirected(res):
    """collapse a motif and its mirror reading (a<->c swap never produces the same motif; we keep unique cell sets)."""
    return {frozenset(cells_tuple for cells_tuple in r[4]) for r in res}
