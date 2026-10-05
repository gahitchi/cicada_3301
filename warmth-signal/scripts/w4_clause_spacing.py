"""T248: are LP2's clause marks spaced like real sentence ends, or like marks dropped at random (geometric gaps)?
Real sentences are less variable than random gaps (few 1-2 word and few very long sentences). Statistic: coefficient of variation (CV)
and share of 1-2 word clauses, for LP2 vs (a) geometric gaps with LP2's mean, (b) 168-sentence chunks of 50 English texts, (c) LP1."""
import json, numpy as np, pandas as pd, w3_sentences as S
rng = np.random.default_rng(248)
w = pd.read_csv(S.ROOT + 'atomic/words.csv')
def cl(df): return df.groupby('clause_gid', sort=False).size().values
lp2 = cl(w[(w.page_start >= 15) & (~w.solved)]); lp1 = cl(w[w.page_start < 15])
def feats(x): x = np.asarray(x, float); return dict(cv=x.std() / x.mean(), short=float((x <= 2).mean()), long=float((x >= 40).mean()), mean=x.mean())
n = len(lp2); f2 = feats(lp2)
geo = [feats(rng.geometric(1 / lp2.mean(), n)) for _ in range(5000)]
eng = []
for k, f in S.texts.items():
    x = S.sent_lengths(open(f, errors='ignore').read())
    for s in range(0, len(x) - n, n): eng.append(dict(text=k, **feats(x[s:s + n])))
def pct(key, pool): v = np.array([g[key] for g in pool]); return float((v >= f2[key]).mean()), float(np.median(v)), float(np.percentile(v, 5)), float(np.percentile(v, 95))
out = dict(lp2=f2, lp1=feats(lp1), n=n)
for key in ('cv', 'short', 'long'):
    out[key] = dict(geometric=pct(key, geo), english=pct(key, eng))
    print('%-5s LP2 %.3f | random gaps: P(>=) %.3f median %.3f [5-95%% %.3f-%.3f] | English chunks: P(>=) %.3f median %.3f [%.3f-%.3f]' % ((key, f2[key]) + out[key]['geometric'] + out[key]['english']))
# per text: how many of each text's chunks have CV at least LP2's
bytext = {}
for e in eng: bytext.setdefault(e['text'], []).append(e['cv'])
out['cv_by_text'] = {k: [round(float(np.median(v)), 3), round(float(np.mean(np.array(v) >= f2['cv'])), 3), len(v)] for k, v in bytext.items()}
print('LP1', feats(lp1)); print('English chunks', len(eng))
print(sorted(out['cv_by_text'].items(), key=lambda kv: -kv[1][0])[:12])
json.dump(out, open('../results/w4_clause_spacing.json', 'w'), indent=1)
