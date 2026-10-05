"""W3b: sentence lengths. LP2's clause marks survive any reordering inside a clause, so words-per-sentence is a second order-free trace of the hidden text."""
import re, sys, json, glob, os, numpy as np, pandas as pd, corpora
sys.path.insert(0, '/mnt/project-files/lp2-structure/scripts')
ROOT = corpora.ROOT
w = pd.read_csv(ROOT + 'atomic/words.csv'); w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
lp2 = w.groupby('clause_gid', sort=False).size().values
def sent_lengths(raw):
    raw = corpora.strip_pg(raw).replace("'", '').replace('’', '')
    out, n = [], 0
    for piece in re.findall(r"[A-Za-z]+|[.!?]", raw):
        if piece in '.!?':
            if n: out.append(n); n = 0
        else: n += 1
    return np.array(out)
texts = {k: ROOT + v for k, v in corpora.TEXTS.items()}
for f in sorted(glob.glob(ROOT + 'warmth-signal/corpora_extra/*.txt')):
    k = os.path.basename(f)[:-4]
    if not k.startswith('cicada-questions'): texts[k] = f
def summ(x): return dict(n=len(x), median=float(np.median(x)), mean=round(float(x.mean()), 1), p_le5=round(float((x <= 5).mean()), 3), p_ge30=round(float((x >= 30).mean()), 3))
bins = [1, 3, 5, 8, 12, 17, 23, 30, 40, 60, 10**6]
def h(x): return np.histogram(x, bins=bins)[0].astype(float)
def G(o, p): e = o.sum() * p; m = o > 0; return 2 * float((o[m] * np.log(o[m] / e[m])).sum())
o = h(lp2); rng = np.random.default_rng(245); rows = []
for k, f in texts.items():
    x = sent_lengths(open(f, errors='ignore').read())
    if len(x) < 3 * len(lp2): continue
    hx = h(x); p = (hx + .5) / (hx + .5).sum(); g = G(o, p)
    gs = []   # same-source chunks of as many sentences as LP2 has clauses
    for s in range(0, len(x) - len(lp2) + 1, max(1, len(lp2) // 2)):
        r = np.r_[x[:s], x[s + len(lp2):]]; hr = h(r); gs.append(G(h(x[s:s + len(lp2)]), (hr + .5) / (hr + .5).sum()))
    rows.append(dict(text=k, G=round(g, 1), P=float((np.array(gs) >= g).mean()), chunks=len(gs), **summ(x)))
rows.sort(key=lambda r: (-r['P'], r['G']))
print('LP2 clauses', summ(lp2))
for r in rows: print('%-50s G %6.1f P %.3f (%3d chunks) median %4.0f mean %5.1f <=5 %.3f >=30 %.3f' % (r['text'], r['G'], r['P'], r['chunks'], r['median'], r['mean'], r['p_le5'], r['p_ge30']))
json.dump(dict(lp2=summ(lp2), lp2_hist=o.tolist(), bins=bins, rows=rows), open('../results/w3_sentences.json', 'w'), indent=1)
