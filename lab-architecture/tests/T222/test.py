"""T222 (own assumption, from the in-word lag-5 residue): every word is encrypted with the same fixed key pattern restarted at
the word's first rune (k = K[position in word] + o_w, o_w a per-word offset from anywhere, even a hash), with the skip rule.
Then c[j] - c[j'] inside a word = (p[j] - p[j']) + (K[j] - K[j']): across words it follows English in-word differences shifted by a
constant, whatever o_w is. A period-5 pattern would also explain the in-word lag-5 repeats (104/2105).
Statistic: for each position pair (j, j'), j < j' <= 9, j' - j >= 2 (adjacent pairs are biased by the skip rule), best shift
log-likelihood of the difference histogram under English in-word differences, summed over pairs. Null and power by simulation."""
import sys, json, math, itertools, numpy as np; sys.path.insert(0, '/mnt/project-files/lab-architecture')
from bench import data, lm
L2 = data.lp2(); C = L2.c.astype(int); WS = list(L2.word_start) + [len(C)]
WORDS = [(a, b) for a, b in zip(WS[:-1], WS[1:])]; LENS = [b - a for a, b in WORDS]
rng = np.random.default_rng(222)
# English in-word position-pair difference distributions (letter spelling), from held-out text cut at LP2 word lengths
def eng_pairs(n_words=40000):
    ws = [w for w in lm.corpus_words('1661.txt') if w.isalpha()]
    from bench import gp
    T = {}
    for w in ws[:n_words]:
        t = [int(x) for x in gp.letters(w.upper())]
        for j, jj in itertools.combinations(range(min(len(t), 10)), 2):
            if jj - j >= 2: T.setdefault((j, jj), np.zeros(29))[(t[j] - t[jj]) % 29] += 1
    return {k: (v + 0.5) / (v + 0.5).sum() for k, v in T.items()}
PE = eng_pairs()
def stat(c, words):
    tot = 0.0; per = {}
    H = {}
    for a, b in words:
        n = min(b - a, 10)
        for j, jj in itertools.combinations(range(n), 2):
            if jj - j >= 2: H.setdefault((j, jj), np.zeros(29, int))[(c[a + j] - c[a + jj]) % 29] += 1
    for k, h in H.items():
        if k not in PE or h.sum() < 30: continue
        lp = np.log(29 * PE[k]); best = max(float((h * np.roll(lp, s)).sum()) for s in range(29))
        per[k] = best; tot += best
    return tot, per
def enc_skip(p, keyfn, q=0.8):
    c = np.zeros(len(p), int); last = None; out = []
    return c
def simulate(planted):
    """English with LP2 word lengths; key: random uniform (null) or fixed 10-pattern restarted per word + random per-word offset."""
    K = rng.integers(0, 29, 12); ct = np.zeros(len(C), int); last = None
    txt = lm.heldout_text(len(C) + 2000, rng); pos = 0
    for a, b in WORDS:
        o = int(rng.integers(0, 29)); kpos = 0
        for i in range(a, b):
            x = txt[pos]; pos += 1
            while True:
                k = (K[kpos % 12] + o) % 29 if planted else int(rng.integers(0, 29)); kpos += 1
                y = (x + k) % 29
                if last is None or y != last or rng.random() > 0.8: break
            ct[i] = y; last = y
    return ct
real, per = stat(C, WORDS)
null = [stat(simulate(False), WORDS)[0] for _ in range(30)]
plant = [stat(simulate(True), WORDS)[0] for _ in range(5)]
# the lag-5 residue itself, for the record
l5 = sum(1 for a, b in WORDS for j in range(b - a - 5) if C[a + j] == C[a + j + 5]); n5 = sum(max(0, b - a - 5) for a, b in WORDS)
res = dict(real=real, null_mean=float(np.mean(null)), null_sd=float(np.std(null)), z=(real - np.mean(null)) / np.std(null),
           P=float(np.mean(np.array(null) >= real)), planted_mean=float(np.mean(plant)), planted_z=(np.mean(plant) - np.mean(null)) / np.std(null),
           inword_lag5=f'{l5}/{n5}', top_pairs=sorted([(round(v, 1), k) for k, v in per.items()], reverse=True)[:6])
json.dump(res, open('/mnt/project-files/lab-architecture/tests/T222/result.json', 'w'), indent=1, default=str); print(json.dumps(res, indent=1, default=str))
