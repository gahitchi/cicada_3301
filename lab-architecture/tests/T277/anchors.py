# T277: did the shuffle leave (a) sentence-first words or (b) words inside quotes in place? (prereg tests/T275/prereg.md)
import csv, json, numpy as np, importlib.util as u
s = u.spec_from_file_location('t255', '/mnt/project-files/lab-architecture/tests/T255/test.py'); T = u.module_from_spec(s); s.loader.exec_module(T)
ROOT = '/mnt/project-files/'; K = 13
L, cl = T.lp2(); X = np.minimum(L, 12); N = len(X)
first = np.r_[True, cl[1:] != cl[:-1]]
# English profiles (letters): overall, sentence-initial, adjacent-pair joint
C = T.corpora(); allc = np.ones(K); inic = np.ones(K); J = np.ones((K, K))
for S in C.values():
    for snt in S:
        x = np.minimum(np.array(snt), 12); np.add.at(allc, x, 1); inic[x[0]] += 1; np.add.at(J, (x[:-1], x[1:]), 1)
pa, pi = allc / allc.sum(), inic / inic.sum(); J /= J.sum(); pmi = np.log(J / np.outer(J.sum(1), J.sum(0)))
lp2_marg = np.bincount(X, minlength=K) + 0.5; lp2_marg /= lp2_marg.sum()
def llr_first(x, f, marg): return float(np.log(pi[x[f]] / marg[x[f]]).sum())
# (b) quote spans as word index ranges
q = json.load(open(ROOT + 'atomic/derived/quotes.json'))['ticks']; ticks = [t['char_gid'] for t in q if t['kind'] == 'quote' and t['page'] >= 15]
rows = [r for r in csv.DictReader(open(ROOT + 'atomic/words.csv')) if int(r['page_start']) >= 15 and r['solved'] == 'False']
rows.sort(key=lambda r: int(r['word_gid'])); wid = [int(r['word_gid']) for r in rows]
firstchar = {}
for r in csv.DictReader(open(ROOT + 'atomic/chars.csv')):
    if r['kind'] == 'rune' and r['word_gid'] != '' and r['part'] == 'LP2': firstchar.setdefault(int(r['word_gid']), int(r['gid']))
fc = np.array([firstchar[w] for w in wid])
spans = [(int(np.searchsorted(fc, a, side='right')), int(np.searchsorted(fc, b, side='right'))) for a, b in zip(ticks[0::2], ticks[1::2])]
def llr_quotes(x): return float(sum(pmi[x[i], x[i + 1]] for a, b in spans for i in range(a, b - 1)))
rng = np.random.default_rng(277)
real_a = llr_first(X, first, lp2_marg); real_b = llr_quotes(X)
nul_a = []; nul_b = []
for _ in range(20000):
    y = rng.permutation(X); nul_a.append(llr_first(y, first, lp2_marg)); nul_b.append(llr_quotes(y))
nul_a, nul_b = np.array(nul_a), np.array(nul_b)
# calibration on English chunks with LP2's frame size: anchored-first vs full shuffle; quotes kept in order vs shuffled
cal = dict(a_anchored=[], a_shuffled=[], b_kept=[], b_shuffled=[])
names = sorted(C)
for i in range(300):
    l, c = T.chunk(C[names[i % len(names)]], rng); l = np.minimum(l, 12); f = np.r_[True, c[1:] != c[:-1]]
    m = np.bincount(l, minlength=K) + 0.5; m /= m.sum()
    sh = l.copy(); rest = np.flatnonzero(~f); sh[rest] = rng.permutation(l[rest]); cal['a_anchored'].append(llr_first(sh, f, m))
    cal['a_shuffled'].append(llr_first(rng.permutation(l), f, m))
    full = rng.permutation(l); kept = full.copy()
    for a, b in spans: kept[a:b] = l[a:b]
    cal['b_kept'].append(llr_quotes(kept)); cal['b_shuffled'].append(llr_quotes(full))
cal = {k: np.array(v) for k, v in cal.items()}
thr_a = np.quantile(nul_a, 0.99); thr_b = np.quantile(nul_b, 0.99)
out = dict(spans_words=[b - a for a, b in spans],
  a=dict(lp2=real_a, null_mean=float(nul_a.mean()), P=float((nul_a >= real_a).mean()), power_anchored=float((cal['a_anchored'] - cal['a_shuffled'].mean() + nul_a.mean() >= thr_a).mean()),
         english_anchored_mean=float(cal['a_anchored'].mean()), english_shuffled_mean=float(cal['a_shuffled'].mean())),
  b=dict(lp2=real_b, null_mean=float(nul_b.mean()), P=float((nul_b >= real_b).mean()), power_kept=float((cal['b_kept'] >= thr_b).mean()),
         english_kept_mean=float(cal['b_kept'].mean()), english_shuffled_mean=float(cal['b_shuffled'].mean())))
print(json.dumps(out, indent=1)); json.dump(out, open('result.json', 'w'), indent=1)
