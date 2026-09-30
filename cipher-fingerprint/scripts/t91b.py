"""T91b (addendum A): in-word difference profiles for F1, F3, F5 and the lag-5 control; plus sensitivity S1 on the stored matrix."""
import json, random, zlib, numpy as np
import fplib as F, gen, analyse_t91 as A
names = ['F1 iid', 'F3 in-word lag-5 key repeat r=0.3', 'F3 in-word lag-5 key repeat r=0.6', 'F5 per-word period-5 key', 'C2 totient', 'C7 per-word step progressive']
out = {}
real = F.features_b(F.REAL); print('real', {k: round(v, 1) for k, v in real.items()})
def judgeb(fp, arr):
    r = {}
    for k in fp:
        a = np.array(arr[k]); z = (fp[k] - a.mean()) / max(a.std(), 1e-9); r[k] = (round(z, 1), bool(fp[k] < a.min() or fp[k] > a.max()))
    bad = [k for k, (z, o) in r.items() if abs(z) >= 4 and o]
    return r, bad
ctrl = None
for pool in ('pp', 'lp'):
    by = F.pool(pool); mats = A.load(pool)
    for n in names:
        rng = random.Random(zlib.crc32((n + pool + 'b').encode())); q = mats[n]['q']
        arr = {k: [] for k in real}
        for _ in range(100):
            fb = F.features_b(gen.make(n, F.plaintext(by, rng), rng, q))
            for k in fb: arr[k].append(fb[k])
        r, bad = judgeb(real, arr)
        out['%s|%s' % (n, pool)] = dict(z=r, excluded_by=bad, means={k: round(float(np.mean(v)), 1) for k, v in arr.items()})
        print(pool, '%-36s' % n, 'EXCLUDED' if bad else 'ok', bad, {k: r[k][0] for k in r})
        if pool == 'pp' and n == 'F1 iid': iid_arr = arr
        if pool == 'pp' and n == 'F3 in-word lag-5 key repeat r=0.6': f3_arr = arr
# control
hb = F.pool('holmes'); rng = random.Random(991); n = 'F3 in-word lag-5 key repeat r=0.6'
cf = F.features_b(gen.make(n, F.plaintext(hb, rng), rng, A.load('pp')[n]['q']))
out['control_F3_vs_F3'] = judgeb(cf, f3_arr); out['control_F3_vs_F1'] = judgeb(cf, iid_arr)
print('control vs own', out['control_F3_vs_F3']); print('control vs iid', out['control_F3_vs_F1'])
# sensitivity S1
fp = json.load(open(F.HERE + '/results/real_fingerprint.json'))
A.SCORED = [k for k in A.SCORED if k not in ('rep5', 'rep5_samesplit', 'rep6')]
s1 = {}
for pool in ('pp', 'lp'):
    for name, d in A.load(pool).items(): s1.setdefault(name, {})[pool] = A.judge(fp, d)
out['S1'] = {k: {p: (v['verdict'], v['fails'][:3], v['lag5']) for p, v in r.items()} for k, r in s1.items()}
json.dump(out, open(F.HERE + '/results/t91b.json', 'w'), indent=1, default=str)
for k, r in sorted(s1.items()):
    if any(v['verdict'] != 'EXCLUDED' for v in r.values()):
        print('S1 not excluded in some pool: %-40s' % k, {p: (v['verdict'], v['worst'], v['lag5']) for p, v in r.items()})
