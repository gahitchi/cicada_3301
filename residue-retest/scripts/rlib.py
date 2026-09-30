"""Shared loaders and the DG surrogate generator for T80-T90."""
import numpy as np, pandas as pd
from numba import njit
A = '/mnt/project-files/atomic/'
R = pd.read_csv(A + 'runes.csv', low_memory=False)
U = R[(R.page >= 15) & (R.page <= 70) & (R.solved == False)].sort_values('rune_gid').reset_index(drop=True)
C = U.value.values.astype(np.int64)          # 12,956 unsolved runes
N0 = 12880                                   # lp2_pages 0-54 length used by T16/D-01
PAGE = U.page.values; LINE = U.line_gid.values; SEG = U.segment.values; WORD = U.word_gid.values
DOUB = (C[1:] == C[:-1]).mean()

@njit(cache=True)
def _dg(n, q, seed):
    np.random.seed(seed)
    out = np.empty(n, np.int64); out[0] = np.random.randint(29)
    for i in range(1, n):
        while True:
            x = np.random.randint(29)
            if x != out[i - 1] or np.random.random() > q: break
        out[i] = x
    return out

def fit_q(target=DOUB):
    # doublet rate of DG = (1-q)/29 / (1 - q/29)  ->  solve for q
    d = target; return (1 - 29 * d) / (1 - d)
Q = fit_q()
def dg(n, seed): return _dg(n, Q, seed)
