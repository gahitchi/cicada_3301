import json, glob, numpy as np
D = '/mnt/project-files/lab-architecture/tests/T280/'
null = sum((json.load(open(f)) for f in sorted(glob.glob(D + 'null_*.json'))), [])
rules = sorted(null[0]); M = np.array([[r[k] for k in rules] for r in null]); mu, sd = M.mean(0), M.std(0, ddof=1)
Z = (M - mu) / sd; nullmax = Z.max(1); q99 = float(np.quantile(nullmax, 0.99))
lp = json.load(open(D + 'lp2.json')); zl = (np.array([lp[k] for k in rules]) - mu) / sd
top = np.argsort(-zl)[:8]; Pmax = float((1 + (nullmax >= zl.max()).sum()) / (1 + len(nullmax)))
plants = json.load(open(D + 'plants.json')); pr = []
for p in plants:
    z = (np.array([p['scores'][k] for k in rules]) - mu) / sd; i = rules.index(p['rule'])
    pr.append(dict(plant=p['plant'], z_rule=float(z[i]), found=bool(z[i] > q99), argmax=rules[int(z.argmax())]))
fam = {f: float(zl[[i for i, r in enumerate(rules) if r.startswith(f)]].max()) for f in ('A:', 'R:', 'B:')}
out = dict(n_null=len(null), n_rules=len(rules), lp2_max_z=float(zl.max()), lp2_top=[(rules[i], float(zl[i])) for i in top],
           P_max=Pmax, null_max_q99=q99, null_max_median=float(np.median(nullmax)), family_max_z=fam,
           plants_found=sum(p['found'] for p in pr), plants=len(pr), plant_detail=pr,
           lp2_mean_z=float(zl.mean()), lp2_frac_z_pos=float((zl > 0).mean()))
json.dump(out, open(D + 'result.json', 'w'), indent=1); print(json.dumps(out, indent=1))
