"""T86: count mod 29 = phi(page) mod 29 on held-out solved pages and on fresh count types of the unsolved pages."""
import json, numpy as np, pandas as pd
from sympy import totient
from rlib import R
rng = np.random.default_rng(86)
cat = pd.read_csv('/mnt/project-files/page-numerology/catalogue_pages.csv')
marks = pd.read_csv('/mnt/project-files/atomic/marks.csv'); pages = pd.read_csv('/mnt/project-files/atomic/pages.csv').dropna(subset=['page'])
words = pd.read_csv('/mnt/project-files/atomic/words.csv')
Q = ['runes', 'words', 'lines', 'clause_marks', 'ornaments', 'ornament_dots', 'word_dots', 'gp_sum', 'value_sum', 'lp2_start']
def tots(pg):
    t1 = int(totient(pg)) % 29 if pg > 0 else -1
    t2 = int(totient(pg - 15)) % 29 if pg > 15 else -1
    return t1, t2
def run(df, cols, n=20000):
    df = df.reset_index(drop=True); T = np.array([tots(int(p)) for p in df.page])
    V = []; M = []
    for c in cols:
        v = df[c].values.astype(float); ok = ~np.isnan(v) & (v > 0); V.append(np.where(ok, v, -1).astype(np.int64)); M.append(ok)
    V = np.array(V); M = np.array(M)
    def hits(V):
        r = V % 29; return (((r == T[:, 0]) | (r == T[:, 1])) & (V > 0)).sum()
    real = int(hits(V)); null = np.empty(n)
    for i in range(n):
        W = V.copy()
        for k in range(len(cols)):
            ix = np.flatnonzero(M[k]); W[k, ix] = V[k, rng.permutation(ix)]
        null[i] = hits(W)
    return dict(real=real, null_mean=float(null.mean()), null_sd=float(null.std()), P=float((1 + (null >= real).sum()) / (n + 1)), pages=len(df), cols=cols)
out = {}
U = cat[(cat.page >= 15) & (cat.page <= 70) & (cat.runes > 0)]
out['instrument_check_original_unsolved'] = run(U, Q)
H = cat[cat.solved == True]
out['T86a_heldout_solved'] = run(H, [c for c in Q if c != 'lp2_start'])
# fresh count types on unsolved pages
Ru = R[(R.page >= 15) & (R.page <= 70) & (R.solved == False)].sort_values('rune_gid')
f = pd.DataFrame({'page': sorted(Ru.page.unique())})
f['F_runes'] = f.page.map(Ru[Ru.value == 0].groupby('page').size()).fillna(0)
f['doublets'] = f.page.map({p: int((g.value.values[1:] == g.value.values[:-1]).sum()) for p, g in Ru.groupby('page')})
f['one_rune_words'] = f.page.map(Ru[Ru.word_len == 1].groupby('page').size()).fillna(0)
f['red_runes'] = f.page.map(pages.set_index('page').n_red_runes)
f['split_words'] = f.page.map(words[words.split_across_lines == True].groupby('page_start').size()).fillna(0)
f['ticks'] = f.page.map(marks[marks.kind == 'tick'].groupby('page').size()).fillna(0)
fresh = ['F_runes', 'doublets', 'one_rune_words', 'red_runes', 'split_words', 'ticks']
out['fresh_values_nonzero'] = {c: int((f[c] > 0).sum()) for c in fresh}
out['T86b_fresh_unsolved'] = run(f, fresh)
print(json.dumps(out, indent=1)); json.dump(out, open('../results/t86_totient.json', 'w'), indent=1)
