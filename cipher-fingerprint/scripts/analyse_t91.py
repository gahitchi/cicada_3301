"""T91 analysis: score a fingerprint (real or a control) against every stored construction, per the pre-registered criteria."""
import json, glob, sys, numpy as np
import fplib as F
SCORED = [k for k in json.load(open(F.HERE + '/results/real_fingerprint.json')) if k != 'rep5_pairs']
def load(pool):
    out = {}
    for fn in glob.glob(F.HERE + '/results/matrix/*__%s.json' % pool):
        d = json.load(open(fn)); out[d['name']] = d
    return out
def judge(fp, d):
    z = {}; outside = {}
    for k in SCORED:
        a = np.array(d['features'][k]); sd = max(a.std(), 1e-9)
        z[k] = (fp[k] - a.mean()) / sd; outside[k] = fp[k] < a.min() or fp[k] > a.max()
    bad = [k for k in SCORED if abs(z[k]) >= 4.0 and outside[k]]
    mx = max(SCORED, key=lambda k: abs(z[k]))
    verdict = 'EXCLUDED' if bad else ('MARGINAL' if abs(z[mx]) >= 3.0 else 'SURVIVES')
    in5 = np.array(d['features']['in5']); x5 = np.array(d['features']['x5'])
    lag5 = in5.mean() >= 1.25 and x5.mean() <= 1.10 and np.percentile(in5, 1) <= fp['in5'] <= np.percentile(in5, 99)
    bad.sort(key=lambda k: -abs(z[k]))
    return dict(verdict=verdict, fails=[(k, round(z[k], 1)) for k in bad], worst=(mx, round(z[mx], 1)), lag5=bool(lag5),
                in5=round(in5.mean(), 2), x5=round(x5.mean(), 2), in1=round(np.mean(d['features']['in1']), 3), q=d['q'])
if __name__ == '__main__':
    fp = json.load(open(F.HERE + '/results/real_fingerprint.json'))
    res = {}
    for pool in ('pp', 'lp'):
        for name, d in sorted(load(pool).items()):
            res.setdefault(name, {})[pool] = judge(fp, d)
    json.dump(res, open(F.HERE + '/results/t91_real_verdicts.json', 'w'), indent=1)
    for name, r in res.items():
        print('%-42s' % name, ' | '.join('%s %-8s worst %s %s in5 %.2f x5 %.2f%s fails:%s' % (p, v['verdict'], v['worst'][0], v['worst'][1], v['in5'], v['x5'], ' LAG5' if v['lag5'] else '', ','.join(k for k, _ in v['fails'][:4])) for p, v in r.items()))
