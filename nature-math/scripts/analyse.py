import json, numpy as np
R = '/mnt/project-files/nature-math/results/'
a = [json.loads(l) for l in open(R + 'nm23_jobs.jsonl')]; b = [json.loads(l) for l in open(R + 'nm4_jobs.jsonl')]
lp = json.load(open(R + 'nm23_lp2.json')); out = {}
def gate(nulls, v): nulls = np.array(nulls); return dict(n=len(nulls), q99=float(np.quantile(nulls, .99)), max=float(nulls.max()), median=float(np.median(nulls)), lp2=v, P=float(((nulls >= v).sum() + 1) / (len(nulls) + 1)))
N2 = [r for r in a if r['kind'] == 'null']; C2 = [r for r in a if r['kind'] == 'ctrl']
out['NM2'] = gate([r['nm2'] for r in N2], lp['nm2_best'])
q = out['NM2']['q99']; out['NM2']['controls'] = [dict(plant=r['plant'], score=round(r['nm2'], 1), ordered=round(r['ordered'], 1), clears=r['nm2'] > q, found=r['nm2'] >= 0.99 * r['ordered'] - 1e-9 * 0) for r in C2 if r['k'] < 15]
for fam in ('vdc', 'crt'):
    out['NM3_' + fam] = gate([r['nm3'][fam][0] for r in N2], lp['nm3'][fam][0]); q = out['NM3_' + fam]['q99']
    out['NM3_' + fam]['controls'] = [dict(plant=r['plant'], score=round(r['nm3'][fam][0], 1), ordered=round(r['ordered'], 1), clears=r['nm3'][fam][0] > q) for r in C2 if r['k'] >= 15 and r['plant'].startswith(fam[:3])]
N4 = [r for r in b if r['kind'] == 'null']; C4 = [r for r in b if r['kind'] == 'ctrl']; L4 = [r for r in b if r['kind'] == 'lp2']
for fam in ('PR', 'PW', 'AR'):
    out['NM4_' + fam] = gate([r['fam'][fam][0] for r in N4], L4[0]['fam'][fam][0] if L4 else None) if L4 else dict(pending=True)
    q = float(np.quantile([r['fam'][fam][0] for r in N4], .99))
    out['NM4_' + fam]['controls'] = [dict(plant=r['plant'], score=round(r['fam'][fam][0], 1), ordered=round(r['ordered'], 1), clears=r['fam'][fam][0] > q) for r in C4 if r['plant'][:2].upper() == fam or (fam == 'AR' and r['plant'] in ('phi', 'spf'))]
if L4: out['NM4_named_lp2'] = L4[0]['fam']['named']; out['NM4_best_lp2'] = {k: L4[0]['fam'][k] for k in ('PR', 'PW', 'AR')}
json.dump(out, open(R + 'summary.json', 'w'), indent=1); print(json.dumps(out, indent=1))
