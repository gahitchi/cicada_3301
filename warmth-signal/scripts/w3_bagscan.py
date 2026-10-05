"""T246: is LP2 (or one of its sections) a contiguous passage of a known text with its words shuffled? (T192 points to a whole-text shuffle;
T174 only checked clause-sized windows.) A shuffled passage keeps its exact bag of word lengths, so the right window matches with distance ~0.
Distance = L1 between length histograms. Null: the same scan for held-out passages from texts that are not in the panel."""
import json, glob, os, numpy as np, pandas as pd, corpora
CAP = 20
ROOT = corpora.ROOT
C = corpora.everything()
w = pd.read_csv(ROOT + 'atomic/words.csv'); w = w[(w.page_start >= 15) & (~w.solved)].sort_values('word_gid')
lens = np.minimum(w.length.values, CAP); seg = w.segment.values
def hist(x): return np.bincount(x, minlength=CAP + 1)
def scan(o, n, texts):
    best = (10**9, None, None)
    for k, v in texts.items():
        v = np.minimum(np.array(v), CAP)
        if len(v) < n: continue
        P = np.zeros((len(v) + 1, CAP + 1), np.int32); P[1:] = np.cumsum(np.eye(CAP + 1, dtype=np.int32)[v], 0)
        d = np.abs(P[n:] - P[:-n] - o[None, :]).sum(1); i = int(d.argmin())
        if d[i] < best[0]: best = (int(d[i]), k, i)
    return best
units = [('all LP2', lens)] + [('segment %d' % s, lens[seg == s]) for s in sorted(set(seg)) if (seg == s).sum() > 20]
rng = np.random.default_rng(246); out = []
names = list(C)
GROUP = {'melville-moby_dick': 'mobydick', 'Leaves-of-Grass_1322': 'whitman-leaves', 'Paradise-Lost_20': 'milton-paradise', 'Paradise-Lost_26': 'milton-paradise'}
grp = lambda k: GROUP.get(k, k)
for name, x in units:
    n = len(x); o = hist(x); b = scan(o, n, C)
    # null: passages of n words from a text, scanned against the panel WITHOUT that text (what a non-source text looks like)
    null = []
    for t in range(30):
        k = names[int(rng.integers(len(names)))]
        while len(C[k]) < 3 * n: k = names[int(rng.integers(len(names)))]
        v = np.minimum(np.array(C[k]), CAP); a = int(rng.integers(0, len(v) - n))
        null.append(scan(hist(v[a:a + n]), n, {j: C[j] for j in C if grp(j) != grp(k)})[0])
    out.append(dict(unit=name, words=n, best_dist=b[0], best_text=b[1], best_word=b[2], null_min=int(min(null)), P=float(np.mean(np.array(null) <= b[0])), null_median=float(np.median(null))))
    print('%-11s %5d words  best distance %4d (%s @%s)  non-source passages: min %d median %.0f  P %.2f' % (name, n, b[0], b[1], b[2], min(null), np.median(null), np.mean(np.array(null) <= b[0])), flush=True)
json.dump(out, open('../results/w3_bagscan.json', 'w'), indent=1)
