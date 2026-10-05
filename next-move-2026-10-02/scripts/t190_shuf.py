import json, numpy as np
from multiprocessing import Pool
import t190 as T
S, CL = T.build()
def job(a):
    k, rep = a; s = S[k]; M = T.alph(k)
    rng = np.random.default_rng(7000 + rep); vals = s[:20000]
    r = rng.choice(vals, T.NEED)
    return k, {'A': T.modeA(T.C, r, M, T.NOFF_A)[0], 'B': T.modeB(T.C, r, M, T.NOFF_B), 'C': T.modeC(T.C, r, M, T.NOFF_C)}
if __name__ == '__main__':
    with Pool(4) as p: res = p.map(job, [(k, i) for k in S for i in range(10)])
    json.dump(res, open('/mnt/project-files/next-move-2026-10-02/results/t190_shufnull.json', 'w')); print('shuf done')
