import json, glob, numpy as np
TG = json.load(open('targets.json')); NT = len(TG)
best = np.full(NT, 99); zeros = np.zeros(NT, int); where = {}; nb = 0
for f in glob.glob('books_[0-9].jsonl'):
    for l in open(f):
        try: r = json.loads(l)
        except Exception: continue
        if r.get('status') != 'ok': continue
        nb += 1
        for k, v in r.get('best', {}).items():
            k = int(k)
            if v[0] < best[k]: best[k] = v[0]; where[k] = [r['repo']] + v
        for k in r.get('zeros', {}): zeros[int(k)] += 1
idx = {}
for i, (kd, k, n) in enumerate(TG): idx[(kd, k)] = i
rows = []; rank_z = []; rank_b = []
for i, (kd, k, n) in enumerate(TG):
    if kd != 'lp2': continue
    dz = np.array([zeros[idx[('decoy%d' % d, k)]] for d in range(20)]); db = np.array([best[idx[('decoy%d' % d, k)]] for d in range(20)])
    pz = (1 + (dz >= zeros[i]).sum()) / 21; pb = (1 + (db <= best[i]).sum()) / 21
    rank_z.append(pz); rank_b.append(pb)
    rows.append(dict(sentence=k, words=n, best=int(best[i]), zero_books=int(zeros[i]), decoy_best_median=float(np.median(db)), decoy_zero_median=float(np.median(dz)), p_zero=round(pz, 3), p_best=round(pb, 3), where=where.get(i)))
ctl = [dict(t=TG[i], best=int(best[i]), where=where.get(i)) for i in range(NT) if TG[i][0].startswith('control')]
# overall: mean of -log p over sentences, LP2 vs each decoy treated as LP2 (leave-one-out ranks)
def score(kd):
    s = 0
    for (k0, k, n) in [t for t in TG if t[0] == 'lp2']:
        vals = [zeros[idx[(kd, k)]]] + [zeros[idx[('decoy%d' % d, k)]] for d in range(20) if 'decoy%d' % d != kd] + ([zeros[idx[('lp2', k)]]] if kd != 'lp2' else [])
        s += np.mean(np.array(vals[1:]) >= vals[0])
    return s
S = {kd: score(kd) for kd in ['lp2'] + ['decoy%d' % d for d in range(20)]}
out = dict(books=nb, controls=ctl, lp2_score=S['lp2'], decoy_scores=sorted(S[k] for k in S if k != 'lp2'),
           P_overall=float((1 + sum(S[k] <= S['lp2'] for k in S if k != 'lp2')) / 21),
           sentences_beating_all_decoys=[r for r in rows if r['p_zero'] <= 1 / 21 + 1e-9 or r['p_best'] <= 1 / 21 + 1e-9],
           rows=sorted(rows, key=lambda r: r['p_zero']))
json.dump(out, open('result.json', 'w'), indent=1)
print('books', nb, 'controls', [(c['t'][0], c['best']) for c in ctl]); print('LP2 score', round(S['lp2'], 2), 'decoys', [round(x, 2) for x in out['decoy_scores']], 'P', out['P_overall'])
for r in out['sentences_beating_all_decoys']: print(r)
