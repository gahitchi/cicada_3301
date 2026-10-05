# T255 robustness: rerun the A/E/B/C construction classifier with English word lengths measured in LP1 book-spelling runes
import sys, re, json, numpy as np
sys.path.insert(0, '../T255'); sys.path.insert(0, '../../bench')
import test as T, gp
def sentences_book(raw):
    raw = raw.replace("'", '').replace('’', '').replace('‘', ''); out = []
    for s in re.split(r'[.!?]+', raw):
        L = [len(gp.book(w)) for w in re.findall(r'[A-Za-z]+', s)]; L = [x for x in L if x > 0]
        if L: out.append(L)
    return out
T.sentences = sentences_book
rng = np.random.default_rng(2571); C = T.corpora(); names = sorted(C)
KINDS = ['A', 'E', 'F', 'B', 'C']; sims = {k: [] for k in KINDS}
for i in range(300):
    L, cl = T.chunk(C[names[i % len(names)]], rng)
    for k in KINDS: sims[k].append(T.stats(*T.construct(L, cl, k, rng)))
sims = {k: np.array(v) for k, v in sims.items()}
real = np.array(T.stats(*T.lp2())); out = {}
import math
class chi2:
    @staticmethod
    def sf(x, k=7): return math.erfc(math.sqrt(x/2)) + math.sqrt(2*x/math.pi)*math.exp(-x/2)*(1 + x/3 + x*x/15)
for k in KINDS:
    mu = sims[k].mean(0); cov = np.cov(sims[k].T); d = real - mu; m2 = float(d @ np.linalg.solve(cov, d))
    out[k] = dict(mahal2=round(m2, 2), P=float(chi2.sf(m2, 7)), z=[round(float(x), 2) for x in d / np.sqrt(np.diag(cov))], mean=[round(float(x), 3) for x in mu])
print(json.dumps(out, indent=0)); json.dump(out, open('result_book_spelling.json', 'w'), indent=1)
