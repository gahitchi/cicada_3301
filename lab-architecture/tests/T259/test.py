import sys, json, numpy as np
from scipy.optimize import linear_sum_assignment
import importlib.util as _u
_s = _u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = _u.module_from_spec(_s); _s.loader.exec_module(T)
from multiprocessing import Pool
N = 2896; K = 13
def pmi_table():
    C = T.corpora(); J = np.ones((K, K))
    for S in C.values():
        x = np.minimum(np.concatenate([np.array(s) for s in S]), 12); np.add.at(J, (x[:-1], x[1:]), 1)
    J = (J + J.T) / 2; J /= J.sum(); p = J.sum(1)
    return np.log(J / np.outer(p, p)), C
def score_W(c, Wc, M):
    R = N // Wc; ex = N % Wc
    starts = [np.arange(k * R, k * R + min(k, ex) + 1) for k in range(Wc)]
    S = np.full((Wc, Wc), -1e9)
    cache = {}
    def win(s1, s2):
        d = s2 - s1
        if d < 0: s1, s2, d = s2, s1, -d
        if s2 + R > N: return -1e9
        if d not in cache:
            v = M[c[:N - d], c[d:]]; cache[d] = np.r_[0, np.cumsum(v)]
        P = cache[d]; return P[s1 + R] - P[s1]
    for a in range(Wc):
        for b in range(Wc):
            if a == b: continue
            S[a, b] = max(win(s1, s2) for s1 in starts[a] for s2 in starts[b])
    r, cidx = linear_sum_assignment(-S)
    # drop the weakest link (the last original column has no successor)
    vals = np.sort(S[r, cidx]); return float(vals[1:].sum())
WS = list(range(2, 61))
def search(c, M): return np.array([score_W(c, w, M) for w in WS])
def transpose(L, Wc, rng):
    rows = [L[i:i + Wc] for i in range(0, len(L), Wc)]; order = rng.permutation(Wc)
    out = []
    for col in order: out += [r[col] for r in rows if col < len(r)]
    return np.array(out)
def job(args):
    kind, seed = args; rng = np.random.default_rng(seed)
    if kind == 'null': c = rng.permutation(LP2)
    elif kind == 'real': c = LP2
    else:
        S = C[NAMES[seed % len(NAMES)]]; L, _ = T.chunk(S, rng); Wc = int(rng.integers(5, 61)); c = np.minimum(transpose(np.minimum(L, 12), Wc, rng), 12)
        return kind, seed, Wc, search(c, M).tolist()
    return kind, seed, None, search(c, M).tolist()
M, C = pmi_table(); NAMES = sorted(C)
LP2 = np.minimum(T.lp2()[0], 12)
if __name__ == '__main__':
    import time; t = time.time()
    jobs = [('real', 0)] + [('null', 1000 + i) for i in range(int(sys.argv[1]))] + [('plant', 2000 + i) for i in range(int(sys.argv[2]))]
    out = open('jobs.jsonl', 'a')
    with Pool(4) as p:
        for r in p.imap_unordered(job, jobs):
            out.write(json.dumps(dict(kind=r[0], seed=r[1], W=r[2], scores=r[3])) + '\n'); out.flush(); print(r[0], r[1], r[2], round(time.time() - t), flush=True)
