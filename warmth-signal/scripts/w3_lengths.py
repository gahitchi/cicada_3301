"""W3 plaintext-closeness meter: how close is LP2's word-length profile to each candidate text? (graded; order-free, because T170/T192 show LP2 has no word order)"""
import numpy as np, json, corpora
CAP = 13
def hist(L):
    h = np.bincount(np.minimum(L, CAP), minlength=CAP + 1)[1:].astype(float); return h
def G(obs, p):
    e = obs.sum() * p; m = obs > 0
    return 2 * float((obs[m] * np.log(obs[m] / e[m])).sum())
if __name__ == '__main__':
 C = corpora.all_corpora(); lp2 = np.array(corpora.lp2()); N = len(lp2)
 H = {k: hist(np.array(v)) for k, v in C.items()}
 P = {k: (h + 0.5) / (h + 0.5).sum() for k, h in H.items()}
 o = hist(lp2)
 out = {'lp2_hist': o.tolist(), 'texts': {}}
 # calibration null per text: G of consecutive N-word chunks against the rest of the same text
 for k, v in C.items():
     v = np.array(v); gs = []
     if len(v) >= 3 * N:
         for s in range(0, len(v) - N + 1, N // 2):
             ch = v[s:s + N]; rest = np.r_[v[:s], v[s + N:]]
             hr = hist(rest); gs.append(G(hist(ch), (hr + .5) / (hr + .5).sum()))
     g = G(o, P[k])
     out['texts'][k] = dict(n=len(v), G_lp2=g, chunk_G=gs, pct=(float(np.mean(np.array(gs) >= g)) if gs else None),
                            share=(H[k] / H[k].sum()).round(4).tolist())
 # confusion: does the meter pick a chunk's own text among all texts?
 big = [k for k in C if len(C[k]) >= 3 * N]
 hits = tot = 0
 for k in big:
     v = np.array(C[k])
     for s in range(0, len(v) - N + 1, N):
         ch = hist(v[s:s + N]); rest = np.r_[v[:s], v[s + N:]]
         best = min(big, key=lambda j: G(ch, P[j]) if j != k else G(ch, (hist(rest) + .5) / (hist(rest) + .5).sum()))
         hits += best == k; tot += 1
 out['calibration_top1'] = [hits, tot]
 json.dump(out, open('../results/w3_lengths.json', 'w'), indent=1)
 print('calibration: own text picked first in %d/%d chunks of %d words' % (hits, tot, N))
 print('%-18s %7s %8s %s' % ('text', 'words', 'G(LP2)', 'share of own chunks at least this far'))
 for k, d in sorted(out['texts'].items(), key=lambda x: x[1]['G_lp2']):
     print('%-18s %7d %8.1f %s' % (k, d['n'], d['G_lp2'], d['pct']))
 print('LP2 share', (o / o.sum()).round(3))
 for k in ('sherlock', 'kybalion', 'liberal', 'lp1_cicada', 'cicada_signed'):
     print(k.ljust(14), np.array(out['texts'][k]['share']).round(3))
